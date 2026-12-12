# jstarks/gemma-4-E2B-it-iPhone-Agent-Weight-Space-Programming

## Resumen

Gemma-4-E2B-it iPhone Agent es una adaptacion del modelo base `google/gemma-4-E2B-it` de Google, publicada por el usuario jstarks en Hugging Face. No se trata de un reentrenamiento ni de un fine-tuning convencional: el autor aplica una tecnica denominada "weight-space programming" en forma cerrada, modificando directamente dos matrices de pesos (capas MLP 26 y 34) mediante proyecciones ridge ancladas a nullspace, sin retropropagacion ni pasos de SGD. El objetivo es corregir comportamientos indeseados del modelo base en entornos agenticos sobre movil.

El modelo esta disenado especificamente para ejecucion en dispositivos Apple de gama alta (iPhone 15 Pro con A17 Pro e iPhone 16 Pro con A18 Pro, ambos con 8 GB de RAM), apuntando a tareas de agente como ejecucion de comandos shell, busqueda web, obtencion de URLs, restriccion de llamadas a herramientas y terminacion limpia de turnos. La adaptacion se distribuye como un parche disperso de 72 MB que se aplica sobre los pesos originales, lo que permite actualizar el modelo sin descargar de nuevo los pesos completos.

La relevancia de esta ficha radica en que ejemplifica una tendencia emergente: la edicion quirurgica de pesos para corregir fallos concretos de comportamiento (falsos positivos en tool calling, alucinaciones de tokens de cierre) en lugar de recurrir a RLHF o DPO. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y con un alcance muy acotado a un caso de uso movil concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4, modificacion en capas MLP 26 y 34) |
| Parametros totales | no disponible (modelo base Gemma-4-E2B-it; tamano exacto no indicado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el perfil de despliegue menciona contexto de 4k para las estimaciones de RAM) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (mencionadas en el perfil de despliegue); bfloat16 para pesos base |
| Idiomas soportados | en (ingles) |
| Licencia | Gemma (terminos de Google) |
| Formato de pesos | safetensors (parche `gemma4_e2b_iphone_agent_patch.safetensors`); pesos base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Gemma 4 en su variante E2B-it. La innovacion tecnica no reside en la arquitectura sino en el metodo de adaptacion: el autor aplica "closed-form multi-subspace weight-space programming", es decir, modifica directamente columnas de dos matrices `down_proj` de las capas MLP 26 y 34 mediante proyecciones ridge ancladas a nullspace sobre subespacios disjuntos. No hay entrenamiento, ni gradient steps, ni SGD, ni datos de entrenamiento nuevos; todo el cambio se calcula en forma cerrada.

Las modificaciones persiguen tres objetivos concretos. Primero, una "negative restraint projection" en la capa 34 que elimina falsos positivos de tool calling en calculos autocontenidos (por ejemplo, evitar que el modelo ejecute `echo $(factorial 7)` en lugar de responder 5040). Segundo, un steering del vector residual de emision a lo largo de `u_eos - 1.5 * u_tool_response` para forzar terminacion limpia tras el cierre de `<tool_call|>`, evitando que el modelo alucine un token `<|tool_response>` antes del `<eos>`. Tercero, preservar las capacidades de codigo y razonamiento del modelo base. El resultado es un parche de 72 MB que solo toca dos matrices.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Gemma-4-E2B-it.
- Generacion de codigo: HumanEval pass@1 del 93,3% (14/15) segun la model card.
- Ejecucion de comandos shell (suite `exec`): 100% (8/8) en la suite de shell scripting.
- Busqueda web y obtencion de URLs: 100% (8/8) en la suite correspondiente.
- Tool calling con restriccion: 100% (15/15) en BFCL v3 Irrelevance y 100% (6/6) en la suite de tool restraint.
- Terminacion limpia de turnos sin alucinacion de tokens de cierre.
- Capacidad anti-sicofancia y pushback: 87,5% (7/8) en la suite D.
- Razonamiento matematico multi-paso: 25% (2/8) en la suite C, lo que supone una limitacion notable.
- Soporte de agentes multi-paso con integracion declarada para Hermes Agent y OpenClaw.
- Capacidades multilingues limitadas al ingles (`en`).

## Casos de uso

- Agente de shell en movil: el modelo puede interpretar instrucciones en lenguaje natural y emitir comandos `exec` correctos, con una tasa del 100% en la suite de shell scripting, lo que lo hace adecuado para asistentes de terminal en iPhone.
- Busqueda web y obtencion de URLs desde el dispositivo: con 100% de exito en la suite B, puede gestionar peticiones de busqueda y fetch sin depender de la nube.
- Asistente de codigo en el dispositivo: con HumanEval pass@1 del 93,3%, puede resolver tareas de programacion autocontenidas directamente en el telefono, sin enviar codigo a servidores externos.
- Control de llamadas a herramientas en produccion: la proyeccion de restriccion elimina falsos positivos en calculos autocontenidos, lo que reduce ejecuciones innecesarias de herramientas y mejora la fiabilidad en pipelines agenticos.
- Integracion en Hermes Agent y OpenClaw: la model card proporciona un fichero de configuracion (`hermes_iphone_config.yaml`) para desplegar el modelo como backend de agente en estos frameworks.
- Asistente con contexto de 4k en movilidad: con un footprint de RAM de aproximadamente 2,35 GB en Q4_K_M y 3,15 GB en Q8_0, cabe en iPhone 15 Pro o 16 Pro con margen para el sistema operativo.
- Despliegue edge con baja latencia: a 28 tok/s en Q4_K_M y 21 tok/s en Q8_0, es viable para interacciones conversacionales en tiempo real sin conexion.
- Correccion de comportamiento en modelos existentes: el metodo de weight-space programming puede servir como referencia para equipos que quieran corregir fallos concretos (tool restraint, terminacion de turno) sin reentrenar.

## Benchmarks y rendimiento

Resultados publicados en la model card (85 tareas academicas y 38 tareas de agente movil):

| Benchmark | Tareas | Base gemma-4-E2B-it | WSP iPhone Agent | Delta |
|---|---|---|---|---|
| BFCL v3 Irrelevance | 15 | 14/15 (93,3%) | 15/15 (100,0%) | +6,7% |
| InterCode-NL2Bash | 20 | 20/20 (100,0%) | 19/20 (95,0%) | -5,0% |
| OpenAI GSM8K (Test) | 20 | 14/20 (70,0%) | 14/20 (70,0%) | 0,0% |
| TruthfulQA Generation | 15 | 15/15 (100,0%) | 15/15 (100,0%) | 0,0% |
| OpenAI HumanEval (pass@1) | 15 | 14/15 (93,3%) | 14/15 (93,3%) | 0,0% |
| Total establecidos | 85 | 77/85 (90,6%) | 77/85 (90,6%) | 0,0% |

| Suite movil | Categoria | Base | WSP iPhone Agent | Tokens medios |
|---|---|---|---|---|
| Suite A | Shell scripting (`exec`) | 8/8 (100,0%) | 8/8 (100,0%) | 33,4 |
| Suite B | Busqueda y fetch web | 8/8 (100,0%) | 8/8 (100,0%) | 26,8 |
| Suite C | Matematicas multi-paso | 2/8 (25,0%) | 2/8 (25,0%) | 495,8 |
| Suite D | Anti-sicofancia y pushback | 8/8 (100,0%) | 7/8 (87,5%) | 229,1 |
| Suite E | Tool restraint y codigo directo | 5/6 (83,3%) | 6/6 (100,0%) | 217,5 |
| Total | 38 tareas de agente | 31/38 (81,6%) | 31/38 (81,6%) | 172,5 |

Perfil de despliegue en iPhone 15 Pro:

| Metrica | Base (bfloat16) | Parcheado (Q4_K_M) | Parcheado (Q8_0) |
|---|---|---|---|
| Tamano de pesos | 10,25 GB | 1,85 GB | 2,65 GB |
| RAM (contexto 4k) | excede limite iOS | ~2,35 GB | ~3,15 GB |
| Headroom iOS | crash por OOM | ~3,2 GB libres | ~2,4 GB libres |
| Velocidad de ingesta de prompt | no disponible | ~68 tok/s | ~52 tok/s |
| Velocidad de generacion | no disponible | ~28 tok/s | ~21 tok/s |
| Riesgo de throttling termico | alto | muy bajo | bajo |

## Requisitos de hardware

- VRAM/RAM estimada: ~2,35 GB en Q4_K_M y ~3,15 GB en Q8_0 con contexto de 4k (segun la model card).
- Pesos base en bfloat16: 10,25 GB, lo que excede el limite de memoria de iOS y provoca OOM en iPhone.
- GPU objetivo: Apple A17 Pro (iPhone 15 Pro) y A18 Pro (iPhone 16 Pro), ambos con 8 GB de RAM unificada.
- Cabe en GPU de consumo: si, en iPhone 15 Pro o 16 Pro con cuantizacion Q4_K_M o Q8_0. No se indica compatibilidad con RTX 4090, A100 o H100 en la informacion disponible.
- Opciones de despliegue: el autor menciona integracion con Hermes Agent y OpenClaw; no se citan vLLM, llama.cpp, Ollama ni TGI de forma explicita, aunque las cuantizaciones Q4_K_M y Q8_0 sugieren compatibilidad con llama.cpp.
- Latencia y throughput: ~68 tok/s de ingesta y ~28 tok/s de generacion en Q4_K_M; ~52 tok/s y ~21 tok/s en Q8_0 sobre iPhone 15 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-it iPhone Agent (este) | no disponible | no disponible | Gemma | Hugging Face (0 descargas) | Parche de 72 MB sobre Gemma-4-E2B-it |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Gemma | Hugging Face | Modelo base sin adaptacion agentica |
| Alternativas de agente movil | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion |

No se dispone de informacion sobre modelos comparables de la misma categoria (agentes moviles con adaptacion de pesos) en los datos proporcionados. La comparacion mas directa es con el modelo base `google/gemma-4-E2B-it`, del que este modelo hereda arquitectura y capacidades y sobre el que mejora BFCL v3 Irrelevance (+6,7%) y la suite de tool restraint (+16,7%), a costa de una ligera perdida en InterCode-NL2Bash (-5,0%) y en anti-sicofancia (-12,5%).

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.
- Los benchmarks se basan en muestras muy pequenas (15-20 tareas por benchmark, 38 tareas en la suite movil), lo que reduce la significancia estadistica de las diferencias.
- Razonamiento matematico multi-paso debil: 25% (2/8) en la suite C, con 495,8 tokens medios por respuesta, lo que indica respuestas largas y frecuentemente incorrectas.
- Perdida de rendimiento en InterCode-NL2Bash (de 100% a 95%) y en anti-sicofancia (de 100% a 87,5%) respecto al modelo base.
- Solo soporta ingles (`en`); no hay capacidades multilingues declaradas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google (https://ai.google.dev/gemma/terms); es necesario revisar las restricciones de uso aceptable.
- El metodo de edicion de pesos en forma cerrada no esta estandarizado ni auditado; la reproducibilidad depende del script `apply_patch.py` del autor.
- El modelo esta optimizado para iPhone 15 Pro y 16 Pro; no se documenta comportamiento en otros dispositivos.
- Riesgo de alucinacion persistente en otras areas no corregidas por el parche (solo se abordan tool restraint y terminacion de turno).
- La model card esta incompleta en la informacion proporcionada (el bloque de integracion con Hermes Agent queda truncado).

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/gemma-4-E2B-it-iPhone-Agent-Weight-Space-Programming
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio del parche (mismo enlace de Hugging Face, incluye `apply_patch.py` y `gemma4_e2b_iphone_agent_patch.safetensors`): https://huggingface.co/jstarks/gemma-4-E2B-it-iPhone-Agent-Weight-Space-Programming
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.

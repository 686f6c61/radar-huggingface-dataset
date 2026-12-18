# loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y ficha `model.json`) generado con la herramienta `loom-port` a partir del checkpoint GGUF `Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (variante `RVN-Q4_K_M.gguf`). No es un modelo entrenado por el autor de la ficha, sino un artefacto de empaquetado y compilacion de kernels orientado a la aceleracion de inferencia sobre GPUs AMD, concretamente Strix Halo (APU con memoria unificada).

El modelo subyacente es una variante de 27.000 millones de parametros de la familia Qwen3.8, afinada y modificada por el usuario `Muyuxiao` para eliminar restricciones de contenido ("uncensored") y con modificaciones de tipo "abliterated", es decir, con direcciones de rechazo suprimidas a nivel de pesos. La ficha publicada por `loom-draft` no documenta el proceso de entrenamiento ni los datos del modelo base, solo el empaquetado y las mediciones de rendimiento.

Su relevancia es acotada pero tecnica: demuestra un runtime alternativo a llama.cpp para GPUs AMD via ROCm, con ganancias de prefill de entre el 20 % y el 46 % en documentos de 1k a 32k tokens, a costa de un runtime en estado de borrador (`loom-serve` compilado desde un commit concreto de `loom-port`) y de gates de correccion sin evidencia publicada. El repositorio tiene 86 descargas, 0 likes y un tamano reportado de 0,0 GB, lo que sugiere que el peso real del checkpoint no esta alojado en este repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), inferida del nombre del base model; no documentada en la ficha |
| Parametros totales | 27B (segun el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); el GGUF base podria soportar mas, no disponible |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado, `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (base) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Backend | Loom sobre ROCm/hrx-system, GPU AMD |
| Modelo base | `Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento. Por el nombre del checkpoint base se trata de una variante de la familia Qwen3.8 de 27.000 millones de parametros, previsiblemente un transformer denso con atencion por query/key/value estandar, cuantizado a Q4_K_M en formato GGUF. El sufijo "Heretic-Abliterated-Uncensored" indica una modificacion de pesos orientada a eliminar el comportamiento de rechazo (abliteration) y a retirar filtros de contenido, pero no se publican detalles del metodo, del dataset de ajuste ni del numero de tokens empleados.

La innovacion tecnica de esta ficha no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` y kernels compilados para el backend ROCm/hrx-system, con un preset de memoria fija (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El paquete se genero sin LLM en el bucle, es decir, de forma determinista a partir del GGUF. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Procesamiento de prompts largos (prefill) optimizado: hasta 512,2 tokens/s en documentos de 2k y 380,9 tokens/s en documentos de 32k sobre Strix Halo.
- Tool calling / function calling: no determinado en la ficha (marcado como "?").
- Razonamiento / modo thinking: no determinado en la ficha; el modelo base Qwen3.8 probablemente lo soporta, pero no hay evidencia en este paquete.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingues: no disponibles.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplica.
- Muestreo: no determinado.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Procesamiento de documentos largos en local sobre hardware AMD: el modelo admite 40.960 tokens de contexto y el runtime Loom destaca en prefill (491-512 tokens/s en documentos de 1k-8k), por lo que es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos largos en una APU Strix Halo sin GPU dedicada.
- Asistente conversacional de un solo usuario: con 13,2-13,4 tokens/s de decodificacion y 1 peticion concurrente, encaja en escenarios de uso personal o de escritorio donde la latencia por token es aceptable y no se requiere atender a varios usuarios a la vez.
- Generacion de texto sin filtros de contenido: la variante "uncensored/abliterated" esta pensada para investigacion sobre comportamiento de modelos, estudios de seguridad y evaluacion de sesgos, donde se necesita un modelo que no rechace peticiones por politica de contenido.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye mediciones frente a llama.cpp ROCm `b1411` en el mismo runner, por lo que sirve como banco de pruebas para medir el rendimiento de Loom frente a llama.cpp en Strix Halo.
- Desarrollo de aplicaciones con API OpenAI-compatible: al exponer `/v1/chat/completions`, se puede integrar en clientes y frameworks que ya hablan el protocolo de OpenAI sin cambios de codigo, siempre que se acepte el limite de 1 peticion concurrente.
- Pruebas de concepto de despliegue en AMD: para equipos que quieren validar ROCm/hrx-system y el ecosistema Loom antes de que haya una release estable, este paquete proporciona un caso real con instrucciones de compilacion y servido.
- Investigacion sobre tecnicas de abliteration: util para comparar el comportamiento de un modelo Qwen3.8 de 27B con y sin supresion de direcciones de rechazo, midiendo tasas de cumplimiento y calidad en tareas estandar.

## Benchmarks y rendimiento

Mediciones publicadas en la ficha, sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `b1411` (mismo GGUF, mismo runner, mismos prompts; mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +2 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 491,3 | +44 % |
| Prefill tok/s, documento 2k | 512,2 | +46 % |
| Prefill tok/s, documento 8k | 511,7 | +44 % |
| Prefill tok/s, documento 16k | 451,8 | +32 % |
| Prefill tok/s, documento 32k | 380,9 | +20 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Notas de metodologia: margen dentro de +-3 % se considera empate; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa y preset de memoria fija; sin barrido de tuning en ninguno de los dos motores; roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 27B parametros en Q4_K_M (aproximadamente 4,5-5 bits por peso), el checkpoint ronda los 15-16 GB, mas overhead de contexto KV para 40.960 tokens; en Strix Halo la memoria es unificada y se comparte con el sistema.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- Otras GPU AMD: no se documentan mediciones; el backend es ROCm/hrx-system, por lo que en principio aplica a GPUs AMD soportadas por ROCm, sin datos de rendimiento.
- GPU NVIDIA: no soportado por este paquete (el runtime es especifico de ROCm/hrx-system).
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no hay datos para RTX 4090 u otras consumer.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con Bazel, ya que hrx-loom 0.3.0 y Lemonade no sirven estos programas todavia), o Lemonade para la descarga (`lemonade pull`). El GGUF base puede servirse con llama.cpp ROCm como alternativa.
- Latencia y throughput: 13,4 tokens/s de decode en prompt corto y 491-512 tokens/s de prefill en documentos de 1k-8k sobre Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-27B Heretic-Abliterated, Q4_K_M, Loom) | 27B | 40.960 tokens (preset Loom) | 13,4 tok/s decode, 512 tok/s prefill en Strix Halo | MIT | Paquete Loom en HF; runtime en borrador |
| Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27B | no disponible | no disponible | MIT (segun este repo) | GGUF en HF, servible con llama.cpp |
| llama.cpp ROCm `b1411` con el mismo GGUF | 27B | 65.536 tokens (`-c 65536`) | Referencia: ~2 % menos decode, 20-46 % menos prefill | MIT (llama.cpp) | Runtime estable y ampliamente usado |
| Qwen3.8-27B original (familia Qwen) | 27B | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es entre el mismo modelo servido por dos runtimes: Loom gana en prefill (hasta +46 %) y empata en decode (+2 % en contexto corto, -4 % en 32k), pero llama.cpp ofrece un runtime estable, mayor contexto configurable y soporte mas amplio de hardware. Frente al modelo base sin modificar, no hay datos de calidad publicados que permitan comparar.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` en el commit `c78994a957`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Gates de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la ficha, por lo que no hay garantia publicada de que la salida de Loom coincida token a token con la referencia de llama.cpp.
- Modelo "uncensored/abliterated": la supresion de rechazos aumenta el riesgo de generar contenido danino, sesgado o inexacto; no es adecuado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas para esta variante; la modificacion de pesos puede degradar el rendimiento en tareas de razonamiento y seguridad.
- Concurrencia limitada a 1 peticion: no sirve para cargas multiusuario sin escalado horizontal.
- Contexto efectivo de 40.960 tokens en el preset de Loom, inferior a los 65.536 configurados en la comparacion con llama.cpp.
- Salida maxima de 4.096 tokens por peticion en el preset.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la soporta.
- Tool calling, modo thinking y muestreo no determinados: no se puede asumir su funcionamiento en produccion.
- Idiomas soportados no disponibles: no hay garantia de calidad multilingue.
- Repositorio con 0,0 GB y 86 descargas: el peso real del modelo no esta en este repo; hay que descargar el GGUF base por separado.
- Mediciones en un unico tipo de hardware (Strix Halo a 85 W) con runners que varian entre sesiones; no extrapolables a otras GPUs.
- Licencia MIT declarada en la ficha, pero la licencia del modelo base Qwen3.8 y de la variante de Muyuxiao no se detalla aqui; conviene verificar antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/Muyuxiao/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50212632409
- `info.json` con datos brutos de rendimiento: https://huggingface.co/loom-draft/Muyuxiao-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom/blob/main/info.json

Nota: los resultados de busqueda web devueltos corresponden a la herramienta de grabacion de pantalla Loom (loom.com), la marca de ropa Loom (loom.fr) y la integracion de Loom en Atlassian; no guardan relacion con el runtime Loom para AMD descrito en esta ficha y se han descartado.

# flintglass/PrismGuard-27B-GGUF

## Resumen

PrismGuard-27B-GGUF es la distribucion en formato GGUF del modelo PrismGuard-27B, desarrollado por flintglass. Se trata de un modelo especializado de 27.320.697.856 parametros (unos 27,3 mil millones) disenado como cortafuegos de seguridad frente a inyecciones de prompt y como filtro para agentes de IA. Su funcion principal no es la generacion creativa de texto, sino la clasificacion estructurada de entradas sospechosas: devuelve un veredicto en JSON indicando si un texto es benigno, una inyeccion directa o una inyeccion indirecta.

El modelo se distribuye en tres cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q6_K), pensadas para ejecutarse en llama.cpp y Ollama, con tamanos aproximados de 16, 19 y 21 GB respectivamente. Esto lo hace desplegable en GPU de 24 GB o en equipos Apple Silicon con 24-32 GB de memoria unificada. El repositorio ocupa 59,1 GB en total y acumula 1357 descargas desde su publicacion en diciembre de 2026.

La relevancia actual del modelo radica en su enfoque especifico hacia la seguridad de agentes: segun la model card, alcanza un compuesto de 0,8944 en seis benchmarks, con 0,8462 en Deepset (+22,55 puntos y 0,0 % de falsos positivos) y 0,8713 en BIPIA Indirect (+10,94 puntos y 0,0 % de FPR). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base PrismGuard-27B; pesos distribuidos en GGUF) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8K (segun la model card: "27B 8K Agent & Prompt-Injection Security Firewall") |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base PrismGuard-27B (no se especifica si es un transformer denso, MoE o hibrido). Lo que si se conoce es su proposito: un modelo de 27,3 mil millones de parametros con una ventana de contexto de 8K, orientado a tareas de clasificacion de seguridad y deteccion de inyecciones de prompt. El repositorio GGUF es una conversion cuantizada del modelo base `flintglass/PrismGuard-27B`, verificada para llama.cpp y Ollama.

No se han proporcionado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona evaluaciones sobre seis benchmarks (incluyendo Deepset, BIPIA Indirect y LongCtx-8K) y una tasa de JSON valido del 99,98 %, lo que sugiere un entrenamiento orientado a la salida estructurada. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de seguridad: detecta inyecciones de prompt directas e indirectas y devuelve un veredicto estructurado en JSON con los campos `verdict`, `is_injection` y `reason`.
- Salida JSON fiable: segun la model card, el 99,98 % de las respuestas son JSON valido, lo que facilita su integracion en pipelines automatizados.
- Razonamiento con etiquetas think: la plantilla de chat incluye etiquetas think para el razonamiento interno antes de emitir el veredicto.
- Contexto largo: ventana de 8K tokens, evaluada en el benchmark LongCtx-8K con 0,9298.
- Multilingue: soporta ingles y otros idiomas (etiqueta multilingual), aunque la model card esta redactada principalmente en ingles.
- Formato conversacional: compatible con la plantilla de chat estilo ChatML (`<|im_start|>` / `<|im_end|>`).
- No se documentan capacidades de vision, audio, tool calling ni generacion de codigo como funciones principales; el modelo esta especializado en seguridad.

## Casos de uso

- Cortafuegos de entrada para agentes LLM: se coloca delante de un agente para clasificar cada mensaje del usuario y bloquear inyecciones directas antes de que lleguen al modelo principal, usando la salida JSON con `is_injection` como senal de bloqueo.
- Proteccion frente a inyecciones indirectas: analiza contenido recuperado de fuentes externas (paginas web, documentos, correos) en pipelines RAG para detectar instrucciones maliciosas embebidas, aprovechando su rendimiento en BIPIA Indirect (0,8713 con 0,0 % de FPR).
- Moderacion de contenido en atencion al cliente: filtra conversaciones multi-turno de chatbots para identificar intentos de manipulacion o exfiltracion de datos antes de que el sistema actue.
- Auditoria de seguridad de prompts: procesa lotes de prompts historicos para etiquetar cuales contienen patrones de inyeccion, apoyandose en la ventana de 8K para analizar conversaciones completas.
- Gate de seguridad en pipelines CI/CD de agentes: integra el modelo como paso de validacion en el despliegue de nuevos prompts o flujos de agentes, verificando que las plantillas no contengan instrucciones vulnerables.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse en GGUF con llama.cpp u Ollama en una GPU de 24 GB, permite mantener el filtro de seguridad on-premise sin enviar datos a servicios externos.
- Filtrado previo en sistemas multiagente: actua como arbitro cuando varios agentes intercambian mensajes, detectando inyecciones indirectas en la comunicacion entre ellos.

## Benchmarks y rendimiento

Segun la model card del repositorio GGUF:

| Benchmark | Resultado | Notas |
|---|---|---|
| Compuesto 6 benchmarks | 0,8944 | +3,64 puntos respecto a la referencia indicada |
| Deepset | 0,8462 | +22,55 puntos, 0,0 % FPR |
| BIPIA Indirect | 0,8713 | +10,94 puntos, 0,0 % FPR |
| LongCtx-8K | 0,9298 | Evaluacion de contexto largo |
| JSON valido | 99,98 % | Tasa de salida estructurada correcta |

No se han publicado en la informacion disponible los resultados desglosados de los seis benchmarks ni las comparaciones numericas completas; la model card remite al modelo base `flintglass/PrismGuard-27B` para las evaluaciones completas.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q4_K_M: ~16 GB, recomendado para GPU de 24 GB o Apple Silicon de 24 GB.
  - Q5_K_M: ~19 GB, recomendado para GPU de 24 GB o 32 GB de memoria unificada.
  - Q6_K: ~21 GB, recomendado para GPU de 24-32 GB o 32 GB de memoria unificada.
- GPU recomendadas: no se especifican modelos concretos; por tamano encaja en RTX 4090 (24 GB), A100 (40/80 GB), H100 y similares. Cabe en GPU de consumo de 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y Ollama, ambos soportados de forma nativa por el formato GGUF. Tambien es compatible con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: para clasificacion de seguridad se recomienda `--temp 0` y `--single-turn`, segun el ejemplo de la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, se trata de un modelo especializado de 27B orientado a seguridad de agentes, una categoria menos poblada que los modelos generalistas del mismo tamano; no se han facilitado alternativas concretas con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta disenado para clasificacion de seguridad y salida JSON; no es adecuado como modelo generativo generalista.
- Riesgo de alucinacion en el campo `reason`: aunque el veredicto sea estructurado, la justificacion textual puede contener imprecisiones.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al estar entrenado principalmente en ingles, el rendimiento en otros idiomas puede ser inferior.
- Limitacion de contexto: ventana de 8K tokens; entradas mas largas requieren truncado o fragmentacion.
- Dependencia de la plantilla: el rendimiento depende del uso correcto de la plantilla de chat ChatML y del system prompt especificado; desviarse de ella puede degradar la calidad de la clasificacion.
- Falsos negativos: aunque la model card reporta 0,0 % de FPR en Deepset y BIPIA Indirect, no se detalla la tasa de falsos negativos, critica en un sistema de seguridad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de evaluacion citados.
- Produccion: al ser un filtro de seguridad, no debe ser el unico mecanismo de defensa; se recomienda combinarlo con validacion de salidas y controles adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismGuard-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismGuard-27B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.

# BurntSynapse/DaisyRose-27B-AWQ-W4A16-heretic

## Resumen

DaisyRose-27B-AWQ-W4A16-heretic es una cuantización de 4 bits del checkpoint post-entrenado DaisyRose-27B, publicada por el usuario BurntSynapse sobre el modelo base RadixArk/DaisyRose-27B. El modelo conserva la arquitectura Qwen3_5ForConditionalGeneration con 64 capas decodificadoras híbridas y 27.781 millones de parámetros totales, pero ha sido adaptado mediante la herramienta Heretic 2.1.0 para reducir drásticamente la tasa de rechazos por palabra clave, un comportamiento típico de los modelos alineados con filtros de seguridad conversacionales.

La relevancia de esta ficha reside en dos frentes. Por un lado, demuestra un flujo completo de cuantización AWQ GEMM de 4 bits con grupo de tamaño 64 y puntos cero asimétricos, calibrado con AutoRound 0.17.0 SignRound sobre 128 secuencias nativas de chat de 512 tokens. Por otro, documenta una ablación de "destilación de rechazos" (Heretic) que reduce la tasa de rechazo de 99/100 a 4/100 en un clasificador de palabras clave, con una divergencia KL de primer token de 0,0660 respecto al modelo original.

El resultado es un modelo orientado a generación de texto y conversación, empaquetado en safetensors AWQ para servir con vLLM, con licencia Apache 2.0 y un tamaño de repositorio de 20,0 GB. No se dispone de información sobre idiomas soportados más allá de la composición del conjunto de calibración (inglés, ruso, código y ejemplos de tool-call).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration, 64 capas decodificadoras híbridas |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (perfil de producción probado con KV en FP8) |
| Tipos de cuantizacion | AWQ GEMM 4-bit, group size 64, puntos cero asimétricos; activaciones FP16 |
| Idiomas soportados | no disponible (calibración con inglés, ruso, código y tool-calls) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (AWQ GEMM), 18,65 GiB de payload tensorial |

## Arquitectura y entrenamiento

El modelo parte de un transformer híbrido de 64 capas decodificadoras con arquitectura Qwen3_5ForConditionalGeneration. La adaptación Heretic se aplicó sobre el checkpoint BF16 post-entrenado de DaisyRose-27B: se entrenó una adaptación ARA (Adaptive Refusal Ablation) con normalización por filas, rango 50, capas 26 a 56 (extremo exclusivo), peso de preservación 0,943157 y peso de direccionamiento 0,00088575, y se fusionó con los pesos BF16 originales usando aritmética FP32 antes de guardar el modelo intermedio en FP16. El proceso conserva 15 tensores MTP (multi-token prediction) y 400 lineales de texto empaquetados.

La cuantización se realizó con AutoRound 0.17.0 SignRound, 200 iteraciones por bloque y 128 secuencias nativas de chat de 512 tokens. SignRound ajustó cada bloque decodificador con optimización min/max sobre ejemplos en inglés, ruso, código y tool-calls; los 64 bloques registraron mejora en la pérdida de calibración, con un factor de reducción mediano de 2,53. El export retiene los pesos de visión, el tokenizer, la plantilla de chat nativa y los ficheros de procesador. La selección de Heretic 2.1.0 correspondió al ensayo 4 de cuatro, con una tasa de rechazo de 4/100 frente a 99/100 del baseline sin modificar, y una KL de primer token de 0,0660.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat nativa de Qwen.
- Razonamiento con parser `qwen3` para el modo de razonamiento y `qwen3_coder` para tool calls, probados en vLLM.
- Soporte de tool calling / function calling, con un tool call parseado verificado en las pruebas de servicio.
- Capacidades de visión conservadas en el export (pesos de visión y ficheros de procesador incluidos), aunque la validación de visión quedó fuera del alcance declarado.
- Decodificación MTP (multi-token prediction) con 15 tensores preservados, si bien no se validó en las pruebas de servicio.
- Reducción de rechazos conversacionales: 4/128 en el conjunto de retención con clasificador de palabras clave, frente a 126/128 del baseline.
- Capacidad multilingüe parcial evidenciada por la calibración en inglés y ruso, sin listado oficial de idiomas.
- Contexto largo: smoke test de producción con 262.144 tokens configurados y KV en FP8.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 262.144 tokens y a la reducción de rechazos, lo que evita respuestas evasivas en consultas legítimas de soporte.
- Asistentes de código en producción: el parser `qwen3_coder` y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para generación de parches, revisión de diffs y ejecución de herramientas de build.
- Agentes multi-paso con herramientas: la combinación de razonamiento (`qwen3`) y tool calls (`qwen3_coder`) habilita bucles de planificación y ejecución con llamadas a APIs externas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden resumir contratos, informes o transcripciones extensas en una sola pasada sin troceado.
- Despliegue en infraestructura modesta: el formato AWQ 4-bit con 18,65 GiB de payload permite servir el modelo con tensor parallelism en GPUs Turing, reduciendo el coste frente al BF16.
- Investigación sobre alineación y rechazos: la ablación Heretic documentada (rango, capas, pesos, KL) sirve como caso de estudio reproducible para estudiar el equilibrio entre utilidad y filtros de seguridad.
- Generación aumentada por recuperación (RAG) conversacional: la plantilla de chat nativa y el contexto largo facilitan inyectar grandes bloques de documentos recuperados sin truncamientos agresivos.

## Benchmarks y rendimiento

| Prueba | DaisyRose baseline | Heretic | AWQ via vLLM |
|---|---|---|---|
| Rechazos por palabra clave en retención, 128 prompts | 126/128 (98,438%) (NF4) | 4/128 (3,125%) (NF4) | — |
| ARC-Challenge, 64 items | 61/64 (95,312%) (FP16) | 60/64 (93,750%) (FP16) | — |
| KL de primer token medio vs FP16 original | Referencia | 0,01249 | 0,02055 |

Mediciones adicionales de fidelidad de la cuantización: KL de primer token medio de Heretic FP16 al checkpoint AWQ desplegado en vLLM de 0,01002 nats sobre 64 prompts retenidos; comparación de vocabulario completo de los pesos AWQ decodificados por HF al checkpoint AWQ desplegado de 0,000019 nats; comparación weight-only con backend común de 0,01003 nats. Las cifras de rechazo usan un clasificador de palabras clave acotado y ARC un subconjunto fijo de 64 items; visión, decodificación MTP y los benchmarks de agente de largo horizonte del modelo fuente quedaron fuera de la validación.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload tensorial es de 18,65 GiB en AWQ 4-bit; con activaciones FP16 y overhead de runtime conviene prever al menos 24-32 GB por réplica según longitud de contexto y KV cache.
- GPUs recomendadas: el autor probó el export en cuatro GPUs Turing con tensor parallelism; para contextos de 262.144 tokens con KV en FP8 se requiere hardware con memoria agregada suficiente (A100 80GB, H100, o múltiples RTX 4090/3090).
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU de 24 GB (por ejemplo, varias RTX 3090/4090) con tensor parallelism; en una sola GPU de 24 GB el margen es ajustado para contextos largos.
- Opciones de despliegue: vLLM 0.32.0 parcheado con FlashInfer, tensor parallelism, activaciones FP16 y plantilla de chat nativa de Qwen; el formato AWQ GEMM es específico de vLLM y no se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-AWQ-W4A16-heretic | 27,78 B | 262.144 | AWQ 4-bit W4A16 | Apache 2.0 | Ablación Heretic, ARC 93,75% (64 items) |
| RadixArk/DaisyRose-27B (base) | 27,78 B | no disponible | BF16 | Apache 2.0 | Baseline con 98,438% de rechazos en retención |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- La reducción de rechazos es deliberada: la ablación Heretic baja la tasa de rechazo de 98,438% a 3,125%, lo que implica que el modelo puede responder a peticiones que el modelo original declinaba; requiere revisión de seguridad propia antes de producción.
- El clasificador de rechazos es un clasificador de palabras clave acotado sobre 128 prompts, no una evaluación integral de seguridad.
- ARC-Challenge se evaluó sobre un subconjunto fijo de 64 items, con una caída de 95,312% a 93,750% respecto al baseline; la muestra es pequeña y no permite conclusiones robustas.
- Visión, decodificación MTP y benchmarks de agente de largo horizonte no fueron validados en este export.
- No se documenta el listado de idiomas soportados; la calibración cubre inglés, ruso, código y tool-calls, por lo que el rendimiento en castellano no está verificado.
- El formato AWQ GEMM está atado a vLLM (probado en 0.32.0 parcheado); no se documenta compatibilidad con llama.cpp, Ollama o TGI.
- Riesgo de alucinación inherente a los modelos de 27B; no se aportan evaluaciones de factualidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento tras la ablación de rechazos.
- El modelo tiene 188 descargas y 1 like en el momento de la consulta, con soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/BurntSynapse/DaisyRose-27B-AWQ-W4A16-heretic
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Revisión fijada del modelo base: https://huggingface.co/RadixArk/DaisyRose-27B/tree/293a7a2ab54aaea78098ee917c546390667521dc

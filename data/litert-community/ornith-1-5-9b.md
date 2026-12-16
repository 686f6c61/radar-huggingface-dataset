# litert-community/Ornith-1.5-9B

## Resumen

Ornith-1.5-9B es un modelo de lenguaje denso de 9B parámetros desarrollado por Ornith AI como post-entrenamiento de Qwen/Qwen3.5-9B, orientado a tareas de razonamiento y programación agéntica. Esta ficha corresponde a la conversión comunitaria a formato LiteRT-LM (`.litertlm`) publicada por litert-community, pensada para ejecución on-device y en el borde (edge) mediante el runtime LiteRT-LM de Google. El modelo base hereda la arquitectura híbrida de Qwen3.5: 32 capas, de las cuales 24 usan GatedDeltaNet (atención lineal) y 8 usan atención completa.

La relevancia de esta conversión radica en que permite desplegar un modelo de razonamiento de 9B en hardware de consumo y dispositivos móviles con cuantización mixta INT4/INT8, manteniendo un rendimiento reportado por el proveedor de 70,6 en SWE-bench Verified y 46,2 en Terminal-Bench 2.1. El contexto nativo del modelo es de 262.144 tokens, aunque los ficheros LiteRT-LM incluidos están configurados con un presupuesto de 4.096 tokens. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 32 capas (24 GatedDeltaNet de atención lineal + 8 de atención completa), hidden size 4096, 16 cabezas de atención con 4 KV heads de 256, atención lineal con 16 key heads y 32 value heads de 128 |
| Parametros totales | 8.953.803.264 (solo decodificador de texto; el release completo tiene 9.653.104.368 incluyendo torre de visión y cabeza MTP, no incluidas en estos ficheros) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo base; 4.096 tokens en los ficheros LiteRT-LM |
| Tipos de cuantizacion | Mixed INT4 (int4 blockwise-32 en pesos fully connected, int8 en embedding y lm_head, proyecciones de decay/gate de GatedDeltaNet en float) e INT8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | LiteRT-LM (`.litertlm`), con variantes para CPU y GPU |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura híbrida de Qwen3.5, que combina 24 capas de GatedDeltaNet (atención lineal con estado recurrente de tamaño constante) con 8 capas de atención completa (una de cada cuatro). Esta configuración reduce el coste de memoria del KV cache: solo las 8 capas de atención completa mantienen un KV cache creciente, mientras que las 24 capas lineales almacenan una convolución y un estado recurrente de tamaño fijo. El vocabulario es de 248.320 tokens con embeddings no atados.

Ornith-1.5 se describe como un paso hacia la construcción de modelos fundacionales mediante auto-mejora end-to-end: el modelo genera sus propias tareas de entrenamiento, descubre estrategias para resolverlas y mejora su política mediante aprendizaje por refuerzo. El checkpoint upstream es multimodal e incluye una cabeza de multi-token prediction, pero los ficheros LiteRT-LM contienen únicamente el decodificador de texto. La conversión se realizó con litert-torch (commit 115a1360 con el parche híbrido de Qwen3.5) y se probó con litert-lm 0.18.0.

## Capacidades

- Generación de texto y razonamiento: modelo de razonamiento cuyo turno del asistente abre por defecto con un bloque de etiquetas think; en estos ficheros el chat template ejecuta el modelo con el pensamiento desactivado.
- Programación agéntica: orientado a tareas de coding agéntico, con resultados reportados en SWE-bench Verified y Terminal-Bench 2.1.
- Atención lineal híbrida: 24 de 32 capas usan GatedDeltaNet, lo que reduce el coste de contexto largo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente en la información; el chat template incluido está verificado para conversaciones sin herramientas.
- Modo thinking: el modelo base lo soporta por defecto, pero los ficheros LiteRT-LM lo desactivan deliberadamente (el chat template escribe el bloque think vacío).
- Visión y audio: no disponibles en estos ficheros (solo decodificador de texto).

## Casos de uso

- Asistente de programación en el borde: desplegar el modelo en un portátil o estación de trabajo con GPU de consumo para autocompletado, revisión de código y resolución de tareas de terminal, aprovechando su rendimiento reportado en SWE-bench Verified (70,6) y Terminal-Bench 2.1 (46,2).
- Agentes de codificación autónomos en CI/CD: integrar el modelo en pipelines que ejecutan tareas multi-paso de reparación de bugs o generación de parches, con la ventaja de que el modelo fue entrenado específicamente para coding agéntico.
- Aplicaciones on-device en móvil: usar los ficheros LiteRT-LM con cuantización INT4 mixta (6,03 GB) para inferencia local en dispositivos con LiteRT-LM 0.19.x/0.20.0, sin depender de la nube.
- Razonamiento con contexto largo en local: aprovechar la arquitectura híbrida (solo 8 capas con KV cache creciente) para tareas de análisis de documentos extensos, aunque los ficheros incluidos limitan el contexto a 4.096 tokens.
- Prototipado de agentes de terminal: emplear el modelo como núcleo de un agente que ejecuta comandos y resuelve tareas de sistema, dado su entrenamiento en Terminal-Bench.
- Evaluación de modelos de razonamiento en hardware de consumo: usar la conversión como referencia para medir throughput y latencia en Mac Studio M4 Max (45,6 tok/s en GPU con Mixed INT4 según el autor de la conversión).

## Benchmarks y rendimiento

Datos reportados por el proveedor (Ornith), promediados sobre cinco ejecuciones; no verificados por el autor de la conversión:

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B |
|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 |
| SWE-bench Verified | 70,6 | 69,4 | 53,2 |

Rendimiento de la conversión LiteRT-LM (medido en Mac Studio M4 Max):

| Métrica | Valor |
|---|---|
| Decodificación (Mixed INT4, litert-lm 0.18.0, GPU) | 45,6 tok/s |
| Mejora de prefill (Mixed INT4 GPU composite v0190 vs Mixed INT4, litert-lm 0.19.2) | +27,6 % |
| Mejora de decodificación (Mixed INT4 GPU composite v0190 vs Mixed INT4, litert-lm 0.19.2) | +24,5 % |

## Requisitos de hardware

- VRAM/RAM estimada: Mixed INT4 ocupa 6,03 GB; INT8 ocupa 9,17 GB; el modelo en bf16 pesa aproximadamente 19 GB.
- GPU recomendadas: el autor de la conversión probó en Mac Studio M4 Max (GPU). No se especifican GPUs NVIDIA concretas en la información disponible.
- Cabe en GPU de consumo: sí, con la variante Mixed INT4 (6,03 GB) en GPUs con al menos 8 GB de VRAM; la variante INT8 requiere al menos 10-12 GB.
- Opciones de despliegue: LiteRT-LM 0.20.0 (GPU, fichero `mixed_int4_gpu_composite_v0200`), LiteRT-LM 0.19.x (GPU, `mixed_int4_gpu_composite_v0190`; CPU, `int8`). Los ficheros `_v0190` declaran `min_runtime_version` 0.19.0.
- Latencia y throughput: 45,6 tok/s en decodificación con Mixed INT4 en GPU de Mac Studio M4 Max (litert-lm 0.18.0); mejoras de +27,6 % en prefill y +24,5 % en decodificación con los ficheros GPU composite v0190 en litert-lm 0.19.2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B (esta conversión) | 8,95B (texto) | 262.144 (4.096 en LiteRT-LM) | SWE-bench Verified 70,6; Terminal-Bench 2.1 46,2 | MIT | LiteRT-LM, HF |
| Ornith-1.0-9B | 9B (no disponible detalle) | No disponible | SWE-bench Verified 69,4; Terminal-Bench 2.1 43,1 | No disponible | LiteRT-LM, HF |
| Qwen3.5-9B | 9B | 262.144 | SWE-bench Verified 53,2; Terminal-Bench 2.1 21,3 | No disponible | HF |
| Qwen3.5-4B / 2B / 0.8B | 4B / 2B / 0.8B | No disponible | No disponible | No disponible | LiteRT-LM, HF |

## Limitaciones y advertencias

- El modo thinking está desactivado en estos ficheros: el chat template escribe el bloque think vacío en cada turno del asistente, por lo que las respuestas no incluyen razonamiento explícito. No hay interruptor para activarlo.
- El contexto efectivo en los ficheros LiteRT-LM es de 4.096 tokens, muy inferior a los 262.144 tokens del modelo base.
- Solo se incluye el decodificador de texto: no hay torre de visión ni cabeza de multi-token prediction, por lo que no soporta entrada multimodal.
- Los benchmarks de SWE-bench Verified y Terminal-Bench 2.1 son reportados por el proveedor y no han sido verificados de forma independiente por el autor de la conversión.
- Los ficheros `_v0190` requieren LiteRT-LM 0.19.0 o superior; en la GPU de 0.18.1 devuelven `!!!…`.
- El chat template incluido está verificado byte a byte contra el modo `enable_thinking=False` de Ornith solo para conversaciones sin herramientas; el comportamiento con tool calling no está verificado.
- La variante "Ornith-1.5-9B-Mobile" mencionada en el README no tiene repositorio público en el momento de la redacción, y estos ficheros no son esa variante.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales más allá de la licencia MIT.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/litert-community/Ornith-1.5-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Conversión previa Ornith-1.0-9B: https://huggingface.co/litert-community/Ornith-1.0-9B
- Conversiones Qwen3.5-4B: https://huggingface.co/litert-community/Qwen3.5-4B
- Conversión Qwen3.5-2B: https://huggingface.co/litert-community/Qwen3.5-2B
- Conversión Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM

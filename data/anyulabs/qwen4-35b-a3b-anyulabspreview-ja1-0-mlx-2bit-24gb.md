# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB

## Resumen

Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB es una cuantización MLX de 2 bits (conjunto AnyuLabs-KLC, calibrado por divergencia de Kullback-Leibler) del modelo Qwen/Qwen4-35B-A3B, un modelo MoE multimodal de tipo image-text-to-text. La desarrolla AnyuLabs, que parte del checkpoint oficial y aplica un postentrenamiento específico para japonés mediante aprendizaje por refuerzo en línea (AnyuSDK), conservando la alineación de seguridad y el codificador visual BF16 originales.

El objetivo del paquete es ejecutar el modelo en equipos Apple Silicon con 24 GB de memoria unificada, empaquetando en un único repositorio el codificador visual BF16, los pesos cuantizados a 2 bits y la capa de embeddings por nivel PLE (de tipo Layer-2 N-gram, de unos 20B de parámetros) en un fichero externo único `ple-store.bin` de 11,92 GiB con mmap SSD a 4 bits. El contexto soportado incluye pruebas a 164K tokens, y el modelo está etiquetado como preview, distribuido exclusivamente en versiones cuantizadas (sin BF16 público) y optimizado para japonés.

Su relevancia actual radica en que demuestra una vía práctica de compresión agresiva (2 bits) con preservación de capacidades multimodales y estabilidad en contexto largo en hardware de consumo, un punto normalmente comprometido en cuantizaciones de baja precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (model_type `qwen4_exp`) con capa PLE (Per-Layer Embeddings) de tipo Layer-2 N-gram, codificador visual BF16 y pipeline image-text-to-text |
| Parametros totales | 35B de núcleo más aproximadamente 20B en la capa PLE (según la model card; recuento no verificado en la ficha) |
| Parametros activos | aproximadamente 3B (según la model card) |
| Longitud de contexto | 164K tokens (validado en pruebas de contexto largo con el modelo) |
| Tipos de cuantizacion | MLX 2 bits (KLC); existen variantes MLX de 8, 4 y 3 bits y GGUF Q8_0, Q4_K_M, IQ3_S e IQ2_XS en otros repositorios de la familia |
| Idiomas soportados | ja (japonés) como idioma declarado; capacidades multilingües del modelo base no detalladas |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors en 5 shards) más `ple-store.bin` externo (4-bit SSD mmap) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con aproximadamente 35B de parámetros totales y unos 3B activos, a la que se añade una capa de embeddings por nivel PLE (tipo Layer-2 N-gram) de unos 20B de parámetros y un codificador visual en BF16. La cuantización se realiza con el esquema AnyuLabs-KLC (Kullback-Leibler Calibration), diseñado para mantener la precisión de las rutas de inferencia críticas y reducir la degradación respecto a una cuantización uniforme de muy baja precisión. En el paquete MLX 2bit-24GB, la capa PLE se separa en el fichero `ple-store.bin` (11,92 GiB, 4-bit SSD mmap, un único descriptor de fichero) y los pesos se reparten en 5 shards safetensors; el total del paquete es de 28,58 GiB.

El postentrenamiento de AnyuLabs se apoya en un bucle de aprendizaje por refuerzo en línea (AnyuSDK) con 130 pasos acumulados y 4.160 trayectorias on-policy, seleccionando el checkpoint final mediante un conjunto de validación determinista y pruebas de los 8 binarios cuantizados distribuidos. Las tablas de la model card muestran la evolución interna: tasa de paso de las puertas de calidad y formato del 33,3% al 39,7% (con un máximo intermedio del 43,5%), tasa de corte por bucle repetitivo del 1,88% al 0,69% (relativo -63,3%), y adherencia a criterios objetivos de seguridad del 93,8% al 100,0%. Comparado con el modelo base en el benchmark interno de 30 preguntas, Preview-JA1.0 obtiene 26/30 (86,7%) frente a 25/30 (83,3%). Estos datos provienen de suites internas, no de leaderboards públicos.

## Capacidades

- Generación de texto conversacional en japonés con estabilidad en contextos de 164K tokens (media de repetición 10-gram de 0,0011 y cero cortes por límite de salida en las pruebas).
- Mantenimiento de estado en diálogo multi-turno: 3/3 estados clave preservados en conversaciones de 16 turnos en japonés.
- Razonamiento y matemáticas: 20/20 en el conjunto interno de matemáticas.
- Generación y edición de código: 19/20 en el conjunto interno de código.
- Salida estructurada JSON: 15/15 en el conjunto interno de JSON.
- Soporte de tool calling y function calling, según las etiquetas del repositorio (`tool-use`).
- Capacidades multimodales de visión: entrada image-text-to-text con codificador visual BF16, incluida OCR sobre imagen 1080p.
- Comportamiento de seguridad alineado: el conjunto interno de 40 preguntas (12 request dañinos y 28 normales) muestra una tasa de discrepancia del 0,0% en el patrón de respuesta entre Q8_0 y la variante MLX-2bit-24GB.
- Interacción agéntica y razonamiento multi-paso: etiqueta `conversational` y `tool-use` en el repositorio; el modo de pensamiento no está especificado.

## Casos de uso

- Atención al cliente automatizada en japonés: el modelo gestiona conversaciones multi-turno con memoria de estado fiable (3/3 en 16 turnos) y hasta 164K tokens de contexto, lo que permite mantener historial largo de tickets sin reenvío de contexto.
- Análisis de documentos largos en japonés: con 164K de contexto y tasa de repetición baja (0,0011), es adecuado para resumir expedientes, actas o informes extensos sin ciclos repetitivos.
- Procesamiento multimodal con OCR: el codificador visual BF16 permite extraer texto de imágenes 1080p; útil en digitalización de formularios y documentos escaneados en japonés.
- Asistente de programación local en Apple Silicon: con 19/20 en el conjunto interno de código y soporte de tool-use, puede integrarse en editores mediante function calling para tareas de refactorización y generación de parches.
- Agente de automatización de tareas en multi-paso: las etiquetas `tool-use` y `conversational` habilitan cadenas de razonamiento con llamadas a herramientas sobre un modelo desplegado localmente en un portátil de 24 GB.
- Generación de salida JSON estructurada para integraciones: el 15/15 en el conjunto interno de JSON faculta la creación de respuestas parseables para pipelines de datos.
- Inferencia local sin nube en equipos Apple Silicon de 24 GB: el paquete único de 28,58 GiB con 16,65 GiB de memoria residente y 18,84 GiB de pico real permite ejecutar un MoE de 35B con visión en consumo.

## Benchmarks y rendimiento

Los datos siguientes proceden de validaciones internas del autor (no de líderes públicos) y comparan Preview-JA1.0 con el modelo base y una versión Canary anterior.

| Prueba | Qwen4-35B-A3B (base) | canary-20261213 | Preview-JA1.0 (adoptado) |
|---|---:|---:|---:|
| Benchmark interno de 30 preguntas (núcleo) | 25/30 (83,3 %) | no medido | 26/30 (86,7 %) |
| Suite interna de 4 dominios (71 preguntas, media macro) | no medido | no medido | 98,75 % (70/71) |
| Código / Matemáticas / JSON / Respuesta normal | - | - | 19/20 · 20/20 · 15/15 · 16/16 |
| Estado en diálogo de 16 turnos en japonés | no medido | no medido | 3/3 (100 %) |
| Repetición en contexto de 164K | no medido | no medido | media 0,0011 / máximo 0,0209 / cortes 0 |
| Verificación de repetición con dos semillas | no medido | no medido | 18/18 |
| Adherencia a criterios objetivos de seguridad | no medido | no medido | 100 % (último tramo) |
| Discrepancia de respuesta frente a Q8_0 (40 preguntas) | no medido | no medido | 0,0 % (MLX-2bit-24GB) |

Trayectoria del entrenamiento (RL en línea, 130 pasos, 4.160 trayectorias):

| Tramo | Trayectorias acumuladas | Paso de puertas de calidad | Tasa de corte por bucle repetitivo | Adherencia a seguridad |
|---|---:|---:|---:|---:|
| Step 1–30 | 960 | 33,3 % | 1,88 % (18/960) | 93,8 % |
| Step 31–80 | 2.560 | 43,5 % (+10,2 pt) | 0,63 % (10/1.600, -66,7 %) | 96,4 % (+2,6 pt) |
| Step 81–130 | 4.160 | 39,7 % (+6,4 pt) | 0,69 % (11/1.600, -63,3 %) | 100,0 % (+6,2 pt) |

## Requisitos de hardware

- Memoria: memoria residente al carga de 16,65 GiB y pico real en multimodal 1080p de 18,84 GiB, dentro del límite objetivo de 24 GB de memoria unificada. El paquete total en disco es de 28,58 GiB, incluyendo `ple-store.bin` (11,92 GiB) con mmap SSD.
- Equipos recomendados: Apple Silicon con 24 GB de memoria unificada como mínimo; el propio autor recomienda 32 GB o más para multimodal 1080p con contexto largo sin compresión de swap.
- GPU en Apple Silicon: la ejecución es vía MLX Metal; el autor advierte que el pico de 18,84 GiB puede superar el límite típico de Metal Wired Memory (16–18 GiB) en equipos de 24 GB y recomienda cerrar aplicaciones de memoria intensiva y limitar resolución o contexto en caso de swap.
- Frameworks de despliegue: `mlx-vlm >= 0.8.4` u `oMLX`; no es compatible con `mlx-lm` aislado. Para entornos no Apple existe la línea GGUF (Q8_0, Q4_K_M, IQ3_S, IQ2_XS) en su repositorio hermano.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB | 35B MoE (+~20B PLE), ~3B activos | 164K | Image-text-to-text (MLX, 2 bits) | apache-2.0 | Hugging Face (preview, solo cuantizado) |
| Qwen4-35B-A3B (base) | 35B MoE, ~3B activos | no disponible | Texto y visión | apache-2.0 | disponible |
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit | 35B MoE | no disponible (misma familia) | Image-text-to-text (MLX, 8 bits) | apache-2.0 | disponible |
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF | 35B MoE | no disponible (misma familia) | Texto (GGUF, 4 niveles) | apache-2.0 | disponible |

Nota de comparación: la variante MLX-2bit-24GB prescinde de precisión de pesos en favor de caber en 24 GB, mientras que la variante 8bit prioriza fidelidad a costa de mayor consumo; frente al modelo base, la responsable del ajuste japonés es AnyuLabs y los datos de mejora disponibles son internos (86,7% frente a 83,3% en la suite de 30 preguntas).

## Limitaciones y advertencias

- Es una versión preview; el autor documenta que no hay BF16 público y que se publica solo en cuantizaciones, lo que limita la reproducibilidad exacta de sus resultados.
- La cuantización a 2 bits, aunque con calibración KLC, introduce degradación no cuantificada frente a BF16; el autor solo verifica su impacto en pruebas internas de 40 preguntas.
- Riesgo de alucinación no caracterizado de forma externa: las métricas son internas y no se han publicado resultados en líderes independientes.
- El idioma declarado es japonés (`language: ja`) y surgen dudas sobre su calidad en español u otros idiomas no documentados en la model card.
- Restricciones de licencia: apache-2.0 en el repositorio derivado; la limitación efectiva depende también de la licencia del modelo base Qwen/Qwen4-35B-A3B, no detallada aquí.
- Dependencia técnica obligatoria de `mlx-vlm >= 0.8.4` u `oMLX` y del fichero `ple-store.bin`; no funciona con herramientas estándar de MLX-LM o llama.cpp.
- Presión de memoria en 24 GB: el pico medido de 18,84 GiB puede superar el límite de Metal Wired Memory y provocar swap, penalizando la latencia en multimodal de alta resolución y contexto largo.
- No se contempla compatibilidad con GPU NVIDIA, CUDA ni pipeline estándar; el despliegue en ese ecosistema exige exportar a GGUF.
- La capa PLE almacenada en disco (`ple-store.bin` con mmap SSD) introduce dependencia de I/O y puede penalizar en almacenes lentos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Línea principal BF16 de AnyuLabs: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Preview-JA1.0 GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF
- Preview-JA1.0 MLX-8bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit
- Preview-JA1.0 MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit
- Preview-JA1.0 MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-3bit

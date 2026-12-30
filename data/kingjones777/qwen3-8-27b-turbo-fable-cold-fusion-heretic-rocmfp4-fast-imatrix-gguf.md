# kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF es una cuantización en formato GGUF con tipos de tensor ROCmFP4/ROCmFP5 calibrados mediante importance matrix (imatrix) del modelo DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, a su vez derivado de Qwen/Qwen3.8-27B. Lo publica el usuario kingjones777 y está orientado a ejecución local en hardware AMD Ryzen AI Max+ 395 (arquitectura gfx1151, Strix Halo) con ROCm.

El modelo base es un transformer denso de 27.320.697.856 parámetros con arquitectura `qwen3_5` (capas de atención clásica combinadas con capas de atención lineal), torre de visión multimodal y cabeza de borrador MTP (multi-token prediction) para decodificación especulativa. La cuantización reduce el peso de los archivos a 15,3-18,4 GB según la variante (LEAN, FAST, COHERENT), lo que permite cargar un modelo de 27B con contexto de hasta 131.072 tokens en un sistema con 128 GB de memoria unificada.

Su relevancia radica en que demuestra un flujo completo de cuantización de precisión reducida específica para ROCm (fuera del ecosistema CUDA habitual), con métricas publicadas de velocidad (hasta 748 tok/s de procesamiento de prompt y 53,0 tok/s de generación) y de fidelidad frente al modelo original (95,0-97,2 % de coincidencia en el siguiente token). Requiere un fork específico de llama.cpp o el motor Super Roc 0.28.1, ya que llama.cpp estándar no carga los tipos ROCmFP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso `qwen3_5` (atención + atención lineal), con torre de visión multimodal y cabeza MTP |
| Parámetros totales | 27.320.697.856 (≈27,3 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.072 tokens (configurable con `--context`) |
| Tipos de cuantización | ROCmFP4 y ROCmFP5 calibrados con imatrix (variantes LEAN, FAST, COHERENT); cabeza MTP en Q4_0; mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Tamaños de archivo por variante:

| Variante | Archivo | Tamaño | Coincidencia con el original |
|---|---|---:|---:|
| LEAN | `...-ROCmFP4-LEAN-w3.gguf` | 15,3 GB | 95,0 % |
| FAST | `...-ROCmFP5-FAST-w3.gguf` | 17,4 GB | 96,4 % |
| COHERENT | `...-ROCmFP5-COHERENT-w3.gguf` | 18,4 GB | 97,2 % |

## Arquitectura y entrenamiento

La arquitectura es la del modelo Qwen3.8-27B: un transformer denso con capas de atención estándar y capas de atención lineal (`qwen3_5`), lo que reduce el coste de memoria del contexto largo. Incluye además una torre de visión de 27 capas con encoder deepstack (Qwen3.5-VL), exportada como archivo `mmproj` en BF16, y una cabeza de predicción multi-token (MTP) restaurada por DavidAU, que actúa como drafter en decodificación especulativa.

Sobre el entrenamiento del modelo base no se dispone de datos en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO: no disponible). Lo que sí se documenta es el proceso de ajuste del modelo que sirve de base a esta cuantización: tres etapas de desarrollo, una etapa de des-censura posterior («Heretic») y una etapa de «sanación», realizadas por DavidAU sobre Qwen3.8-27B.

La innovación técnica propia de este repositorio es la cuantización: pesos de precisión reducida ROCmFP4/ROCmFP5 calibrados con importance matrix, generados a partir de los pesos en precisión completa de DavidAU, con recetas (`.recipe.json`) asociadas a cada archivo. El motor Super Roc 0.28.1 (o el fork ROCmFPX de llama.cpp) añade soporte para los tipos de tensor ROCmFP4, la torre de visión y la cabeza MTP. Las cifras de fidelidad se midieron comparando el siguiente token elegido frente al modelo original en precisión completa en 10.341 posiciones de prosa en inglés, código y conversaciones.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y generación de código, con velocidades de generación superiores en código que en prosa según las mediciones publicadas (por ejemplo, 34,3 frente a 23,3 tok/s en la variante LEAN con prompts de 4K).
- Comprensión de imágenes (pipeline `image-text-to-text`): la torre de visión Qwen3.5-VL permite entrada de imagen junto a texto; verificado por el autor con una imagen de prueba roja que devolvió «Red» (1.094 tokens de prompt, unos 1.024 correspondientes a imagen).
- Decodificación especulativa mediante cabeza MTP propia, que eleva la generación a 27-33 tok/s en código, razonamiento y JSON frente a unos 13 tok/s sin ella.
- Contexto largo de hasta 131.072 tokens, con capas de atención lineal que reducen el coste de memoria.
- Modelo des-censurado («Heretic»): el ajuste del modelo base elimina restricciones de contenido del modelo original.
- No se documenta tool calling, function calling ni capacidades de audio en la información disponible.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395 (Strix Halo): el caso de uso principal y medido por el autor. Un modelo de 27B con visión y contexto de 131.072 tokens cabe en 128 GB de memoria unificada con archivos de 15,3-18,4 GB, a velocidades de hasta 53 tok/s de generación, sin GPU dedicada.
- Asistente de código con decodificación especulativa: usar la cabeza MTP Q4_0 como drafter permite 27-33 tok/s en generación de código y JSON, útil para autocompletado y generación de estructuras de datos en un flujo de desarrollo interactivo.
- Análisis de documentos largos: el contexto de 131.072 tokens con capas de atención lineal permite procesar prompts de decenas de miles de tokens (se midieron prompts de hasta 46.000 tokens) en una sola pasada, adecuado para resumen y extracción de información sobre documentos extensos.
- Procesamiento de imágenes con consulta textual: el archivo mmproj BF16 permite clasificar o describir imágenes (verificado con clasificación de color), aplicable a etiquetado básico y anotación asistida.
- Investigación sobre cuantización ROCmFP4/ROCmFP5: el repositorio incluye recetas de cuantización, tres variantes con compromisos distintos de tamaño/fidelidad y cifras de coincidencia del siguiente token, lo que lo hace útil para estudios de compresión de modelos en GPUs AMD.
- Despliegue con API compatible con endpoints: el servidor Super Roc expone una API local (`superroc serve -i 127.0.0.1 -p 8080`), compatible con clientes de endpoints, para integrar el modelo en aplicaciones internas sin salida a internet.
- Experimentación con modelos sin censura: el ajuste «Heretic» y la etapa de «sanación» están pensados para investigación sobre comportamiento de modelos sin restricciones de contenido, con las advertencias legales que implican.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de velocidad y fidelidad de cuantización, medidas en Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de potencia «performance» (~140 W bajo carga), con thinking desactivado, temperatura 0, una petición a la vez, caché de prompt vacía y 128 tokens generados.

Velocidades por variante (prompt / generación en tok/s):

| Variante | Prosa 4K | Código 4K | Prosa 32K | Código 32K |
|---|---:|---:|---:|---:|
| LEAN | 748 / 23,3 | 738 / 34,3 | 634 / 19,4 | 603 / 32,5 |
| FAST | 596 / 19,5 | 587 / 28,9 | 523 / 18,4 | 501 / 27,7 |
| COHERENT | 573 / 18,8 | 565 / 38,4 | 507 / 16,5 | 481 / 26,9 |

Máximos publicados: hasta 748 tok/s de procesamiento de prompt y hasta 53,0 tok/s de generación (valores «hasta» son el mejor resultado medido con cada archivo, en los textos anteriores o en tres tareas de programación). Fidelidad frente al modelo original en precisión completa: 95,0 % (LEAN), 96,4 % (FAST), 97,2 % (COHERENT) sobre 10.341 posiciones. Medición anterior con Super Roc 0.20.0: 588,5 tok/s de prompt, 28,99 tok/s de generación, 39,5 tok/s en código.

## Requisitos de hardware

- VRAM/memoria: los archivos pesan 15,3 GB (LEAN), 17,4 GB (FAST) y 18,4 GB (COHERENT); hay que sumar la cabeza MTP (dos archivos Q4_0 de 1,68 GB) y el mmproj BF16. Con contexto de 131.072 tokens la caché KV añade memoria adicional; reduce `--context` para bajarla.
- Hardware medido: Ryzen AI Max+ 395 (gfx1151), 128 GB de memoria unificada, perfil «performance» (~140 W). Es el único hardware con cifras publicadas.
- GPU recomendadas: no disponible para otras GPU. El proyecto apunta exclusivamente a AMD Strix Halo con ROCm (gfx1151).
- GPU de consumo: no hay datos para RTX 4090 ni similares; la cuantización está orientada a memoria unificada AMD, no a GPU NVIDIA.
- Motores de despliegue: Super Roc 0.28.1 o superior (recomendado para los archivos nuevos), o el fork kingjones30/ROCmFPX de llama.cpp (compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`) para los archivos anteriores. llama.cpp estándar no carga los tipos ROCmFP4.
- Latencia y throughput: hasta 748 tok/s de prompt y 53,0 tok/s de generación en el mejor caso; 573-634 tok/s de prompt y 16,5-41,0 tok/s de generación en textos de 32K. El código generado suele ir más rápido que la prosa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad/fidelidad de cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FAST, ROCmFP5) | 27,3 B (denso) | 131.072 | 96,4 % de coincidencia en siguiente token frente al base | Apache 2.0 | GGUF, motor Super Roc / ROCmFPX |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27,3 B | No disponible | Referencia en precisión completa | No disponible | Pesos en precisión completa |
| Variante LEAN (ROCmFP4) | 27,3 B | 131.072 | 95,0 % | Apache 2.0 | GGUF, 15,3 GB |
| Variante COHERENT (ROCmFP5) | 27,3 B | 131.072 | 97,2 % | Apache 2.0 | GGUF, 18,4 GB |

No se han publicado comparativas frente a otros modelos de la misma categoría (por ejemplo, cuantizaciones Q4_K_M o GGUF convencionales de Qwen3.8-27B) en la información disponible.

## Limitaciones y advertencias

- Requiere software no estándar: llama.cpp de serie no puede cargar los archivos; hace falta Super Roc 0.28.1+ o el fork ROCmFPX. Sin ello el modelo no es utilizable.
- Hardware objetivo único: las métricas solo se han validado en Ryzen AI Max+ 395 (gfx1151) con 128 GB; el rendimiento y la compatibilidad en otras GPU AMD o NVIDIA no están documentados.
- Alucinación: el autor evalúa la fidelidad de la cuantización (95,0-97,2 % de coincidencia en el siguiente token), pero no se documentan tasas de alucinación del modelo base ni del ajuste.
- Modelo des-censurado: el ajuste «Heretic» y la etapa de «sanación» eliminan las restricciones de contenido del modelo original; el autor describe el repositorio como «research arti[fact]» (texto truncado). El uso en producción de contenido sensible es responsabilidad del operador.
- Sesgos y multilingüismo: no hay información sobre sesgos ni sobre idiomas soportados; las mediciones de fidelidad se hicieron sobre prosa en inglés, código y conversaciones, por lo que el comportamiento en castellano no está evaluado.
- Formato de repositorio: el tamaño total del repositorio es de 70,4 GB porque incluye varias variantes; descargar solo los archivos necesarios.
- Restricciones de licencia: la licencia del repo es Apache 2.0, pero la licencia del modelo base DavidAU no se indica en la información disponible; conviene verificarla antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Super Roc 0.28.1: https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Fork ROCmFPX (kingjones30): https://github.com/kingjones30/ROCmFPX
- Fork ROCmFPX original (charlie12345): https://github.com/charlie12345/ROCmFPX
- Prompts de referencia Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks

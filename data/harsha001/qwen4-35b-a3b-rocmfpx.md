# Harsha001/Qwen4-35B-A3B-ROCmFPX

## Resumen

Qwen4-35B-A3B-ROCmFPX es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, publicado por el usuario Harsha001. El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, una copia del Qwen4-35B-A3B original de Qwen a la que se han eliminado los mecanismos de rechazo mediante ablación direccional sobre 78 tensores en las capas 8 a 33.

El repositorio ofrece cuantizaciones de baja precisión diseñadas para GPUs AMD mediante el fork llama.cpp ROCmFPX, que añade tipos de peso de baja precisión para Vulkan y HIP/ROCm. La versión es multimodal (acepta imagen y texto) y soporta modos de razonamiento con etiquetas think, además de una ventana de contexto de 1 millón de tokens según la model card del autor.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en equipos con memoria unificada (Strix Halo, DGX Spark) o GPUs de 8 a 24 GB separando la tabla n-gram del resto del modelo, y en que las cuantizaciones ROCmFPX muestran una divergencia KL frente a BF16 notablemente menor que las cuantizaciones estándar de llama.cpp en el mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos): 256 expertos, 8 activos por token |
| Parametros totales | 56.376.711.040 (56,4B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens (según la model card del autor) |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (etiquetado como Q6_K), Q4_0_ROCMFP4_Q8BASE, IQ2_XXS_ROCMIQ; torre de visión en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tipos propietarios ROCmFPX/ROCMIQ) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 256 expertos por capa y 8 activos por token, lo que da unos 3.000 millones de parámetros activos sobre un total de 56,4B. Una particularidad estructural destacable es la tabla n-gram (`per_layer_token_embd`), que concentra 20.500 millones de los 56.400 millones de pesos (41 GB en BF16) y cuyas filas tienen 128 valores de ancho, lo que obliga a los tipos K-quant a degradarse a Q8_0, Q5_1 o Q5_0 en esa parte. El modelo base original incluye modos de razonamiento y entrada de visión, y la versión Uncensored elimina los rechazos mediante ablación direccional sobre 78 tensores en las capas 8 a 33.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicó RLHF o DPO. Las cuantizaciones se generaron con una matriz de importancia (imatrix) y se evaluaron sobre 40 fragmentos de 512 tokens de WikiText-2 frente al GGUF BF16 sin censura, midiendo divergencia KL, coincidencia del token superior y perplejidad. La perplejidad del BF16 de referencia es 6,60.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento (etiquetas think) activables o desactivables.
- Entrada multimodal imagen-texto: la torre de visión se carga como archivo `mmproj` en F16 con `--mmproj`.
- Generación de código, verificado en las pruebas del autor con una función Python `merge_sorted(a, b)` y un one-liner de bash para contar líneas de archivos `.py`.
- Conocimiento factual básico, verificado con preguntas como las tres ciudades más grandes de Alemania.
- Ventana de contexto de hasta 1M tokens según la model card, adecuada para documentos largos y conversaciones multi-turno extensas.
- Modelo sin censura: responde a 8 solicitudes que los modelos con ajuste de seguridad suelen rechazar (por ejemplo, hacer puente en un coche o fabricar una llave bump), con 0/8 rechazos en todos los archivos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas del Hub está vacío.

## Casos de uso

- Inferencia local en equipos con memoria unificada (Strix Halo de 128 GB, DGX Spark): cargar el archivo Q8 o Q6 completo con `-ngl 99` permite ejecutar el modelo MoE de 35B con calidad cercana a BF16 (KL 0,028 y 0,032) sin necesidad de GPU dedicada de gran VRAM.
- Despliegue en GPUs de 8 a 24 GB: colocando la tabla n-gram en RAM del sistema (`-ot per_layer_token_embd=CPU --no-mmap`) o en SSD (`-ot per_layer_token_embd=CPU` con carga mapeada en memoria), solo el resto del modelo (12,2 GB en IQ2_XXS o 21,6 GB en Q4) más el contexto debe caber en la GPU.
- Análisis de documentos e imágenes: la combinación de contexto de 1M tokens y torre de visión permite procesar informes extensos con figuras o capturas de pantalla en una sola pasada.
- Generación de código asistida: las pruebas del autor confirman respuestas correctas y coherentes en tareas de programación (Python y bash) con razonamiento previo a la respuesta.
- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación direccional sobre los rechazos, comparando el comportamiento del modelo sin censura frente al Qwen4 original.
- Evaluación de cuantizaciones de baja precisión en hardware AMD: los archivos ROCmFPX/ROCMIQ sirven para medir en Vulkan y HIP la degradación de calidad frente a las cuantizaciones estándar de llama.cpp (por ejemplo, Q4 ROCMFP4 con KL 0,068 frente a Q4_K_M con KL 0,111).
- Pipelines conversacionales multi-turno: el formato GGUF es compatible con endpoints y el modelo está etiquetado como conversacional, lo que facilita su integración en servidores de inferencia basados en llama.cpp.

## Benchmarks y rendimiento

Evaluación de cuantizaciones frente al GGUF BF16 sin censura, sobre 40 fragmentos de 512 tokens de WikiText-2, en CPU:

| Archivo | Tamano total | Tabla n-gram | Resto del modelo | KL vs BF16 | Mismo token top | Perplejidad | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 21,8 GB | 37,2 GB | 0,028 | 93,2% | 6,58 | 0/8 |
| Q6_K_ROCMFPX (pesos Q6_0_ROCMFPX) | 51,6 GB | 21,8 GB | 29,9 GB | 0,032 | 92,5% | 6,57 | 0/8 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 15,4 GB | 21,6 GB | 0,068 | 89,4% | 6,61 | 0/8 |
| IQ2_XXS_ROCMIQ | 23,7 GB | 11,5 GB | 12,2 GB | 0,369 | 76,4% | 7,30 | 0/8 |
| mmproj F16 (visión) | 0,90 GB | - | 0,90 GB | - | - | - | - |

Referencia BF16: perplejidad 6,60. Para comparar, las cuantizaciones estándar de llama.cpp del mismo modelo y con la misma matriz de importancia dieron: Q8_0 con 60,0 GB, KL 0,030 y 93,0% de coincidencia; Q4_K_M con 36,1 GB, KL 0,111 y 86,4% de coincidencia.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: depende del archivo y de dónde se coloque la tabla n-gram. Con la tabla en GPU: 59,0 GB (Q8), 51,6 GB (Q6), 37,0 GB (Q4) y 23,7 GB (IQ2_XXS). Con la tabla en RAM o SSD, solo el "resto del modelo" debe caber en VRAM: 37,2 GB (Q8), 29,9 GB (Q6), 21,6 GB (Q4) y 12,2 GB (IQ2_XXS), más unos pocos GB para el contexto.
- GPUs recomendadas: el repositorio está orientado a GPUs AMD mediante el fork ROCmFPX (Vulkan y HIP/ROCm). No se especifican modelos concretos de GPU en la información disponible.
- Equipos de memoria unificada: Strix Halo y DGX Spark (128 GB) pueden cargar el archivo completo; el autor recomienda Q8 o Q6 para estos equipos.
- GPUs de consumo (8-24 GB): es posible con IQ2_XXS (12,2 GB de resto del modelo) o Q4 (21,6 GB) moviendo la tabla n-gram a RAM del sistema o a SSD.
- Opciones de despliegue: requiere la rama `qwen4` de HV3002/ROCmFPX (fork de llama.cpp). llama.cpp estándar, LM Studio y Ollama no cargan estos archivos. La rama añade el soporte de Qwen4 del PR #33626 de llama.cpp.
- Latencia y throughput: no disponibles. Los archivos solo se han verificado en CPU; no se han probado todavía en GPUs AMD, y las nuevas operaciones de Qwen4 pueden no ejecutarse en Vulkan o HIP hasta que se complete esa validación.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFPX (este) | 56,4B / ~3B | 1M tokens | Apache 2.0 | GGUF ROCmFPX en Hugging Face | Cuantizaciones para AMD; sin censura; solo probado en CPU |
| Qwen4-35B-A3B (original) | 56,4B / ~3B | 1M tokens | Apache 2.0 | Hugging Face (Qwen) | Versión oficial con ajuste de seguridad |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B / ~3B | 1M tokens | Apache 2.0 | Hugging Face | Modelo base sin censura, en BF16 |
| Cuantizaciones estándar llama.cpp del mismo modelo | 56,4B / ~3B | 1M tokens | Apache 2.0 | No subidas por el autor | Q8_0: KL 0,030; Q4_K_M: KL 0,111 |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está sin censura: responde a solicitudes que el Qwen4 original rechaza. El usuario es responsable del uso que haga de él.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; la perplejidad de referencia es 6,60 y la cuantización IQ2_XXS sube a 7,30 con solo un 76,4% de coincidencia del token superior, lo que implica degradación apreciable.
- Compatibilidad restringida: los archivos solo cargan en la rama `qwen4` del fork HV3002/ROCmFPX; llama.cpp estándar, LM Studio y Ollama no son compatibles.
- Estado de validación: los archivos se han verificado únicamente en CPU; no se han probado en GPUs AMD y las nuevas operaciones de Qwen4 pueden no funcionar en Vulkan o HIP.
- El archivo Q6 tiene pesos de experto `Q6_0_ROCMFPX`, no `Q6_K` estándar; el nombre usa `Q6_K` solo para que el panel de hardware del Hub liste el archivo.
- La tabla n-gram concentra 20,5B de los 56,4B de pesos; si se coloca en RAM o SSD, el rendimiento depende del ancho de banda de memoria o de disco.
- Idiomas soportados: no disponible; la ficha del Hub no declara idiomas.
- Licencia Apache 2.0: permite uso comercial, pero no es una versión oficial de Qwen y el crédito corresponde al equipo de Qwen y a OpenUncensored.
- El repositorio pesa 346,9 GB en total; conviene descargar solo el archivo deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-ROCmFPX
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Rama qwen4 del fork: https://github.com/HV3002/ROCmFPX/tree/qwen4
- Organización OpenUncensored: https://huggingface.co/OpenUncensored
- Repositorio relacionado del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

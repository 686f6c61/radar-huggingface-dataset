# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-fp16-ngram-mtp es una cuantización mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente chimpanzeetaxidriver. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con capacidades de imagen-a-texto, convertido al formato MLX para su ejecución en hardware Apple Silicon. El checkpoint cuantizado conserva las cabezas MTP (multi-token prediction) actualizadas del modelo base y mantiene la tabla de embeddings n-gram PLE en su precisión original (FP16) en lugar de cuantizarla, lo que lo hace especialmente adecuado para despliegues donde dicha tabla se descarga a SSD.

La relevancia de esta ficha radica en que es una cuantización de precisión mixta orientada a inferencia local en Mac: combina capas en 8 bits afines (grupo 64 y grupo 128), capas en FP16 y un pequeño bloque en FP32, con un promedio efectivo de 8,784 bits por peso excluyendo la tabla n-gram (11,385 bits/peso para el checkpoint completo). El resultado es un repo de 80,9 GB que contiene 56.823 millones de parámetros lógicos, de los cuales 35.038 corresponden al modelo de lenguaje, 20.480 a la tabla de embeddings n-gram, 0.447 a la torre de visión y 0.859 a la cabeza MTP.

El modelo requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio, por lo que es imprescindible activar esa opción antes de cargarlo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con cabezas MTP y embeddings n-gram PLE; formato MLX |
| Parametros totales | 56.823.261.843 (56,823B); 35,038B en el modelo de lenguaje, 20,480B en la tabla n-gram, 0,447B en visión, 0,859B en la cabeza MTP |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ (oMLX v0.8.6rc1): affine 8-bit grupo 128 (1,336B), affine 8-bit grupo 64 (34,537B), FP16 (20,504B), FP32 (0,447B); promedio efectivo 8,784 bits/peso sin tabla n-gram y 11,385 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 80,9 GB de repo; 75,313 GiB de almacenamiento efectivo |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Qwen con pipeline image-text-to-text, lo que implica una torre de visión (0,447B de parámetros en esta cuantización) acoplada a un modelo de lenguaje de 35,038B. La arquitectura incorpora cabezas MTP (multi-token prediction), actualizadas en el commit c93e56b del modelo base, y una tabla de embeddings n-gram PLE de 20,480B de parámetros que en esta cuantización se mantiene en FP16 en lugar de comprimirse. Esta decisión de diseño permite descargar la tabla n-gram a SSD sin degradar su precisión, algo que el autor describe como la opción preferida en la mayoría de casos cuando se aplica ese offload.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta publicación es la cuantización de precisión mixta con oQ: distribución de bits por componente (8 bits en la mayor parte de los pesos del lenguaje, FP16 en la tabla n-gram y en parte de las capas, FP32 en un bloque residual de 0,447B), conservación de las cabezas MTP y preservación de la tabla PLE. El checkpoint requiere Trust Remote Code por el tokenizador y el chat template.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text permite entrada conjunta de imagen y texto.
- Procesamiento de imágenes: torre de visión de 0,447B de parámetros incluida en el checkpoint.
- Decodificación multi-token (MTP): las cabezas MTP actualizadas del modelo base están presentes, lo que habilita decodificación especulativa a nivel de modelo.
- Embeddings n-gram PLE: tabla de 20,480B de parámetros que aporta contexto léxico adicional y puede descargarse a SSD.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada grande: el formato MLX y la cuantización mixta permiten ejecutar un MoE de 56,8B parámetros lógicos en equipos Apple Silicon con suficiente memoria unificada, aprovechando el offload de la tabla n-gram a SSD para reducir la presión de memoria.
- Asistentes multimodales de escritorio: al ser image-text-to-text, puede emplearse en aplicaciones locales que reciben capturas de pantalla o imágenes y generan descripciones, resúmenes o respuestas, sin enviar datos a la nube.
- Prototipado de decodificación especulativa: las cabezas MTP conservadas permiten experimentar con decodificación multi-token en MLX para medir aceleraciones de throughput frente a decodificación autoregresiva estándar.
- Procesamiento de documentos con imágenes: extracción de información de capturas, gráficos o formularios combinando la torre de visión con el modelo de lenguaje, en un flujo local.
- Investigación sobre cuantización mixta: el checkpoint sirve como referencia para estudiar el impacto de mantener la tabla n-gram en FP16 frente a cuantizarla, comparando calidad y uso de memoria.
- Evaluación de modelos Qwen4 en hardware Apple: útil para benchmarks de latencia y calidad en MLX antes de decidir un despliegue en servidor con otras herramientas.
- Offload a SSD en equipos con memoria unificada limitada: el diseño del checkpoint está pensado para que la tabla n-gram resida en disco, lo que permite ajustar el modelo a configuraciones de memoria más modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint completo ocupa 75,313 GiB (80,867 GB). Con la tabla n-gram (38,148 GiB) descargada a SSD, la parte residente en memoria ronda los 37 GiB, aunque el autor no detalla el pico exacto de memoria durante la inferencia.
- Hardware objetivo: Apple Silicon con MLX; el tamaño del checkpoint sugiere equipos con memoria unificada de 64 GB o superior para carga completa, o de 32-48 GB con offload de la tabla n-gram a SSD.
- GPU NVIDIA: no es el objetivo de esta publicación (formato MLX); no se proporcionan requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no aplica al formato MLX; en cuanto a memoria, un checkpoint de 75 GiB no cabe en GPUs de consumo de 24 GB sin cuantización adicional.
- Opciones de despliegue: MLX (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.
- Requisito obligatorio: activar Trust Remote Code para cargar el tokenizador y el chat template.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-fp16-ngram-mtp (este) | 56,823B logicos (35,038B LM) | no disponible | MLX safetensors, cuantizacion mixta 8-bit/FP16/FP32 | Apache 2.0 | Requiere Trust Remote Code; conserva tabla n-gram en FP16 |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (A3B) | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| Otras cuantizaciones oQ del mismo base | no disponible | no disponible | MLX | Apache 2.0 | No se dispone de datos de otras variantes en la informacion proporcionada |

No se dispone de información suficiente sobre alternativas comparables de la misma categoría (MoE multimodal cuantizado para MLX) en la información proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio; cargarlo sin esa opción falla, y activarla implica confiar en el código del autor.
- Es una cuantización, no el modelo original: la precisión mixta puede introducir degradaciones de calidad frente al Qwen4-35B-A3B base, especialmente en tareas sensibles a pesos de baja precisión.
- Tabla n-gram en FP16: aunque preserva precisión, incrementa el tamaño del checkpoint hasta 75,313 GiB; sin offload a SSD la huella de memoria es elevada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; aplicable el riesgo habitual de los modelos generativos, sin datos específicos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y del código de tokenizador incluido.
- Popularidad nula en el momento de la ficha (0 descargas, 0 likes), lo que reduce la validación comunitaria del checkpoint.
- No se documentan benchmarks, latencias ni requisitos de memoria pico, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ8e-fp16-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de cabezas MTP actualizadas: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx

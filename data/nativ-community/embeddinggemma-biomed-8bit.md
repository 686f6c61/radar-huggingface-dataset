# nativ-community/embeddinggemma-biomed-8bit

## Resumen

EmbeddingGemma Biomed 8-bit es una conversion cuantizada del modelo de embeddings biomedical de Google DeepMind, publicada por la comunidad Nativ para ejecutarse localmente en Apple Silicon mediante MLX-VLM. El modelo original es un encoder multimodal disenado para generar representaciones vectoriales normalizadas de 768 dimensiones a partir de texto, imagenes, audio y video, orientado a tareas de recuperacion y similitud semantica en el dominio biomedico.

Esta version concreta aplica cuantizacion affine de 8 bits con group size 64 a las 219 matrices de pesos del encoder de texto, mientras que los 1.157 tensores restantes (incluidos los encoders de vision y audio y sus proyecciones de entrada) se mantienen en BF16. El resultado ocupa 1.235 GB en disco y reduce el coste de inferencia en hardware Apple respecto al checkpoint original en precision completa.

Su relevancia radica en que permite desplegar un encoder biomedico multimodal en un portatil con chip Apple M-series, algo inviable con el modelo original en BF16, manteniendo una fidelidad numerica muy alta (coseno minimo de 0,9997 frente a FP32 en las pruebas de validacion del autor de la conversion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multimodal (embedding_gemma2), con encoders de texto, vision y audio |
| Parametros totales | Aproximadamente 740M |
| Parametros activos | 440M con imagenes, 270M solo texto (no es MoE; la variacion depende de las modalidades activas) |
| Longitud de contexto | 8.192 tokens en la entrada (segun Google) |
| Tipos de cuantizacion | 8-bit affine, group size 64 (solo encoder de texto); resto en BF16 |
| Idiomas soportados | Multilingue |
| Licencia | Health AI Developer Foundations (other) |
| Formato de pesos | MLX / safetensors (1.235 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es EmbeddingGemma for Biomedicine de Google DeepMind, un encoder multimodal derivado de la familia EmbeddingGemma. Produce un unico vector normalizado de 768 dimensiones por entrada, y admite entradas combinadas de texto, imagen, audio y video. La variacion en el numero de parametros activos (740M totales, 440M con imagenes, 270M solo texto) indica que los encoders de cada modalidad se activan segun el tipo de input.

La conversion realizada por Nativ Community cuantiza unicamente el encoder de texto (219 matrices de pesos en affine de 8 bits, group size 64) y deja el resto de tensores, incluidos vision, audio y sus proyecciones, en BF16. La validacion reportada compara 13 vectores normalizados frente al checkpoint original en Transformers 5.22.1 en FP32 sobre CPU, con cosenos minimos de 0,999716 (texto), 0,999904 (imagen), 0,999783 (imagen con texto), 0,999899 (dos imagenes), 0,999851 (audio) y 0,999894 (video). No se proporcionan datos sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto en multiples idiomas con un vector normalizado de 768 dimensiones por entrada.
- Extraccion de caracteristicas de imagen (image-feature-extraction) y correspondencia entre figuras y pies de foto.
- Procesamiento de audio y video, aunque el encoder de audio heredado no tiene adaptacion biomedica.
- Combinacion de multiples modalidades (varias vistas de imagen junto con texto) en un unico vector.
- Similitud semantica entre frases (sentence-similarity) y recuperacion de pasajes.
- Admite prefijos de tarea y prompts de consulta segun las convenciones de entrada de Google.
- Reduccion de dimensionalidad del vector (por ejemplo, conservar las primeras 512 o 256 componentes y renormalizar en float32) para indices mas pequenos.

## Casos de uso

- Busqueda semantica de literatura biomedica: indexar pasajes de articulos cientificos con el encoder de texto y recuperar los mas relevantes ante consultas en lenguaje natural, aprovechando el contexto de 8.192 tokens y el soporte multilingue.
- Recuperacion de figuras por descripcion textual: usar el encoder de imagen para indexar figuras y el de texto para las consultas, permitiendo localizar imagenes relevantes en repositorios cientificos.
- Emparejamiento figura-pie de foto: codificar ambos elementos en el mismo espacio vectorial y medir similitud coseno para validar o sugerir correspondencias en documentacion clinica.
- Clasificacion y agrupacion de documentos: generar embeddings de informes o notas clinicas y aplicar clustering o clasificacion por similitud para organizar grandes volumenes de texto.
- Sistemas RAG en dominio biomedico: usar los vectores como base de un indice vectorial para alimentar un LLM con contexto recuperado, ejecutandose localmente en un Mac sin enviar datos sensibles a la nube.
- Prototipado de busqueda multimodal: combinar varias vistas de una imagen y su texto asociado en un unico vector para construir demos de busqueda que acepten imagen y texto como consulta.
- Evaluacion de similitud entre estudios: comparar abstracts o descripciones de estudios para detectar duplicados o trabajos relacionados, con la ventaja de ejecucion local en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada por el autor de la conversion es la fidelidad numerica frente al checkpoint original en FP32, con cosenos minimos entre 0,999716 y 0,999904 segun la modalidad. El propio autor advierte que estas comprobaciones miden acuerdo numerico en ejemplos pequenos y que la calidad de recuperacion, el rendimiento clinico y el comportamiento con contexto completo requieren evaluacion separada.

## Requisitos de hardware

- VRAM/espacio en disco: 1,235 GB de pesos en disco; en memoria unificada de Apple Silicon se requiere aproximadamente esa cantidad mas el overhead del runtime (del orden de 2-3 GB en total).
- GPU recomendadas: chips Apple Silicon (la validacion se realizo en un Apple M5 Max). No es un formato pensado para GPUs NVIDIA, ya que usa MLX.
- Cabe en consumer GPU: si, en Macs con chip Apple M-series; no aplica a GPUs NVIDIA en su formato actual.
- Opciones de despliegue: MLX-VLM 0.8.6 junto con MLX 0.33.0 y Transformers 5.22.1, segun las versiones probadas por el autor. Para el checkpoint original en otros entornos, Transformers.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad.
- Precision: mantener los calculos en BF16 o float32; float16 puede desbordar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| nativ-community/embeddinggemma-biomed-8bit | ~740M (440M/270M activos segun modalidad) | 8.192 tokens | Texto, imagen, audio, video | Health AI Developer Foundations | MLX / safetensors |
| google/embeddinggemma-biomed | ~740M (mismo modelo base) | 8.192 tokens | Texto, imagen, audio, video | Health AI Developer Foundations | Safetensors (BF16) |
| Otros encoders biomedicos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el checkpoint original de Google: misma arquitectura y capacidades, pero la version 8-bit reduce el peso a 1,235 GB y permite ejecucion local en Apple Silicon con una perdida numerica minima. No se dispone de datos de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Herramienta de investigacion y desarrollo: no usar sus salidas directamente para diagnostico, tratamiento o gestion de pacientes.
- El encoder de audio heredado no tiene adaptacion biomedica, por lo que su utilidad en audio clinico es limitada.
- La cuantizacion de 8 bits introduce una pequena desviacion numerica respecto a FP32 (coseno minimo 0,999716 en texto); puede ser relevante en tareas muy sensibles.
- No se han publicado benchmarks de calidad de recuperacion ni de rendimiento clinico; la validacion se limita a acuerdo numerico en ejemplos pequenos.
- Licencia Health AI Developer Foundations con restricciones vinculantes en la seccion 3.2 y una politica de usos prohibidos; es necesario revisar los terminos antes de cualquier uso o redistribucion.
- Requiere hardware Apple Silicon y el stack MLX; no es directamente portable a entornos CUDA sin reconvertir el modelo.
- Mantener los calculos en BF16 o float32; float16 puede provocar desbordamiento.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/embeddinggemma-biomed-8bit
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Convenciones de entrada y mejores practicas: https://huggingface.co/google/embeddinggemma-biomed#best-practices
- Uso previsto y limitaciones: https://huggingface.co/google/embeddinggemma-biomed#usage-and-limitations
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Terminos de la licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Pagina del proyecto Nativ: https://runnativ.ai/

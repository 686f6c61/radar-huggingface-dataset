# fastforks/coatnet-rmlp-2-rw-384-sw-in12k-ft-in1k-fp16

## Resumen

coatnet-rmlp-2-rw-384-sw-in12k-ft-in1k-fp16 es una conversión a float16 del modelo de clasificación de imágenes `timm/coatnet_rmlp_2_rw_384.sw_in12k_ft_in1k`, publicada por el usuario fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el mismo checkpoint CoAtNet original, con los pesos convertidos de float32 a float16 mediante una herramienta determinista, manteniendo ciertos tensores en float32 para preservar la fidelidad numérica. El modelo es, por tanto, una variante cuantizada de un clasificador de imágenes, no un modelo de lenguaje.

La arquitectura CoAtNet combina convoluciones y atención (un híbrido conv-transformer) y está preentrenada en ImageNet-12k y afinada en ImageNet-1k, con resolución de entrada de 384 píxeles. El repositorio ocupa 0,2 GB y contiene un único archivo safetensors de 237,9 MB, frente a los 295,7 MB del original en float32. La licencia es Apache-2.0, heredada del modelo base.

La relevancia de esta ficha es limitada en el contexto de modelos generativos: se trata de un artefacto de conversión de precisión para inferencia de clasificación de imágenes, útil para quienes necesiten reducir el uso de memoria o aprovechar kernels float16 en GPU, pero sin capacidades de generación de texto, razonamiento, código ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (híbrido convolución + atención), variante RMLP, resolución 384 |
| Parametros totales | no disponible (el repo no declara el recuento; el archivo pesa 237,9 MB en fp16 mixto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes, no de texto) |
| Tipos de cuantizacion | float16 mixto (35 de 455 tensores en float16; el resto en float32) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 mixto) |

## Arquitectura y entrenamiento

El modelo base es un CoAtNet con bloques RMLP (relative multi-head attention con MLP), preentrenado en ImageNet-12k y afinado en ImageNet-1k a 384×384 píxeles, según el identificador `coatnet_rmlp_2_rw_384.sw_in12k_ft_in1k` de timm. La arquitectura combina etapas convolucionales en las primeras fases (`stages.0`, `stages.1`) con etapas de atención en fases posteriores (`stages.2`, `stages.3`), más un `stem` convolucional. No se dispone en la información proporcionada del número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO (no aplica a un clasificador).

La conversión realizada por fastforks es determinista y documentada: cada valor float16 es el redondeo del float32 original, y se conservan en float32 los tensores de normalización, embeddings de posición/token, tensores 0-d/1-d, matrices que float16 alteraría notablemente (|x| > 65504 o error relativo > 1e-3) y los tensores bajo una lista extensa de prefijos (stem, convoluciones y atenciones de las primeras etapas, y varias capas de `stages.2` y `stages.3`). Los nombres de claves, formas y tensores enteros no cambian. La verificación reportada compara la salida del archivo fp16 con la del original y muestra errores medios/máximos en logits de 0,001362 / 0,005579 en modo portable, dentro de los límites del test golden.

## Capacidades

- Clasificación de imágenes (ImageNet-1k, 1000 clases) a resolución 384×384.
- Extracción de características visuales mediante el backbone CoAtNet.
- Inferencia en float16 mixto en CUDA con kernels compatibles (modo portable y modo kernels del runner de fastforks).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, audio ni vídeo.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes en 1000 categorías de ImageNet; la versión fp16 reduce el peso del checkpoint a 237,9 MB frente a 295,7 MB, lo que facilita su despliegue en entornos con memoria limitada.
- Extracción de embeddings visuales: usar el backbone CoAtNet como extractor de características para tareas downstream (detección, segmentación o recuperación), aprovechando la mezcla conv-atención del modelo.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías predefinidas para descartar contenido no deseado antes de un pipeline mayor.
- Preetiquetado en anotación de datasets: generar etiquetas automáticas iniciales sobre imágenes para acelerar el etiquetado humano, con revisión posterior.
- Inferencia en GPU de consumo: al ser un checkpoint pequeño en fp16, cabe en GPUs consumer (por ejemplo, RTX 5060 Ti, citada en la verificación) y permite clasificación por lotes en local.
- Benchmark de precisión de cuantización: servir como referencia para evaluar el impacto de la conversión fp16 mixta frente al float32 original en tareas de clasificación.
- Integración en pipelines de visión con timm: cargar el checkpoint en el runner de fastforks o en timm (previa adaptación) para tareas de clasificación dentro de servicios de visión por computador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de verificación de la conversión (error medio/máximo en logits de 0,001362 / 0,005579 en modo portable frente al original), no métricas de precisión (top-1/top-5) sobre ImageNet ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fp16 mixto pesa 237,9 MB; la VRAM real depende del tamaño de lote y de la resolución de entrada (384×384), pero el modelo es pequeño y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU CUDA con soporte float16; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU consumer: sí, en tarjetas con al menos unos pocos GB de VRAM, dado el tamaño reducido del checkpoint.
- Opciones de despliegue: runner de fastforks (modos portable y kernels); timm como framework del modelo base; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coatnet-rmlp-2-rw-384-sw-in12k-ft-in1k-fp16 (este) | no disponible | no aplica | no disponible (sin benchmarks publicados) | Apache-2.0 | Hugging Face (fastforks) |
| timm/coatnet_rmlp_2_rw_384.sw_in12k_ft_in1k (base) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes CoAtNet de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos de benchmarks ni de recuento de parámetros en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no genera texto, código ni razonamiento; cualquier uso en ese sentido es inadecuado.
- La conversión fp16 mixta introduce pequeñas diferencias numéricas frente al float32 (error máximo en logits de 0,005579 en modo portable), aceptables para clasificación pero no para usos que exijan fidelidad exacta.
- fastforks no está afiliado a los autores del modelo base; la conversión no ha sido validada por el equipo de timm.
- El modelo base está entrenado en ImageNet-12k/1k, por lo que sus categorías se limitan a las 1000 clases de ImageNet-1k y puede presentar sesgos propios del dataset de entrenamiento (no documentados en la información disponible).
- Riesgo de alucinación no aplica (no es un modelo de lenguaje); el riesgo relevante es de clasificación errónea en dominios alejados de ImageNet.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se documentan limitaciones de idioma porque el modelo no procesa lenguaje.
- Para producción, verificar la compatibilidad del runner de fastforks con el entorno de despliegue (versión de torch, CUDA) y validar la precisión en el dominio concreto antes de sustituir el float32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/coatnet-rmlp-2-rw-384-sw-in12k-ft-in1k-fp16
- Modelo base: https://huggingface.co/timm/coatnet_rmlp_2_rw_384.sw_in12k_ft_in1k/tree/2c31d82376cc244c907c064332941e6c65be81f1
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio de fastforks (commit `ab4505eba`)

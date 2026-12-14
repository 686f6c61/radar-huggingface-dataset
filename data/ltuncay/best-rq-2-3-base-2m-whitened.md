# ltuncay/BEST-RQ-2.3-base-2M-whitened

## Resumen

BEST-RQ-2.3-base-2M-whitened es un codificador de audio auto-supervisado desarrollado por Ludovic Tuncay (usuario `ltuncay` en Hugging Face). Se trata de un transformer tipo ViT-B (Vision Transformer, base) adaptado al dominio del audio, entrenado con el objetivo BEST-RQ (BERT-based Speech pre-training with Random-projection Quantizer) durante 2.000.000 de pasos de optimizacion. El modelo produce embeddings de 768 dimensiones tanto a nivel de frame como de clip a partir de audio mono a 16 kHz, y su proposito principal es la extraccion de caracteristicas (feature extraction) para tareas downstream de audio y habla.

La relevancia de este checkpoint reside en dos particularidades. Por un lado, incorpora un paso de blanqueamiento (whitening) de las representaciones, ajustado sobre datos equilibrados de AudioSet, que se aplica por defecto en el modo de extraccion `native_one_phase`. Por otro, se distribuye como un modelo pequeno (aproximadamente 86,9 millones de parametros, 0,3 GB de repositorio) con licencia MIT, lo que facilita su uso comercial y su despliegue en entornos con recursos limitados.

El entrenamiento combino, en expectativa, un 80 % de YT-Temporal-1B y un 20 % de AudioSet, con un 80 % de enmascaramiento de parches y un codebook esferico de e-means de 8.192 entradas. El ultimo 10 % de los pasos uso decaimiento coseno. El modelo requiere `trust_remote_code=True` porque incluye codigo personalizado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ViT-B (Vision Transformer base) adaptado a audio, pre-entrenado con BEST-RQ |
| Parametros totales | 86.870.560 (aproximadamente 86,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio mono a 16 kHz; el numero de frames depende de la duracion de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de audio; no se especifican idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un codificador ViT-B que procesa audio mono a 16 kHz y genera representaciones de 768 dimensiones por frame y por clip. El pre-entrenamiento sigue el paradigma BEST-RQ, que combina un enmascaramiento aleatorio de parches de entrada (80 % en este caso) con un cuantizador por proyeccion aleatoria basado en un codebook esferico de e-means de 8.192 entradas. El objetivo es predecir las etiquetas del codebook en las posiciones enmascaradas, sin necesidad de un tokenizador de habla previamente entrenado.

Los datos de entrenamiento se muestrearon en expectativa con un 80 % de YT-Temporal-1B y un 20 % de AudioSet. El entrenamiento se extendio durante 2.000.000 de pasos de optimizacion, con decaimiento coseno aplicado en el ultimo 10 % de los pasos. Una innovacion destacable es la incorporacion de transformaciones de blanqueamiento separadas para frames y clips, ajustadas sobre datos equilibrados de AudioSet y aplicadas por defecto en el modo `native_one_phase`. La model card advierte que promediar frames blanqueados no equivale a usar `pooler_output`, por lo que para caracteristicas de clip debe emplearse `pooler_output`.

## Capacidades

- Extraccion de embeddings de audio a nivel de frame (`last_hidden_state`, forma `[batch, frames, 768]`).
- Extraccion de embeddings de clip (`pooler_output`, forma `[batch, 768]`).
- Procesamiento de audio mono a 16 kHz.
- Aprendizaje auto-supervisado (self-supervised learning) orientado a representaciones reutilizables.
- Blanqueamiento integrado de representaciones para frames y clips.
- No soporta tool calling ni function calling.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- No dispone de modo de razonamiento (thinking mode), vision ni audio generativo.
- Capacidades multilingues no documentadas (es un extractor de caracteristicas, no un modelo linguistico).

## Casos de uso

- Clasificacion de audio y eventos sonoros: usar los embeddings de clip (`pooler_output`) como entrada a un clasificador ligero para tareas como deteccion de eventos en AudioSet, ya que las representaciones estan blanqueadas sobre datos equilibrados de ese corpus.
- Reconocimiento de habla (ASR) como extractor de caracteristicas: conectar `last_hidden_state` a un decodificador acustico o a un modelo CTC, aprovechando que el pre-entrenamiento BEST-RQ esta disenado para representaciones de habla.
- Busqueda y recuperacion por similitud de audio: indexar embeddings de clip de una base de datos de audio y realizar busqueda por vecino mas cercano para recuperacion de contenido sonoro.
- Segmentacion y deteccion de cambios acusticos: emplear la secuencia de embeddings de frame para localizar fronteras entre segmentos de audio (por ejemplo, cambios de hablante o de entorno).
- Preprocesamiento para pipelines de aprendizaje supervisado: congelar el codificador y entrenar cabezas ligeras sobre pocas muestras etiquetadas, reduciendo el coste de anotacion.
- Analisis de grabaciones de reuniones o llamadas: extraer representaciones de clip para agrupar y etiquetar fragmentos de audio en tareas de diarizacion o resumen acustico.
- Filtrado de contenido en plataformas de audio: calcular embeddings para detectar duplicados o contenido similar en catalogos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 86,9 M de parametros (unos 0,35 GB en precision fp32), cabe holgadamente en GPUs de consumo; en fp16 ocuparia alrededor de 0,17 GB solo en pesos, mas activaciones segun la longitud del audio.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias pero aceleraran el procesamiento por lotes.
- Cabe en GPU de consumo: si, incluidas GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEST-RQ-2.3-base-2M-whitened | 86,9 M | No disponible | Extraccion de embeddings de audio | MIT | Hugging Face |
| Resto de la familia BEST-RQ-2 | No disponible | No disponible | Extraccion de embeddings de audio | No disponible | Coleccion en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`: el repositorio incluye codigo personalizado que debe revisarse antes de cargar el modelo, y se recomienda fijar ambos loaders al mismo commit para una inferencia reproducible.
- Dependencias estrictas: es necesario instalar las dependencias de `requirements.txt` con versiones de PyTorch y torchaudio compatibles entre si.
- Solo audio mono a 16 kHz: no se documenta soporte para estereo, otras frecuencias de muestreo ni otros formatos.
- Advertencia de agregacion: promediar frames blanqueados no equivale a `pooler_output`; para caracteristicas de clip debe usarse el pooler.
- No es un modelo generativo: no produce texto, codigo ni respuestas, por lo que no debe emplearse en tareas de generacion.
- Riesgo de sesgo: los datos de entrenamiento (YT-Temporal-1B y AudioSet) pueden introducir sesgos de dominio y de representacion de ciertos tipos de audio.
- Idiomas no documentados: al ser un extractor de caracteristicas, no se especifica cobertura linguistica.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento subyacentes (YT-Temporal-1B y AudioSet) para usos derivados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas downstream en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltuncay/BEST-RQ-2.3-base-2M-whitened
- Recetas de entrenamiento y resultados: https://github.com/LudovicTuncay/audio-embeddings
- Coleccion de la familia BEST-RQ-2: https://huggingface.co/collections/ltuncay/best-rq-2-family-6aad761396dfe31da48ff91a
- Paper original de BEST-RQ-2: https://arxiv.org/abs/2606.30700

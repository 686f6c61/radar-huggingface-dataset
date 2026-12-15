# Chottokun/ruri-v3-70m-lite

## Resumen

ruri-v3-70m-lite es una conversion optimizada del modelo de embeddings japones cl-nagoya/ruri-v3-70m, desarrollado por el usuario Chottokun a partir del trabajo del laboratorio de PLN de la Universidad de Nagoya (Hayato Tsukagoshi y Ryohei Sasano). El modelo original esta basado en ModernBERT y produce embeddings de 384 dimensiones para similitud semantica y recuperacion de informacion en japones. Esta version "lite" reempaqueta los pesos en formato ONNX (FP32 y FP16) y sustituye toda la pila de PyTorch y Transformers por un runtime minimo basado en sentencepiece_lite, onnxruntime y numpy.

La relevancia de esta variante radica en su huella de ejecucion: elimina la dependencia de PyTorch y Transformers, lo que reduce drasticamente el tamano del entorno de despliegue y permite arranques en frio casi instantaneos en entornos serverless (AWS Lambda, Cloud Run) y en el borde. Ademas, el autor reporta una tokenizacion multi-hilo mas de 13 veces mas rapida que los tokenizadores Fast de Hugging Face, con seleccion automatica de FP16 o FP32 segun la capacidad de computo de la GPU detectada mediante ctypes.

El modelo conserva la equivalencia matematica con el original: el autor afirma una similitud coseno de 1.0000 frente a las salidas de PyTorch oficiales, aplicando mean pooling y normalizacion L2. La licencia es Apache 2.0 y el unico idioma soportado es el japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 70M (heredados de cl-nagoya/ruri-v3-70m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y FP16 (formatos ONNX); no se mencionan cuantizaciones INT8/INT4 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 y FP16), tokenizador SentencePiece en FlatBuffers (.spm.fb) |
| Dimension del embedding | 384 |
| Pipeline | feature-extraction / sentence-similarity |
| Tamano del repositorio | 0.8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT, un encoder transformer con atencion de contexto largo y mejoras de eficiencia respecto a BERT clasico, en su variante de 70 millones de parametros y 384 dimensiones de embedding. El modelo base cl-nagoya/ruri-v3-70m fue entrenado por el laboratorio de PLN de la Universidad de Nagoya para tareas de embeddings de texto general en japones; la informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion de esta variante lite no esta en el entrenamiento sino en la inferencia: los pesos originales en safetensors se convirtieron a ONNX en FP32 y FP16, el modelo SentencePiece oficial se serializo a FlatBuffers para acceso mmap sin copia, y se anadio una implementacion de inferencia independiente (ruri_v3_lite.py) que decoupla por completo de PyTorch y Transformers. El tokenizador emplea Safe Boundary Pre-tokenization (SBP) de SentencePiece Lite y se distribuye como wheel C++20 precompilada (cp311-abi3, compatible con Python 3.11 a 3.14 en Linux x86_64). La seleccion de precision es adaptativa: consulta la capacidad de computo de la GPU via ctypes y carga FP16 en Ampere/Ada/Hopper (RTX 3060 en adelante) para aprovechar Tensor Cores, o FP32 en Pascal (GTX 1080) y CPU.

## Capacidades

- Generacion de embeddings de texto en japones de 384 dimensiones, normalizados L2, con mean pooling.
- Similitud semantica entre frases y recuperacion de informacion (retrieval) mediante producto escalar de embeddings.
- Soporte de prefijos de tarea oficiales de ruri-v3 (por ejemplo, "検索クエリ:" para consultas y "文章:" para documentos).
- Tokenizacion multi-hilo con SentencePiece Lite, reportada como mas de 13 veces mas rapida que los tokenizadores Fast de Hugging Face (~3.4 microsegundos por frase).
- Ejecucion sin PyTorch ni Transformers (Zero-Torch), con dependencias limitadas a sentencepiece_lite, onnxruntime (o onnxruntime-gpu), numpy y huggingface_hub.
- Seleccion automatica de precision FP16/FP32 segun el hardware detectado.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Busqueda semantica en japones: el modelo genera embeddings normalizados que permiten indexar documentos y recuperar los mas relevantes frente a una consulta mediante producto escalar, usando los prefijos de tarea oficiales de ruri-v3 para separar consultas de documentos.
- Funciones serverless con arranque en frio minimo: al no requerir PyTorch ni Transformers, el entorno de despliegue se reduce a unos pocos paquetes, lo que lo hace adecuado para AWS Lambda o Cloud Run donde el tiempo de inicializacion es critico.
- Deduplicacion y agrupamiento de textos: calcular similitudes coseno entre pares de frases permite detectar duplicados o agrupar documentos por tematica en corpus japoneses.
- Sistemas de recomendacion de contenido: los embeddings de 384 dimensiones sirven como representacion vectorial de articulos o productos para recuperacion por similitud en bases vectoriales.
- Clasificacion de texto por similitud a prototipos: comparar el embedding de una frase con embeddings de referencia de cada clase permite clasificar sin entrenar un cabezal adicional.
- Despliegue en el borde o en hardware modesto: la disponibilidad de FP32 en CPU y FP16 en GPU consumer (RTX 3060 en adelante) permite ejecutar el modelo en equipos sin acelerador dedicado o con GPUs de gama media.
- Filtrado y enrutamiento en pipelines RAG: como etapa previa a un modelo generativo, el embedding permite seleccionar los fragmentos mas relevantes de un corpus japones antes de pasarlos al generador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la equivalencia numerica con el modelo original (similitud coseno de 1.0000 frente a las salidas de PyTorch) y la velocidad de tokenizacion (mas de 13 veces mas rapida que los tokenizadores Fast de Hugging Face, ~3.4 microsegundos por frase).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 70M de parametros, el modelo en FP32 ocupa aproximadamente 280 MB y en FP16 unos 140 MB, mas el overhead de onnxruntime.
- GPU recomendadas: el autor indica carga automatica de FP16 en GPUs Ampere/Ada/Hopper (RTX 3060 en adelante) para aprovechar Tensor Cores, y FP32 en Pascal (GTX 1080) o CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB de VRAM libre; el modelo esta disenado para funcionar tambien en CPU.
- Opciones de despliegue: onnxruntime (CPU) y onnxruntime-gpu (CUDA) mediante el wrapper ruri_v3_lite.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo).
- Latencia y throughput: no disponibles de forma numerica; el autor solo reporta la mejora de tokenizacion (~3.4 microsegundos por frase) y el arranque en frio casi instantaneo en entornos serverless.
- Requisitos de plataforma: wheel precompilada cp311-abi3 para Linux x86_64 (manylinux_2_28), compatible con Python 3.11 a 3.14.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Chottokun/ruri-v3-70m-lite | 70M | 384 | no disponible | japones | Apache 2.0 | ONNX (FP32/FP16) |
| cl-nagoya/ruri-v3-70m | 70M | 384 | no disponible | japones | Apache 2.0 | safetensors (PyTorch) |
| cl-nagoya/ruri-v3-310m | no disponible en la informacion | no disponible | no disponible | japones | Apache 2.0 | safetensors (PyTorch) |

La diferencia principal frente al modelo base cl-nagoya/ruri-v3-70m es el formato y el runtime: la variante lite elimina la dependencia de PyTorch y Transformers y anade tokenizacion acelerada, manteniendo equivalencia numerica segun el autor. No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones: no esta entrenado ni validado para otros idiomas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su unico proposito es generar embeddings.
- La longitud maxima de contexto no se documenta en la informacion disponible, lo que impide planificar el truncado de documentos largos con precision.
- Riesgo de sesgos y alucinacion no evaluado en la informacion proporcionada; al tratarse de un modelo de embeddings, el riesgo se traslada a errores de recuperacion (falsos positivos o negativos en similitud).
- La wheel de sentencepiece_lite solo esta disponible para Linux x86_64 (manylinux_2_28) y Python 3.11 o superior; no se mencionan builds para macOS, Windows ni ARM.
- La licencia Apache 2.0 permite uso comercial, pero exige cumplir las clausulas de notificacion de modificaciones (seccion 4) respecto al modelo base y a SentencePiece, que el autor documenta en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026: no hay evidencia de adopcion en produccion ni de validacion independiente de la equivalencia numerica reportada.
- La seleccion automatica de precision depende de la deteccion de capacidad de computo via ctypes; en entornos con drivers o GPUs no estandar podria requerir configuracion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chottokun/ruri-v3-70m-lite
- Modelo base cl-nagoya/ruri-v3-70m: https://huggingface.co/cl-nagoya/ruri-v3-70m
- Paper de Ruri (arXiv:2409.07737): https://arxiv.org/abs/2409.07737
- SentencePiece Lite (Google): https://google.github.io/sentencepiece/lite/
- Repositorio de SentencePiece: https://github.com/google/sentencepiece
- Paper de SentencePiece (EMNLP 2018): https://aclanthology.org/D18-2012
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0

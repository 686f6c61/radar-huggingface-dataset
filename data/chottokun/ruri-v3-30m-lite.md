# Chottokun/ruri-v3-30m-lite

## Resumen

ruri-v3-30m-lite es una version optimizada para inferencia sin PyTorch del modelo de embeddings japones cl-nagoya/ruri-v3-30m, desarrollado por Chottokun a partir del trabajo del laboratorio de PLN de la Universidad de Nagoya. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) basado en ModernBERT con 30 millones de parametros y embeddings de 256 dimensiones, disenado para similitud semantica de frases en japones.

La aportacion principal es la eliminacion completa de la dependencia de PyTorch y Transformers: el modelo se distribuye en formato ONNX (FP32 y FP16) acompanado de un tokenizador SentencePiece Lite empaquetado como wheel precompilado y un wrapper propio en Python puro con NumPy. Esto reduce drasticamente el tamano del entorno de ejecucion, acelera el arranque en frio y facilita el despliegue en entornos serverless y edge.

Es relevante porque demuestra una via practica para servir modelos de embeddings en produccion con requisitos minimos de infraestructura, manteniendo equivalencia matematica con la implementacion original (similitud coseno de 1.0000 frente a las salidas oficiales en PyTorch).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 30 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 y FP16); tokenizador SentencePiece en FlatBuffers (.spm.fb) |
| Dimension del embedding | 256 |
| Tamano del repositorio | 0,4 GB |
| Modelo base | cl-nagoya/ruri-v3-30m |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base cl-nagoya/ruri-v3-30m, un encoder transformer optimizado para eficiencia en secuencias largas. La salida se obtiene mediante mean pooling seguido de normalizacion L2, produciendo vectores de 256 dimensiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base y no aparecen en la informacion proporcionada.

Las innovaciones tecnicas de esta version lite son de caracter de despliegue, no de entrenamiento: conversion de los pesos originales en safetensors a ONNX en FP32 y FP16; conversion del modelo SentencePiece oficial a serializacion FlatBuffers para acceso zero-copy mediante mmap; tokenizacion multi-hilo con SentencePiece Lite y Safe Boundary Pre-tokenization (SBP), reportada como 13,4 veces mas rapida que los Fast Tokenizers de Hugging Face (aproximadamente 3,4 microsegundos por frase); y seleccion automatica de FP16 o FP32 en funcion de la capacidad de computo de la GPU consultada via ctypes, sin sobrecarga de PyTorch.

## Capacidades

- Generacion de embeddings de frases en japones con vectores normalizados de 256 dimensiones.
- Similitud semantica y recuperacion de informacion mediante producto escalar (similitud coseno).
- Soporte de prefijos de tarea oficiales de ruri-v3 para consultas y documentos (por ejemplo, prefijos de busqueda y de articulo).
- Tokenizacion rapida multi-hilo con SentencePiece Lite.
- Inferencia en CPU y GPU (CUDA) mediante onnxruntime y onnxruntime-gpu.
- Ejecucion sin PyTorch ni Transformers, con dependencias reducidas a sentencepiece_lite, onnxruntime, numpy y huggingface_hub.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Busqueda semantica en japones: indexar documentos con el prefijo de articulo y consultar con el prefijo de busqueda; la similitud coseno entre vectores de 256 dimensiones permite recuperar pasajes relevantes sin coincidencia lexica exacta.
- Funciones serverless (AWS Lambda, Google Cloud Run): el entorno sin PyTorch reduce el tamano del paquete y el arranque en frio, lo que hace viable servir embeddings bajo demanda en infraestructura con limites estrictos de memoria y tiempo.
- Deduplicacion y agrupacion de textos: calcular embeddings de un corpus japones y agrupar por similitud para eliminar duplicados o clasificar documentos por tematica.
- Sistemas de recomendacion de contenido: representar articulos, noticias o productos y recomendar items similares mediante vecinos mas cercanos en el espacio de embeddings.
- Filtrado y moderacion de contenido: comparar mensajes entrantes con patrones conocidos para detectar duplicados, spam o contenido repetido en foros y comentarios.
- RAG ligero en entornos edge: generar embeddings de fragmentos de documentacion en dispositivos con recursos limitados, usando el modo FP32 en CPU o FP16 en GPU moderna.
- Clasificacion zero-shot por similitud: comparar la representacion de un texto con descripciones de etiquetas para asignar categorias sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la equivalencia numerica con la implementacion oficial en PyTorch: similitud coseno de 1,0000 frente a las salidas de referencia (mean pooling mas normalizacion L2), y una velocidad de tokenizacion de aproximadamente 3,4 microsegundos por frase, 13,4 veces superior a los Fast Tokenizers de Hugging Face.

## Requisitos de hardware

- VRAM estimada: muy reducida dado el tamano de 30 millones de parametros; el repositorio completo ocupa 0,4 GB y la inferencia en FP32 o FP16 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060 o superiores (Ampere, Ada, Hopper) para cargar automaticamente el modelo FP16 y aprovechar Tensor Cores; en Pascal (GTX 1080) o en CPU se carga FP32.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA; tambien funciona en CPU.
- Opciones de despliegue: onnxruntime (CPU) y onnxruntime-gpu (CUDA) con el wrapper ruri_v3_lite; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras de latencia de inferencia; solo el dato de tokenizacion (aproximadamente 3,4 microsegundos por frase con SentencePiece Lite).
- Requisitos de Python: wheel cp311-abi3 compatible con Python 3.11, 3.12, 3.13 y 3.14 en Linux manylinux_2_28 x86_64.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ruri-v3-30m-lite | 30 M | 256 | no disponible | Apache 2.0 | ONNX (FP32/FP16) | Sin PyTorch, tokenizador SentencePiece Lite |
| cl-nagoya/ruri-v3-30m | 30 M | 256 | no disponible | Apache 2.0 | safetensors (PyTorch) | Modelo base original; requiere Transformers |
| Otros modelos de embeddings en japones | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta japones; el rendimiento en otros idiomas no esta garantizado ni documentado.
- No es un modelo generativo: no puede responder preguntas, generar texto ni ejecutar herramientas; solo produce embeddings.
- No se han publicado benchmarks propios (MTEB, JMTEB u otros), por lo que el rendimiento en tareas downstream debe validarse empiricamente.
- La longitud maxima de contexto no esta indicada en la informacion disponible; textos largos pueden requerir truncado.
- El wheel precompilado de sentencepiece_lite solo cubre Linux x86_64 (manylinux_2_28); en otras plataformas habria que compilar desde fuentes.
- La seleccion automatica FP16/FP32 depende de la consulta de capacidad de computo via ctypes; en entornos con drivers o configuraciones CUDA atipicas conviene verificar el modo cargado.
- Riesgo de sesgos y alucinacion: al ser un modelo de embeddings, no genera texto, pero los sesgos del corpus de entrenamiento del modelo base pueden reflejarse en la similitud semantica.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de modificacion de la seccion 4 respecto al modelo base de la Universidad de Nagoya y a SentencePiece de Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chottokun/ruri-v3-30m-lite
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-30m
- Paper de Ruri (arXiv:2409.07737): https://arxiv.org/abs/2409.07737
- SentencePiece Lite: https://google.github.io/sentencepiece/lite/
- Repositorio SentencePiece: https://github.com/google/sentencepiece
- Paper de SentencePiece (EMNLP 2018): https://aclanthology.org/D18-2012
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0

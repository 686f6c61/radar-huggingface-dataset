# fastforks/document-figure

## Resumen

DocumentFigureClassifier v2.5 es un clasificador de imagenes de figuras extraidas de documentos, desarrollado originalmente por docling-project y redistribuido aqui por fastforks bajo el identificador `fastforks/document-figure`. El modelo resuelve un problema concreto en pipelines de extraccion documental: determinar que tipo de elemento visual es cada figura recortada de un PDF (grafico de barras, tabla, logotipo, firma manuscrita, mapa, codigo QR, etc.) para poder enrutarla al extractor adecuado o descartarla.

Tecnicamente se trata de una EfficientNet-B0 preentrenada en ImageNet-1k y afinada sobre figuras del corpus FinePDFs, con una cabeza de clasificacion de 26 clases. La entrada es una unica imagen RGB redimensionada a 224x224 y la salida son logits. Es un modelo pequeno y rapido, pensado para ejecutarse en GPU de consumo con latencias del orden de milisegundos.

La relevancia de esta ficha reside en que el repositorio de fastforks no aloja pesos: es una model card que apunta a los pesos del autor original y verifica su integridad mediante SHA-256. El interes practico esta en la capa de ejecucion que anade fastforks (backends `portable` y `kernels` con kernels CUDA propios), que reduce el tiempo de inferencia frente al codigo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN) con cabeza de clasificacion de 26 clases |
| Parametros totales | no disponible (EfficientNet-B0 tiene aproximadamente 5,3 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 224x224) |
| Tipos de cuantizacion | fp32 (original), fp16 (por defecto en GPU); no se documentan otras |
| Idiomas soportados | no disponible (clasificacion visual, independiente del idioma) |
| Licencia | MIT (pesos); codigo original Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red convolucional EfficientNet-B0 inicializada con pesos de ImageNet-1k (ILSVRC 2012) y afinada para clasificacion de figuras documentales en 26 clases. La entrada se redimensiona forzando el lado corto a 224 y se recorta al centro a 224x224, sin preservar la relacion de aspecto, replicando el pipeline del autor original. La salida son logits por clase.

Los datos de entrenamiento son figuras extraidas de los documentos del corpus FinePDFs (HuggingFaceFW/finepdfs), etiquetadas por docling-project en las 26 categorias. No se detalla en la informacion disponible el numero de tokens ni el volumen exacto del conjunto de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de vision). La innovacion tecnica destacable no esta en el modelo sino en el runtime: fastforks implementa kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la inferencia entre 2,2x y 2,4x respecto al codigo original y 1,7x respecto al backend portable.

## Capacidades

- Clasificacion de imagenes en 26 clases de figuras documentales: graficos, tablas, logotipos, firmas, mapas, codigos QR, calendarios, crucigramas, sellos, entre otras.
- Salida de logits con recuperacion de top-k clases mediante `result.top(5)`.
- Ejecucion en dos backends: `portable` (PyTorch estandar) y `kernels` (kernels CUDA propios, requiere arquitectura de GPU soportada y driver NVIDIA reciente).
- Soporte de `torch.compile` y exportacion a TensorRT/ONNX para despliegues de baja latencia.
- Verificacion de integridad de pesos mediante SHA-256 contra el repositorio del autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso

- Enrutamiento en pipelines de extraccion documental: tras recortar figuras de un PDF, el clasificador decide si cada recorte es un grafico (enviar a un extractor de series de datos), una tabla (enviar a un parser de tablas) o un logotipo (descartar), reduciendo el trabajo de modelos mas costosos.
- Filtrado de ruido en ingestion masiva: en corpus de millones de paginas, descartar firmas, sellos y codigos QR antes de pasarlos a un OCR o a un VLM, ahorrando computo.
- Deteccion de firmas y sellos en documentos contractuales: identificar recortes con firma manuscrita o sello para derivarlos a un modulo de verificacion especifico.
- Indexacion y busqueda visual: etiquetar figuras por tipo para permitir busquedas del tipo "todos los graficos de este informe" en un repositorio documental.
- Preprocesado para RAG documental: clasificar cada figura antes de generar su descripcion con un modelo vision-lenguaje, de modo que solo los tipos relevantes (graficos, tablas) reciban ese tratamiento caro.
- Analisis de calidad de digitalizacion: detectar presencia anomala de mapas, calendarios o crucigramas en lotes que deberian contener solo informes financieros, como senal de error en el escaneo o en el recorte.
- Clasificacion en tiempo real en GPU de consumo: con latencias de 2,9 ms por imagen en el backend `kernels` sobre una RTX 5060 Ti, es viable procesar flujos continuos de recortes en una sola tarjeta.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por fastforks (RTX 5060 Ti 16 GB, sm_120, fp16):

| Entrada | Original fp32 | Original fp16 | Portable | Kernels | Aceleracion kernels vs original | Aceleracion kernels vs portable |
|---|---|---|---|---|---|---|
| 224x224 sintetica | 6,98 ms | 7,73 ms | 4,92 ms | 2,90 ms | 2,4x | 1,7x |
| Figura real 1543x679 | 6,30 ms | 7,17 ms | 4,99 ms | 2,91 ms | 2,2x | 1,7x |

Memoria pico (MiB, asignada/reservada): 46/70 en portable y kernels para entrada sintetica; 67/94 y 67/78 en la figura real segun backend.

Tiempos de carga y primera llamada: carga de 0,09 s (original), 0,15 s (portable), 0,20 s (kernels); primera llamada de 0,01 s (original y portable) y 0,00 s (kernels).

`torch.compile` y TensorRT sobre entrada 224x224: portable 4,92 ms; compile 5,47 ms (compilacion en frio de 10,7 s); TensorRT fp16 0,537 ms (construccion ONNX + engine de 19,9 s); kernels 2,90 ms.

Precision: paridad con el codigo original verificada. En CPU float32, diferencia maxima absoluta de logits <= 0,002; en GPU float16, diferencia media <= 0,02 y p99 <= 0,25. Precision reportada por el autor: 0,91 de accuracy global y 0,69 de balanced accuracy en el split de validacion de FinePDFs.

## Requisitos de hardware

- VRAM: inferior a 1 GiB en todos los backends medidos; memoria pico del asignador de PyTorch de 46-79 MiB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el backend `kernels` requiere una arquitectura con kernel precompilado disponible en `fastforks/kernels` y driver NVIDIA reciente. Las mediciones se hicieron sobre RTX 5060 Ti 16 GB (sm_120).
- Cabe holgadamente en cualquier GPU de consumo, incluidas tarjetas de gama baja con 4 GB o menos.
- Opciones de despliegue: paquete `fastforks` (`pip install fastforks`) con backends `portable` y `kernels`; exportacion a ONNX y TensorRT; `torch.compile`. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no procede para un clasificador de vision de este tamano).
- Latencia: 2,90 ms por imagen en `kernels` y 4,92 ms en `portable` sobre la GPU de referencia; 0,537 ms con TensorRT. Throughput estimado de cientos de imagenes por segundo en una sola tarjeta, aunque no se publica una cifra oficial de imagenes/segundo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocumentFigureClassifier v2.5 (este) | EfficientNet-B0 | 26 | 224x224 | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (docling-project) |
| EfficientNet-B0 ImageNet-1k | EfficientNet-B0 | 1000 | 224x224 | Apache-2.0 (referencia) | Ampliamente disponible |
| ResNet-50 ImageNet-1k | ResNet-50 | 1000 | 224x224 | BSD-3 / Apache-2.0 segun implementacion | Ampliamente disponible |

La comparacion directa con clasificadores genericos de ImageNet no es del todo equivalente: este modelo esta especializado en figuras documentales, tarea para la que los clasificadores genericos no ofrecen las clases necesarias. No se dispone en la informacion proporcionada de otros clasificadores de figuras documentales con los que comparar resultados de accuracy.

## Limitaciones y advertencias

- Las clases son gruesas: 0,91 de accuracy global pero solo 0,69 de balanced accuracy en el split de validacion de FinePDFs. Clases raras como calendario, crucigrama o sello tienen recall inferior a 0,45, por lo que fallara con frecuencia en esas categorias.
- La imagen se estira a 224x224 sin preservar la relacion de aspecto, lo que puede degradar la clasificacion de figuras muy alargadas.
- Riesgo de confusion entre clases visualmente proximas (por ejemplo, graficos y tablas, o sellos y firmas); conviene calibrar umbrales de confianza antes de produccion.
- El repositorio `fastforks/document-figure` no contiene pesos: depende de la disponibilidad del repositorio del autor original y de los kernels precompilados para la arquitectura de GPU concreta. Si no hay kernel para la GPU, el backend `kernels` lanza `BackendUnavailableError`.
- El backend `kernels` exige driver NVIDIA reciente; en entornos sin GPU NVIDIA hay que usar `portable`.
- Licencia MIT en los pesos y Apache-2.0 en el codigo, lo que permite uso comercial, pero la model card advierte que el paquete de codigo original se registra como "research-use package" y recomienda revisar las cadenas de licencia antes de otros usos.
- Al ser un clasificador de vision no genera texto: no hay riesgo de alucinacion linguistica, pero si de asignacion erronea de clase con alta confianza.
- No se documentan sesgos demograficos ni linguisticos; el sesgo relevante es el desbalance de clases del corpus FinePDFs.

## Enlaces

- Modelo en Hugging Face (fastforks): https://huggingface.co/fastforks/document-figure
- Modelo original (docling-project): https://huggingface.co/docling-project/DocumentFigureClassifier-v2.5
- Commit fijado del original: https://huggingface.co/docling-project/DocumentFigureClassifier-v2.5/tree/f859dfbff5c9916cd996942d4b0db7fa25808220
- Pesos (safetensors): https://huggingface.co/docling-project/DocumentFigureClassifier-v2.5/resolve/f859dfbff5c9916cd996942d4b0db7fa25808220/model.safetensors
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels CUDA: https://huggingface.co/fastforks/kernels
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/document_figure/card.toml
- Corpus FinePDFs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs

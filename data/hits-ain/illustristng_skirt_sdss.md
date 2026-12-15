# HITS-AIN/IllustrisTNG_SKIRT_SDSS

## Resumen

IllustrisTNG_SKIRT_SDSS es un autoencoder variacional (VAE) exportado a ONNX por el Heidelberg Institute for Theoretical Studies (HITS) dentro del proyecto Spherinator. No es un modelo de lenguaje: es un modelo generativo de imagenes astronomicas que comprime simulaciones hidrodinamicas de galaxias del proyecto IllustrisTNG, renderizadas con el codigo de transferencia radiativa SKIRT, en representaciones latentes sobre una hiperesfera.

El modelo aprende una distribucion Power Spherical sobre un espacio latente unitario de 257 dimensiones, con una concentracion escalar que indica la confianza del embedding. Se distribuye como tres grafos ONNX (encoder, decoder y reconstruccion end-to-end) con eje de batch dinamico, lo que permite integrarlo en pipelines de analisis de datos sin dependencias de frameworks de deep learning.

Su relevancia radica en que permite reducir imagenes sinteticas de galaxias de 128x128x3 a vectores latentes compactos para tareas de busqueda por similitud, agrupamiento, deteccion de anomalias y exploracion de espacios de parametros en simulaciones cosmologicas, todo con licencia Apache 2.0 y un AI-BOM SPDX 3.0.1 que documenta hashes de cada artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VariationalAutoencoder con backbone ResNet18 y cabeza esferica (Power Spherical) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 3x128x128) |
| Tipos de cuantizacion | no disponible (exportado en float32) |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 19), tres grafos: encoder.onnx, decoder.onnx, reconstruction.onnx |

## Arquitectura y entrenamiento

El modelo es un VAE variacional con backbone ResNet18 que procesa imagenes RGB de 128x128 pixeles y produce un vector latente de 257 dimensiones normalizado a norma unitaria sobre una hiperesfera, junto con un parametro de concentracion kappa mayor o igual que 1 que modela una distribucion Power Spherical. La dimension de salida del encoder es 256 y la dimension latente total es 257, con hiperparametros beta de 1e-06 y max_scale de 10000.0. El decoder reconstruye la imagen de 3x128x128 a partir del vector latente.

Los datos de entrenamiento provienen del dataset HITS-AIN/Illustris_TNG_SKIRT_SDSS, compuesto por imagenes sinteticas de galaxias generadas combinando la simulacion cosmologica IllustrisTNG con el codigo de transferencia radiativa SKIRT para simular observaciones tipo SDSS. No se dispone de informacion sobre el numero de imagenes, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion adicionales mas alla del termino beta del VAE. El modelo tiene version 1.0.0 y se exporta con eje de batch dinamico en los tres grafos ONNX.

## Capacidades

- Codificacion de imagenes astronomicas de 128x128x3 a embeddings de 257 dimensiones sobre la hiperesfera unitaria.
- Estimacion de concentracion kappa por muestra, que actua como medida de confianza del embedding.
- Reconstruccion de imagenes a partir de vectores latentes mediante el decoder.
- Pipeline end-to-end de codificacion y reconstruccion en un unico grafo ONNX.
- Inferencia con batch dinamico arbitrario en los tres grafos.
- Ejecucion con ONNX Runtime sin dependencia de PyTorch u otros frameworks.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues.

## Casos de uso

- Busqueda por similitud de galaxias simuladas: codificar un catalogo de imagenes SKIRT-SDSS con encoder.onnx y recuperar las galaxias mas proximas en el espacio latente esferico mediante distancia coseno o geodesica, aprovechando que los embeddings estan normalizados.
- Agrupamiento y clasificacion morfologica no supervisada: los embeddings de 257 dimensiones sirven como entrada a algoritmos de clustering (k-means, UMAP, HDBSCAN) para identificar familias morfologicas en simulaciones sin etiquetas previas.
- Deteccion de anomalias en catalogos sinteticos: la concentracion kappa permite flaggear imagenes con embeddings poco confiables o atipicos respecto a la distribucion de entrenamiento.
- Exploracion de espacios de parametros de simulacion: interpolando en el espacio latente y decodificando con decoder.onnx se pueden generar imagenes sinteticas intermedias para estudiar la sensibilidad de la morfologia a parametros fisicos.
- Compresion de catalogos de imagenes: reducir un conjunto de imagenes de 128x128x3 (49152 valores float32) a vectores de 257 valores permite almacenar y transmitir catalogos con una reduccion de mas de dos ordenes de magnitud.
- Integracion en pipelines de analisis sin GPU: al estar en ONNX con opset 19, el modelo se puede desplegar en entornos de CPU con ONNX Runtime, adecuado para procesar lotes grandes de simulaciones en clusters de calculo cientifico.
- Generacion de datos aumentados: muestrear vectores latentes de la distribucion Power Spherical aprendida y decodificarlos para producir imagenes sinteticas adicionales de galaxias con caracteristicas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0.2 GB en float32, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU con ONNX Runtime.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), con posibilidad de usar proveedores de ejecucion CUDA o TensorRT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamano de batch, que es dinamico.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension latente | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IllustrisTNG_SKIRT_SDSS | VAE ResNet18 (ONNX) | 257 (esferico) | 3x128x128 | Apache 2.0 | Hugging Face |
| Otros modelos Spherinator del mismo autor | VAE (ONNX) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Autoencoders astronomicos genericos (p. ej. Zoobot, AstroCLIP) | no comparable directamente | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Modelo especifico de dominio: solo es valido para imagenes sinteticas de galaxias generadas con IllustrisTNG y SKIRT; no se ha validado en imagenes reales de SDSS ni en otros dominios astronomicos.
- Resolucion fija de 128x128 pixeles; no admite imagenes de mayor resolucion sin reentrenamiento.
- Riesgo de reconstruccion borrosa o perdida de detalles finos, inherente a los VAE con termino beta bajo (1e-06), que prioriza la fidelidad de reconstruccion sobre la regularizacion del espacio latente.
- La concentracion kappa no es una probabilidad calibrada; su interpretacion como confianza es relativa.
- No se documenta el tamano ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos de representacion (por ejemplo, hacia ciertos rangos de masa o morfologia).
- Licencia Apache 2.0 permite uso comercial, pero el modelo no tiene aplicacion comercial directa fuera del ambito cientifico.
- El ejemplo de uso de la model card apunta a un repositorio distinto (bernddoser/IllustrisTNG_SKIRT_SDSS) y a una ruta interna (vae/resnet18/S256/encoder.onnx) que no coincide con la estructura del repositorio HITS-AIN; conviene verificar las rutas reales antes de integrarlo.
- No dispone de benchmarks publicados que permitan estimar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/HITS-AIN/IllustrisTNG_SKIRT_SDSS
- Dataset de entrenamiento: https://huggingface.co/datasets/HITS-AIN/Illustris_TNG_SKIRT_SDSS
- Repositorio Spherinator: https://github.com/HITS-AIN/Spherinator
- Especificacion SPDX: https://spdx.dev/use/specifications/

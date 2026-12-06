# adcw447/nf_cbamresnet50.anfr_in1k

## Resumen

ANFR-50 (CBAM) es una red neuronal convolucional para clasificacion de imagenes desarrollada por Vasilis Siomos, Jonathan Passerat-Palmbach y Giacomo Tarroni en el contexto de su articulo sobre aprendizaje federado publicado en TMLR (2025). Se trata de una ResNet-50 modificada que elimina por completo las capas de normalizacion por activacion (normalization-free) y sustituye esa funcion por una estandarizacion de pesos escalada junto con modulos de atencion CBAM (Convolutional Block Attention Module) en cada bloque residual. El modelo esta preentrenado sobre ImageNet-1k y sirve como punto de partida para los experimentos federados del articulo.

La relevancia de este checkpoint es doble. Por un lado, demuestra que es posible entrenar una ResNet-50 competitiva sin normalizacion por activacion, lo que simplifica el diseno de arquitecturas y evita problemas de estadisticas por cliente en entornos federados con datos heterogeneos. Por otro, ofrece unos pesos publicos (28,07 millones de parametros, top-1 de 80,37 en ImageNet-1k) que pueden reutilizarse como backbone en tareas de vision por computador o como base para investigacion en aprendizaje federado.

El modelo se distribuye en formato safetensors a traves de Hugging Face con licencia MIT, integrado en el ecosistema timm. No es un modelo de lenguaje: no genera texto ni soporta tool calling; sus capacidades se limitan a clasificacion de imagenes y extraccion de caracteristicas visuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nf_cbamresnet50 (ResNet-50 sin normalizacion por activacion, con estandarizacion de pesos escalada y atencion CBAM en cada bloque) |
| Parametros totales | 28.073.608 (28,07 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224 x 224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 en la que se han eliminado las capas de normalizacion por activacion (BatchNorm) y se ha introducido una estandarizacion de pesos escalada, ademas de modulos CBAM de atencion por canal en cada bloque. Esta combinacion busca recalibrar caracteristicas sin depender de estadisticas por lote, algo especialmente problematico en aprendizaje federado cuando los clientes tienen distribuciones de datos heterogeneas. El modelo forma parte de la familia ANFR (Adaptive Normalization-Free Feature Recalibration) junto con otras dos variantes backbone descritas en el articulo.

El entrenamiento se realizo con el script de entrenamiento de timm sobre ImageNet-1k, usando RMSProp (variante TensorFlow), tasa de aprendizaje 0,09 con batch size de 1.024, decaimiento por pasos, weight decay de 7e-6, RandAugment (rand-m8-n2-mstd1), mixup 0,2, drop path 0,1 y precision mixta. Los pesos publicados corresponden a la media movil exponencial (EMA) de la ejecucion de entrenamiento con decaimiento 0,9999, que es la version que cargan los experimentos del articulo. La entrada es de 224 x 224 con interpolacion bicubica y normalizacion estandar de ImageNet.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales como backbone convolucional para tareas posteriores (deteccion, segmentacion, clasificacion con transferencia).
- Atencion por canal mediante CBAM en cada bloque, lo que permite recalibrar caracteristicas sin normalizacion por activacion.
- Entrenamiento federado: los pesos estan pensados como inicializacion para experimentos de aprendizaje federado con datos heterogeneos.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision-lenguaje, audio ni otras capacidades multimodales mas alla de la vision pura.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo puede desplegarse como clasificador de 1.000 clases directamente, con 28 M de parametros y una latencia baja en GPU consumer, adecuado para filtrado o etiquetado automatico de imagenes.
- Backbone para transferencia en dominios especificos: al ser una ResNet-50, puede servir como extractor de caracteristicas congelado o afinado para clasificacion medica, industrial o de satelite, sustituyendo la cabeza final.
- Investigacion en aprendizaje federado: los pesos son el punto de partida de los experimentos del articulo ANFR, por lo que resultan utiles para reproducir o comparar estrategias de agregacion con datos no IID.
- Estudio de arquitecturas sin normalizacion: sirve para analizar el impacto de eliminar BatchNorm en robustez, calibracion y comportamiento frente a cambios de distribucion.
- Deteccion y segmentacion como backbone: al integrarse en frameworks como torchvision o detectron, puede alimentar cabezas de deteccion de objetos o segmentacion semantica.
- Prototipado rapido en timm: al registrarse como modelo de timm, puede combinarse con las utilidades de la libreria (transformaciones, fine-tuning, exportacion) para experimentos de vision en pocas lineas.
- Sistemas de moderacion de contenido visual: clasificacion previa de imagenes en categorias amplias antes de un filtro mas especifico, gracias a su bajo coste computacional.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1k top-1 | 80,37 | Tabla 10 del articulo (arXiv:2410.02006) |

No se han publicado en la informacion disponible otros resultados de benchmarks (top-5, throughput, latencia) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 112 MB solo para pesos, mas activaciones; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En FP16: alrededor de 56 MB de pesos, con margen amplio para batch sizes moderados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para entrenamiento o fine-tuning se recomienda RTX 3090/4090, A100 o H100.
- Cabe en GPU consumer sin problema, incluidas GPUs de gama baja y algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: timm con PyTorch (requiere registrar la arquitectura desde el repositorio de codigo), exportacion a ONNX o TorchScript, y despliegue en servidores de inferencia compatibles con ONNX Runtime o TensorRT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nf_cbamresnet50.anfr_in1k | 28,07 M | 224 x 224 | 80,37 | MIT | Hugging Face (timm) |
| ResNet-50 estandar (timm) | ~25,6 M | 224 x 224 | ~80,4 (referencia habitual) | BSD-3 / Apache-2.0 segun variante | Hugging Face (timm) |
| ConvNeXt-Tiny | ~28 M | 224 x 224 | ~82,1 (referencia habitual) | CC BY 4.0 / MIT segun variante | Hugging Face (timm) |
| EfficientNet-B0 | ~5,3 M | 224 x 224 | ~77,7 (referencia habitual) | Apache-2.0 | Hugging Face (timm) |

Nota: los valores de los modelos comparativos son referencias habituales de la literatura y no proceden de la informacion proporcionada; deben verificarse contra las model cards oficiales antes de usarse en una decision tecnica.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni mantiene conversaciones; no debe evaluarse como un LLM.
- Entrenado unicamente en ImageNet-1k, por lo que su rendimiento fuera de ese dominio (imagenes medicas, satelite, industrial) requerira fine-tuning.
- Riesgo de sesgo heredado de ImageNet-1k: las clases y la distribucion del dataset pueden infrarepresentar ciertas categorias, culturas o condiciones de captura.
- No se han publicado analisis de calibracion, robustez ante corrupciones ni evaluaciones de equidad en la informacion disponible.
- La arquitectura no esta definida en timm; es necesario importar el modulo `fl_bench.networks.anfr` del repositorio de codigo o copiar las lineas de registro, lo que anade friccion al despliegue.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar el aviso de copyright y citar el articulo original en trabajos academicos.
- La fecha de creacion del repositorio (2026) y el bajo numero de descargas (73) sugieren un modelo de investigacion con poca validacion externa; conviene verificar los pesos antes de usarlos en produccion.
- No hay informacion sobre cuantizacion oficial ni sobre comportamiento en precision reducida distinta de FP16.

## Enlaces

- Hugging Face: https://huggingface.co/adcw447/nf_cbamresnet50.anfr_in1k
- Repositorio de codigo: https://github.com/siomvas/ANFR
- Articulo (OpenReview, TMLR 2025): https://openreview.net/forum?id=GtdYFLsblb
- Articulo (arXiv): https://arxiv.org/abs/2410.02006

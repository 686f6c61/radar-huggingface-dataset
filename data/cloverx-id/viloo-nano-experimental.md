# cloverx-id/ViLoo-Nano-Experimental

## Resumen

ViLoo Nano Experimental es un backbone de vision hibrido CNN + Transformer de tamano muy reducido, desarrollado por el usuario cloverx-id y publicado en Hugging Face con licencia Apache 2.0. El modelo combina etapas convolucionales (stem y stages 1-2) con bloques Transformer en las etapas de mayor profundidad (stages 3-4), lo que da lugar a una piramide de caracteristicas de cuatro niveles (strides 4, 8, 16 y 32) utilizable tanto para clasificacion de imagenes como para tareas de deteccion.

El backbone tiene 2.888.784 parametros y el clasificador completo para ImageNet-1k suma 3.146.040 parametros. Se entreno con precision bfloat16 sobre timm/imagenet-1k-wds a 224x224 con el optimizador LuminaV, aunque el entrenamiento se interrumpio en la epoca 22 de 50 por limites de presupuesto de computo, antes del cooldown coseno. Por ello se distribuye como una release experimental con checkpoints reanudables.

Su interes radica en ser un modelo extremadamente ligero (repo de 0,1 GB, pesos bf16 de 5,53-6,02 MB) con salidas piramidales agnosticas a la resolucion, lo que lo hace apto para entornos con recursos muy limitados, prototipado rapido y experimentacion con arquitecturas hibridas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida CNN + Transformer (backbone piramidal con 2 etapas convolucionales y 2 etapas Transformer) |
| Parametros totales | 3.146.040 (3,15 M) con cabeza de clasificacion; 2.888.784 (2,89 M) de backbone |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada 224x224 en preentrenamiento, agnostico a resolucion en inferencia) |
| Tipos de cuantizacion | bfloat16, fp8 (float8_e4m3fn, pesos conv-BN plegados por canal con escalas), int8 (w8, pesos conv-BN plegados por canal con escalas) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo sigue un diseno piramidal de cuatro etapas. El stem aplica dos convoluciones 3x3 con stride 2 (salida s4, 32 canales) con RaBatchNorm2d y RaGELU. La etapa 1 mantiene s4 con 32 canales y dos ConvBlocks compuestos por DWConv 3x3, RaBatchNorm2d, PWConv 1x1, RaGELU y PWConv 1x1 con conexion residual. La etapa 2 baja a s8 con 64 canales mediante una convolucion con stride 2 y dos ConvBlocks. Las etapas 3 y 4 sustituyen las convoluciones por bloques Transformer: stage 3 opera a s16 con 128 canales y 4 bloques de 4 cabezas; stage 4 a s32 con 256 canales y 2 bloques de 8 cabezas. Estos bloques usan Sinusoidal3DEmbedding (con z=log2 del stride), RaNorm, atencion bidireccional RaAttention con qk_norm y RaSwiGLU. La cabeza de clasificacion es un Global AvgPool sobre s32 seguido de RaNorm(256) y Linear(256, 1000).

El entrenamiento se realizo sobre timm/imagenet-1k-wds a 224x224 con el optimizador LuminaV (lr=0.002, min_lr=1e-05, weight_decay=0.05, sin GradScaler ni gradient clipping, con parametros 1D y biases excluidos del weight decay). El schedule contemplaba warmup lineal de 1.000 pasos y decaimiento coseno hasta 1e-05 en 50 epocas planificadas (5.000 pasos/epoca, batch 256), con perdida de entropia cruzada en float32 y label smoothing 0.1. El entrenamiento se detuvo en la epoca 22 de 50 mientras el learning rate seguia alto, antes del cooldown coseno, en una unica NVIDIA L4 de 24 GB. Las estadisticas de RaBatchNorm2d se mantienen en float32 aunque los pesos y activaciones esten en bfloat16.

## Capacidades

- Clasificacion de imagenes: cabeza Linear de 1000 clases entrenada sobre ImageNet-1k.
- Extraccion de caracteristicas piramidales: salidas en s4 (32), s8 (64), s16 (128) y s32 (256) aptas para necks de deteccion.
- Agnostico a la resolucion: preentrenado a 224x224 pero genera la piramide a resoluciones arbitrarias como 640x640 (se recomienda multiplos de 32).
- Deteccion de objetos: la model card incluye la etiqueta object-detection y las salidas piramidales estan pensadas para necks de deteccion, aunque no se reportan metricas de deteccion.
- Inferencia en bf16 y en 8 bits (fp8 e4m3 e int8 w8 con dequantizacion a bfloat16 al cargar).
- No dispone de generacion de texto, tool calling, capacidades de agentes ni procesamiento de lenguaje.

## Casos de uso

- Clasificacion de imagenes en dispositivos con recursos muy limitados: con 3,15 M de parametros y pesos bf16 de unos 6 MB, el modelo cabe en microcontroladores con suficiente memoria o en CPUs de bajo consumo, lo que permite clasificacion local sin GPU.
- Prototipado rapido de pipelines de vision: el tamano reducido permite iterar sobre preprocesado, aumentos de datos y cabezas personalizadas en minutos sobre una sola GPU consumer.
- Backbone para deteccion de objetos en tiempo real: la piramide de cuatro niveles (s4 a s32) se conecta directamente a necks tipo FPN/PAN y permite inferencia a resoluciones altas como 640x640 sin reentrenar el backbone.
- Extraccion de embeddings para busqueda visual o recuperacion de imagenes: la salida global de 256 dimensiones tras el Global AvgPool sirve como descriptor compacto para indexacion y similitud.
- Clasificacion de imagenes medicas o industriales de bajo coste: el modelo puede reentrenarse con conjuntos pequenos y cabezas adaptadas, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigacion sobre arquitecturas hibridas CNN-Transformer: la implementacion con modulos luminamoon.nn, los checkpoints reanudables y los logs por epoca lo convierten en una base reproducible para estudiar el efecto de las etapas Transformer frente a las convolucionales.
- Despliegue en entornos edge con cuantizacion: los pesos fp8 e int8 con escalas por canal permiten reducir a la mitad el espacio de almacenamiento (2,82-3,07 MB) en dispositivos con memoria restringida.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de imagenes | ImageNet-1k (Validation), timm/imagenet-1k-wds | Top-1 Accuracy | 58,45 % |
| Clasificacion de imagenes | ImageNet-1k (Validation), timm/imagenet-1k-wds | Top-5 Accuracy | 82,38 % |

Los resultados corresponden al mejor checkpoint de la epoca 22, con el entrenamiento interrumpido antes del cooldown coseno. No se han publicado resultados de benchmarks adicionales (deteccion, transferencia a otros datasets) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 para el modelo completo (3,15 M de parametros, pesos de 6,02 MB); en fp8 o int8, alrededor de 3 MB de pesos mas escalas.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (Ampere o posterior, como NVIDIA L4, A100, H100, RTX 3090, RTX 4090); el entrenamiento original se realizo en una NVIDIA L4 de 24 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante `model.py` e `inference.py` incluidos en el repo (el modelo requiere la libreria `luminamoon`); no se menciona soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la informacion disponible. Como referencia de categoria, el modelo se situa en el rango de backbones ultraligeros de ~3 M de parametros para clasificacion en ImageNet-1k, pero no hay datos de benchmarks de alternativas en la informacion suministrada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Estado experimental: el entrenamiento se detuvo en la epoca 22 de 50 con el learning rate aun alto, antes del cooldown coseno, por lo que la precision reportada (58,45 % Top-1) no representa el rendimiento potencial del modelo con el schedule completo.
- Resultados no verificados: las metricas de la model card estan marcadas como `verified: false` y proceden del propio autor.
- Dependencia de `luminamoon`: la definicion del modelo y la inferencia requieren la libreria `luminamoon`, lo que anade una dependencia externa al despliegue.
- Capacidades limitadas a vision: no hay soporte de texto, generacion, tool calling ni agentes; el uso queda restringido a clasificacion y extraccion de caracteristicas.
- Sin metricas de deteccion: aunque la model card incluye la etiqueta object-detection y la arquitectura piramidal es compatible con deteccion, no se publican resultados en tareas de deteccion.
- Riesgo de sesgo y alucinacion: no se documentan analisis de sesgos; al entrenarse solo con ImageNet-1k, la distribucion de clases y el sesgo del dataset condicionan las predicciones.
- Resolucion de entrada: se recomienda usar multiplos de 32 para mantener la coherencia de la piramide; resoluciones no alineadas pueden degradar la calidad de las caracteristicas.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/cloverx-id/ViLoo-Nano-Experimental
- Dataset de entrenamiento: https://huggingface.co/datasets/timm/imagenet-1k-wds
- Repositorio del modelo (archivos incluidos en la model card): `model.py`, `inference.py`, `config.json`, `training_metadata.json`, `metrics.jsonl`, `assets/training_curves.png`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.

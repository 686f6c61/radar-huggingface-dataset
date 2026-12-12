# fastforks/fastvit

## Resumen

FastViT es una familia de modelos de clasificación de imágenes desarrollada por Apple (Vasu et al., 2023) que combina un mecanismo de mezcla de tokens reparameterizable (RepMixer) con atención en la última etapa. El repositorio `fastforks/fastvit` no aloja pesos propios: es una model card que actúa como manifiesto para que la librería fastforks descargue los pesos originales publicados por el autor (en los repos de timm) y verifique su integridad mediante SHA-256. Está pensado para inferencia de clasificación ImageNet-1k sobre imágenes RGB de 256x256 píxeles.

Los pesos originales provienen de los repositorios `timm/fastvit_sa24.apple_dist_in1k`, `timm/fastvit_t12.apple_dist_in1k` y `timm/fastvit_t8.apple_dist_in1k`, entrenados sobre ImageNet-1k (ILSVRC 2012). La propuesta de fastforks es ofrecer una capa de ejecución con dos backends (`portable` y `kernels`) que aceleran la inferencia entre 3,9 y 4,8 veces respecto al código original en una RTX 5060 Ti, manteniendo una huella de memoria muy reducida (inferior a 0,1 GiB en fp16).

La relevancia actual radica en su eficiencia: los tres variantes procesan una imagen en menos de 11 ms con el código original y por debajo de 1,5 ms con el backend de kernels, lo que los hace aptos para pipelines de clasificación de alta frecuencia en GPUs de consumo. El modelo es de clasificación pura (salida de logits), sin capacidades generativas ni de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastViT (RepMixer reparameterizable + atención en la última etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada fija 256x256) |
| Tipos de cuantizacion | no disponible (se reportan ejecuciones en fp16 y fp32) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin texto) |
| Licencia | apple-sample-code (LicenseRef-Apple-Sample-Code); código Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Entrada | una imagen RGB, redimensionada (lado corto 284) y recorte central a 256x256 |
| Salida | logits de clase |
| Backends | portable, kernels |
| Variantes | fastvit_sa24, fastvit_t12, fastvit_t8 (todas apple_dist_in1k) |

## Arquitectura y entrenamiento

FastViT emplea un diseño híbrido de visión: un token mixer reparameterizable (RepMixer) que puede plegarse en convoluciones en tiempo de inferencia, combinado con mecanismos de atención situados únicamente en la última etapa de la red. Esta estructura reduce el coste computacional de la atención y permite que el modelo se despliegue como una red puramente convolucional tras la reparameterización, lo que explica las latencias de milisegundos reportadas.

El entrenamiento se realizó sobre ImageNet-1k (ILSVRC 2012, clasificación), según indica la model card. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de ImageNet-1k, ni si hubo fases de RLHF o DPO (no aplicables en un clasificador). La innovación técnica destacable es el RepMixer reparameterizable y la atención restringida a la etapa final, que equilibran precisión y velocidad. La model card no incluye detalles adicionales sobre aumentación de datos ni hiperparámetros de entrenamiento.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k, con salida de logits.
- Procesamiento de una imagen RGB por inferencia, con entrada fija de 256x256 (resize de lado corto 284 y recorte central).
- Tres variantes de distinto coste: `fastvit_sa24` (mayor), `fastvit_t12` y `fastvit_t8` (menor).
- Ejecución en dos backends: `portable` (compatible) y `kernels` (acelerado).
- Verificación de integridad de pesos mediante SHA-256 antes de la carga.
- Compatibilidad con `torch.compile` y exportación a ONNX y TensorRT (según los benchmarks de la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No soporta visión generativa, audio ni modo thinking; es un clasificador discriminativo.

## Casos de uso

- Clasificación de imágenes a gran escala en producción: el modelo devuelve logits de ImageNet-1k en menos de 1,5 ms por imagen con el backend `kernels`, adecuado para pipelines que procesan miles de imágenes por segundo en una sola GPU.
- Etiquetado automático de datasets de visión: con `fastvit_t8` y su huella de 45 MiB, se puede pre-etiquetar grandes colecciones de imágenes antes de una revisión humana.
- Filtrado y moderación de contenido visual: la clasificación en 1000 clases permite descartar o priorizar imágenes por categoría en sistemas de moderación.
- Preprocesamiento en pipelines de visión por computador: usar los logits como características o señal auxiliar antes de un modelo mayor (detección, segmentación).
- Inferencia en el borde o en GPUs de consumo: las tres variantes caben en GPUs modestas (RTX 5060 Ti 16 GB probada) con menos de 0,1 GiB de memoria pico en fp16, lo que permite despliegue en estaciones de trabajo.
- Servicio de clasificación de baja latencia con TensorRT: la variante `fastvit_sa24` alcanza 0,818 ms por imagen con TensorRT fp16, útil para APIs de clasificación en tiempo real.
- Validación de integridad en despliegues regulados: el mecanismo de verificación SHA-256 de fastforks permite auditar que los pesos cargados son los del autor original.

## Benchmarks y rendimiento

La model card reporta tiempos de inferencia y memoria, no métricas de precisión (top-1/top-5). Los datos de latencia y memoria son los siguientes (RTX 5060 Ti 16 GB, sm_120, entrada 256x256):

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|---|
| fastvit_sa24 | 7,10 | 10,9 | 6,36 | 1,48 | 4,8x | 85 / 118 |
| fastvit_t12 | 3,61 | 5,66 | 3,36 | 0,872 | 4,1x | 55 / 66 |
| fastvit_t8 | 3,07 | 4,91 | 3,44 | 0,765 | 4,0x | 45 / 118 |

Con `torch.compile` y TensorRT:

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compilación en frío (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| fastvit_sa24 | 6,36 | 3,97 | 0,818 | 1,48 | 8,44 | 54,5 |
| fastvit_t12 | 3,36 | 2,32 | 0,431 | 0,872 | 7,39 | 39,7 |
| fastvit_t8 | 3,44 | 2,55 | 0,368 | 0,765 | 6,81 | 30,8 |

No se han publicado resultados de benchmarks de precisión (top-1, top-5) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 0,1 GiB en fp16 para las tres variantes (memoria pico asignada de 45 a 85 MiB según variante y backend).
- GPU recomendadas: RTX 5060 Ti 16 GB (probada en la model card); cualquier GPU con soporte CUDA y al menos 1 GiB libre es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con CUDA (por ejemplo, RTX 3060 en adelante); la huella es mínima.
- Opciones de despliegue: fastforks (backends `portable` y `kernels`), exportación a ONNX y TensorRT; el código original es PyTorch/timm.
- Latencia: de 0,368 a 10,9 ms por imagen según variante, backend y precisión; con TensorRT fp16 entre 0,368 y 0,818 ms.
- Throughput estimado: no disponible de forma explícita; puede derivarse de la latencia (por ejemplo, `fastvit_t8` con TensorRT a 0,368 ms implicaría del orden de 2.700 imágenes por segundo en teoría, sin considerar overhead de batching).
- Tiempo de carga: entre 0,14 y 2,77 s según backend y variante; primera llamada entre 0,03 y 0,98 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Latencia reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fastvit_sa24 (este repo) | Clasificador CNN/atención híbrido | no disponible | 256x256 | 1,48 ms (kernels) | apple-sample-code | Pesos en timm, manifiesto en fastforks |
| fastvit_t12 (este repo) | Clasificador CNN/atención híbrido | no disponible | 256x256 | 0,872 ms (kernels) | apple-sample-code | Pesos en timm, manifiesto en fastforks |
| fastvit_t8 (este repo) | Clasificador CNN/atención híbrido | no disponible | 256x256 | 0,765 ms (kernels) | apple-sample-code | Pesos en timm, manifiesto en fastforks |

No se dispone en la información proporcionada de datos de modelos alternativos comparables (por ejemplo, otras familias de clasificadores eficientes) con parámetros, contexto o rendimiento verificables, por lo que la comparativa con terceros se indica como no disponible.

## Limitaciones y advertencias

- Modelo exclusivamente discriminativo: no genera texto, no razona y no soporta agentes ni tool calling.
- Sesgos: no documentados en la información disponible; al entrenarse solo con ImageNet-1k, hereda los sesgos de etiquetado y representación de ese dataset.
- Riesgo de alucinación: no aplica en sentido generativo, pero la clasificación puede ser errónea o poco calibrada en clases ambiguas o fuera de distribución.
- Limitación de idioma: no aplica (modelo de visión); no procesa texto.
- Contexto: entrada fija de 256x256; no admite resoluciones variables sin reentrenamiento o ajuste.
- Licencia: los pesos están bajo la licencia de código de ejemplo de Apple (LicenseRef-Apple-Sample-Code), que no concede derechos de patente; el código es Apache-2.0. La model card indica uso comercial "yes", pero recomienda revisar los términos antes de cualquier uso.
- Este repositorio no contiene pesos: depende de la descarga desde los repos de timm y de la verificación SHA-256; un fallo de red o un cambio en el origen rompe la carga.
- Los benchmarks se han medido en una única GPU (RTX 5060 Ti 16 GB, sm_120); el rendimiento en otro hardware puede diferir.
- Solo se han validado 12 descargas y 0 likes: ecosistema muy poco adoptado, con soporte comunitario limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/fastvit
- Pesos fastvit_sa24: https://huggingface.co/timm/fastvit_sa24.apple_dist_in1k
- Pesos fastvit_t12: https://huggingface.co/timm/fastvit_t12.apple_dist_in1k
- Pesos fastvit_t8: https://huggingface.co/timm/fastvit_t8.apple_dist_in1k
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend kernels: https://huggingface.co/fastforks/kernels
- Código original (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia: https://huggingface.co/timm/fastvit_sa24.apple_dist_in1k/blob/0b86f2b98f83274e9f03b6ddbcb3942b84efb839/README.md

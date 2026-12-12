# fastforks/shufflenetv2

## Resumen

ShuffleNetV2 es una arquitectura de red neuronal convolucional para clasificación de imágenes publicada originalmente por Ma et al. en 2018, disenada para ser eficiente en dispositivos con recursos limitados. Este repositorio concreto, `fastforks/shufflenetv2`, no contiene pesos: es una model card que documenta la integración del modelo original (procedente de `torchvision`) dentro del framework `fastforks`, que descarga los pesos del autor desde `download.pytorch.org` y los verifica mediante SHA-256.

El modelo resuelve clasificación de imágenes en ImageNet-1k (1000 clases), tomando una imagen RGB de 224x224 píxeles y devolviendo logits. La variante documentada es `shufflenet_v2_x1_0.tv_in1k`, con aproximadamente 1,4 millones de parámetros en su configuración x1.0 y una ventana de entrada fija de 224x224. Su relevancia actual radica en el interés por modelos de visión de bajo coste computacional para inferencia en el borde y en pipelines de producción con requisitos estrictos de latencia y memoria.

El repositorio pertenece al autor `fastforks` y se distribuye bajo una licencia "other" que remite a la licencia BSD-3-Clause del código original de `pytorch/vision`. Cuenta con 12 descargas y ningún "like" en el momento de la consulta, y fue creado el 29 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ShuffleNetV2 (channel split y channel shuffle units) |
| Parametros totales | no disponible (variante x1.0 de ShuffleNetV2; el repositorio no declara el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 224x224 (redimensionado con lado corto 256 y recorte central) |
| Tipos de cuantizacion | no disponible (se documentan ejecuciones en fp32 y fp16, no cuantizacion de pesos) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | other / see-model-card; codigo BSD-3-Clause; pesos sin licencia separada declarada por los autores |
| Formato de pesos | `.pth` (PyTorch); los pesos no se alojan en el repositorio, se descargan desde `download.pytorch.org` |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Salida | logits |
| Backends | `portable`, `kernels` |
| Libreria | fastforks |
| Hardware de referencia | NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120) |

## Arquitectura y entrenamiento

ShuffleNetV2 es una red convolucional que introduce dos ideas principales: la división de canales (channel split) dentro de cada bloque y la mezcla de canales (channel shuffle) entre grupos, lo que reduce el coste de memoria y las operaciones de acceso a memoria frente a arquitecturas anteriores. La variante x1.0 es la configuración base de la familia, pensada para un equilibrio entre precisión y eficiencia. El modelo documentado aquí es el checkpoint preentrenado de `torchvision` en ImageNet-1k (ILSVRC 2012), es decir, entrenado para clasificación de 1000 clases sobre el conjunto estándar de ImageNet.

No se dispone de información sobre el número exacto de tokens de entrenamiento (no aplica, es visión), la composición detallada del dataset más allá de ImageNet-1k, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables a un clasificador de imágenes). La innovación técnica destacable en este repositorio no está en la arquitectura en sí, sino en la integración con `fastforks`: kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la inferencia, verificación de paridad numérica contra el código original y comprobación de integridad de los pesos mediante SHA-256.

## Capacidades

- Clasificación de imágenes en ImageNet-1k: devuelve logits para 1000 clases a partir de una imagen RGB de 224x224.
- Inferencia en fp32 y fp16, con backend `portable` (PyTorch estándar) y backend `kernels` (kernels CUDA propios).
- Aceleración mediante `torch.compile` y exportación a TensorRT (documentadas en la model card).
- Verificación de paridad numérica: error máximo absoluto <= 0.002 en CPU fp32 y error medio <= 0.02 / p99 <= 0.08 en GPU fp16 frente al código original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo "thinking", visión generativa, audio ni generación de texto.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet para filtrar contenido no deseado en plataformas, aprovechando la latencia de 0,8 ms con el backend `kernels`.
- Etiquetado automático de imágenes en pipelines de datos: preprocesar grandes volúmenes de imágenes para generar etiquetas top-5 y alimentar sistemas de búsqueda o recomendación.
- Inferencia en el borde: el bajo coste de memoria (39-55 MiB) y la latencia sub-milisegundo permiten desplegarlo en GPUs de consumo o dispositivos embebidos con CUDA.
- Control de calidad en fabricación: clasificación rápida de imágenes de productos en líneas de inspección donde se requiere throughput alto y memoria mínima.
- Preprocesamiento para modelos mayores: usar ShuffleNetV2 como extractor de características o clasificador previo en cascada antes de un modelo más pesado, reduciendo el coste total.
- Prototipado y benchmarking de infraestructura: servir como modelo de referencia para validar pipelines de despliegue (TensorRT, `torch.compile`, kernels CUDA) por su reducido tamaño y su paridad numérica verificada.
- Investigación en eficiencia de visión: base para experimentos de cuantización, pruning o destilación gracias a su arquitectura ligera y a los datos de rendimiento publicados.

## Benchmarks y rendimiento

Precisión en ImageNet-1k (5000 imágenes aleatorias de validación, top-1 / top-5 %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `shufflenet_v2_x1_0.tv_in1k` | 71.00 / 88.72 | 71.06 / 88.74 | 71.04 / 88.80 | 71.04 / 88.78 | 71.10 / 88.78 |

Latencia y memoria (entrada 224x224, RTX 5060 Ti 16 GB):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | vs portable |
|---|---|---|---|---|---|---|
| `shufflenet_v2_x1_0.tv_in1k` | 4,79 ms | 6,53 ms | 3,72 ms | 0,804 ms | 6,0x | 4,6x |

Memoria pico (MiB, asignada / reservada): original 47 / 48; portable 39 / 48; kernels 55 / 76.

Aceleración adicional:

| Modelo | Portable | torch.compile | TensorRT (fp16) | Kernels |
|---|---|---|---|---|
| `shufflenet_v2_x1_0.tv_in1k` | 3,72 ms | 1,98 ms | 0,329 ms | 0,804 ms |

Tiempos de arranque y primera llamada (s): carga original 1,13 / portable 1,44 / kernels 1,30; primera llamada original 1,15 / portable 0,36 / kernels 0,11. Preparación de `torch.compile`: 7,73 s; build de ONNX + engine TensorRT: 16,9 s.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; memoria pico asignada de 39 MiB (portable) a 55 MiB (kernels), con reservada de hasta 76 MiB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; el backend `kernels` requiere una arquitectura con kernel precompilado (probado en RTX 5060 Ti 16 GB, sm_120) y un driver NVIDIA reciente.
- Cabe en cualquier GPU de consumo moderna; también en GPUs de gama baja con CUDA.
- Opciones de despliegue: `fastforks` (backends `portable` y `kernels`), PyTorch nativo, `torch.compile`, TensorRT (fp16) y exportación ONNX.
- Latencia y throughput: 0,329 ms con TensorRT fp16, 0,804 ms con kernels, 1,98 ms con `torch.compile` y 3,72 ms en portable, por imagen de 224x224 en RTX 5060 Ti.
- El backend `kernels` lanza `BackendUnavailableError` si no hay kernel precompilado para la arquitectura de la GPU, sin fallback silencioso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShuffleNetV2 x1.0 (este repo) | no disponible (familia x1.0) | 224x224 fija | 71,0 % (medido) | BSD-3-Clause (código); pesos sin licencia separada | Hugging Face (card) + `download.pytorch.org` |
| MobileNetV2 | no disponible en la informacion | 224x224 | no disponible en la informacion | BSD-3-Clause (torchvision) | torchvision |
| ResNet-18 | no disponible en la informacion | 224x224 | no disponible en la informacion | BSD-3-Clause (torchvision) | torchvision |
| EfficientNet-B0 | no disponible en la informacion | 224x224 | no disponible en la informacion | BSD-3-Clause (torchvision) | torchvision |

No se han publicado en la información disponible datos comparativos de rendimiento frente a estas alternativas; la comparación se limita a la categoría (clasificadores CNN ligeros de ImageNet-1k).

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo la model card. La descarga de pesos depende de `download.pytorch.org` y de la verificación SHA-256.
- Licencia ambigua: la model card indica "other / see-model-card"; el código es BSD-3-Clause, pero los autores no declaran una licencia separada para los pesos. Verificar antes de uso comercial, aunque la card asume uso comercial permitido.
- Precisión limitada: 71,0 % top-1 en ImageNet-1k, inferior a arquitecturas más pesadas; no apta para tareas que requieran alta precisión fine-grained.
- Entrada fija de 224x224: no admite resoluciones variables sin modificar el pipeline de preprocesado.
- El backend `kernels` consume más memoria pico (55/76 MiB) que el original (47/48 MiB) por los workspaces de cuDNN en las convoluciones pequeñas.
- El backend `kernels` requiere kernel precompilado para la arquitectura de GPU; en arquitecturas no soportadas falla explícitamente.
- Riesgo de sesgo y alucinación: como clasificador entrenado en ImageNet-1k, hereda los sesgos de ese dataset (desequilibrio de clases, sesgos geográficos y culturales en las etiquetas); no genera texto, por lo que el riesgo de alucinación se limita a clasificaciones erróneas con alta confianza.
- Sin soporte multilingüe ni de texto: las etiquetas de salida están en inglés (ImageNet-1k).
- Solo se documenta una variante (`shufflenet_v2_x1_0.tv_in1k`); otras variantes de la familia no están integradas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/shufflenetv2
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Código original (pytorch/vision, commit 1f1a920d685d): https://github.com/pytorch/vision
- Licencia del código original: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Pesos originales: https://download.pytorch.org/models/shufflenetv2_x1-5666bf0f80.pth
- card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/shufflenetv2/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md

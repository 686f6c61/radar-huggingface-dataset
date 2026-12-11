# fastforks/vgg

## Resumen

VGG (fastforks) es una ficha de integración del clásico modelo convolucional VGG-16 de Simonyan y Zisserman (2014), publicada por el proyecto fastforks. No se trata de un modelo nuevo ni de pesos reentrenados: el repositorio de Hugging Face contiene únicamente la model card y los metadatos; los pesos se descargan desde los enlaces oficiales de PyTorch y se verifican contra el hash SHA-256 registrado. El objetivo es ofrecer una implementación reproducible, con backend portable y kernels CUDA propios, que reproduzca fielmente las salidas del código original de `torchvision`.

La arquitectura es la VGG-16 canónica: apilamiento de convoluciones 3x3 con max-pooling y tres capas totalmente conectadas, entrenada sobre ImageNet-1k (ILSVRC 2012). El modelo opera sobre una única imagen RGB de entrada fija de 224x224 y produce logits para las 1000 clases de ImageNet. Su relevancia actual es la de un baseline de clasificación de imágenes ampliamente conocido, ahora empaquetado con mediciones de latencia, memoria y paridad numérica frente al código de referencia.

El valor diferencial de esta ficha no está en el modelo en sí, sino en la infraestructura que lo acompaña: comparativas de rendimiento entre la implementación original en fp32, el backend portable en fp16 y los kernels CUDA propios, con verificación de paridad (error absoluto máximo <= 0.002 en CPU fp32 y error medio <= 0.02 en GPU fp16). Es útil para quien necesite un clasificador de imágenes estable y bien caracterizado, no para quien busque capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (VGG-16: convoluciones 3x3 apiladas + 3 capas FC) |
| Parametros totales | no disponible (VGG-16 canónico: ~138 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 224x224) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Código BSD-3-Clause; pesos sin licencia separada declarada por los autores; licencia de la ficha: "other" (see-model-card) |
| Formato de pesos | .pth (PyTorch); descarga externa, no alojados en el repo |

## Arquitectura y entrenamiento

VGG-16 es una red neuronal convolucional puramente feed-forward. Consta de 13 capas convolucionales con filtros de 3x3 y stride 1, intercaladas con cinco capas de max-pooling de 2x2, seguidas de tres capas totalmente conectadas (4096, 4096 y 1000 unidades). La entrada es una imagen RGB de 224x224, redimensionada con lado corto 256 y recorte central. La salida son logits sobre las 1000 clases de ImageNet-1k.

El entrenamiento original se realizó sobre ImageNet-1k (ILSVRC 2012). No hay información en la model card sobre número de tokens (no aplica), composición del dataset más allá de ImageNet-1k, ni sobre etapas de RLHF/DPO (no aplica a un clasificador). La innovación técnica relevante de esta ficha es la infraestructura de ejecución: un backend portable en fp16 y un backend de kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) que aceleran la inferencia y se comparan numéricamente contra el código original fijado en el commit `1f1a920d685d` de `pytorch/vision`.

## Capacidades

- Clasificación de imágenes: asigna una de las 1000 clases de ImageNet-1k a una imagen RGB de 224x224, devolviendo logits y un método `top(k)` para las k clases más probables.
- Verificación de integridad: los pesos descargados se validan contra el SHA-256 registrado en la model card.
- Doble backend: `portable` (fp16) y `kernels` (CUDA propio), con selección automática mediante `mode="auto"` y registro de la elección.
- Paridad numérica verificada frente al código de referencia: error absoluto máximo <= 0.002 en CPU fp32 y error medio <= 0.02 (p99 <= 0.08) en GPU fp16.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento, visión generativa, audio ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Etiquetado automático de imágenes en pipelines de datos: el modelo clasifica imágenes en una de las 1000 categorías de ImageNet, útil para preetiquetar y filtrar grandes colecciones antes de una revisión humana.
- Baseline de referencia en investigación: sirve como punto de comparación reproducible (con paridad numérica documentada) frente a arquitecturas más modernas en experimentos de clasificación.
- Moderación de contenido básica: detección de categorías de objetos o escenas para el filtrado preliminar de imágenes en plataformas, combinado con otros clasificadores especializados.
- Sistemas de búsqueda visual por categoría: indexación de imágenes por su clase ImageNet para búsqueda y organización de bibliotecas multimedia.
- Validación de infraestructura de inferencia: sus mediciones de latencia, memoria y paridad lo convierten en un banco de pruebas para verificar backends, drivers CUDA y precisiones (fp16/fp32) en GPUs nuevas.
- Prototipado rápido en clasificación de imágenes: con `pip install fastforks` y una llamada a `classification.load("vgg16.tv_in1k")`, se obtiene un clasificador funcional sin gestionar pesos manualmente.

## Benchmarks y rendimiento

Clasificación sobre ImageNet-1k val (5000 imágenes aleatorias, top-1 / top-5 en %):

| Variante | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| `vgg16.tv_in1k` | 72.86 / 90.68 | 72.84 / 90.68 | 72.90 / 90.64 | 72.88 / 90.62 | 72.96 / 90.62 |

Rendimiento y memoria (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Variante | Tiempo original fp32 | original | portable | kernels | Aceleración kernels vs original | vs portable |
|---|---|---|---|---|---|---|
| `vgg16.tv_in1k` | 3.62 ms | 4.09 ms | 1.99 ms | 1.50 ms | 2.4x | 1.3x |

Memoria pico (MiB, asignada / reservada): original 825 / 846; portable 313 / 372; kernels 332 / 388.

Arranque y primera llamada: carga 3.22 s (original), 1.74 s (portable), 1.90 s (kernels); primera llamada 0.30 s (original), 0.00 s (portable), 0.06 s (kernels).

torch.compile y TensorRT: portable 1.99 ms; compile 1.86 ms; TensorRT fp16 1.17 ms; kernels 1.50 ms. Preparación: compilación 4.08 s (primera llamada en frío), construcción ONNX + engine 15.9 s. Memoria pico (asignada / reservada): portable 313 / 372; compile 342 / 368; kernels 332 / 388; TensorRT (engine + torch) 599 / 628.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0.3 GiB asignados (~0.4 GiB reservados) en fp16 con el backend portable; ~0.8 GiB en fp32 con el código original.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; las mediciones se realizaron en una RTX 5060 Ti 16 GB (sm_120). El backend `kernels` requiere un kernel precompilado para la arquitectura de la GPU, descargado desde `fastforks/kernels` en el primer uso.
- Cabe en GPU de consumo: sí, con amplio margen; la RTX 5060 Ti 16 GB es el hardware de referencia y el consumo de memoria es inferior a 1 GiB.
- Opciones de despliegue: librería `fastforks` (`pip install fastforks`), con modos `portable`, `kernels` y `auto`; exportación a ONNX y TensorRT documentada en las mediciones.
- Latencia y throughput: 1.50 ms por imagen con kernels, 1.99 ms con portable y 1.17 ms con TensorRT fp16 en la RTX 5060 Ti; el arranque del modelo ronda 1.7-1.9 s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Entrada | Top-1 ImageNet (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VGG-16 (fastforks) | CNN VGG-16 | ~138 M (canónico) | 224x224 | 72.86 (medido, 5000 imágenes) | Código BSD-3-Clause; pesos sin licencia separada | Hugging Face (ficha) + descarga externa |
| ResNet-50 | CNN residual | ~25.6 M | 224x224 | no disponible en esta ficha | BSD-3-Clause (torchvision) | torchvision |
| MobileNetV3 | CNN ligera | ~5.4 M (large) | 224x224 | no disponible en esta ficha | BSD-3-Clause (torchvision) | torchvision |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada; la comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona, no soporta tool calling ni agentes.
- Restringido a las 1000 clases de ImageNet-1k; no reconoce categorías fuera de ese conjunto.
- Entrada fija de 224x224: requiere redimensionado (lado corto 256) y recorte central; no admite otras resoluciones sin degradar el rendimiento.
- Los pesos no están alojados en el repositorio: dependen de enlaces externos y de la verificación SHA-256; si el enlace cae, la carga falla.
- Licencia de los pesos ambigua: los autores no declaran una licencia separada para los pesos; la ficha asume BSD-3-Clause a partir del código. Verificar antes de uso comercial.
- El backend `kernels` exige un kernel precompilado para la arquitectura de GPU y un driver NVIDIA reciente; si no existe, lanza `BackendUnavailableError` sin fallback silencioso.
- Riesgo de sesgo y alucinación inherente al dataset ImageNet-1k (desequilibrios de clase, etiquetas ruidosas); no es un modelo generativo, por lo que la alucinación se manifiesta como clasificaciones erróneas con alta confianza.
- Solo 9 descargas y 0 likes en el momento de la consulta: proyecto de nicho con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/vgg
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernels
- Código original (pytorch/vision, commit fijado): https://github.com/pytorch/vision
- Licencia de referencia: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Pesos VGG-16 (PyTorch): https://download.pytorch.org/models/vgg16-397923af.pth
- Metadatos de la ficha (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/vgg/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md

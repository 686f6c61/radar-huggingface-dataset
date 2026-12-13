# fastforks/birefnet

## Resumen

BiRefNet (fastforks) es una ficha de despliegue del modelo BiRefNet de ZhengPeng7, una red bilateral de referencia para segmentación dicotómica de imágenes (DIS) y eliminación de fondo de alta resolución, publicada por Zheng et al. en CAAI AIR 2024. El repositorio `fastforks/birefnet` no aloja pesos: actúa como tarjeta de modelo y catálogo de variantes que descargan los pesos de los autores y los verifican contra hashes SHA-256. La tarea es matting: dada una imagen RGB, produce una máscara alfa `[H, W]` en el rango [0, 1] donde 1 corresponde al primer plano.

El modelo combina un codificador Swin Transformer v1 a resolución completa y media con un decodificador que incorpora bloques ASPP deformables, parches de imagen como referencia y atención de gradiente, generando una única máscara de primer plano por imagen. Está pensado para recorte fino de sujetos y objetos salientes en imágenes de alta resolución, un caso de uso habitual en edición fotográfica, comercio electrónico y generación de assets.

La relevancia actual del repositorio radica en su empaquetado para producción: ofrece tres variantes (`birefnet`, `birefnet-lite` y `rmbg-2.0`), dos backends (`portable` y `kernels`) y datos medidos de latencia, memoria y compilación en una RTX 5060 Ti de 16 GB. Las variantes `birefnet` y `birefnet-lite` usan pesos con licencia MIT (uso comercial permitido), mientras que `rmbg-2.0` emplea pesos CC-BY-NC-4.0 de BRIA (no comercial y con acceso restringido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer v1 (codificador) + decodificador con ASPP deformable, referencia por parches y atencion de gradiente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de cualquier H x W >= 32, con padding a multiplo de 32) |
| Tipos de cuantizacion | no disponible (los benchmarks usan fp16 y fp32; no se documentan cuantizaciones int8/int4) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Mixta: codigo MIT; pesos `birefnet` y `birefnet-lite` MIT; pesos `rmbg-2.0` CC-BY-NC-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación dicotómica de imagen (DIS) construida sobre un codificador Swin Transformer v1 que opera a resolución completa y media. El decodificador integra bloques ASPP deformables, utiliza parches de la propia imagen como referencia bilateral y aplica atención de gradiente para refinar los bordes. La salida es una única máscara alfa por imagen, lo que simplifica el pipeline respecto a arquitecturas de matting con trimap obligatoria (aunque el repositorio menciona que los modelos guiados por trimap también aceptan una).

El entrenamiento se realizó sobre un conjunto agregado de datasets de segmentación y matting: DIS5K (segmentación dicotómica), DUTS (detección de objetos salientes), HRSOD y UHRSD (objetos salientes de alta y ultra-alta resolución), HRS10K y P3M-10k (matting de retratos con preservación de privacidad). La model card advierte que algunos de estos conjuntos tienen términos de solo investigación; el repositorio considera únicamente la licencia de los pesos (MIT) para la marca de uso comercial. No se documentan en la información disponible el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables a esta tarea).

La innovación técnica destacable del empaquetado fastforks es la verificación de integridad de pesos por SHA-256 y la existencia de dos backends: `portable` (PyTorch) y `kernels` (kernels optimizados), con soporte medido de `torch.compile` y TensorRT. La variante `rmbg-2.0` reutiliza esta misma red con los pesos de RMBG-2.0 de BRIA.

## Capacidades

- Segmentación dicotómica de imagen: genera una máscara alfa binaria/continua de primer plano a partir de una imagen RGB.
- Eliminación de fondo (background removal) en imágenes de alta resolución, con entrada de cualquier tamaño H x W >= 32 (padding a múltiplo de 32).
- Matting de retratos y sujetos, incluyendo preservación de privacidad (entrenado con P3M-10k).
- Detección de objetos salientes (salient object detection) en escenas naturales y de alta resolución.
- Soporte de trimap opcional en los modelos guiados por trimap (fondo / desconocido / primer plano).
- Procesamiento por lotes a nivel de imagen única: una máscara de primer plano por imagen.
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (optimizado), con soporte de `torch.compile` y TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general ni audio: es un modelo puramente de segmentación de imagen.

## Casos de uso

- Eliminación de fondo en fotografía de producto: el modelo genera una máscara alfa precisa para recortar productos sobre fondo neutro; la variante `birefnet-lite` a 1080x1920 tarda 58,1 ms en el backend `portable`, adecuada para pipelines de catálogo a gran escala.
- Edición fotográfica y composición: la máscara alfa continua en [0, 1] permite mezclar el sujeto con nuevos fondos respetando bordes finos (pelo, transparencias), gracias al decodificador con atención de gradiente.
- Recorte de retratos para aplicaciones de privacidad: entrenado con P3M-10k, permite aislar la figura humana y aplicar desenfoque o sustitución de fondo antes de publicar imágenes.
- Generación de assets para comercio electrónico y publicidad: procesamiento por lotes con `rmbg-2.0` o `birefnet` para producir PNG con transparencia a partir de fotos de estudio; la variante `birefnet` a 1080x1920 tarda 133 ms en `portable` y 121 ms en `kernels`.
- Preprocesado para modelos generativos: la máscara alfa sirve como entrada para inpainting, sustitución de fondo o composición en pipelines de difusión, donde se necesita separar sujeto y fondo con precisión.
- Segmentación de objetos salientes en imágenes de alta resolución: con entradas probadas de hasta 3000x4000 (1,7 GiB de pico en `birefnet`), útil en teledetección, análisis de documentos o catalogación de imágenes.
- Procesamiento en tiempo real en GPU de consumo: la variante `birefnet-lite` con backend `kernels` a 1080x1920 tarda 47,6 ms con 594 MiB de pico, lo que permite integración en aplicaciones interactivas sobre una RTX 5060 Ti.

## Benchmarks y rendimiento

Los datos disponibles son de latencia y memoria, no de calidad de segmentación (IoU, F-measure, etc.). Se midieron en una RTX 5060 Ti de 16 GB (sm_120) con entrada sintética de 1080x1920.

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Pico memoria portable (MiB alloc/reserved) |
|---|---|---|---|---|---|
| `birefnet` | 234 | 133 | 121 | 1,9x | 1165 / 1288 |
| `birefnet-lite` | 75,1 | 58,1 | 47,6 | 1,6x | 748 / 792 |
| `rmbg-2.0` | 149 | 133 | 121 | 1,2x | 1165 / 1288 |

| Modelo | Carga portable (s) | Primera llamada portable (s) | torch.compile (ms) | TensorRT fp16 (ms) | Compilación en frío (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `birefnet` | 0,46 | 0,56 | 138 | 87,8 | 93,8 | 201 |
| `birefnet-lite` | 0,67 | 0,42 | 50,2 | 49,0 | 75,1 | 156 |
| `rmbg-2.0` | 0,94 | 0,49 | 110 | 88,1 | 82,9 | 219 |

No se han publicado resultados de benchmarks de calidad (métricas de segmentación) en la información disponible.

## Requisitos de hardware

- VRAM estimada: `birefnet` y `rmbg-2.0` alcanzan 1165 MiB de pico asignado (1288 MiB reservado) a 1080x1920 en backend `portable`; `birefnet-lite` baja a 748 MiB (792 reservado).
- Entradas de alta resolución: a 3000x4000, `birefnet` y `rmbg-2.0` usan 1,7 GiB de pico asignado (2,8 y 2,6 GiB reservado respectivamente); `birefnet-lite` usa 0,9 GiB (1,8 reservado).
- GPU recomendadas: los datos están medidos en una RTX 5060 Ti de 16 GB. Por el consumo de memoria, cualquier GPU consumer con 4 GB o más debería poder ejecutar `birefnet-lite` a 1080x1920; para 3000x4000 se recomienda al menos 8 GB. No se documentan pruebas en A100 o H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 5060 Ti, RTX 4090 o equivalentes con suficiente VRAM según la resolución de entrada.
- Opciones de despliegue: backends `portable` (PyTorch) y `kernels`; también se documenta exportación a ONNX y TensorRT (fp16), además de `torch.compile`.
- Latencia y throughput: a 1080x1920, `birefnet-lite` con `kernels` alcanza 47,6 ms por imagen; `birefnet` con TensorRT fp16, 87,8 ms. El backend `kernels` acelera entre 1,2x y 1,9x frente al código original.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia de pesos | Uso comercial | Latencia 1080x1920 (portable) |
|---|---|---|---|---|---|
| `birefnet` (fastforks) | Swin v1 + decodificador bilateral | cualquier H x W >= 32 | MIT | Sí | 133 ms |
| `birefnet-lite` (fastforks) | Swin v1 + decodificador bilateral (reducido) | cualquier H x W >= 32 | MIT | Sí | 58,1 ms |
| `rmbg-2.0` (fastforks) | misma red BiRefNet con pesos BRIA | cualquier H x W >= 32 | CC-BY-NC-4.0 | No | 133 ms |

Las tres variantes comparten arquitectura y difieren en pesos y licencia. No se dispone en la información proporcionada de comparativas con otros modelos de matting (por ejemplo, U2-Net, MODNet o SAM) en parámetros, contexto o calidad, por lo que esa comparación se indica como no disponible.

## Limitaciones y advertencias

- Es un modelo de segmentación de imagen: no procesa texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- La variante `rmbg-2.0` usa pesos CC-BY-NC-4.0 de BRIA: prohibido el uso comercial y con acceso restringido (gated). Solo `birefnet` y `birefnet-lite` (MIT) permiten uso comercial.
- Algunos datasets de entrenamiento (DIS5K, DUTS, HRSOD, UHRSD, HRS10K, P3M-10k) tienen términos de solo investigación; el repositorio solo considera la licencia de los pesos para la marca comercial, lo que conviene revisar antes de un despliegue en producción.
- El repositorio no aloja pesos: depende de la disponibilidad de los repos de los autores y de la verificación SHA-256; un cambio en esos repos rompería la descarga.
- El modelo está marcado como "Tier: experimental" en el empaquetado fastforks.
- No se documentan métricas de calidad de segmentación (IoU, F-measure, MAE) en la información disponible, por lo que no se puede evaluar su precisión frente a alternativas.
- La entrada debe tener H y W >= 32 y se rellena (padding) a múltiplo de 32, lo que puede introducir artefactos en imágenes de tamaños arbitrarios.
- No se documentan sesgos demográficos ni de otro tipo; al ser un modelo de matting, el riesgo principal es la segmentación incorrecta en escenas complejas o sujetos con transparencias difíciles.
- El rendimiento medido corresponde a una única GPU (RTX 5060 Ti, sm_120); no hay datos de latencia en A100, H100 u otras arquitecturas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/birefnet
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos originales BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- Pesos BiRefNet_lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Pesos RMBG-2.0: https://huggingface.co/briaai/RMBG-2.0
- Código original: https://github.com/ZhengPeng7/BiRefNet
- Licencia del código original: https://github.com/ZhengPeng7/BiRefNet/blob/f7079632d681ecf12161fcea8905682934e59e51/LICENSE
- Model card original (licencia): https://huggingface.co/ZhengPeng7/BiRefNet/blob/e2bf8e4460fc8fa32bba5ea4d94b3233d367b0e4/README.md

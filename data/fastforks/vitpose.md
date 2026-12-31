# fastforks/vitpose

## Resumen

ViTPose es un modelo de estimacion de pose humana 2D en imagenes, publicado originalmente por Xu et al. en 2022, que combina un encoder ViT (Vision Transformer) estandar con un decoder ligero de deconvolucion o bilineal. La variante ViTPose++ entrena un unico backbone sobre seis conjuntos de datos de pose mediante expertos MLP especificos por dataset. El repositorio `fastforks/vitpose` es una integracion de esos pesos en la libreria `fastforks`, con soporte para backends `portable` y `kernels` acelerado por CUDA.

El modelo sigue un enfoque top-down: recibe una imagen RGB y una caja delimitadora por persona, recorta cada persona a 256 x 192 y devuelve 17 keypoints COCO con decodificacion subpixel DARK. Es relevante para desarrolladores que necesitan un estimador de pose rapido y con licencia permisiva (Apache-2.0) en GPU de consumo, ya que la version `vitpose-plus-small` procesa una imagen 1080x1920 en 3,76 ms con el backend `kernels` en una RTX 5060 Ti de 16 GB.

El repositorio no aloja pesos: la libreria `fastforks` descarga los ficheros de los repositorios de los autores (`usyd-community`) y verifica su integridad mediante SHA-256. El modelo no esta orientado a generacion de texto ni a tareas linguisticas; su ambito es exclusivamente la deteccion de keypoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) top-down con decoder de deconvolucion o bilineal; ViTPose++ con expertos MLP por dataset |
| Parametros totales | no disponible (variantes small, base, large y huge; cifras concretas no publicadas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de cualquier H x W >= 32, rellenada a multiplo de 32) |
| Tipos de cuantizacion | no disponible (fp32 y fp16 reportados en pruebas de rendimiento) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos de las variantes listadas) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ViTPose emplea un encoder ViT estandar seguido de un decoder ligero que puede ser de deconvolucion o bilineal (variante `-simple`). La salida son mapas de calor que se convierten en keypoints mediante decodificacion subpixel DARK. ViTPose++ amplia el enfoque entrenando un unico backbone sobre seis conjuntos de datos de pose, con expertos MLP por dataset que permiten especializacion sin duplicar el encoder. Existen variantes de backbone small, base, large y huge, todas bajo arquitectura ViT plano.

El entrenamiento utiliza COCO 2017 (anotaciones de instancias) e ImageNet-1k (ILSVRC 2012), con el ViT inicializado a partir de preentrenamiento MAE en ImageNet-1k. No se reportan en la informacion disponible detalles sobre RLHF, DPO ni otras tecnicas de alineacion, al no tratarse de un modelo generativo de lenguaje. La innovacion practica del paquete `fastforks` es la exposicion de un `module()` portable que mapea recortes a mapas de calor, junto con kernels CUDA optimizados que reducen la latencia hasta 27,7 veces frente a la implementacion original en el caso de `vitpose-plus-small`.

## Capacidades

- Estimacion de pose humana 2D top-down con 17 keypoints COCO y puntuaciones de confianza por keypoint.
- Decodificacion subpixel DARK para mayor precision en la localizacion de articulaciones.
- Entrada de una imagen RGB y una caja por persona; salida de `keypoints`, `keypoint_scores`, `boxes` y `scores`.
- Soporte de integracion con `fastforks.detection` para obtener las cajas de persona.
- Backends `portable` y `kernels` (este ultimo con kernels CUDA).
- Modelos de malla corporal (`sam-3d-body-dinov3-h` y `gem-x-body`) para colocar personas en camara mediante `intrinsics=K`.
- Sin capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Analisis deportivo: seguimiento de articulaciones en video 1080x1920 a menos de 10 ms por fotograma con `vitpose-plus-base` y backend `kernels`, adecuado para analisis de tecnica en tiempo real.
- Vigilancia de seguridad industrial: deteccion de posturas de riesgo (caidas, posturas forzadas) integrando el modelo tras un detector de personas; su licencia Apache-2.0 permite uso comercial.
- Rehabilitacion y fisioterapia: cuantificacion de rangos de movimiento articulares en sesiones grabadas, aprovechando los 17 keypoints con confianza y la precision subpixel DARK.
- Animacion y captura de movimiento: extraccion de esqueletos 2D por persona para pipelines de animacion o avatares, con recortes de 256 x 192 que reducen el coste computacional.
- Interaccion hombre-maquina: control gestual o postural en aplicaciones de escritorio, usando `vitpose-plus-small` (3,76 ms por imagen 1080x1920) en GPU de consumo.
- Analisis de imagenes de alta resolucion: el modelo acepta hasta 3000x4000 con un pico de 4,4 a 5,5 GiB en fp16, util para fotografia deportiva o medica de gran formato.
- Reconstruccion 3D aproximada: combinacion con los modelos de malla corporal y parametros intrinsecos de camara para situar personas en el espacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (AP, MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se reportan mediciones de velocidad y memoria en una RTX 5060 Ti de 16 GB con imagen sintetica 1080x1920:

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Peak memoria portable (MiB) | Peak memoria kernels (MiB) |
|---|---|---|---|---|---|
| `vitpose-base` | 139 | 17,4 | 9,18 | 299 / 322 | 256 / 282 |
| `vitpose-base-simple` | 145 | 17,6 | 8,60 | 312 / 342 | 281 / 304 |
| `vitpose-plus-base` | 162 | 17,4 | 9,15 | 299 / 322 | 265 / 304 |
| `vitpose-plus-huge` | 610 | 102 | 55,7 | 1382 / 1424 | 1335 / 1364 |
| `vitpose-plus-large` | 331 | 52,3 | 28,1 | 736 / 762 | 691 / 722 |
| `vitpose-plus-small` | 120 | 7,37 | 3,76 | 172 / 238 | 120 / 158 |

Tiempos de carga y primera llamada (segundos):

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `vitpose-base` | 0,16 | 0,17 | 0,26 | 0,33 | 0,42 | 0,26 |
| `vitpose-base-simple` | 0,15 | 0,16 | 0,17 | 0,17 | 0,49 | 0,38 |
| `vitpose-plus-base` | 0,19 | 0,17 | 0,25 | 0,12 | 0,41 | 0,25 |
| `vitpose-plus-huge` | 0,65 | 1,04 | 0,51 | 0,25 | 0,43 | 0,34 |
| `vitpose-plus-large` | 0,41 | 0,32 | 0,41 | 0,17 | 0,40 | 0,28 |

## Requisitos de hardware

- VRAM estimada en inferencia (fp16, imagen 1080x1920): entre 120 y 282 MiB en `vitpose-plus-small` y `vitpose-base` con backend `kernels`; hasta 1335 MiB en `vitpose-plus-huge`.
- Imagenes de 3000x4000 en fp16: pico de 4,4 GiB (`vitpose-plus-small`) a 5,5 GiB (`vitpose-plus-huge`) en backend portable.
- GPU recomendadas: RTX 5060 Ti 16 GB es la GPU de referencia de las mediciones; cualquier GPU CUDA con al menos 2-6 GB libres es suficiente para las variantes small y base.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs consumer con 8 GB o mas, incluidas RTX 3060, RTX 4060 y RTX 4090.
- Opciones de despliegue: libreria `fastforks` con backends `portable` (PyTorch) y `kernels` (CUDA); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 3,76 ms por imagen 1080x1920 con `vitpose-plus-small` y backend `kernels` (unas 266 imagenes por segundo en esa GPU); 9,18 ms con `vitpose-base`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (AP) de ViTPose en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable con alternativas como HRNet, HRFormer o RTMPose. A nivel de disponibilidad:

| Modelo | Parametros | Contexto/entrada | Licencia | Formato |
|---|---|---|---|---|
| ViTPose (fastforks) | no disponible | imagen H x W >= 32 | Apache-2.0 | safetensors |
| Alternativas (HRNet, HRFormer, RTMPose) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni tiene capacidades linguisticas, de razonamiento o de generacion.
- Enfoque top-down: requiere cajas de persona previas; los errores del detector se propagan a los keypoints.
- No se han publicado metricas de precision (AP) en la informacion disponible; conviene validar el rendimiento en el dominio objetivo antes de produccion.
- El repositorio `fastforks/vitpose` no aloja pesos: depende de la descarga desde `usyd-community` y de la verificacion SHA-256; un fallo de red o de integridad impide la carga.
- La model card indica que el codigo original se registra como paquete de uso de investigacion; aunque la licencia declarada es Apache-2.0, conviene revisar los ficheros `LICENSE` antes de usos distintos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con COCO e ImageNet, es esperable un sesgo hacia las distribuciones de esos datasets.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de keypoints espurios en oclusiones o recortes de baja resolucion.
- Entrada minima de 32 x 32 píxeles rellenada a multiplo de 32; imagenes muy pequenas o recortes degradados reducen la precision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/vitpose
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original: https://github.com/huggingface/transformers (etiqueta `v4.57.1`)
- Pesos `vitpose-base`: https://huggingface.co/usyd-community/vitpose-base
- Pesos `vitpose-base-simple`: https://huggingface.co/usyd-community/vitpose-base-simple
- Pesos `vitpose-plus-base`: https://huggingface.co/usyd-community/vitpose-plus-base
- Pesos `vitpose-plus-huge`: https://huggingface.co/usyd-community/vitpose-plus-huge
- Pesos `vitpose-plus-large`: https://huggingface.co/usyd-community/vitpose-plus-large
- Pesos `vitpose-plus-small`: https://huggingface.co/usyd-community/vitpose-plus-small
- Fichero de hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/vitpose/card.toml
- Evidencia de licencia: https://huggingface.co/usyd-community/vitpose-base-simple
- Paper ViTPose (Xu et al. 2022): no disponible como enlace en la informacion proporcionada

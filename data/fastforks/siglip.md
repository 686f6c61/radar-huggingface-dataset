# fastforks/siglip

## Resumen

SigLIP (fine-tuned) es un clasificador de imágenes derivado de la torre visual SigLIP So400m/14 (Zhai et al., 2023), ajustado sobre ImageNet-1k con una cabeza de attention pooling. El modelo original procede de la familia SigLIP de Google Research, mientras que esta ficha corresponde al paquete de inferencia `fastforks` de kleinicke, que no aloja pesos propios: descarga los pesos del repositorio `timm` del autor y los verifica mediante SHA-256.

El modelo resuelve clasificación de imágenes en 1000 clases de ImageNet-1k, devolviendo logits por clase. Su interés práctico no está en la arquitectura en sí, sino en la infraestructura que lo acompaña: `fastforks` ofrece backends alternativos (`portable` y `kernels`) que reducen el tiempo de inferencia y el pico de memoria frente al código original de `pytorch-image-models`, con comprobación de paridad numérica documentada.

La relevancia actual es doble: por un lado, demuestra un patrón de empaquetado reproducible (model card sin pesos, hashes verificables, benchmarks medidos); por otro, proporciona kernels CUDA propios que aceleran la inferencia de un ViT de 400 millones de parámetros en GPUs de consumo como la RTX 5060 Ti. La entrada es fija a 378x378 píxeles y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (SigLIP So400m/14) con cabeza de attention pooling |
| Parametros totales | So400m (aproximadamente 400 M, segun nomenclatura del checkpoint; cifra exacta no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 378x378) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin interfaz de texto) |
| Licencia | Apache-2.0 (codigo y pesos del autor) |
| Formato de pesos | safetensors (descargados del repo `timm/vit_so400m_patch14_siglip_378.webli_ft_in1k`) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con parches de 14x14 y resolucion de entrada de 378x378, correspondiente a la variante So400m de la familia SigLIP. La torre visual original fue preentrenada por Google con un objetivo de contraste imagen-texto sobre WebLI (datos web de imagenes y texto no publicados) y posteriormente ajustada de forma supervisada sobre ImageNet-1k (ILSVRC 2012) con una cabeza de attention pooling, que sustituye al pooling medio habitual y agrega los tokens con pesos aprendidos.

El paquete `fastforks` no reentrena el modelo: reproduce la inferencia del codigo original de `pytorch-image-models` en el commit `0df212b369a5` y anade dos backends. El backend `portable` implementa el pipeline en PyTorch puro con resize y crop en GPU; el backend `kernels` usa kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`) descargados desde `fastforks/kernels` en el primer uso. La paridad se verifica contra las salidas de referencia: en CPU float32 la diferencia maxima absoluta es menor o igual a 0,002; en GPU float16 la diferencia media es menor o igual a 0,02 y el p99 menor o igual a 0,08 sobre los logits.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k, con salida de logits por clase.
- Extraccion de caracteristicas visuales de alta calidad gracias a la torre SigLIP preentrenada con objetivo contrastivo.
- Inferencia en fp16 y fp32 con paridad numerica documentada frente al codigo original.
- Ejecucion en GPU mediante el backend `portable` (PyTorch) o `kernels` (kernels CUDA propios), con seleccion automatica en `mode="auto"`.
- Compatibilidad con `torch.compile` y exportacion a ONNX y TensorRT (medida en los benchmarks del autor).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de imagenes.
- Capacidades multilingues: no aplica.

## Casos de uso

- Moderacion de contenido visual: clasificar imagenes subidas por usuarios en categorias de ImageNet como paso previo a filtros mas especificos, aprovechando la precision top-1 del 90 % en validacion.
- Etiquetado automatico de catalogos de producto: generar etiquetas de clase para imagenes de inventario y alimentar motores de busqueda o sistemas de recomendacion.
- Preprocesado en pipelines de vision: usar el modelo como extractor de caracteristicas congelado para tareas posteriores de deteccion o segmentacion mediante fine-tuning de cabezas ligeras.
- Control de calidad industrial: clasificar imagenes de linea de produccion en clases predefinidas cuando el dominio se aproxima a las categorias de ImageNet, con inferencia en torno a 13 ms por imagen en una RTX 5060 Ti.
- Prototipado rapido en investigación: comparar el comportamiento de un ViT SigLIP ajustado frente a alternativas con una API de una linea (`classification.load(...)`), sin gestionar pesos manualmente.
- Despliegue en estaciones de trabajo con GPU de consumo: el modelo cabe en 16 GB de VRAM con un pico asignado de 0,9 GiB en fp16, lo que permite ejecutarlo junto a otros procesos en una sola GPU.
- Servicio de clasificacion de baja latencia: con el backend `kernels` y TensorRT se alcanzan 11,4 ms por imagen a 224x224, adecuado para APIs de clasificacion con requisitos de milisegundos.

## Benchmarks y rendimiento

Precision en ImageNet-1k (5000 imagenes aleatorias de validacion, top-1 / top-5 en %):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `vit_so400m_patch14_siglip_378.webli_ft_in1k` | 90,04 / 98,90 | 90,02 / 98,88 | 89,98 / 98,94 | 90,02 / 98,90 | 90,00 / 98,92 |

Tiempo de inferencia y memoria (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Backend | Tiempo (ms) | Pico asignado / reservado (MiB) |
|---|---|---|
| Original fp32 | 76,9 | 2495 / 2564 |
| Original (fp16) | 25,8 | no disponible |
| Portable | 13,1 | 879 / 1708 |
| Kernels | 12,9 | 876 / 926 |
| `torch.compile` | 13,3 | 909 / 944 |
| TensorRT (fp16) | 11,4 | 1701 / 1752 (motor + torch) |

Tiempos de arranque y primera llamada:

| Backend | Carga (s) | Primera llamada (s) |
|---|---|---|
| Original | 7,52 | 0,35 |
| Portable | 7,29 | 0,07 |
| Kernels | 5,82 | 0,09 |

Preparacion: `torch.compile` tarda 14,2 s en la primera llamada en frio; la construccion de ONNX y motor TensorRT tarda 60,7 s.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GiB de pico asignado en fp16 a 378x378 (1,0 GiB reservado); en fp32 el pico sube a unos 2,5 GiB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte para fp16; los benchmarks se midieron en una RTX 5060 Ti de 16 GB (sm_120). Para el backend `kernels` se requiere un kernel precompilado para la arquitectura de la GPU y un driver NVIDIA reciente.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4070, RTX 4090 y RTX 5060 Ti, con margen amplio de VRAM.
- Opciones de despliegue: paquete `fastforks` (`pip install fastforks`), exportacion a ONNX y TensorRT, y `torch.compile`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput: 13,1 ms por imagen con `portable` y 12,9 ms con `kernels` a 224x224; 11,4 ms con TensorRT fp16. A 378x378 el pico de memoria medido es de 0,9 GiB. El throughput exacto en imagenes por segundo no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SigLIP So400m/14 ft ImageNet-1k (este) | ~400 M | 378x378 | 90,04 % (fp32, 5000 imgs) | Apache-2.0 | Pesos en `timm`, inferencia via `fastforks` |
| ViT-L/16 (ImageNet-21k ft) | ~300 M | 384x384 | no disponible en esta informacion | Apache-2.0 (timm) | Pesos en `timm` |
| SigLIP So400m/14 original (Zhai et al.) | ~400 M | 384x384 | no disponible en esta informacion | Apache-2.0 | Pesos en `timm` y Google |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada al modelo de esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card. La inferencia depende de descargar los pesos del repositorio `timm` del autor y verificar su SHA-256.
- El modelo clasifica exclusivamente en las 1000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario sin reentrenamiento de la cabeza.
- La entrada es fija a 378x378 (redimensionado del lado corto y recorte central); no admite resoluciones arbitrarias sin cambios en el pipeline.
- Riesgo de sesgo: los datos de preentrenamiento WebLI no se han publicado y pueden contener sesgos demograficos, geograficos y culturales; ImageNet-1k tambien presenta desequilibrios conocidos entre clases.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero puede asignar clases con alta confianza a imagenes ambiguas o fuera de distribucion.
- La model card califica el paquete como de uso en investigación y recomienda revisar las cadenas de licencia antes de cualquier otro uso, pese a declarar Apache-2.0 para codigo y pesos.
- El backend `kernels` exige un kernel precompilado para la arquitectura de GPU; si no existe, lanza `BackendUnavailableError` y no recurre silenciosamente al backend `portable`.
- Los benchmarks se midieron en una unica GPU (RTX 5060 Ti, sm_120) y con versiones concretas de torch y fastforks; el rendimiento en otro hardware puede diferir.
- La fecha de creacion del repositorio (2026-10-29) es posterior a la de esta ficha; conviene verificar la vigencia de los enlaces y hashes antes de usarlo en produccion.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/siglip
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Pesos del autor (timm): https://huggingface.co/timm/vit_so400m_patch14_siglip_378.webli_ft_in1k
- README con evidencia de licencia: https://huggingface.co/timm/vit_so400m_patch14_siglip_378.webli_ft_in1k/blob/efb07b5711bda4e3eb24630db9879e0832615ad4/README.md
- Codigo original (pytorch-image-models, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha tecnica del modelo en fastforks: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/siglip/card.toml

# fastforks/coatnet

## Resumen

CoAtNet es una familia de redes neuronales para clasificacion de imagenes que combina bloques MBConv (propios de las redes convolucionales) con bloques de atencion tipo transformer que emplean sesgo de posicion relativa. El diseno original procede de Dai et al. (2021) y las variantes aqui descritas son las configuraciones `rw` disponibles en `timm`, reempaquetadas por el proyecto fastforks.

El repositorio `fastforks/coatnet` no contiene pesos: es una model card que referencia los pesos publicados por el autor original en los repositorios `timm` de Hugging Face y verifica su integridad mediante SHA-256. Incluye diez variantes que van desde las versiones `nano` hasta la `rmlp_2_rw_384`, con entrada fija de 224x224 o 384x384 y salida de logits sobre las 1.000 clases de ImageNet-1k.

Su relevancia actual es practica: ofrece una via reproducible para ejecutar clasificadores CoAtNet preentrenados en ImageNet-1k y fine-tuneados en ImageNet-12k con soporte para backend portable y kernels, licencia Apache-2.0 en pesos y codigo, y consumo de memoria inferior a 0,2 GiB en fp16 para la mayoria de variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida MBConv + transformer con sesgo de posicion relativa |
| Parametros totales | No disponible (varia por variante, de `nano` a `rmlp_2`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; inferencia probada en fp16) |
| Idiomas soportados | No disponible (modelo de vision, sin entrada textual) |
| Licencia | Apache-2.0 (codigo y pesos de todos los repositorios referenciados) |
| Formato de pesos | Safetensors (alojados en repositorios `timm` externos, no en este repo) |

## Arquitectura y entrenamiento

CoAtNet organiza la red en dos fases: una pila inicial de bloques MBConv, similares a los de EfficientNet, seguida de bloques transformer con atencion relativa en lugar de sesgo de posicion absoluto. Esta combinacion reduce el coste de atencion sobre mapas de alta resolucion y mantiene la eficiencia de las convoluciones en las capas tempranas. Las variantes `rmlp` anaden un modulo MLP con normalizacion por RMS en lugar del bloque feed-forward estandar.

Las variantes `sw_in1k` y `sw_in12k_ft_in1k` indican el regimen de entrenamiento: preentrenamiento con pesos compartidos (`sw`) sobre ImageNet-1k o ImageNet-12k, en este ultimo caso seguido de fine-tuning en ImageNet-1k. El autor no detalla en la model card el numero de tokens de imagen, el tamaño de los datasets de preentrenamiento ni si se emplearon tecnicas de regularizacion adicionales (mixup, cutmix, label smoothing). La resolucion de entrada es fija: 224x224 en la mayoria de variantes y 384x384 en `coatnet_rmlp_2_rw_384.sw_in12k_ft_in1k`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k con salida de logits.
- Extraccion de caracteristicas visuales intermedias para tareas de transferencia/embeddings.
- Inferencia en backend `portable` (PyTorch puro) y backend `kernels` (biblioteca `fastforks/kernel-libs`).
- Ejecucion en GPU CUDA con PyTorch (fp16 validado en RTX 5060 Ti 16 GB).
- Entrada de una sola imagen RGB con resize y center-crop deterministas segun variante.
- No soporta texto, tool calling, agentes, capacidades multilingues ni salida generativa.

## Casos de uso

- Clasificacion de imagenes en produccion: usar cualquier variante `sw_in1k` para etiquetar imagenes de entrada en una canalizacion de vision por computador con licencia Apache-2.0 y consumo inferior a 0,2 GiB en fp16, lo que facilita el despliegue en servidores modestos.
- Extraccion de embeddings visuales para busqueda y similitud: la salida de capas intermedias alimenta indices vectoriales para buscar imagenes parecidas; la variante `nano` reduce el coste computacional cuando la precision no es critica.
- Fine-tuning especifico de dominio: los pesos de las variantes `rmlp_2_rw_384` (384x384) permiten ajustar modelos de clasificacion de alta resolucion sobre datasets propios con calidad visual fina.
- Filtrado semiautomatico de imagenes en plataformas de contenido: un clasificador de ImageNet-1k sirve como primera capa para detectar categorias obvias (animales, objetos, escenas) antes de un modelo mas especifico.
- Validacion de infraestructura de inferencia: dadas las memorias medidas (0,1-0,2 GiB), estas variantes son utiles como modelos de prueba para verificar la carga de safetensors, validacion SHA-256 y backend `kernels` en nuevos entornos GPU.
- Investigacion comparativa de arquitecturas hibridas: permite reproducir resultados de CoAtNet frente a ConvNeXt o Swin con los mismos pesos publicados en `timm` y verificar la integridad mediante los hashes proporcionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye precision de validacion en ImageNet-1k, accuracy top-1/top-5 ni latencias comparativas.

## Requisitos de hardware

- VRAM estimada: dicha por la model card en fp16 sobre RTX 5060 Ti 16 GB: 0,1 GiB de pico asignado para `coatnet_0_rw_224`, `coatnet_nano_rw_224`, `coatnet_rmlp_1_rw`, `coatnet_rmlp_1_rw2` y `coatnet_rmlp_nano_rw`; 0,2 GiB para `coatnet_1_rw_224`, `coatnet_2_rw_224` y `coatnet_rmlp_2_rw_224`.
- GPU recomendadas: cualquier GPU CUDA con al menos 1-2 GiB libres es suficiente para estas variantes en fp16.
- Cabe en GPU de consumo: si, en cualquier GPU con CUDA y 2 GiB o mas; la model card cita pruebas en RTX 5060 Ti 16 GB.
- Opciones de despliegue: PyTorch con el paquete `fastforks` (backends `portable` y `kernels`); tambien disponible el codigo original en `huggingface/pytorch-image-models` (commit `0df212b369a5`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoAtNet (fastforks/timm) | No disponible por variante | 224x224 o 384x384 | Clasificacion ImageNet-1k | Apache-2.0 | Pesos en `timm/*` referenciados |
| ConvNeXt (timm) | No disponible | 224x224 | Clasificacion ImageNet-1k | Apache-2.0 | Disponible en timm |
| Swin Transformer (timm) | No disponible | 224x224 | Clasificacion ImageNet-1k | MIT/Apache-2.0 segun variante | Disponible en timm |
| EfficientNetV2 (timm) | No disponible | 224x224-480x480 | Clasificacion ImageNet-1k | Apache-2.0 | Disponible en timm |

No se dispone de datos de parametros exactos ni de comparativa numerica de precision/latencia en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta marcada como "Tier: experimental"; no se garantiza estabilidad de API ni resultados en produccion.
- Los pesos no estan alojados en este repositorio: su descarga depende de enlaces externos a `huggingface.co/timm/*` con revisión SHA-256. Cualquier cambio en esos repositorios rompe la verificacion.
- La entrada es fija (resize+center-crop a 224x224 o 384x384), lo que puede degradar la precision en imagenes con objetos pequeños o relaciones de aspecto inusuales.
- Entrenado exclusivamente en ImageNet (1k o 12k); posible sesgo hacia clases y distribuciones de ese dataset.
- No disponible informacion sobre sesgos demograficos, robustez frente a adversariales ni calibracion de la confianza.
- Licencia Apache-2.0 confirmada en todos los repositorios de pesos referenciados, incluida la model card original con uso comercial permitido; sin embargo la model card pide consultar las cadenas de licencia originales por si hay restricciones adicionales del paquete de investigacion.
- La cadena de suministro (`kernels` backend) requiere la biblioteca `fastforks/kernel-libs`; sin ella solo se dispone del backend `portable`.

## Enlaces

- Repositorio del modelo: https://huggingface.co/fastforks/coatnet
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernel libs: https://huggingface.co/fastforks/kernel-libs
- Codigo original (timm, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/coatnet/card.toml
- Repositorios de pesos del autor:
  - https://huggingface.co/timm/coatnet_0_rw_224.sw_in1k
  - https://huggingface.co/timm/coatnet_1_rw_224.sw_in1k
  - https://huggingface.co/timm/coatnet_2_rw_224.sw_in12k_ft_in1k
  - https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k
  - https://huggingface.co/timm/coatnet_rmlp_1_rw2_224.sw_in12k_ft_in1k
  - https://huggingface.co/timm/coatnet_rmlp_1_rw_224.sw_in1k
  - https://huggingface.co/timm/coatnet_rmlp_2_rw_224.sw_in12k_ft_in1k
  - https://huggingface.co/timm/coatnet_rmlp_2_rw_224.sw_in1k
  - https://huggingface.co/timm/coatnet_rmlp_2_rw_384.sw_in12k_ft_in1k
  - https://huggingface.co/timm/coatnet_rmlp_nano_rw_224.sw_in1k
- Evidencia de licencia: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k/blob/89fb9ccadc876a973c6ff954b089eb6723174c7a/README.md

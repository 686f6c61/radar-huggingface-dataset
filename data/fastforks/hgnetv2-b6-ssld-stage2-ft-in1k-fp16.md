# fastforks/hgnetv2-b6-ssld-stage2-ft-in1k-fp16

## Resumen

`fastforks/hgnetv2-b6-ssld-stage2-ft-in1k-fp16` es una conversion optimizada del checkpoint `timm/hgnetv2_b6.ssld_stage2_ft_in1k`, un clasificador de imagenes basado en la arquitectura HGNetV2 (la misma familia usada como backbone en los detectores RT-DETR de Baidu). El modelo original fue entrenado por PaddlePaddle/PaddleClas con el esquema SSLD (Semi-Supervised Learning Distillation) sobre ImageNet-1k, y este derivado lo publica el proyecto fastforks, no los autores originales.

La aportacion concreta de este repositorio es doble: por un lado, se han plegado (fold) las 174 capas BatchNorm del modelo dentro de las convoluciones o capas lineales precedentes, eliminando esos tensores del fichero; por otro, se ha convertido a float16 la mayoria de los tensores flotantes (176 de 351). El resultado pasa de 301,8 MB a 150,6 MB, es decir, una reduccion de aproximadamente el 50 % del peso en disco, sin reentrenamiento.

Es relevante para quien despliegue clasificacion de imagenes en produccion con restricciones de VRAM o de ancho de banda: permite cargar el modelo en CUDA en fp16 con verificacion de equivalencia byte a byte frente al original en float32. No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imagenes ImageNet-1k con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (CNN tipo backbone de RT-DETR), con BatchNorm plegada en convoluciones/lineales |
| Parametros totales | no disponible (el fichero pesa 150,6 MB en fp16; el original 301,8 MB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | float16 (176 de 351 tensores flotantes); el resto se mantiene en float32; no se publican GGUF ni int8 |
| Idiomas soportados | no aplica (clasificacion de imagenes con etiquetas ImageNet-1k en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`hgnetv2-b6-ssld-stage2-ft-in1k-fp16.safetensors`, 150.581.744 bytes) |

## Arquitectura y entrenamiento

El modelo base es un HGNetV2 de variante B6, una red convolucional disenada por Baidu como backbone eficiente para tareas de vision (deteccion de objetos en RT-DETR y clasificacion en PaddleClas). El checkpoint `ssld_stage2_ft_in1k` corresponde al segundo estadio del pipeline SSLD (Semi-Supervised Learning Distillation) seguido de un fine-tuning supervisado sobre ImageNet-1k. No se dispone en la informacion proporcionada del numero exacto de parametros, del volumen de tokens/imagenes de entrenamiento ni de la composicion del dataset mas alla de ImageNet-1k.

La innovacion tecnica de este repositorio derivado no esta en el entrenamiento (no hay reentrenamiento) sino en la optimizacion de despliegue. Se aplica un plegado de BatchNorm en float32 con la formula `w' = w * gamma / sqrt(var + eps)`, `b' = (b - mean) * gamma / sqrt(var + eps) + beta` sobre 174 capas, dejando fuera del fichero los tensores de normalizacion y registrandolos en la metadata `fastforks_folded_bn`. Posteriormente se convierte a float16 cada valor mediante redondeo, manteniendo en float32 las estadisticas de normalizacion, embeddings de posicion/token, tensores 0-d y 1-d, y cualquier matriz que fp16 alteraria de forma perceptible (|x| > 65504 o error relativo > 1e-3). Los nombres de claves, las formas y los tensores enteros no cambian.

La verificacion publicada compara la salida del fichero convertido con la del original en float32 sobre una RTX 5060 Ti con torch 2.14.1+cu130: los logits son identicos entre ambos ficheros, con error medio/maximo de 0,001601/0,006807 en modo portable y 0,002007/0,009058 en modo kernels, dentro de los limites del test golden (0,008/0,033). El proceso es determinista.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales (backbone convolucional reutilizable para deteccion, segmentacion o tareas downstream mediante fine-tuning).
- Inferencia en float16 sobre CUDA con equivalencia funcional verificada respecto al original en float32.
- Carga directa como `state_dict` de safetensors (con sustitucion de las BatchNorm plegadas por `torch.nn.Identity()` si no se usa fastforks).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.

## Casos de uso

- Clasificacion de imagenes en produccion con VRAM limitada: al ocupar 150,6 MB en fp16, cabe en GPUs de gama baja y en entornos con presupuesto de memoria ajustado, manteniendo la precision del checkpoint original segun la verificacion publicada.
- Etiquetado automatico de catalogos de producto: clasificar imagenes de e-commerce en categorias ImageNet o en clases derivadas tras un fine-tuning ligero, con inferencia por lotes en CUDA.
- Preprocesado en pipelines de vision por computador: usar el backbone HGNetV2 B6 como extractor de caracteristicas congelado para alimentar clasificadores ligeros o sistemas de recuperacion por similitud visual.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes entrantes para descartar categorias no deseadas antes de un modelo mas costoso, aprovechando el bajo coste de memoria.
- Prototipado e investigacion en entornos con una sola GPU consumer: la reduccion a la mitad del peso en disco y en VRAM facilita experimentos reproducibles en tarjetas como RTX 4090 o RTX 5060 Ti sin necesidad de infraestructura de datacenter.
- Despliegue en el borde (edge) con CUDA: en dispositivos con GPU integrada o Jetson, el tamano de 150 MB y el formato fp16 reducen el ancho de banda de memoria y el tiempo de carga del modelo.
- Benchmarking de pipelines de cuantizacion: servir como referencia para validar herramientas de plegado de BatchNorm y conversion fp16, dado que el repositorio documenta el proceso y las comprobaciones de equivalencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta las metricas de verificacion de la conversion (error de logits frente al original en float32), no metricas de precision sobre ImageNet-1k (top-1, top-5) ni latencia o throughput.

| Modo | Error medio / maximo (este fichero) | Error medio / maximo (original) | Salida vs original | Resultado |
|---|---|---|---|---|
| portable | 0,001601 / 0,006807 (limite 0,008 / 0,033) | 0,001601 / 0,006807 (limite 0,008 / 0,033) | identica | PASS |
| kernels | 0,002007 / 0,009058 (limite 0,008 / 0,033) | 0,002007 / 0,009058 (limite 0,008 / 0,033) | identica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,15 GB solo para los pesos en fp16; con activaciones y batch pequeno, cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU CUDA con soporte fp16, incluidas RTX 4090, RTX 5060 Ti (usada en la verificacion), A100 y H100; el modelo no requiere memoria de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con CUDA y soporte fp16.
- Opciones de despliegue: el repositorio esta pensado para la libreria fastforks; sin ella, se puede cargar como safetensors estandar con `load_state_dict` sustituyendo previamente las BatchNorm plegadas por `torch.nn.Identity()`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/hgnetv2-b6-ssld-stage2-ft-in1k-fp16 | no disponible (150,6 MB en fp16) | Clasificacion ImageNet-1k | safetensors fp16 | Apache-2.0 | Hugging Face |
| timm/hgnetv2_b6.ssld_stage2_ft_in1k (original) | no disponible (301,8 MB en fp32) | Clasificacion ImageNet-1k | safetensors fp32 | Apache-2.0 | Hugging Face |
| Otros backbones HGNetV2 de timm (p. ej. b2) | no disponible | Clasificacion ImageNet-1k | safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento (top-1/top-5) para comparar la precision frente a alternativas como ResNet, EfficientNet o ConvNeXt en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imagenes, no un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- Las etiquetas de salida son las 1.000 clases de ImageNet-1k en ingles; para dominios especificos requiere fine-tuning.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en imagenes fuera de la distribucion de ImageNet.
- La conversion a fp16 puede introducir pequenas diferencias numericas en escenarios no cubiertos por la verificacion publicada; el autor limita la equivalencia byte a byte a la configuracion probada (RTX 5060 Ti, torch 2.14.1+cu130, modos portable y kernels).
- Sin fastforks, es obligatorio sustituir las BatchNorm plegadas por `torch.nn.Identity()` antes de `load_state_dict`; una BatchNorm inicializada por defecto no equivale a la identidad.
- El repositorio no esta afiliado a los autores originales; la licencia Apache-2.0 se hereda del checkpoint de timm y el copyright permanece en los autores.
- No se documentan sesgos especificos, pero al derivar de ImageNet-1k hereda los sesgos de dicho dataset (representacion desigual de clases y geografias).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/hgnetv2-b6-ssld-stage2-ft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/hgnetv2_b6.ssld_stage2_ft_in1k/tree/d394602b2adabf26b3067ca070478686684e898f
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Licencia upstream (PaddleClas): https://github.com/PaddlePaddle/PaddleClas/blob/HEAD/LICENSE
- Referencia de licencia en timm: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k

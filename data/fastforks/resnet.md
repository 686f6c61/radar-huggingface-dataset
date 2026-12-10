# fastforks/resnet

## Resumen

fastforks/resnet es un contenedor de model card para las variantes ResNet de torchvision (ResNet-18, ResNet-50 y ResNet-152), publicadas por el proyecto fastforks, una libreria de inferencia alternativa que reimplementa modelos de vision con kernels propios y un backend portable. El repositorio no aloja pesos: actua como indice que enlaza a los checkpoints originales de PyTorch y verifica su integridad mediante SHA-256. El modelo resuelve clasificacion de imagenes sobre ImageNet-1k (1.000 clases) a partir de una unica imagen RGB de 224x224 pixeles.

La relevancia de esta ficha no reside en la arquitectura ResNet en si, ampliamente conocida desde 2015, sino en la propuesta de fastforks: ofrecer una via de ejecucion optimizada (backend `kernels`) que acelera la inferencia entre 4x y 6,9x respecto al codigo original de torchvision en fp16, con reduccion de memoria pico. Esto convierte a estos checkpoints en candidatos utiles para pipelines de clasificacion de alta frecuencia donde el coste por imagen es critico.

Las tres variantes cubren un rango de capacidad que va desde 11,7 millones de parametros (ResNet-18) hasta 60,2 millones (ResNet-152), con precisiones top-1 en ImageNet-1k de 70,8%, 82,0% y 82,9% respectivamente. La licencia del codigo es BSD-3-Clause; la de los pesos se asume equivalente segun la model card, aunque el autor no la declara de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet (bloques residuales basicos y bottleneck) |
| Parametros totales | ResNet-18: 11,7 M; ResNet-50: 25,6 M; ResNet-152: 60,2 M (valores estandar de la arquitectura; no desglosados en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224x224) |
| Tipos de cuantizacion | no disponible (la model card solo reporta ejecucion en fp16 y fp32) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Codigo BSD-3-Clause; pesos con licencia "other" segun metadatos, asumida BSD-3-Clause en la model card |
| Formato de pesos | `.pth` (checkpoints PyTorch originales, no alojados en el repo) |

Variantes incluidas:

| Variante | Checkpoint | SHA-256 (12 hex) | Entrada |
|---|---|---|---|
| `resnet18.tv_in1k@1` | resnet18-f37072fd.pth | `f37072fd47e8` | 224x224 (resize lado corto 256 + center crop) |
| `resnet50.tv2_in1k@1` | resnet50-11ad3fa6.pth | `11ad3fa62ca7` | 224x224 (resize lado corto 232 + center crop) |
| `resnet152.tv2_in1k@1` | resnet152-f82ba261.pth | `f82ba2614b9f` | 224x224 (resize lado corto 232 + center crop) |

## Arquitectura y entrenamiento

Las tres variantes son ResNet clasicas descritas en He et al. (2015): redes convolucionales con conexiones residuales, normalizacion por lotes y pooling global promedio antes de la capa fully connected de 1.000 salidas. ResNet-18 emplea bloques residuales basicos (dos convoluciones 3x3 por bloque); ResNet-50 y ResNet-152 emplean bloques bottleneck (1x1, 3x3, 1x1). La unica diferencia de preprocesado entre variantes es el lado corto del resize: 256 para ResNet-18 y 232 para las variantes `tv2`.

El entrenamiento se realizo sobre ImageNet-1k (ILSVRC 2012), segun declara la model card. No se especifican en la informacion disponible el numero de tokens equivalentes, la composicion exacta del dataset, ni si hubo tecnicas de ajuste fino adicionales (RLHF, DPO u otras) mas alla del entrenamiento supervisado estandar de clasificacion. Las variantes `tv2` corresponden a los pesos de la segunda generacion de recetas de entrenamiento de torchvision, que tipicamente incorporan mejoras de augmentation y regularizacion, aunque la model card no detalla la receta concreta.

La innovacion tecnica destacable no esta en el modelo sino en el runtime: fastforks ofrece dos backends (`portable` y `kernels`) que reimplementan el forward pass. El backend `kernels` usa kernels propios y logra reducciones de latencia de 4,0x a 6,9x frente al codigo original en fp16, con memoria pico inferior. Tambien se documenta compatibilidad con `torch.compile` y TensorRT.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k, con salida de logits por clase.
- Entrada de una unica imagen RGB redimensionada y recortada a 224x224.
- Ejecucion en dos backends: `portable` (compatible con hardware estandar) y `kernels` (optimizado, probado en sm_120).
- Soporte de precision fp16 y fp32; el backend `portable` cae a fp32 cuando fp16 no es soportado o no es finito.
- Compatibilidad con `torch.compile` y exportacion a ONNX + TensorRT.
- Verificacion de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso, vision-lenguaje, audio ni capacidades multilingues: es un clasificador de imagenes puro.

## Casos de uso

- Moderacion de contenido visual a gran escala: el modelo puede clasificar imagenes entrantes en categorias de ImageNet como paso previo a filtros mas especificos; el backend `kernels` permite procesar lotes a 0,47 ms por imagen (ResNet-18) en una RTX 5060 Ti, lo que habilita throughput de miles de imagenes por segundo por GPU.
- Etiquetado automatico de catalogos de producto: ResNet-50 o ResNet-152 con 82% top-1 permiten preetiquetar imagenes de e-commerce en categorias genericas antes de la revision humana, reduciendo coste de anotacion.
- Preprocesado en pipelines de vision por computador: usar los logits como features o como filtro de calidad (por ejemplo, descartar imagenes que no correspondan a la clase esperada) antes de un modelo mayor.
- Deteccion de imagenes fuera de dominio en produccion: comparar la distribucion de logits contra umbrales calibrados para marcar entradas anomalas antes de enviarlas a un modelo especifico.
- Clasificacion en dispositivos con GPU de consumo: ResNet-18 ocupa 0,1 GiB de memoria pico en fp16, por lo que cabe en GPUs de gama media y en entornos embebidos con CUDA.
- Benchmarking de infraestructura: las tablas de latencia y memoria de la model card permiten usar estas variantes como carga de referencia para medir el rendimiento de nuevos runtimes o GPUs.
- Servicio de inferencia de baja latencia: con TensorRT, ResNet-18 alcanza 0,220 ms por imagen, adecuado para aplicaciones interactivas o de video en tiempo real.

## Benchmarks y rendimiento

Precision en ImageNet-1k (top-1 / top-5, %), medida por fastforks:

| Variante | Dataset / protocolo | Original fp32 | Portable fp16 | Kernels |
|---|---|---|---|---|
| `resnet18.tv_in1k` | val, 5.000 imagenes aleatorias | 70,80 / 89,18 | 70,82 / 89,12 | 70,74 / 89,10 |
| `resnet50.tv2_in1k` | val, 5.000 imagenes aleatorias | 82,02 / 95,32 | 81,94 / 95,30 | 81,96 / 95,34 |
| `resnet50.tv2_in1k` | val, 1 imagen por clase (1.000) | no disponible | 80,20 / 96,40 | 80,20 / 96,40 |
| `resnet152.tv2_in1k` | val, 5.000 imagenes aleatorias | 82,90 / 96,22 | 82,90 / 96,24 | 82,90 / 96,24 |

Latencia (ms) y memoria pico (MiB, asignada / reservada) en RTX 5060 Ti 16 GB, entrada 224x224:

| Variante | Original fp32 | Original fp16 | Portable | Kernels | Aceleracion kernels vs original |
|---|---|---|---|---|---|
| `resnet18.tv_in1k` | 1,91 | 2,44 | 1,44 | 0,472 | 4,0x |
| `resnet50.tv2_in1k` | 4,74 | 5,84 | 3,15 | 0,826 | 5,7x |
| `resnet152.tv2_in1k` | 12,8 | 16,3 | 8,51 | 1,85 | 6,9x |

Memoria pico (MiB) con backend `kernels`: 58 / 110 (ResNet-18), 116 / 162 (ResNet-50), 152 / 224 (ResNet-152). Con `torch.compile`: 1,04 ms (ResNet-18), 2,10 ms (ResNet-50), 4,55 ms (ResNet-152). Con TensorRT fp16: 0,220 ms, 0,466 ms y 1,09 ms respectivamente.

## Requisitos de hardware

- VRAM estimada: 0,1 GiB pico para ResNet-18 y ResNet-50, 0,2 GiB para ResNet-152 (backend portable, fp16, entrada 224x224). Con backend `kernels` la reserva sube ligeramente (110-224 MiB) pero la asignacion real es similar.
- GPU probadas: NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120), con torch 2.x. No se documentan pruebas en A100, H100 ni otras GPU en la informacion disponible.
- Cabe holgadamente en cualquier GPU de consumo con CUDA: incluso una GTX 1650 o RTX 3050 de 4 GB puede ejecutar las tres variantes.
- Opciones de despliegue: libreria fastforks (backends `portable` y `kernels`), PyTorch nativo via torchvision, `torch.compile`, ONNX Runtime y TensorRT. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia: 0,47-1,85 ms por imagen con `kernels`; 0,22-1,09 ms con TensorRT fp16. El coste de compilacion es de 4,3-8,8 s (torch.compile) y 14-24 s (ONNX + engine de TensorRT).
- Arranque: carga de pesos entre 0,16 s y 2,34 s segun variante y backend.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks ResNet-18 | 11,7 M | 224x224 | 70,8% | BSD-3-Clause (asumida) | Hugging Face (card) + PyTorch |
| fastforks ResNet-50 | 25,6 M | 224x224 | 82,0% | BSD-3-Clause (asumida) | Hugging Face (card) + PyTorch |
| fastforks ResNet-152 | 60,2 M | 224x224 | 82,9% | BSD-3-Clause (asumida) | Hugging Face (card) + PyTorch |
| EfficientNet-B0 (referencia) | 5,3 M | 224x224 | ~77,7% | Apache-2.0 (torchvision) | torchvision |
| ConvNeXt-T (referencia) | 28,6 M | 224x224 | ~82,1% | BSD-3-Clause (torchvision) | torchvision |

Los datos de EfficientNet-B0 y ConvNeXt-T son valores de referencia de la literatura y de torchvision; no proceden de la model card de fastforks y no se han verificado en el mismo protocolo. La ventaja competitiva de fastforks no es la precision sino el runtime: frente a la implementacion estandar de torchvision, el backend `kernels` reduce la latencia de 4x a 6,9x con la misma precision (diferencias de menos de 0,1 puntos en top-1).

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no detecta objetos, no segmenta, no genera texto ni responde a prompts.
- Entrada fija de 224x224: imagenes de otra resolucion se redimensionan y recortan, lo que puede perder detalle en objetos pequenos.
- Riesgo de sesgo: ImageNet-1k tiene desequilibrios conocidos de clase, geografia y demografia; las predicciones pueden ser menos fiables en categorias poco representadas.
- Riesgo de alucinacion en sentido estricto no aplica, pero el modelo siempre devuelve una distribucion sobre 1.000 clases, incluso ante imagenes fuera de dominio; es necesario calibrar umbrales de confianza.
- La licencia de los pesos no esta declarada de forma explicita por el autor; la model card asume BSD-3-Clause a partir de la licencia del codigo. Conviene verificar antes de uso comercial.
- El repositorio no contiene pesos: la descarga depende de los enlaces de download.pytorch.org y de la verificacion SHA-256. Un cambio en esos enlaces rompe la reproducibilidad.
- Los benchmarks se han medido unicamente en una RTX 5060 Ti (sm_120) con torch 2.x; el rendimiento en otras GPU o versiones de CUDA puede diferir.
- El backend `kernels` esta marcado como "stable" pero es especifico de fastforks; no hay garantia de soporte a largo plazo ni de compatibilidad con otras librerias.
- No hay informacion sobre cuantizacion (int8, int4) ni sobre despliegue en CPU; el foco de la model card es GPU con CUDA.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/resnet
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Definicion de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/resnet/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Codigo original (torchvision, commit 1f1a920d): https://github.com/pytorch/vision
- Licencia de torchvision: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Pesos ResNet-18: https://download.pytorch.org/models/resnet18-f37072fd.pth
- Pesos ResNet-50: https://download.pytorch.org/models/resnet50-11ad3fa6.pth
- Pesos ResNet-152: https://download.pytorch.org/models/resnet152-f82ba261.pth

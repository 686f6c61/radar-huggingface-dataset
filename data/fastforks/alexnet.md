# fastforks/alexnet

## Resumen

AlexNet es una red neuronal convolucional presentada por Alex Krizhevsky, Ilya Sutskever y Geoffrey Hinton en 2012, considerada el punto de inflexion que popularizo el deep learning en vision por computador al ganar el desafio ILSVRC de ese ano con una ventaja notable sobre los metodos clasicos. El repositorio `fastforks/alexnet` no contiene pesos propios: es una model card que documenta como el paquete `fastforks` descarga los pesos originales de PyTorch Vision, verifica su integridad mediante SHA-256 y los ejecuta con distintos backends (portable, kernels CUDA propios, torch.compile y TensorRT).

La arquitectura es la clasica de cinco capas convolucionales seguidas de tres capas totalmente conectadas, entrenada sobre ImageNet-1k (ILSVRC 2012) con entradas fijas de 224x224 pixeles y salida de logits sobre las 1000 clases de ImageNet. Su relevancia actual no esta en el rendimiento bruto, muy superado por las arquitecturas modernas, sino en servir como referencia historica y como banco de pruebas reproducible para comparar precision numerica, latencia y consumo de memoria entre implementaciones.

El valor practico del repositorio reside en las mediciones publicadas: tiempos de inferencia, memoria pico y paridad numerica frente al codigo original, todo ello sobre una GPU consumer (RTX 5060 Ti de 16 GB). Esto lo convierte en una ficha util para quien necesite validar pipelines de clasificacion de imagenes o comparar backends de inferencia en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (AlexNet: 5 convoluciones + 3 capas totalmente conectadas) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 224x224) |
| Tipos de cuantizacion | fp32 (original), fp16 (portable y kernels); TensorRT fp16 |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Codigo BSD-3-Clause; pesos sin licencia separada declarada por los autores (la card asume BSD-3-Clause) |
| Formato de pesos | `.pth` (PyTorch, `alexnet-owt-7be5be79.pth`), descargado desde download.pytorch.org |

## Arquitectura y entrenamiento

AlexNet sigue el esquema convolucional clasico: cinco capas de convolucion con activaciones ReLU, max pooling y normalizacion por respuesta local en las primeras capas, seguidas de tres capas densas con dropout. La entrada es una imagen RGB redimensionada con lado corto 256 y recorte central a 224x224. La salida son logits sobre las 1000 clases de ImageNet-1k.

El entrenamiento original se realizo sobre el conjunto de entrenamiento de ImageNet-1k (ILSVRC 2012), con aumentos de datos y tecnicas de regularizacion como dropout. No se documenta en esta card el numero exacto de tokens ni detalles adicionales de composicion del dataset, ni si hubo fases de ajuste fino con RLHF (no aplicable en clasificacion de imagenes). La innovacion tecnica destacable en este repositorio no esta en el modelo sino en la infraestructura: backends `portable` y `kernels` (kernels CUDA propios: `cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`), verificacion de integridad por SHA-256 y comprobacion de paridad numerica frente al codigo original fijado en el commit `1f1a920d685d`.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k a partir de una unica imagen RGB.
- Salida de logits crudos, lo que permite aplicar cualquier postprocesado (softmax, top-k, umbrales).
- Ejecucion en CPU (float32) y GPU (float16 por defecto en los backends portable y kernels).
- Backend `portable` compatible con PyTorch estandar y `torch.compile`.
- Backend `kernels` con kernels CUDA propios, con seleccion automatica mediante `mode="auto"` segun las mediciones registradas.
- Soporte de exportacion a ONNX y construccion de motores TensorRT (fp16) documentado en las mediciones.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es un clasificador de imagenes puro.

## Casos de uso

- Etiquetado automatico de imagenes en pipelines de datos: el modelo devuelve logits sobre ImageNet-1k que permiten generar etiquetas top-k para catalogos, datasets de entrenamiento o sistemas de busqueda visual, con la ventaja de que la inferencia en fp16 cabe holgadamente en GPUs consumer.
- Referencia de paridad numerica en migraciones de framework: al publicarse la diferencia maxima frente al codigo original (max |diff| <= 0.002 en CPU fp32; media <= 0.02 y p99 <= 0.08 en GPU fp16), sirve como test de regresion al portar modelos a nuevos backends o versiones de PyTorch.
- Benchmark de infraestructura de inferencia: con tiempos medidos de 0.970 ms (portable), 0.604 ms (kernels) y 0.401 ms (TensorRT fp16) sobre RTX 5060 Ti, es util para comparar latencias y memoria pico entre backends antes de escalar a modelos mayores.
- Prototipado rapido de clasificadores: al cargarse con `classification.load("alexnet.tv_in1k")` y devolver `result.top(5)` directamente, permite validar en minutos una idea de clasificacion antes de invertir en arquitecturas mas costosas.
- Educacion y docencia: es un ejemplo canonico de CNN para explicar convoluciones, pooling y capas densas, con la ventaja de que el repositorio documenta el origen de los pesos y su verificacion criptografica.
- Despliegue en entornos con GPU de gama media: el consumo pico registrado (151 MiB asignados en portable, 184 MiB en kernels) permite ejecutar el modelo junto a otros servicios en una sola GPU de 16 GB sin competir por memoria.
- Validacion de pipelines ONNX/TensorRT: la card documenta el coste de preparacion (4.33 s de compilacion, 13.4 s de construccion de motor ONNX + TensorRT) y la memoria del motor (278 MiB), lo que ayuda a dimensionar entornos de despliegue.

## Benchmarks y rendimiento

Precision sobre ImageNet-1k val (5000 imagenes aleatorias), top-1 / top-5 en porcentaje:

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `alexnet.tv_in1k` | 57.72 / 80.54 | 57.66 / 80.54 | 57.80 / 80.50 | 57.72 / 80.54 | 57.82 / 80.42 |

Latencia de inferencia (ms) y memoria pico (MiB asignada / reservada), entrada 224x224, RTX 5060 Ti 16 GB:

| Modelo | Original fp32 | Original | Portable | Kernels | Aceleracion kernels vs original | Aceleracion kernels vs portable |
|---|---|---|---|---|---|---|
| `alexnet.tv_in1k` | 1.17 ms | 1.82 ms | 0.970 ms | 0.604 ms | 1.9x | 1.6x |

Arranque y primera llamada (segundos):

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `alexnet.tv_in1k` | 2.51 | 1.30 | 1.40 | 0.81 | 0.02 | 0.06 |

torch.compile y TensorRT (entrada 224x224):

| Modelo | Portable | Compile | TensorRT fp16 | Kernels | Compilacion (primera llamada en frio) | Construccion ONNX + motor |
|---|---|---|---|---|---|---|
| `alexnet.tv_in1k` | 0.970 ms | 0.824 ms | 0.401 ms | 0.604 ms | 4.33 s | 13.4 s |

Memoria pico (MiB asignada / reservada): portable 151 / 224; compile 183 / 204; kernels 184 / 228; TensorRT (motor + torch) 278 / 312.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 151 MiB asignados en backend portable fp16 y 184 MiB en kernels; el motor TensorRT ocupa unos 278 MiB junto con torch.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA reciente; las mediciones se realizaron sobre una RTX 5060 Ti de 16 GB (sm_120). El backend `kernels` requiere un kernel precompilado para la arquitectura de la GPU, descargado desde `fastforks/kernels`; si no existe, lanza `BackendUnavailableError` sin fallback silencioso.
- Cabe en cualquier GPU consumer moderna (incluso con 4-8 GB de VRAM) y en CPU en float32.
- Opciones de despliegue: paquete `fastforks` (backends portable y kernels), PyTorch estandar, `torch.compile`, exportacion ONNX y TensorRT fp16. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagenes).
- Latencia y throughput: 0.604 ms por imagen con kernels, 0.970 ms con portable y 0.401 ms con TensorRT fp16 en RTX 5060 Ti; el coste de arranque es de 1.30-1.40 s de carga y entre 0.02 y 0.06 s de primera llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlexNet (este repositorio) | no disponible en la card | 224x224 fija | 57.72 % (original fp32, 5000 imagenes) | Codigo BSD-3-Clause; pesos sin licencia separada declarada | Pesos en download.pytorch.org, card en Hugging Face |
| VGG16 | no disponible en la informacion proporcionada | 224x224 | no disponible | BSD-3-Clause (PyTorch Vision) | Pesos en download.pytorch.org |
| ResNet-50 | no disponible en la informacion proporcionada | 224x224 | no disponible | BSD-3-Clause (PyTorch Vision) | Pesos en download.pytorch.org |

No se dispone en la informacion proporcionada de datos de benchmarks de los modelos alternativos para una comparacion cuantitativa rigurosa; las cifras de AlexNet corresponden a la evaluacion sobre 5000 imagenes aleatorias de ImageNet-1k val y no son directamente comparables con las cifras oficiales de la validacion completa.

## Limitaciones y advertencias

- Precision limitada: el top-1 del 57.72 % sobre 5000 imagenes esta muy por debajo de arquitecturas modernas; no es adecuado para produccion que requiera alta exactitud.
- Entrada fija de 224x224 con redimensionado y recorte central; no admite resoluciones arbitrarias ni multiples imagenes por llamada.
- Solo clasifica las 1000 clases de ImageNet-1k; no detecta objetos, no segmenta y no genera texto.
- Sesgos conocidos: los sesgos del dataset ImageNet-1k (representacion desigual de categorias, etiquetas ruidosas) se heredan directamente; no se documenta ningun analisis de sesgo en la card.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- Licencia: el codigo es BSD-3-Clause, pero los autores no declaran una licencia separada para los pesos; la card asume BSD-3-Clause a partir del codigo. Conviene verificar antes de uso comercial.
- El backend `kernels` depende de kernels precompilados para la arquitectura de GPU concreta y de un driver NVIDIA reciente; si no hay kernel disponible, falla explicitamente.
- El repositorio no aloja pesos: requiere descarga desde download.pytorch.org y verificacion SHA-256, lo que anade una dependencia de red en el primer uso.
- No se documentan idiomas ni capacidades multilingues porque el modelo no procesa texto.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/alexnet
- Repositorio del codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend kernels: https://huggingface.co/fastforks/kernels
- Pesos originales: https://download.pytorch.org/models/alexnet-owt-7be5be79.pth
- Codigo original (PyTorch Vision, commit 1f1a920d685d): https://github.com/pytorch/vision
- Licencia de PyTorch Vision: https://github.com/pytorch/vision/blob/1f1a920d685d46dfbe187934b785b7ecb7a182f2/LICENSE
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/alexnet/card.toml

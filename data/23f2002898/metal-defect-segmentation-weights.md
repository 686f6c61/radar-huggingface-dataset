# 23F2002898/metal-defect-segmentation-weights

## Resumen

El repositorio `23F2002898/metal-defect-segmentation-weights` contiene los pesos entrenados de tres modelos UNet que forman el ensemble final del proyecto BSDA2001P (IIT Madras BS) presentado a la competicion de Kaggle "SurfaceGuard AI: Industrial Surface Anomaly Segmentation". No es un modelo de lenguaje ni un modelo fundacional: es un conjunto de pesos de segmentacion de imagenes orientado a un dominio muy concreto, la deteccion de defectos en superficies metalicas.

Cada uno de los tres modelos recibe una imagen RGB de 128 × 800 pixeles de una superficie de acero y predice cuatro mascaras binarias independientes (`defect_a`, `defect_b`, `defect_c`, `defect_d`). Los encoders son EfficientNet-B3 y ResNeXt50_32x4d, ambos preentrenados en ImageNet, y el tamano de los modelos va de 13,2 M a 32,0 M de parametros. El ensemble combina los tres modelos mediante test-time augmentation y un promedio ponderado seguido de umbrales y filtrado de areas por clase.

Su relevancia es acotada pero clara para quien trabaje en inspeccion visual industrial: publica pesos con licencia MIT, una receta de inferencia reproducible (normalizacion ImageNet, TTA con volteos, umbrales por clase) y resultados medidos tanto en validacion como en el leaderboard publico de Kaggle. El repositorio ocupa 0,5 GB y la libreria de referencia es PyTorch con `segmentation-models-pytorch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet con encoder EfficientNet-B3 (modelos A y C) y ResNeXt50_32x4d (modelo B), via `segmentation_models_pytorch` |
| Parametros totales | A: 13,2 M; B: 32,0 M; C: 13,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada fija de 128 × 800 × 3 |
| Tipos de cuantizacion | no disponible (se publican `state_dict` en FP32; el repo incluye tag ONNX pero no se detallan artefactos cuantizados) |
| Idiomas soportados | no disponible (no aplica, modelo de segmentacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pth`); tag `onnx` en el repositorio |

## Arquitectura y entrenamiento

Los tres modelos son UNet clasicas de `segmentation-models-pytorch` con `classes=4` y `in_channels=3`. El modelo A usa encoder EfficientNet-B3 con pesos ImageNet y se entreno durante 18 epocas; el modelo B usa ResNeXt50_32x4d con pesos ImageNet y 16 epocas; el modelo C parte de los pesos del modelo A y se entrena 8 epocas adicionales con un wrapper que reescala la entrada 2× hasta 256 × 1600 dentro de la red y devuelve los logits a 128 × 800. La funcion de perdida combina BCE y Dice suave, calculada por imagen y solo sobre pares que contienen algun defecto. El optimizador es AdamW con una epoca de warmup lineal y decaimiento coseno, en precision mixta sobre 2 × T4.

El entrenamiento usa un split 90/10 estratificado segun si la imagen tiene o no defecto (semilla 42) y aumentacion con volteos horizontal y vertical; el modelo C anade jitter de brillo y contraste. El seguimiento de experimentos se hizo en el proyecto de Weights & Biases `23F2002898-dlgenai/metal-defect-segmentation`. La innovacion practica no esta en la arquitectura, sino en la receta de inferencia: TTA con imagen original, volteo horizontal y volteo vertical promediados como probabilidades, promedio ponderado A 0,4 / B 0,2 / C 0,4, umbrales por clase (0,4 / 0,6 / 0,4 / 0,3) y eliminacion de componentes conectados de 8 vecinos por debajo de un area minima (100 / 200 / 200 / 500 pixeles).

## Capacidades

- Segmentacion semantica multi-clase: genera cuatro mascaras binarias independientes sobre imagenes de superficie metalica de 128 × 800.
- Deteccion de defectos con clases separadas (`defect_a` a `defect_d`), con umbrales calibrados por clase.
- Ensemble con test-time augmentation (volteos horizontal y vertical) y promedio ponderado de probabilidades.
- Post-procesado integrado en la receta: umbralizado por clase y filtrado de componentes pequenos por area minima.
- Exportacion potencial a ONNX (el repositorio incluye el tag `onnx`, aunque la model card solo documenta los `state_dict` de PyTorch).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Inspeccion visual en linea de produccion de acero: el ensemble se integra en un pipeline de camara industrial que captura tiras de 128 × 800 y devuelve mascaras por clase de defecto para accionar el rechazo o la alerta; la receta de umbrales y areas minimas ya viene calibrada para ese formato.
- Control de calidad con GPU de gama media: los 13,2 M de parametros del modelo A y los 32,0 M del B permiten inferencia en tiempo real sobre T4 o RTX consumer, lo que facilita desplegar inspeccion en plantas sin infraestructura de datacenter.
- Prototipado rapido de segmentacion de defectos: al ser pesos `state_dict` de `segmentation-models-pytorch` con licencia MIT, sirven como punto de partida para fine-tuning sobre otros materiales o iluminaciones cambiando el dataset.
- Sistema de alertas con post-procesado: la eliminacion de componentes menores de 100-500 pixeles reduce falsos positivos en superficies con ruido, util para generar alarmas solo ante defectos de tamano significativo.
- Benchmark interno de segmentacion industrial: los resultados de validacion (Dice de primer plano 0,773 en el ensemble) permiten comparar contra modelos propios con la misma metrica de competicion (0,70 × Dice + 0,20 × score de falsos positivos + 0,10 × precision en mascaras vacias).
- Exportacion a ONNX para despliegue en entornos sin PyTorch: el tag `onnx` del repositorio sugiere esa via, util para integrar el modelo en runtimes de inferencia ligeros en el borde.
- Investigacion sobre ensembles con TTA: la receta documentada (volteos, pesos por modelo, umbrales por clase) es reproducible y sirve como linea base metodologica en experimentos de segmentacion con desbalanceo de clases.

## Benchmarks y rendimiento

Metrica de competicion: 0,70 × Dice de primer plano + 0,20 × score de falsos positivos + 0,10 × precision en mascaras vacias.

| Modelo | Validacion (1.140 imagenes, ajustado) | Leaderboard publico de Kaggle |
|---|---|---|
| A: EfficientNet-B3 | 0,762 | 0,65969 |
| B: ResNeXt50 | 0,736 | no disponible |
| C: EfficientNet-B3 con 2× | 0,765 | no disponible |
| Ensemble A + B + C | 0,773 | 0,68153 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo A y el C rondan 1-2 GB en FP32 para un lote pequeno a 128 × 800; el modelo B, con 32,0 M de parametros, se mantiene por debajo de 3-4 GB en FP32. El ensemble completo requiere cargar los tres a la vez, por lo que conviene presupuestar 4-6 GB en FP32.
- GPU recomendadas: el entrenamiento se hizo en 2 × T4 con precision mixta, por lo que una T4, una RTX 3060/4060 o superiores son suficientes para inferencia. Para lotes grandes o mayor throughput, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con 6 GB o mas de VRAM, incluida la gama de entrada moderna.
- Opciones de despliegue: PyTorch nativo con `segmentation-models-pytorch`, exportacion a ONNX Runtime (tag `onnx` en el repo), TorchScript o TensorRT para latencia baja. No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (13-32 M de parametros) y la resolucion de entrada, se espera latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Resultado publicado |
|---|---|---|---|---|---|
| Ensemble A+B+C (este repo) | 13,2 M + 32,0 M + 13,2 M | 128 × 800 | Segmentacion de defectos en acero, 4 clases | MIT | 0,68153 en leaderboard de Kaggle |
| UNet EfficientNet-B3 estandar (smp, ImageNet) | ~13 M | flexible | Segmentacion binaria/multiclase generica | MIT (smp) | no disponible |
| DeepLabV3+ con ResNet50 (torchvision) | ~26 M | flexible | Segmentacion semantica generica | BSD-3 | no disponible |
| Mask R-CNN (torchvision) | ~44 M | flexible | Segmentacion de instancias | BSD-3 | no disponible |

No se dispone de comparaciones directas con otros pesos publicados especificos de segmentacion de defectos en superficies metalicas dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: los modelos se entrenaron solo con las imagenes de acero de esta competicion, a 128 × 800. Sobre otros materiales, tamanos de imagen o condiciones de iluminacion su fiabilidad cae.
- Sobreajuste de umbrales: los umbrales y areas minimas se ajustaron sobre un unico split de validacion, lo que sobreestimo la puntuacion del leaderboard en aproximadamente 0,09 (0,773 en validacion frente a 0,68153 en publico).
- Riesgo de falsos positivos y negativos fuera de la distribucion de entrenamiento; no hay evaluacion publicada en otros datasets.
- Sin informacion sobre sesgos: no se documentan analisis de sesgo por tipo de superficie, iluminacion o camara.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion; conviene revisar las condiciones de la competicion de Kaggle sobre el uso de los datos originales.
- Formato de pesos atado a `segmentation-models-pytorch`: cargar los `state_dict` requiere la version compatible de la libreria y, para el modelo C, el wrapper `build_model` del repositorio del proyecto.
- No es un modelo de proposito general: no procesa texto, no soporta tool calling ni agentes, y su salida son mascaras, no descripciones.
- Sin garantias de produccion: no se documentan tests de robustez, calibracion ni monitorizacion de deriva.

## Enlaces

- Hugging Face: https://huggingface.co/23F2002898/metal-defect-segmentation-weights
- Competicion de Kaggle: "SurfaceGuard AI: Industrial Surface Anomaly Segmentation" (referenciada en la model card; no se proporciona URL directa)
- Repositorio del proyecto con `src/models.py` y `build_model`: referenciado en la model card, sin URL directa disponible
- Weights & Biases: proyecto `23F2002898-dlgenai/metal-defect-segmentation` (referenciado en la model card, sin URL directa)
- `segmentation-models-pytorch`: libreria requerida para cargar los pesos (no se proporciona URL en la informacion disponible)

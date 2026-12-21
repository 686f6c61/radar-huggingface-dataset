# Mahmoud5Mansour/dl-final-flowers-104-resnet50

## Resumen

`Mahmoud5Mansour/dl-final-flowers-104-resnet50` es un modelo de clasificacion de imagenes basado en ResNet-50 preentrenado en ImageNet, adaptado al conjunto de datos Flowers-104 mediante el reentrenamiento de una nueva cabeza clasificadora con el backbone congelado. Lo publica el usuario Mahmoud5Mansour en Hugging Face bajo licencia MIT y procede de un cuaderno de Kaggle llamado `mahmoud5mansour/dl-final-frozen-stage`.

El modelo resuelve una tarea acotada: clasificar imagenes de flores en 104 categorias. Es relevante como ejemplo reproducible de transfer learning con backbone congelado, util para prototipos rapidos de clasificacion fine-grained y como linea base en proyectos docentes o de validacion. El entrenamiento fue muy corto (5 epocas, learning rate 1e-3, batch 32, dropout 0.2, imagenes de 224 px), lo que explica un rendimiento moderado pero funcional.

No se dispone de informacion sobre parametros activos, idiomas (es un modelo de vision) ni formatos de pesos distintos de los propios de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual) con backbone congelado y cabeza clasificadora nueva |
| Parametros totales | no disponible (ResNet-50 estandar ronda 25,6 M, pero no se confirma en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint) |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional ResNet-50 preentrenada en ImageNet como extractor de caracteristicas congelado. Sobre ella se entrena una cabeza clasificadora nueva para las 104 clases de Flowers-104. El entrenamiento se realizo durante 5 epocas con learning rate 1e-3, tamano de batch 32, dropout 0.2 y resolucion de entrada de 224 px. El checkpoint proviene del cuaderno de Kaggle `mahmoud5mansour/dl-final-frozen-stage`.

No se especifica el numero de tokens (no aplica), la composicion exacta del dataset mas alla de Flowers-104, ni si se aplicaron tecnicas de aumento de datos, regularizacion adicional o ajuste fino posterior. Tampoco se documenta el uso de RLHF/DPO, algo ajeno a este tipo de modelo.

## Capacidades

- Clasificacion de imagenes en 104 categorias de flores (Flowers-104).
- Extraccion de caracteristicas visuales mediante el backbone ResNet-50.
- Inferencia sobre imagenes de 224 px de resolucion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion automatica de flores en aplicaciones de jardineria o botanica: el modelo asigna una de las 104 clases a una imagen de 224 px, adecuado para catalogar fotos de usuario en una app movil.
- Linea base en proyectos de transfer learning: sirve como referencia reproducible (78,15 % de accuracy en test) para comparar estrategias de ajuste fino con backbone congelado frente a fine-tuning completo.
- Prototipado rapido en entornos academicos: su entrenamiento corto (5 epocas) y su licencia MIT facilitan su uso como ejemplo en cursos de deep learning.
- Filtrado o etiquetado previo en pipelines de datos: puede preclasificar imagenes de flores antes de una revision humana o de un modelo mas especializado.
- Demostraciones de despliegue de modelos PyTorch: el checkpoint puede servirse con TorchServe o FastAPI para ensenar el ciclo completo de puesta en produccion.
- Validacion de conjuntos de datos Flowers-104: util para detectar imagenes mal etiquetadas comparando la prediccion del modelo con la etiqueta original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy en test | 78,15 % |
| Macro F1 en test | 0,7442 |
| Top-5 accuracy en test | 93,51 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un ResNet-50 con imagenes de 224 px y batch pequeno; no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime, FastAPI con torch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mahmoud5Mansour/dl-final-flowers-104-resnet50 | no disponible (ResNet-50) | no aplica | 78,15 % accuracy test | MIT | Hugging Face |
| ResNet-50 ImageNet (torchvision) | ~25,6 M | no aplica | no aplica a Flowers-104 | BSD-3 | torchvision |
| Otros modelos fine-tuned en Flowers-104 | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas en Flowers-104.

## Limitaciones y advertencias

- Accuracy moderada (78,15 %) y macro F1 de 0,7442: puede confundir clases visualmente similares dentro de Flowers-104.
- Entrenamiento muy corto (5 epocas) con backbone congelado: el rendimiento podria mejorar con fine-tuning completo o mas epocas.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza; no se documenta calibracion.
- Limitado a las 104 clases de Flowers-104; no generaliza a otras especies fuera de ese conjunto.
- Entrada fija de 224 px; imagenes de mayor resolucion deben redimensionarse.
- Licencia MIT: permite uso comercial, pero no se ofrecen garantias ni soporte.
- El modelo no procesa texto ni otros idiomas; no es adecuado para tareas fuera de la clasificacion de imagenes.
- No se documentan sesgos especificos, pero al derivar de ImageNet puede heredar sesgos de ese dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Mahmoud5Mansour/dl-final-flowers-104-resnet50
- Cuaderno de Kaggle de origen: `mahmoud5mansour/dl-final-frozen-stage` (no se proporciona URL directa en la informacion disponible)

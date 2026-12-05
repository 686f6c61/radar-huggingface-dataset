# bdornellas/pets-convnext-sagemaker

## Resumen

El modelo `bdornellas/pets-convnext-sagemaker` es un clasificador de imagenes de razas de perros y gatos (37 clases) desarrollado por el usuario bdornellas. Se trata de un ajuste fino (fine-tuning) del modelo base `facebook/convnext-tiny-224`, una red neuronal convolucional de la familia ConvNeXt, sobre el dataset Oxford-IIIT Pet. El modelo esta pensado como demostracion docente para una asignatura de computacion distribuida, entrenado mediante un trabajo de SageMaker en una instancia ml.g6.xlarge.

Con 27.848.581 parametros totales y un tamano de repositorio de 0,2 GB, es un modelo compacto orientado exclusivamente a la clasificacion de imagenes. No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Su interes practico reside en que sirve como ejemplo reproducible de un pipeline de entrenamiento en la nube con exportacion a ONNX y compatibilidad con Transformers.js, lo que permite desplegarlo tanto en servidores como en el navegador.

La relevancia actual del modelo es limitada fuera del ambito educativo y de demostracion. Su licencia CC BY-SA 4.0 y su origen en un dataset academico lo hacen adecuado para experimentacion, pero no para producción comercial sin revisar las obligaciones de atribucion y comparticion bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura, variante tiny) |
| Parametros totales | 27.848.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ConvNeXt-tiny, una red convolucional pura que moderniza el diseno de ResNet incorporando elementos inspirados en los transformers (convoluciones depthwise de 7x7, normalizacion LayerNorm, activacion GELU y estructura de bloques tipo stage). La variante tiny de ConvNeXt opera sobre entradas de 224x224 pixeles y produce un vector de caracteristicas que se proyecta a las 37 clases del dataset Oxford-IIIT Pet.

El ajuste fino se realizo durante 5 epocas sobre un split estratificado 80/20 del dataset Oxford-IIIT Pet (1.480 imagenes de entrenamiento y 370 de validacion), alcanzando una precision de validacion del 93,2 %. El entrenamiento se ejecuto como un SageMaker training job (`pets-pytorch-2026-12-04-21-19-20-078`) en una instancia ml.g6.xlarge con 220 segundos facturables. No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos mas alla del preprocesado estandar de ConvNeXt. La model card no detalla hiperparametros como learning rate, batch size u optimizador.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perro y gato (12 razas felinas y 25 caninas).
- Inferencia via pipeline de Transformers (`pipeline("image-classification")`).
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- Compatibilidad con Transformers.js para ejecucion en navegador.
- Integracion con endpoints de SageMaker (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision general (solo clasificacion), audio ni modo thinking.
- No soporta capacidades multilingues (no procesa lenguaje natural).

## Casos de uso

- Demostracion docente de computacion distribuida: el modelo sirve como ejemplo completo de un ciclo de entrenamiento en SageMaker, desde el ajuste fino hasta el despliegue, con metricas de tiempo facturable y precision de validacion documentadas.
- Clasificacion de fotos de mascotas en aplicaciones de consumo: una app movil o web puede identificar la raza de un perro o gato a partir de una foto, usando el modelo exportado a ONNX o Transformers.js para inferencia en el dispositivo.
- Prototipado rapido de pipelines de vision: al ser un modelo pequeno (0,2 GB) y con pipeline estandar de Transformers, permite validar arquitecturas de clasificacion antes de escalar a modelos mayores.
- Etiquetado asistido de datasets: el modelo puede pre-etiquetar imagenes de perros y gatos en un flujo de anotacion semi-automatica, con revision humana posterior, gracias a su 93,2 % de precision en validacion.
- Despliegue en el navegador con Transformers.js: la exportacion ONNX permite ejecutar la clasificacion del lado del cliente sin enviar imagenes a un servidor, util en aplicaciones con requisitos de privacidad.
- Ejemplo de integracion con SageMaker Endpoints: el tag `endpoints_compatible` permite desplegar el modelo como endpoint gestionado para servir predicciones via API REST en una arquitectura de microservicios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion (Oxford-IIIT Pet, split 80/20) | 93,2 % |
| Epocas de entrenamiento | 5 |
| Imagenes de entrenamiento | 1.480 |
| Imagenes de validacion | 370 |
| Tiempo facturable de entrenamiento | 220 s (ml.g6.xlarge) |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de la precision de validacion indicada en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un unico batch de imagen 224x224; el modelo pesa 0,2 GB en safetensors.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una instancia ml.g6.xlarge (GPU NVIDIA L4). Para inferencia, una GTX 1650 o superior es mas que suficiente.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: pipeline de Transformers, ONNX Runtime, Transformers.js (navegador), SageMaker Endpoints, y potencialmente llama.cpp no aplica (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un ConvNeXt-tiny, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU, pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bdornellas/pets-convnext-sagemaker | 27,8 M | 224x224 px | 93,2 % (val) | CC BY-SA 4.0 | Hugging Face |
| facebook/convnext-tiny-224 (base) | 28,6 M | 224x224 px | no disponible (ImageNet) | CC BY-SA 4.0 | Hugging Face |
| ResNet-50 (referencia clasica) | 25,6 M | 224x224 px | no disponible | BSD-3 | Amplia |

La comparativa con alternativas especificas para Oxford-IIIT Pet no esta disponible en la informacion proporcionada. El modelo base ConvNeXt-tiny es la referencia directa, y el ajuste fino mejora su especializacion en las 37 razas a costa de perder generalidad en ImageNet.

## Limitaciones y advertencias

- El modelo solo clasifica 37 razas concretas de perros y gatos; cualquier otra raza o especie sera forzada a una de las clases existentes, generando predicciones incorrectas.
- Precision del 93,2 % medida sobre un split de validacion pequeno (370 imagenes), por lo que la estimacion tiene alta varianza y puede no generalizar a fotos del mundo real con condiciones de iluminacion, angulo o fondo distintas.
- No se documentan sesgos especificos, pero el dataset Oxford-IIIT Pet tiene una distribucion limitada de imagenes que puede introducir sesgos hacia ciertas razas o condiciones fotograficas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en imagenes fuera de distribucion.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- El modelo se entreno como demostracion docente; no hay garantias de mantenimiento, soporte ni actualizaciones.
- No procesa texto ni soporta tareas multimodales mas alla de la clasificacion de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bdornellas/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Paper del dataset (Parkhi et al., CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Dataset en Hugging Face (timm/oxford-iiit-pet): https://huggingface.co/datasets/timm/oxford-iiit-pet

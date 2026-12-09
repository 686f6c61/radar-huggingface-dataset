# ASmallBowl/pets-convnext-sagemaker

## Resumen

El modelo `ASmallBowl/pets-convnext-sagemaker` es un clasificador de imagenes de razas de perros y gatos, afinado a partir de `facebook/convnext-tiny-224` sobre el dataset Oxford-IIIT Pet. Lo desarrolla el usuario ASmallBowl como demostracion de un trabajo de entrenamiento en SageMaker para una clase de Computacion Distribuida, y su publicacion en Hugging Face permite reutilizarlo mediante `transformers` o `transformers.js`.

Tecnicamente es una red convolucional ConvNeXt en su variante "tiny" (27,8 millones de parametros), especializada en una tarea de clasificacion de 37 clases (12 razas de gato y 25 de perro). No es un modelo generativo ni un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que asigna una etiqueta de raza a una imagen de entrada.

Su relevancia es acotada: se trata de un modelo de demostracion educativa, con solo 5 epocas de entrenamiento y 1.480 imagenes de entrenamiento, que alcanza un 93,2% de exactitud en validacion. Es util como ejemplo de pipeline completo (entrenamiento en SageMaker, exportacion a ONNX, publicacion en el Hub) y como clasificador ligero para prototipos, pero no esta pensado para produccion a gran escala ni para tareas generales de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante tiny, 224x224) |
| Parametros totales | 27.848.581 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (repo incluye ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt en su variante tiny con resolucion de entrada 224x224, heredada directamente de `facebook/convnext-tiny-224`. ConvNeXt es una red convolucional pura que moderniza el diseno de ResNet incorporando elementos propios de los transformers (convoluciones depthwise de mayor kernel, normalizacion LayerNorm, activacion GELU y capas de downsample separadas). La cabeza de clasificacion se sustituye por una de 37 salidas correspondientes a las razas del dataset Oxford-IIIT Pet.

El entrenamiento se realizo en un trabajo de SageMaker sobre una instancia `ml.g6.xlarge`, con 5 epocas y 234 segundos facturables. El dataset se dividio de forma estratificada 80/20, con 1.480 imagenes de entrenamiento y 370 de validacion. No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos especificas; tampoco se detalla la composicion exacta del dataset mas alla de la referencia a Parkhi et al. (CVPR 2012) y a las imagenes bajo licencia CC BY-SA 4.0. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, ya que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos.
- Inferencia via `transformers` con el pipeline `image-classification`.
- Exportacion a ONNX y compatibilidad con `transformers.js` para ejecucion en navegador o entornos JavaScript.
- Integracion con endpoints de SageMaker (tag `endpoints_compatible`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla de la clasificacion de imagenes.

## Casos de uso

- Prototipos de clasificacion de mascotas: el modelo puede etiquetar una foto con la raza probable entre las 37 clases, util para demos o aplicaciones de prueba de concepto con `pipeline("image-classification")`.
- Educacion y demostracion de MLOps: sirve como ejemplo completo de entrenamiento en SageMaker, exportacion a ONNX y publicacion en el Hub, adecuado para clases o talleres sobre computacion distribuida.
- Aplicaciones web ligeras con `transformers.js`: al estar exportado a ONNX, puede ejecutarse en el navegador para clasificar imagenes sin backend, por ejemplo en un formulario de subida de fotos.
- Etiquetado asistido de datasets: puede preetiquetar imagenes de perros y gatos en un pipeline de anotacion, reduciendo el trabajo manual en conjuntos con esas 37 razas.
- Filtrado en galerias o apps de adopcion: clasificacion rapida de fotos de animales para organizar contenido por raza en una aplicacion de refugio o adopcion.
- Pruebas de integracion con endpoints de SageMaker: el tag `endpoints_compatible` permite desplegarlo como endpoint gestionado para validar flujos de inferencia en AWS.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud de validacion | 93,2% |
| Epocas | 5 |
| Imagenes de entrenamiento | 1.480 |
| Imagenes de validacion | 370 |
| Tiempo facturable de entrenamiento | 234 s (ml.g6.xlarge) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de clasificacion de imagenes. Tampoco se ofrecen comparaciones con otros clasificadores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 27,8 millones de parametros, la inferencia cabe holgadamente en menos de 1 GB de VRAM en precision FP32 (los pesos ocupan aproximadamente 111 MB) y aun menos en FP16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia. Para entrenamiento se uso una `ml.g6.xlarge` en SageMaker.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline), ONNX Runtime, `transformers.js` en navegador, endpoints de SageMaker. No se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASmallBowl/pets-convnext-sagemaker | 27,8 M | Clasificacion 37 razas | no aplica | cc-by-sa-4.0 | Hugging Face |
| facebook/convnext-tiny-224 | 28,6 M | Clasificacion ImageNet-1k (1000 clases) | no aplica | no disponible en la informacion | Hugging Face |
| Otros clasificadores de Oxford-IIIT Pet | no disponible | Clasificacion 37 razas | no aplica | variable | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa. La comparacion con el modelo base es estructural: comparten arquitectura y numero de parametros, pero difieren en la cabeza de clasificacion y en el dataset de entrenamiento.

## Limitaciones y advertencias

- Modelo de demostracion educativa: entrenado con solo 5 epocas y 1.480 imagenes, no esta validado para produccion.
- Sesgos potenciales: el dataset Oxford-IIIT Pet tiene una distribucion concreta de razas e imagenes; el modelo puede fallar en razas no representadas o en fotos con condiciones de iluminacion, angulo o fondo distintas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero puede asignar una raza incorrecta con alta confianza en imagenes ambiguas o fuera de dominio.
- Limitaciones de contexto o idioma: no procesa texto; solo acepta imagenes. No hay soporte multilingue.
- Restricciones de licencia: CC BY-SA 4.0 permite uso comercial con atribucion y compartir igual; las imagenes del dataset original tambien estan bajo CC BY-SA 4.0, lo que puede condicionar la redistribucion de datos.
- Caveat para produccion: no se documentan procesos de validacion externa, pruebas de robustez ni calibracion de confianza; se recomienda validar con datos propios antes de cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/ASmallBowl/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Paper de referencia (Parkhi et al., CVPR 2012): no disponible como enlace directo en la informacion proporcionada
- Repositorio o demo adicional: no disponible

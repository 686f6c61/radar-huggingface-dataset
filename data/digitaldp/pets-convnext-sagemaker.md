# digitaldp/pets-convnext-sagemaker

## Resumen

El modelo `digitaldp/pets-convnext-sagemaker` es un clasificador de imagenes de razas de perros y gatos, afinado a partir de `facebook/convnext-tiny-224` sobre el dataset Oxford-IIIT Pet. Lo desarrolla el usuario `digitaldp` como demostracion para una clase de Computacion Distribuida, empleando un trabajo de entrenamiento de SageMaker sobre una instancia `ml.g6.xlarge` con 199 segundos facturables. El modelo resuelve una tarea acotada de vision por computador: asignar una de 37 clases de raza (12 de gato y 25 de perro) a una imagen de entrada.

Arquitectonicamente es un ConvNeXt tiny, una red convolucional pura de tipo transformerizado con 27.848.581 parametros totales y resolucion de entrada de 224x224 pixeles. El entrenamiento fue corto (5 epocas) sobre 1.480 imagenes de entrenamiento y 370 de validacion, con un split estratificado 80/20, alcanzando un 93,2% de precision en validacion. El repositorio pesa 0,2 GB e incluye pesos en safetensors y ONNX, lo que facilita su despliegue tanto en entornos Python con Transformers como en el navegador mediante transformers.js.

Su relevancia es limitada y fundamentalmente didactica: no es un modelo de proposito general ni compite en tareas de lenguaje o razonamiento, sino que ejemplifica el ciclo completo de fine-tuning, empaquetado y publicacion de un clasificador de imagenes pequeno, con licencia CC BY-SA 4.0 y compatibilidad con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, variante tiny) |
| Parametros totales | 27.848.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (se publican safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin capacidades linguisticas) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de `facebook/convnext-tiny-224`, una ConvNeXt tiny con bloques convolucionales depthwise y diseno inspirado en Vision Transformers, adaptada a clasificacion de imagenes a 224x224. Sobre esa base se sustituyo la cabeza de clasificacion para dar salida a las 37 clases de raza del dataset Oxford-IIIT Pet. El entrenamiento se ejecuto como un trabajo de SageMaker en una instancia `ml.g6.xlarge`, con 5 epocas, 1.480 imagenes de entrenamiento y 370 de validacion procedentes de un split estratificado 80/20.

No se documenta en la model card el uso de RLHF, DPO ni tecnicas de aumento de datos o regularizacion especificas. Tampoco se detalla la funcion de perdida, el optimizador ni la tasa de aprendizaje empleados. El resultado reportado es una precision de validacion del 93,2%. La innovacion tecnica es minima: se trata de un fine-tuning estandar orientado a demostrar el flujo de trabajo con SageMaker y la exportacion a ONNX para su uso con transformers.js.

## Capacidades

- Clasificacion de imagenes en 37 clases de raza de perro y gato.
- Inferencia directa mediante el pipeline `image-classification` de Transformers.
- Exportacion a ONNX, lo que permite ejecucion en entornos ligeros y en el navegador con transformers.js.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general mas alla de la clasificacion de razas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion de fotos de mascotas en aplicaciones de consumo: el modelo etiqueta una imagen con una de las 37 razas, adecuado para apps de identificacion de mascotas con un catalogo acotado.
- Demostracion docente de fine-tuning y despliegue: sirve como ejemplo completo de entrenamiento en SageMaker, exportacion a ONNX y publicacion en Hugging Face para clases de Computacion Distribuida.
- Prototipado rapido de pipelines de vision: al cargarse con una sola linea de `pipeline`, permite validar integraciones de clasificacion de imagenes antes de invertir en modelos mayores.
- Inferencia en el navegador: gracias al formato ONNX y a transformers.js, puede ejecutarse del lado del cliente sin backend, util para demos interactivas.
- Etiquetado asistido de datasets de mascotas: con un 93,2% de precision en validacion, puede preetiquetar imagenes de perros y gatos para revision humana en flujos de anotacion.
- Filtrado y organizacion de fototecas: clasificar automaticamente imagenes de mascotas por raza para organizar colecciones o generar metadatos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion (Oxford-IIIT Pet, 370 imagenes) | 93,2% |
| Epocas de entrenamiento | 5 |
| Imagenes de entrenamiento | 1.480 |
| Imagenes de validacion | 370 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 27,8 millones de parametros, mas el overhead de activaciones a 224x224; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: Transformers con `pipeline`, ONNX Runtime, transformers.js en navegador, SageMaker endpoints y Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo tiny, se espera latencia de milisegundos por imagen en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| digitaldp/pets-convnext-sagemaker | 27,8 M | imagen 224x224 | 93,2% precision validacion (Oxford-IIIT Pet) | CC BY-SA 4.0 | Hugging Face, ONNX |
| facebook/convnext-tiny-224 | ~28 M | imagen 224x224 | no disponible en esta ficha (modelo base ImageNet) | no disponible | Hugging Face |
| Otros clasificadores de Oxford-IIIT Pet | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito muy acotado: solo clasifica 37 razas de perro y gato; cualquier otra clase de imagen producira una etiqueta incorrecta entre las disponibles.
- Entrenamiento corto (5 epocas) y dataset pequeno (1.480 imagenes), lo que limita la generalizacion a condiciones de iluminacion, angulo o fondo distintas de las del dataset.
- Riesgo de sesgo hacia las razas y ejemplares presentes en Oxford-IIIT Pet; el rendimiento puede degradarse en razas poco representadas o en imagenes de baja calidad.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; no aplica la nocion de alucinacion linguistica, pero si puede asignar etiquetas erroneas con alta confianza.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; revisar compatibilidad antes de integrarlo en productos propietarios.
- No se documentan limitaciones de contexto ni de idioma porque no aplican; no se detallan sesgos demograficos ni eticos en la model card.
- Para produccion se recomienda validar el modelo sobre el dominio objetivo y considerar un modelo mayor si se requiere mayor robustez o un catalogo de clases mas amplio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digitaldp/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Paper de referencia del dataset (Parkhi et al., "Cats and Dogs", CVPR 2012): no disponible como enlace directo en la informacion proporcionada
- Repositorio o demo adicional: no disponible

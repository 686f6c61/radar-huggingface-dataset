# CDauph/pets-convnext-sagemaker

## Resumen

`CDauph/pets-convnext-sagemaker` es un clasificador de imagenes de razas de perros y gatos desarrollado por el usuario CDauph como demostracion para una asignatura de computacion distribuida. Se trata de un fine-tuning de `facebook/convnext-tiny-224` sobre el dataset Oxford-IIIT Pet, con 37 clases (12 razas de gato y 25 de perro), entrenado mediante un trabajo de SageMaker sobre una instancia ml.g6.xlarge durante 224 segundos facturables.

El modelo resuelve una tarea acotada de vision por computador: clasificacion de imagen unica en una de 37 categorias de raza. No es un modelo generativo ni multimodal; es un ConvNeXt tiny de 27,8 millones de parametros con cabeza de clasificacion ajustada, y su interes practico es servir como ejemplo reproducible de pipeline MLOps (entrenamiento gestionado, exportacion a ONNX y safetensors, despliegue compatible con SageMaker y transformers.js).

Por su tamano reducido y su naturaleza de demo academica, debe evaluarse como punto de partida o referencia educativa, no como un clasificador de produccion de alta precision. La model card reporta una precision de validacion del 93,2% sobre 370 imagenes, lo que da una idea del rendimiento esperado pero no constituye una evaluacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante tiny, 224x224), red convolucional pura con bloques estilo transformer |
| Parametros totales | 27.848.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (el repo incluye ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin procesamiento de lenguaje) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt tiny, una red convolucional moderna que adopta decisiones de diseno propias de los transformers (convoluciones depthwise de 7x7, normalizacion LayerNorm, activacion GELU y estructura de bloques invertidos) manteniendo la simplicidad de una CNN. El modelo base es `facebook/convnext-tiny-224`, preentrenado en ImageNet-1k, y sobre el se ha realizado un fine-tuning supervisado con una cabeza de clasificacion de 37 clases.

El entrenamiento se ejecuto como un SageMaker training job (`pets-pytorch-2026-12-05-07-03-55-783`) en una instancia ml.g6.xlarge, durante 5 epocas, con un split estratificado 80/20 del dataset Oxford-IIIT Pet: 1.480 imagenes de entrenamiento y 370 de validacion. El coste facturable fue de 224 segundos. No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos o regularizacion especificas. La innovacion tecnica destacable no esta en el modelo en si, sino en el flujo de despliegue: exportacion a ONNX y soporte para transformers.js, lo que permite inferencia en navegador y en endpoints gestionados.

## Capacidades

- Clasificacion de imagenes en 37 clases de raza (12 de gato, 25 de perro).
- Salida de probabilidades por clase mediante el pipeline `image-classification` de transformers.
- Inferencia en CPU y GPU a traves de PyTorch/transformers.
- Inferencia en navegador mediante transformers.js (formato ONNX incluido en el repo).
- Despliegue en Amazon SageMaker y en endpoints compatibles.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta generacion de texto, codigo, matematicas ni vision general (solo clasificacion cerrada).
- No soporta agentes ni modos de razonamiento extendido (thinking mode).

## Casos de uso

- Demo docente de MLOps: el modelo sirve para ilustrar un ciclo completo de entrenamiento gestionado en SageMaker, exportacion y publicacion en Hugging Face, con tiempos y costes medibles (224 segundos facturables).
- Clasificacion de fotos en aplicaciones de adopcion de mascotas: dado un conjunto de imagenes subidas por refugios, el modelo preetiqueta la raza probable para que el personal la revise, reduciendo el trabajo manual en catalogos pequenos.
- Prototipado rapido en navegador: gracias al formato ONNX y transformers.js, se puede integrar en una web de demostracion que clasifique fotos de mascotas en el cliente sin backend.
- Etiquetado asistido de datasets: el modelo puede usarse para preanotar imagenes de perros y gatos y acelerar la construccion de un corpus mayor, con revision humana posterior.
- Filtrado y organizacion de galerias fotograficas: clasificacion automatica por raza en bibliotecas de imagenes de mascotas para busqueda y agrupacion.
- Prueba de concepto de clasificacion de imagen en entornos con recursos limitados: sus 27,8 millones de parametros permiten ejecucion en CPU o en GPUs de consumo, util para validar pipelines antes de escalar a modelos mayores.
- Referencia comparativa en experimentos academicos: sirve como baseline de ConvNeXt tiny fine-tuneado frente a otras arquitecturas en tareas de clasificacion fina de razas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Precision de validacion | 93,2% | 370 imagenes del split de validacion de Oxford-IIIT Pet, 5 epocas |
| Imagenes de entrenamiento | 1.480 | Split estratificado 80/20 |
| Imagenes de validacion | 370 | Split estratificado 80/20 |
| Tiempo de entrenamiento | 224 segundos facturables | SageMaker ml.g6.xlarge |

No se han publicado resultados de benchmarks estandar (ImageNet, MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un clasificador de imagen especifico y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 27,8 millones de parametros (el repo completo ocupa 0,2 GB, incluyendo pesos en safetensors y ONNX).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo base se entreno originalmente en configuraciones de datacenter, pero la inferencia cabe en GPUs de consumo.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador, Amazon SageMaker endpoints, y potencialmente vLLM no aplica (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia por imagen en GPU de consumo deberia ser de pocos milisegundos, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CDauph/pets-convnext-sagemaker | 27,8 M | Clasificacion 37 razas | 93,2% (validacion propia) | cc-by-sa-4.0 | Hugging Face |
| facebook/convnext-tiny-224 | 28,6 M | Clasificacion ImageNet-1k | no disponible en esta ficha | cc-by-nc-4.0 (modelo base) | Hugging Face |
| Otros fine-tunes de ConvNeXt en Oxford-IIIT Pet | variable | Clasificacion 37 razas | no disponible | variable | Hugging Face |

La comparacion directa con alternativas de la misma categoria es limitada porque no se dispone de resultados publicados de otros fine-tunes sobre el mismo split. El modelo base `facebook/convnext-tiny-224` es el referente inmediato, pero su licencia (cc-by-nc-4.0) difiere de la del fine-tune (cc-by-sa-4.0), lo que conviene verificar antes de un uso comercial.

## Limitaciones y advertencias

- Precision reportada sobre solo 370 imagenes de validacion; la varianza estadistica es alta y no se aportan intervalos de confianza ni matriz de confusion.
- Entrenado unicamente con 1.480 imagenes y 5 epocas: riesgo de sobreajuste y de baja generalizacion a imagenes fuera de distribucion (iluminacion, angulos, razas mezcladas).
- Clasificacion cerrada en 37 razas: cualquier imagen que no pertenezca a esas clases se asignara igualmente a una de ellas, sin opcion de "desconocido".
- Sesgos potenciales derivados del dataset Oxford-IIIT Pet (composicion, procedencia de las imagenes, posibles desequilibrios entre razas), no documentados por el autor.
- Licencia cc-by-sa-4.0: permite uso comercial con atribucion y compartir igual, pero obliga a licenciar obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con la licencia del modelo base.
- Modelo de demostracion academica, sin evaluacion independiente ni mantenimiento declarado; descargas y likes nulos en el momento de la consulta.
- No apto para diagnostico veterinario ni para decisiones sobre animales sin revision humana.
- No procesa texto ni soporta interaccion conversacional; su uso esta restringido a clasificacion de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CDauph/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet (timm): https://huggingface.co/datasets/timm/oxford-iiit-pet
- Dataset original Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Paper de referencia del dataset (Parkhi et al., "Cats and Dogs", CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
- Documentacion de Amazon SageMaker: https://docs.aws.amazon.com/sagemaker/

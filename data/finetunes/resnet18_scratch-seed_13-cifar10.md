# finetunes/resnet18_scratch-seed_13-cifar10

## Resumen

`resnet18_scratch-seed_13-cifar10` es un modelo de clasificacion de imagenes publicado por el usuario `finetunes` en Hugging Face. Consiste en una arquitectura ResNet-18 de `microsoft/resnet-18` entrenada desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos CIFAR-10, con 10 clases de salida y entradas de 128 x 128 pixeles.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento. El objetivo declarado es el estudio de la multiplicidad predictiva (predictive multiplicity), es decir, analizar como modelos con el mismo procedimiento de entrenamiento discrepan en sus predicciones. Esta ejecucion concreta corresponde a la semilla 13 y alcanza una exactitud de 0,9254 y un F1 macro de 0,9252 en el split de test de CIFAR-10.

Su relevancia es principalmente metodologica y de investigacion reproducible: el repositorio incluye los logits (`eval_logits.npy`) y las incrustaciones de la capa final (`eval_embeddings.npy`) de cada ejemplo de test, lo que permite analizar desacuerdos entre semillas sin reentrenar. No cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual de `microsoft/resnet-18`, configuracion sin pesos preentrenados) |
| Parametros totales | 11.191.242 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 128 x 128 pixeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional ResNet-18 estandar, con 11,19 millones de parametros, tomada de la configuracion de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) pero inicializada aleatoriamente, sin cargar pesos preentrenados. La cabeza de clasificacion se ajusta a las 10 clases de CIFAR-10. Las imagenes se procesan a 128 p x 128 p: durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal, y en evaluacion un resize a 146 p seguido de center crop.

El entrenamiento se realizo sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) durante 30 epocas, con tamano de lote 128, optimizador AdamW con tasa de aprendizaje 0,001 y weight decay 0,05 (sin aplicar a sesgos ni capas de normalizacion), un 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No se realizo seleccion de modelo: se publica el peso de la ultima epoca. El tiempo de entrenamiento fue de 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de entrenamiento es 13, afectando a la inicializacion de pesos, las aumentaciones, el dropout y el orden de datos; se activaron algoritmos deterministas, esperandose igualdad bit a bit solo con el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en 10 categorias de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia mediante la tarea `image-classification` de `transformers` con `pipeline`.
- Generacion de logits por clase y de incrustaciones de la penultima capa para analisis.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de procesamiento de audio o video.
- Las capacidades de deteccion de objetos, segmentacion o vision-lenguaje no estan disponibles.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta semilla con los de las otras 19 ejecuciones para medir el porcentaje de ejemplos de test donde los modelos discrepan en la prediccion, usando `eval_logits.npy` sin reentrenar.
- Analisis de incertidumbre y calibracion: emplear las incrustaciones de `eval_embeddings.npy` (float16) para entrenar cabezas de calibracion, detectores de fuera de distribucion o estimadores de confianza sobre la representacion aprendida.
- Docencia y experimentos de vision por computador: servir como linea base reproducible de ResNet-18 entrenada desde cero con hiperparametros documentados, util en asignaturas y talleres de aprendizaje profundo.
- Validacion de infraestructura de entrenamiento: el entrenamiento completo dura 4,2 minutos, por lo que el modelo y su configuracion permiten verificar rapidamente entornos de GPU, versiones de CUDA/cuDNN y determinismo de pipelines.
- Prototipado de clasificadores de imagenes de baja resolucion: para tareas con objetos genericos de 10 categorias y resolucion cercana a 128 p, puede utilizarse como base inicial antes de reentrenar con datos propios.
- Investigacion sobre sesgo de semilla: cuantificar la varianza de exactitud y F1 macro entre semillas (0 a 19) para dimensionar el efecto de la aleatoriedad en resultados publicados de modelos pequenos.
- Pruebas de integracion de `transformers`: modelo ligero (11,19 M de parametros) adecuado para validar la carga de safetensors y el pipeline de clasificacion en entornos de CI.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | test (uoft-cs/cifar10) | 0,9254 |
| Macro F1 | test (uoft-cs/cifar10) | 0,9252 |

No se han publicado otros resultados de benchmarks ni comparaciones con modelos similares en la informacion disponible. No constan metricas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,19 millones de parametros (aproximadamente 44,8 MB en FP32) el modelo ocupa decenas de MB en memoria, con el overhead de activaciones limitado al procesar imagenes de 128 x 128 p; cifras exactas no disponibles.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entreno en una NVIDIA GeForce RTX 5070 Ti. Para inferencia son suficientes GPU de entrada como RTX 3060, RTX 4060 o incluso GPU integradas con soporte CUDA/ROCm.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo reciente, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, exportacion a ONNX o TorchScript y despliegue en servidores de inferencia convencionales. No consta soporte especifico para vLLM, llama.cpp, Ollama o TGI, orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo de 30 epocas con lote 128 se completo en 4,2 minutos en RTX 5070 Ti, como referencia indirecta del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_13-cifar10` | 11,19 M | 128 x 128 | Accuracy 0,9254; macro F1 0,9252 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (checkpoint base) | 11,69 M (arquitectura ResNet-18) | 224 x 224 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/resnet18_scratch-seed_*` | 11,19 M | 128 x 128 | no disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, configuracion de entrada, licencia y disponibilidad.

## Limitaciones y advertencias

- Dominio limitado: entrenado exclusivamente en CIFAR-10 (10 clases, imagenes de 32 x 32 escaladas a 128 p); su uso fuera de ese dominio o con clases distintas degradara la precision de forma no cuantificada.
- Sesgos no evaluados: no se han publicado analisis de sesgo por clase, rendimiento por subgrupos ni evaluaciones de robustez frente a perturbaciones.
- Riesgo de predicciones erroneas: al ser un clasificador cerrado de 10 clases, asignara siempre una de las 10 etiquetas aunque la imagen no pertenezca a ninguna; no incorpora deteccion de fuera de distribucion.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca sin validacion ni early stopping, por lo que no se garantiza que sea el mejor checkpoint de la ejecucion.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia; conviene revisar las condiciones de los datos de CIFAR-10 para usos derivados.
- Determinismo condicionado: la reproducibilidad bit a bit solo se espera con el mismo modelo de GPU (RTX 5070 Ti) y la misma pila de software (torch 2.16.0, transformers 5.27.1, CUDA 13.2, cuDNN 92801).
- Metricas no verificadas: accuracy y macro F1 estan marcadas como `verified: false` en el model-index; no han sido auditadas de forma independiente.
- Disponibilidad del repositorio: el tamano del repo figura como 0.0 GB y no constan descargas ni likes, por lo que la disponibilidad a largo plazo de los ficheros auxiliares no esta garantizada.
- Modelo de investigacion: su proposito es el estudio de multiplicidad predictiva; no esta disenado ni documentado para produccion directa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_13-cifar10
- Checkpoint base de arquitectura: https://huggingface.co/microsoft/resnet-18
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio (incluye config y `uv.lock`)
- No constan papers, blogs, demos ni repositorios adicionales en la informacion disponible.

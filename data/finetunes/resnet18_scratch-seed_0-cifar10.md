# finetunes/resnet18_scratch-seed_0-cifar10

## Resumen

`finetunes/resnet18_scratch-seed_0-cifar10` es un clasificador de imagenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos CIFAR-10 de 10 clases. Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros, y que solo difieren en la semilla de entrenamiento.

El objetivo declarado no es la maxima precision, sino el estudio de la multiplicidad predictiva: disponer de 20 modelos casi identicos en configuracion pero con pesos distintos permite analizar la varianza de las predicciones ante una misma entrada. Para ello, el repositorio incluye los logits de evaluacion (`eval_logits.npy`) y las representaciones de la capa final (`eval_embeddings.npy`) de todos los ejemplos de test de CIFAR-10.

Con unos 11,19 millones de parametros y resolucion de entrada de 128 px, el modelo alcanza un 92,64 % de accuracy y un 92,63 de F1 macro en el split de test. Su licencia Apache 2.0 y su small footprint lo hacen utilizable sin coste para experimentos didacticos, validaciones de pipelines de clasificacion de imagenes y baselines de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con bloques residuales, config de `microsoft/resnet-18`) |
| Parametros totales | 11.191.242 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no aplicable (modelo de vision; entrada de imagen a 128 px) |
| Tipos de cuantizacion | no disponible (pesos en precisión original; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo con libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es ResNet-18 tomada como configuracion de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), es decir, bloques residuales con atajos de identidad organizados en cuatro etapas y una cabeza de clasificacion lineal sobre 10 clases. Los pesos se inicializan de forma aleatoria, sin carga de pesos preentrenados en ImageNet.

El entrenamiento usa `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), con el split `train` para entrenar y `test` para evaluar. La entrada se redimensiona a 128 px; en train se aplica `RandomResizedCrop` con escala [0.35, 1.0] y flip horizontal, y en evaluacion se redimensiona a 146 px y se hace center crop. Se entrenan 30 epocas con batch 128, AdamW con lr 0,001 y weight decay 0,05 (sin aplicar a biases ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, gradient clipping a 1,0 y autocast en bf16. No hay seleccion de modelo por validacion: se publica el modelo de la ultima epoca. El tiempo de entrenamiento fue de 4,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es parte explicita del diseno: se fija la semilla de entrenamiento a 0 para la inicializacion de pesos, el data augmentation, el dropout y el orden de datos. El codigo, la config y el `uv.lock` estan en la carpeta `training/` del repositorio del modelo. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo cabe esperar con el mismo modelo de GPU y el mismo stack de software.

## Capacidades

- Clasificacion de imagenes en las 10 clases de CIFAR-10 (avion, automovil, pajaros, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Exportacion de logits y embeddings de la capa final para los ejemplos de test, pensada para analisis de multiplicidad predictiva y calibracion.
- Reproducibilidad controlada con semilla fija y stack de paquetes documentado.
- No soporta entrada de texto, audio ni tareas multimodales.
- No soporta tool calling ni agentes: no es un modelo de lenguaje.
- Capacidad de adaptacion: al ser pesos entrenados en 128 px sobre CIFAR-10, esta especializado en ese regimen de entrada y clases.

## Casos de uso

- Estudio de multiplicidad predictiva: usar los 20 runs con semillas 0 a 19 para medir la varianza de las predicciones sobre CIFAR-10 y analizar en que ejemplos el modelo cambia de decision segun la semilla.
- Baseline docente de clasificacion de imagenes: sirve para ensenar el flujo completo con `transformers`, desde la carga del pipeline hasta la evaluacion en test.
- Validacion de pipelines de inferencia: gracias a su bajo coste (11,19 M de parametros), se usa para comprobar integraciones de `transformers`, `accelerate` o servidores de inferencia sin consumir GPU grande.
- Analisis de calibracion: los logits guardados en `eval_logits.npy` permiten calcular temperaturas, curvas de fiabilidad y metricas ECE sin volver a ejecutar el modelo.
- Investigacion sobre reentrenamiento: con la semilla como unica variable, permite estudiar como de grande es la diferencia entre dos reentrenamientos identicos en CIFAR-10.
- Prototipado de clasificadores de baja resolucion (hasta 128 px) para tareas de vision de bordes o validacion rapida, donde 10 clases fijas son suficientes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, campo `verified: false`):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | uoft-cs/cifar10 | test | Accuracy | 0,9264 |
| Image Classification | uoft-cs/cifar10 | test | Macro F1 | 0,9263 |

No hay mas datos de benchmarks en la informacion disponible. No se comparan resultados con otras arquitecturas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 0,1-0,3 GB para pesos en float32/float16 y batch pequeno; el modelo tiene 11,19 M de parametros.
- GPU recomendadas: cualquier GPU moderna de consumer, incluidas RTX 4090, RTX 3060, RTX 5070 Ti (la usada en entrenamiento). Tambien cabria en CPU, aunque con mayor latencia.
- Cabe en consumer GPU: si, con amplio margen; incluso en GPU integradas si se procesa por lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, servidores de inferencia basados en transformers, y conversion a otros formatos (ONNX) si se necesita latencia muy baja. No se documentan pesos GGUF ni versiones para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tiempo de entrenamiento (4,2 minutos para 30 epocas) da una idea del orden de magnitud del coste en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_0-cifar10` | 11,19 M | imagen 128 px | 92,64 % accuracy, 92,63 F1 macro | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (weights preentrenados en ImageNet) | 11,17 M | imagen 224 px (config original) | no disponible aqui; no entrenado para CIFAR-10 | MIT/Apache (segun repo original) | Hugging Face |
| Otros runs `resnet18_scratch-seed_N-cifar10` de `finetunes` | 11,19 M | imagen 128 px | no disponibles en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas CNN clasificadoras para CIFAR-10 (por ejemplo, ResNet-20 o VGG reducido) | no disponibles | no aplicable | no disponibles | no disponible | no disponible |

La comparacion relevante es con el resto de la serie de 20 semillas y con el ResNet-18 preentrenado de Microsoft: el modelo aqui documentado es el unico que combina entrenamiento desde cero en CIFAR-10 y un seed concreto documentado a nivel de commit y stack.

## Limitaciones y advertencias

- Entrenado unicamente para las 10 clases de CIFAR-10; no predice fuera de ese vocabulario.
- Especifico de entrada a 128 px con preprocesado concreto (resize 146 + center crop en evaluacion); usar otra resolucion o preprocesado degrada el rendimiento.
- No hay seleccion de modelo por validacion: se publica la ultima epoca, por lo que el resultado es el de entrenamiento completo, no el mejor checkpoint.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Al ser un modelo de vision, no tiene capacidades linguisticas, de generacion de texto ni de agentes; no debe evaluarse con metricas de LLM.
- Reproducibilidad bit a bit solo garantizada con la misma GPU y stack de software; el propio autor lo advierte.
- No se documentan sesgos de datos especificos ni riesgos de alucinacion, al no tratarse de un modelo generativo.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, sin garantias explicitas por parte del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_0-cifar10
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- Repositorio de la organizacion: https://huggingface.co/finetunes

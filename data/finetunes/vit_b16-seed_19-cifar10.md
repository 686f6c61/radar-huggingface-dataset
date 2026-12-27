# finetunes/vit_b16-seed_19-cifar10

## Resumen

`vit_b16-seed_19-cifar10` es un ajuste fino completo del Vision Transformer `google/vit-base-patch16-224-in21k` sobre el conjunto de datos CIFAR-10 (10 clases), publicado por el usuario `finetunes`. Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros, y que solo difieren en la semilla de ajuste fino. Su proposito es el estudio de la multiplicidad predictiva: medir hasta que punto dos modelos con el mismo rendimiento agregado discrepan en predicciones individuales.

El modelo tiene 85,8 millones de parametros, entrada de imagen de 224x224 px con parches de 16x16, y una tarea de clasificacion de imagenes en 10 clases. Declara un 98,55 % de exactitud y un F1 macro de 98,55 % en el split de prueba de CIFAR-10. El ajuste fino es corto (3 epocas, 6 minutos en una RTX 5070 Ti), sin seleccion de modelo intermedio: se publica el estado tras la ultima epoca.

Su interes no es competitivo frente a los grandes modelos de vision actuales, sino metodologico: la serie de 20 semillas, junto con los artefactos publicados (`eval_logits.npy` y `eval_embeddings.npy`), permite reproducir analisis de varianza en predicciones por muestra y de estabilidad del clasificador con un presupuesto de entrenamiento minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, parches de 16x16 px, entrada de 224x224 px) |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (modelo denso, no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible (los pesos se publican en `safetensors`; no se declaran variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (libreria `transformers`) |

| Otros datos | Valor |
|---|---|
| Modelo base | `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) |
| Conjunto de datos | `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), 10 clases |
| Tarea | `image-classification` |
| Tamano del repositorio | 0,3 GB |
| Semilla de ajuste fino | 19 |
| Descargas y likes | 0 y 0 en el momento de la consulta |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer base de Google preentrenado en ImageNet-21k a resolucion 224 px, con parches de 16x16. El ajuste fino es completo (todos los pesos del encoder) y sustituye la cabeza de clasificacion original por una nueva de 10 clases. La entrada es de 224 px: durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimension a 256 px y recorte central.

El entrenamiento dura 3 epocas con tamano de lote 64, optimizador AdamW con tasa de aprendizaje 3e-05, decaimiento de peso 0,05 (excluido en sesgos y capas de normalizacion), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hay seleccion de modelo por validacion: se publica el estado de la ultima epoca. El tiempo total de entrenamiento registrado es de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La trazabilidad es inusualmente detallada. Se documentan las versiones exactas de las dependencias (`accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1), el commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`) y la semilla 19, que controla la inicializacion de la cabeza, el aumento de datos, el dropout y el orden de las muestras. Se habilitaron algoritmos deterministas. Una advertencia relevante: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, cuya pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; la reproducibilidad exacta requiere el mismo kernel, y con `USE_HUB_KERNELS=0` el resultado varia ligeramente. Ademas, se publican `eval_logits.npy` (logits de todo el split de prueba en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para esas mismas muestras).

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, ave, gato, ciervo, perro, rana, caballo, barco y camion).
- Extraccion de caracteristicas: los embeddings previos a la cabeza lineal son recuperables y el propio encoder sirve como extractor visual de proposito general.
- Inferencia por lotes y en un solo ejemplo mediante `transformers` (`pipeline("image-classification")`).
- Compatible con los endpoints de inferencia del Hub (etiqueta `endpoints_compatible`).
- Serie reproducible de 20 semillas para analisis comparativos de predicciones por muestra.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, audio, tool calling ni modo de pensamiento: es un clasificador puro.

## Casos de uso

- Estudios de multiplicidad predictiva: la serie de 20 semillas con los mismos datos e hiperparametros permite medir cuantas muestras del split de prueba cambian de prediccion entre semillas y estimar la varianza del clasificador para cada ejemplo usando `eval_logits.npy`.
- Analisis de incertidumbre y calibracion: los logits y embeddings por ejemplo publicados permiten ajustar temperaturas, matrices de confusion o metodos de deteccion de fuera de distribucion sin reentrenar.
- Extraccion de caracteristicas visuales: el encoder ViT preentrenado en ImageNet-21k y ajustado en CIFAR-10 sirve como extractor de 768 dimensiones para clasificadores ligeros, recuperacion por similitud o agrupamiento en imagenes de baja resolucion.
- Prototipado rapido de vision: con 6 minutos de entrenamiento en una GPU de consumo, el flujo completo (datos, script, configuracion y `uv.lock`) es replicable para validar metodologias de ajuste fino antes de escalar a datasets mayores.
- Docencia y formacion: el repositorio documenta versiones exactas, semillas, hardware y el efecto de un kernel GELU sustituto, lo que constituye un caso practico solido de reproducibilidad bit a bit en aprendizaje profundo.
- Referencia base en comparativas de robustez: al publicarse 20 variantes identicas salvo la semilla, se puede usar como control para cuantificar cuanto de una diferencia observada proviene del ruido de entrenamiento y no de un cambio de arquitectura o datos.
- Evaluacion de infraestructura de inferencia: un clasificador ViT-B/16 de 85,8 millones de parametros y 0,3 GB en disco es una carga de trabajo ligera para probar despliegues con `transformers`, endpoints o servidores de produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Dataset y split | Valor |
|---|---|---|
| Accuracy | `uoft-cs/cifar10`, split `test` | 0,9855 |
| Macro F1 | `uoft-cs/cifar10`, split `test` | 0,9855 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,35 GB solo para pesos, mas activaciones; con bf16/float16 se situa alrededor de 0,2 GB de pesos. El repositorio ocupa 0,3 GB en disco.
- Entrenamiento registrado: 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, en bf16.
- Cabe sin problema en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM es suficiente, incluida una RTX 3060, una RTX 4090 o una GTX 1660 de 6 GB; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, TensorFlow/ONNX mediante exportacion no documentada, y los endpoints de inferencia del Hub (la model card etiqueta el modelo como compatible). No se declaran integraciones especificas con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion publicada.
- Requisito de software: `transformers` 5.27.1 y, si se instala el paquete `kernels`, se descarga el kernel `kernels-community/activation`; la reproduccion bit a bit exige el mismo kernel y la misma GPU y pila de software.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto/alcance | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_19-cifar10` | 85,8 M | 224x224 px | Clasificacion en 10 clases de CIFAR-10 | 98,55 % accuracy, 98,55 % F1 macro en el test de CIFAR-10 (no verificado) | Apache 2.0 | Hugging Face, `safetensors`, `transformers` |
| `google/vit-base-patch16-224-in21k` | 85,8 M | 224x224 px | Clasificacion en ImageNet-21k; sin cabeza ajustada a CIFAR-10 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/vit_b16-seed_*-cifar10` | 85,8 M | 224x224 px | Clasificacion en 10 clases de CIFAR-10 | no disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros modelos sobre CIFAR-10 para una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo clasifica las 10 categorias de CIFAR-10; cualquier imagen fuera de esas clases se forzara a una de ellas, sin opcion de rechazo.
- Las imagenes son de baja resolucion y se reescalan a 224 px; el rendimiento en imagenes de alta resolucion, escenas complejas, deteccion o segmentacion no esta evaluado.
- Riesgo de alucinacion como falsos positivos: al ser un clasificador de clases cerradas, la salida no lleva incertidumbre ni abstenccion; en produccion conviene calibrar los logits (que se publican) o aplicar umbrales de confianza.
- Los resultados (98,55 % de exactitud y F1 macro) estan declarados por el autor y marcados como no verificados; no se han replicado de forma independiente.
- El ajuste dura 3 epocas sin seleccion de modelo por validacion, por lo que no hay garantia de que el estado publicado generalice mejor que una epoca anterior.
- La reproducibilidad bit a bit depende de la GPU, del stack de software y del kernel GELU del Hub; con `USE_HUB_KERNELS=0` el resultado cambia ligeramente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos y las limitaciones del preentrenamiento en ImageNet-21k; no hay auditoria de sesgos declarada.
- Sin descargas ni likes en la fecha de consulta: no existe evidencia de uso comunitario ni de validacion por terceros.
- No es un modelo multimodal conversacional; no admite texto, preguntas ni instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_19-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation

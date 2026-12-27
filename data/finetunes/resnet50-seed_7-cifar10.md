# finetunes/resnet50-seed_7-cifar10

## Resumen

`resnet50-seed_7-cifar10` es un ajuste fino completo de la red convolucional `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases), publicado por el usuario `finetunes` en Hugging Face. El modelo resuelve una tarea acotada de clasificacion de imagenes a 224 px con entrada RGB y salida de 10 clases, y forma parte de una familia de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino.

Su relevancia no es tanto el rendimiento absoluto como el proposito experimental: la coleccion esta disenada para estudiar multiplicidad predictiva, es decir, el grado de desacuerdo entre modelos igualmente validos en la misma tarea. Para ello el repositorio publica, ademas de los pesos, los logits de todo el split de test (`eval_logits.npy`) y las embeddings de entrada de la ultima capa lineal (`eval_embeddings.npy` en float16).

La arquitectura es una ResNet-50 estandar con 23.581.642 parametros de pesos completos, entrenada durante 3 epocas con AdamW en bf16 sobre una NVIDIA GeForce RTX 5070 Ti, con un coste de entrenamiento de 3,5 minutos. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual, `microsoft/resnet-50`) |
| Parametros totales | 23.581.642 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 224 x 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizacion oficial documentada) |
| Idiomas soportados | no disponible (no aplica; tarea de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via `transformers`), con ficheros auxiliares NumPy: `eval_logits.npy`, `eval_embeddings.npy` (float16) |

## Arquitectura y entrenamiento

El modelo es una ResNet-50 clasica de 23,58 millones de parametros con nueva cabeza de clasificacion de 10 salidas, ajustada de extremo a extremo sobre `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`). Los datos provienen de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando con el split `train` y evaluando en `test`. El preprocesado usa entradas de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluacion, redimensionado a 256 y recorte central.

El ajuste fino se realizo durante 3 epocas con tamano de lote 64, AdamW con lr 0,0003, weight decay 0,05 (excluido en sesgos y normalizaciones), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No se aplico seleccion de modelo: se publica el modelo tras la ultima epoca. La ejecucion empleo una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18, `torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5 y `scikit-learn` 1.10.0. Se habilitaron algoritmos deterministas, si bien la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

La semilla documentada es la 7, que controla inicializacion de la cabeza, aumento de datos, dropout y orden de datos. El codigo, la configuracion y el `uv.lock` completos estan en el directorio `training/` del repositorio, con commit `a7a435d982a734732e9a7c268fb509f26012785d`.

## Capacidades

- Clasificacion de imagenes en 10 clases predefinidas de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia directa mediante `transformers` con el pipeline `image-classification`.
- Extraccion de caracteristicas a traves de las embeddings de entrada de la ultima capa lineal, disponibles para el split de test en `eval_embeddings.npy`.
- Analisis de multiplicidad predictiva: los logits por ejemplo (`eval_logits.npy`, en orden del dataset) permiten comparar decisiones entre las 20 semillas.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, modo de pensamiento ni procesamiento de audio.
- No se documenta soporte multilingue ni ninguna capacidad multimodal mas alla de la entrada de imagen.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar, con los logits de `eval_logits.npy` de las 20 semillas, cuantos ejemplos de test cambian de etiqueta segun la semilla y con que margen, para medir el desacuerdo entre modelos equivalentes.
- Auditoria de robustez de clasificadores de imagen: usar las embeddings de 2048 dimensiones (`eval_embeddings.npy`) para analizar la geometria del espacio de caracteristicas y la separacion entre clases mediante tecnicas como t-SNE, UMAP o clasificadores lineales de sondas.
- Prototipado rapido de pipelines de vision: servir el modelo con el pipeline `image-classification` de `transformers` para validar flujos de preprocesado (resize 256 + center crop) antes de escalar a clasificadores mayores.
- Referencia docente y de reproducibilidad: el repositorio incluye codigo completo, configuracion, `uv.lock` y versiones exactas de dependencias, lo que permite reproducir de principio a fin un ajuste fino de 3,5 minutos en una GPU de consumo.
- Generacion de conjuntos de datos etiquetados de bajo coste: clasificar imagenes de 10 categorias con un modelo de 0,1 GB y 23,6 millones de parametros apto para CPU, util como preetiquetador en procesos de anotacion.
- Investigacion sobre calibracion y confianza: al disponer de logits por ejemplo, se pueden ajustar tecnicas de calibracion (temperature scaling) y comparar su estabilidad entre semillas.
- Integracion en entornos restringidos: el tamano reducido del repositorio (0,1 GB) y la licencia Apache 2.0 facilitan su despliegue en contenedores pequenos o dispositivos con recursos limitados para tareas de clasificacion de 10 clases.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub) sobre el split `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9673 |
| Macro F1 | 0,9672 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni cifras de latencia o throughput. El autor declara que los valores del benchmark son resultado de una evaluacion no verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato publicado. Con 23,58 millones de parametros en fp32 (unos 94 MB de pesos) se espera un consumo muy por debajo de 1 GB en fp32 y del orden de 50 MB en fp16/bf16, pero es una estimacion derivada del numero de parametros, no un dato del autor.
- GPU recomendadas: no hay recomendacion documentada. La unica GPU indicada en el repositorio es la empleada para el entrenamiento (NVIDIA GeForce RTX 5070 Ti, 3,5 minutos para 3 epocas). Cualquier GPU moderna es suficiente para inferencia.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo, e incluso en CPU, dado el tamano de 0,1 GB del repositorio.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; no se documentan otros runners como vLLM, llama.cpp o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato de tiempo es el de entrenamiento (3,5 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Longitud de contexto | Licencia | Accuracy CIFAR-10 | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_7-cifar10` | 23.581.642 | no aplica (entrada 224 x 224 px) | Apache 2.0 | 0,9673 (test) | Hugging Face, safetensors |
| `microsoft/resnet-50` (modelo base, sin ajuste a CIFAR-10) | 23,5 M aprox. | no aplica | Apache 2.0 | no disponible | Hugging Face |
| Otras semillas de la coleccion `finetunes` (seed 0 a 19) | 23.581.642 | no aplica | Apache 2.0 | no disponible para semillas concretas | Hugging Face |
| Otras arquitecturas de clasificacion de imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la unica referencia cuantitativa es el resultado del propio modelo.

## Limitaciones y advertencias

- El modelo solo clasifica las 10 clases de CIFAR-10; sobre imagenes de dominio distinto (resolucion, objetos o estilo diferentes) el comportamiento no esta documentado.
- La evaluacion se realizo sobre CIFAR-10 reescalado a 224 px con resize 256 y recorte central; aplicar otro preprocesado puede degradar el rendimiento.
- Los resultados de accuracy (0,9673) y macro F1 (0,9672) estan declarados como no verificados en el Hub: no han sido reproducidos por un tercero.
- No hubo seleccion de modelo por validacion: se publica el estado tras la ultima epoca, por lo que no se aplico ningun criterio de early stopping ni de mejor checkpoint.
- La reproducibilidad bit a bit solo esta garantizada con la misma GPU (RTX 5070 Ti) y la misma pila de software documentada; en otro hardware se esperan pequenas diferencias.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un clasificador, el riesgo relevante es de clasificacion erronea, no de invencion de contenido.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero no se ofrecen garantias ni soporte del autor.
- El modelo forma parte de una coleccion de 20 ejecuciones; para resultados agregados debe consultarse la coleccion completa y no esta semilla aislada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/finetunes/resnet50-seed_7-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Directorio de codigo de entrenamiento del repositorio: `training/` (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, demos) para este modelo.

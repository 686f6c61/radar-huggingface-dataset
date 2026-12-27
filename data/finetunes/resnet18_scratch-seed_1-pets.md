# finetunes/resnet18_scratch-seed_1-pets

## Resumen
`resnet18_scratch-seed_1-pets` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (sin pesos preentrenados) sobre el conjunto de datos Oxford-IIIT Pet, que contiene 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` dentro de una serie reproducible de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento.

El objetivo del modelo no es maximizar la precision, sino servir como artefacto para estudiar multiplicidad predictiva: al disponer de 20 modelos identicos en todo salvo la semilla, se puede medir la variabilidad de las predicciones y la incertidumbre del proceso de entrenamiento. El repositorio acompana los pesos con `eval_logits.npy` y `eval_embeddings.npy`, que contienen las salidas y las caracteristicas de la ultima capa lineal para cada ejemplo del conjunto de test.

Con 11,2 millones de parametros y una entrada de 128x128, el modelo cabe con holgura en cualquier GPU de consumo y se infiere en milisegundos, lo que lo hace adecuado como linea base ligera y como material docente o de investigacion sobre reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales, config de `microsoft/resnet-18`) |
| Parametros totales | 11.205.093 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 128x128 px) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, no textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo replica la configuracion de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) con inicializacion aleatoria, sin cargar pesos preentrenados. La entrada es de 128 px; durante el entrenamiento se aplico `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal, y en evaluacion un redimensionado a 146 px seguido de recorte central.

El entrenamiento duro 60 epocas con batch 64, optimizador AdamW con learning rate 0,001, weight decay 0,05 (no aplicado a sesgos ni normalizaciones), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast bf16. No se realizo seleccion de modelo: se publica el estado tras la ultima epoca. El dataset empleado es `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), con split `train` para entrenamiento y `test` para evaluacion. La semilla de entrenamiento es 1, fijando inicializacion, aumentos de datos, dropout y orden de los datos; el tiempo total de entrenamiento fue de 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. No se menciona RLHF ni tecnicas de alineacion, algo esperable en un modelo de vision.

## Capacidades
- Clasificacion de imagenes en 37 clases de razas de perros y gatos del dominio Oxford-IIIT Pet.
- Inferencia directa via `pipeline("image-classification")` de transformers.
- Exposicion de logits (`eval_logits.npy`) y embeddings de la penultimate capa (`eval_embeddings.npy`, float16) para el split de test, util para analisis de incertidumbre y multiplicidad predictiva.
- Entrenamiento reproducible con algoritmos deterministas sobre un stack de software fijado (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues o de vision general (es una CNN de clasificacion acotada a su dominio).

## Casos de uso
- Estudio de multiplicidad predictiva: comparar las predicciones de esta semilla con las otras 19 del mismo experimento (semillas 0-19) para cuantificar cuanto varian las decisiones del modelo ante datos identicos.
- Linea base en experimentos de vision: usar el 0,6323 de accuracy y 0,6296 de macro F1 como referencia frente a modelos preentrenados o con aumentos de datos mas agresivos.
- Docencia y formacion: demostrar de forma practica el efecto de la semilla de entrenamiento y la importancia de fijar determinismo en pipelines de deep learning, con un entrenamiento de apenas 2,4 minutos.
- Prototipado rapido de clasificadores de mascotas: integrar el pipeline de transformers en una aplicacion de demostracion que catalogue imagenes de perros y gatos en las 37 razas del dataset.
- Analisis de incertidumbre con embeddings: emplear `eval_embeddings.npy` para estudiar la geometria del espacio de caracteristicas o entrenar clasificadores alternativos sobre la ultima capa.
- Validacion de infraestructura de entrenamiento reproducible: verificar que un entorno concreto (CUDA, cuDNN, versiones fijadas) produce resultados equivalentes bit a bit al commit publicado.
- Benchmark de despliegue ligero: servir el modelo via transformers o exportarlo a ONNX para medir latencia y throughput en CPU o GPU de gama baja.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (split `test` de `timm/oxford-iiit-pet`, no verificados por terceros):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet (test) | Accuracy | 0,6323 |
| Image Classification | timm/oxford-iiit-pet (test) | Macro F1 | 0,6296 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 11,2 millones de parametros; en fp32 ocupa unos 45 MB de pesos, por lo que la huella en GPU es inferior a 500 MB incluyendo activaciones para batch pequeno.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entreno en una NVIDIA GeForce RTX 5070 Ti (2,4 minutos para 60 epocas), pero el modelo cabe tambien en GPUs de gama baja como GTX 1650 o incluso en iGPU.
- Cabe en GPU de consumo: si, con enorme margen; tambien es viable en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de transformers, exportacion a ONNX o TorchScript, y servidores tipo TorchServe; para modelos CNN pequenos, ONNX Runtime suele ofrecer la mejor latencia en CPU.
- Latencia y throughput estimados: no disponibles como mediciones publicadas; por tamano y resolucion (128x128) se espera inferencia en el orden de milisegundos por imagen en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Accuracy en pets (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_1-pets (este) | 11,2 M | imagen 128x128 | 0,6323 | Apache-2.0 | Hugging Face (0 descargas) |
| Otras semillas de la misma serie (seed_0 ... seed_19) | 11,2 M | imagen 128x128 | no disponible en esta ficha | Apache-2.0 | Hugging Face (repositorio del autor `finetunes`) |
| microsoft/resnet-18 | ~11,7 M | imagen variable | no disponible | Apache-2.0 | Hugging Face (pesos preentrenados en ImageNet) |
| ResNet-50 en timm | ~25,6 M | imagen variable | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a modelos de la misma familia porque no hay datos de rendimiento de las alternativas en el conjunto Oxford-IIIT Pet en la informacion disponible.

## Limitaciones y advertencias
- Precision moderada: 0,6323 de accuracy sobre 37 clases indica que el modelo comete errores frecuentes, coherente con un entrenamiento desde cero y solo 60 epocas.
- Dominio acotado: solo clasifica las 37 razas de Oxford-IIIT Pet; no generaliza a otras categorias ni tareas de vision.
- No se ha realizado seleccion de modelo ni validacion: se publica la ultima epoca, por lo que puede haber sobreajuste respecto al split de entrenamiento.
- Los resultados de benchmarks estan sin verificar (`verified: false`) y son declarados por el autor.
- La equivalencia bit a bit solo se garantiza en la misma GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1); en otro hardware el determinismo puede romperse.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- Riesgo de sesgo heredado del dataset Oxford-IIIT Pet (distribucion de razas, condiciones de fotografia), no cuantificado en la informacion disponible.
- Modelo de investigacion con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni soporte del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_1-pets
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet18_scratch-seed_1-pets/tree/main/training)
- Commit de arquitectura: 65a5785d9156231087c481e0c7dd33a5ff6f7e3e (`microsoft/resnet-18`)
- Commit del dataset: 089695c834a7deb60505b7cc506672db1c31a6aa (`timm/oxford-iiit-pet`)
- Commit del repositorio del modelo: a7a435d982a734732e9a7c268fb509f26012785d

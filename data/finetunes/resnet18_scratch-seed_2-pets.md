# finetunes/resnet18_scratch-seed_2-pets

## Resumen

`resnet18_scratch-seed_2-pets` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos Oxford-IIIT Pet en su variante de 37 clases. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de vision.

El modelo cuenta con 11.205.093 parametros y esta pensado como pieza de un experimento de reproducibilidad mas que como un clasificador listo para produccion: alcanza una precision de 0,634 y un F1 macro de 0,6319 en el split de prueba. Su interes radica en que permite comparar hasta 20 modelos identicos salvo por la semilla, junto con los logits y las embeddings del penultimo nivel publicados por ejemplo de test.

Se distribuye en formato safetensors para la libreria `transformers` bajo licencia Apache 2.0, con entrada fija de 128 px y sin datos declarados de idiomas ni de contexto (no aplica, al ser un modelo de vision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, `microsoft/resnet-18`, config sin pesos preentrenados) |
| Parametros totales | 11.205.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada de 128 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional ResNet-18 estandar, tomada unicamente como configuracion desde `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) e inicializada de forma aleatoria. El entrenamiento se realizo sobre `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), usando el split `train` para ajuste y el split `test` para evaluacion, con 37 clases de razas de mascotas.

El preprocesado emplea imagenes de 128 px: en entrenamiento, RandomResizedCrop con escala [0.35, 1.0] y flip horizontal; en evaluacion, resize a 146 px y center crop. El regimen de entrenamiento fue de 60 epocas, batch de 64, optimizador AdamW con tasa de aprendizaje 0,001, weight decay 0,05 (sin aplicarlo a sesgos ni capas de normalizacion), warmup del 10 % seguido de decaimiento coseno, gradiente clipping de 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el resultado de la ultima epoca. El tiempo total de entrenamiento fue de 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti.

La semilla de entrenamiento (inicializacion de pesos, aumentos de datos, dropout y orden de datos) es la 2. El repositorio incluye el codigo, la configuracion y el `uv.lock` completos en el directorio `training/`, ademas de dos ficheros auxiliares: `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la ultima capa lineal para los mismos ejemplos). Con algoritmos deterministas activados, se espera igualdad bit a bit solo en la misma GPU y el mismo stack de software (CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1, entre otros).

## Capacidades

- Clasificacion de imagenes de mascotas en 37 clases del dataset Oxford-IIIT Pet.
- Extraccion de caracteristicas: las embeddings del penultimo nivel se publican en float16 para todos los ejemplos de test.
- Carga directa mediante `pipeline("image-classification")` de `transformers`.
- Inferencia en bf16 soportada por la configuracion de entrenamiento declarada.
- Entrada fija de 128 px (con resize 146 y center crop en evaluacion).
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modalidades distintas de la imagen.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de las 20 semillas para identificar ejemplos donde los modelos discrepan, usando los logits y embeddings publicados por ejemplo.
- Analisis de calibracion y confianza: los logits de test permiten calcular la entropia de la distribucion de salida y correlacionarla con la correccion del modelo.
- Linea base de referencia para transfer learning: sirve como punto de partida (accuracy 0,634) frente al que medir mejoras con pesos preentrenados o resoluciones mayores.
- Prototipo de clasificador de razas de mascotas: integrable en una demo local con `transformers` para pruebas de concepto offline y validacion de pipeline de datos.
- Validacion de reproducibilidad: dado el codigo y el lockfile incluidos, permite reejecutar el entrenamiento en una RTX 5070 Ti con el stack fijado y verificar igualdad bit a bit.
- Extraccion de embeddings para agrupamiento o recuperacion visual: las embeddings de 512 dimensiones de la capa previa al clasificador pueden usarse para similitud entre imagenes de mascotas.
- Auditoria de conjuntos de datos: comparar rendimiento por raza (F1 macro 0,6319) para detectar clases con manejo deficiente en Oxford-IIIT Pet.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (split `test` de `timm/oxford-iiit-pet`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6340 |
| Macro F1 | 0,6319 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 11,2 millones de parametros, la inferencia en float32 ocupa aproximadamente 45 MB de pesos, por lo que cualquier GPU de consumo es suficiente.
- GPU recomendadas para entrenamiento: se documento el entrenamiento en una NVIDIA GeForce RTX 5070 Ti (2,4 minutos para 60 epocas).
- Cabe en GPU de consumo: si, con enorme margen; tambien en CPU.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), exportacion a ONNX o TorchScript no documentada; integracion en vLLM, llama.cpp o Ollama no aplica (modelo de vision clasico).
- Latencia y throughput: no disponibles en la model card; dada la arquitectura y el peso, son propios de una ResNet-18 a 128 px.

## Comparativa con modelos similares

| Modelo | Parametros | Preentrenado | Entrada | Accuracy en pets (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| resnet18_scratch-seed_2-pets (este) | 11,2 M | No (scratch) | 128 px | 0,6340 | Apache 2.0 | Hugging Face |
| resnet18_scratch (otras semillas 0-19) | 11,2 M | No (scratch) | 128 px | no disponible para semillas individuales | Apache 2.0 | Hugging Face |
| microsoft/resnet-18 | 11,7 M (no disponible en esta busqueda) | Si (ImageNet) | variable | no disponible | Apache 2.0 (modelo original) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables extraidos en la informacion proporcionada; las cifras de parametros de las alternativas deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Precision moderada (0,634 de accuracy y 0,6319 de F1 macro): es una linea base de entrenamiento desde cero, no un clasificador competitivo frente a modelos preentrenados.
- No se realizo seleccion de modelo: el checkpoint publicado corresponde a la epoca 60 y podria no ser el mejor en validacion.
- Al ser un modelo de vision no tiene sesgos linguisticos declarados, pero hereda los sesgos y desequilibrios de razas presentes en Oxford-IIIT Pet.
- Riesgo de alucinacion no aplica en sentido generativo, aunque si puede producir clasificaciones erroneas con confianza (logits no calibrados estandar).
- No se declara ningun tipo de cuantizacion ni soporte para otros formatos distintos de safetensors.
- Resolucion fija bajo (128 px) limita la capacidad de discriminar razas con diferencias sutiles.
- La reproducibilidad bit a bit solo esta garantizada en la misma GPU (RTX 5070 Ti) y el mismo stack de software.
- Uso comercial permitido por la licencia Apache 2.0; deben revisarse las condiciones del dataset Oxford-IIIT Pet para usos derivados.
- Repositorio sin descargas ni "likes" en el momento de la consulta: no hay evidencia de uso o validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_2-pets
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Commit de arquitectura: 65a5785d9156231087c481e0c7dd33a5ff6f7e3e
- Commit del dataset: 089695c834a7deb60505b7cc506672db1c31a6aa
- Commit del repo: a7a435d982a734732e9a7c268fb509f26012785d

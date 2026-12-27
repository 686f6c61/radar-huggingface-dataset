# finetunes/resnet50-seed_16-cifar10

## Resumen

`resnet50-seed_16-cifar10` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases), publicado por el usuario `finetunes` en Hugging Face. Se trata de una red neuronal convolucional ResNet-50 de 23,58 millones de parametros entrenada para clasificacion de imagenes de 224 px de entrada, con una nueva cabeza de clasificacion de 10 salidas.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros que difieren unicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de multiplicidad predictiva: disponer de modelos equivalentes en rendimiento pero con predicciones divergentes en los mismos ejemplos de test. El repositorio incluye ademas los logits (`eval_logits.npy`) y las embeddings de la ultima capa (`eval_embeddings.npy` en float16) para todos los ejemplos del split de test, en el orden del dataset.

Es relevante para investigadores que necesiten analizar incertidumbre, calibracion y desacuerdo entre modelos, y para desarrolladores que quieran un clasificador CIFAR-10 ligero y facilmente desplegable con el ecosistema `transformers`. El entrenamiento completo tardo 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti, lo que lo convierte en un caso reproducible y economico de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red convolucional residual) |
| Parametros totales | 23.581.642 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion generica de transformers, no documentada) |
| Idiomas soportados | no disponible (no aplica, modelo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ResNet-50 estandar de `transformers` con backbone heredado de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y una nueva cabeza de clasificacion lineal para las 10 clases de CIFAR-10. Se realizo un ajuste fino completo de todos los parametros. Las entradas se procesan a 224 px: en entrenamiento con `RandomResizedCrop` de escala [0,5; 1,0] y volteo horizontal aleatorio; en evaluacion con resize a 256 y recorte central.

El entrenamiento se ejecuto sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) durante 3 epocas, con batch de 64, optimizador AdamW a tasa de aprendizaje 0,0003, weight decay de 0,05 (no aplicado a sesgos ni normalizaciones), warmup del 10%, decaimiento coseno, clipping de gradiente de 1,0 y autocast en bf16. No se hizo seleccion de modelo: se publica el modelo tras la ultima epoca. La semilla de ajuste fino es 16, que afecta a la inicializacion de la cabeza, al orden de los datos y al dropout. El codigo, la configuracion y el `uv.lock` completos estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Generacion de logits y embeddings de la capa previa a la ultima lineal.
- Compatible con el pipeline `image-classification` de `transformers` y con `endpoints_compatible`.
- Inferencia reproducible en el mismo hardware y stack de software (algoritmos deterministas activados).
- Participa en un conjunto de 20 modelos de semillas distintas 0-19 para estudios de multiplicidad predictiva y comparacion de predicciones.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni procesamiento de texto; no aplica multimodalidad de lenguaje.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo con los de las otras 19 semillas para medir el desacuerdo entre ejecuciones equivalentes en rendimiento.
- Clasificacion de imagenes de bajo coste en produccion: un ResNet-50 de 23,6 M de parametros corre en CPU con latencia util para tareas de filtrado previo o etiquetado masivo.
- Educacion e investigacion: referencia reproducible (no se realiza seleccion de modelo, epoca fija, semilla documentada) para practicas de fine-tuning.
- Punto de partida para tecnicas de calibracion y cuantificacion de incertidumbre: incluye logits y embeddings del split de test en formato `npy` listos para analisis.
- Deteccion de brecha de dominio: al estar entrenado con aumento de datos RandResizedCrop y volteo horizontal, puede servir como linea base al evaluar imagenes fuera de CIFAR-10.
- Integracion en pipelines de vision: `pipeline("image-classification")` permite usarlo como componente de un flujo mayor de analisis de imagenes con muy poco codigo.
- Benchmark de reproducibilidad: referencia con versiones de paquetes fijadas y `uv.lock` para validar entornos de entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el split `test` de CIFAR-10:

| Modelo | Accuracy | Macro F1 | Dataset | Split |
|---|---|---|---|---|
| resnet50-seed_16-cifar10 | 0,9652 | 0,9652 | cifar10 | test |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc., no aplican a un modelo de clasificacion de imagen) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (modelo de 0.1 GB en repositorio y 23,58 M de parametros); cifras de cuantizacion no documentadas.
- GPU recomendadas: cualquier GPU消費era moderna es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2).
- Cabe en GPUs de consumo: si, tambien en CPU y en entornos sin GPU, dada la escala del modelo.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, integracion en endpoints (etiqueta `endpoints_compatible`), exportacion a otros formatos no documentada en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; como referencia cualitativa, un entrenamiento de 3,5 minutos para 3 epocas sobre CIFAR-10 indica un coste de inferencia muy bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento test CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_16-cifar10 | 23,58 M | imagen 224x224 px | Accuracy 0,9652, macro F1 0,9652 (autor, no verificado) | apache-2.0 | Hugging Face |
| microsoft/resnet-50 (base) | 25,56 M aprox. (no disponible en la info) | imagen 224x224 px | no disponible | apache-2.0 | Hugging Face |
| Otras semillas de la serie | 23,58 M | imagen 224x224 px | no disponibles en la informacion proporcionada | apache-2.0 | Hugging Face |

Solo se dispone de datos detallados del modelo base y de la propia serie de semillas; no se han encontrado en la informacion modelos comparables de otros autores con resultados en CIFAR-10 para esta ficha.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al entrenarse sobre CIFAR-10, sus clases y distribuciones son las del dataset, sin evaluacion fuera de dominio.
- Riesgo de alucinacion: no aplica directamente; el riesgo es asignar una clase de CIFAR-10 a imagenes que no pertenecen a ninguna de las 10 categorias.
- Limitaciones de contexto o idioma: no aplica; es un clasificador de imagenes sin capacidad de texto.
- Restricciones de licencia: apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay clausulas adicionales documentadas.
- Caveat importante: el autor declara que los resultados son reproducibles solo en el mismo hardware y stack de software (NVIDIA RTX 5070 Ti, CUDA 13.2, torch 2.16.0, transformers 5.27.1); los numeros del benchmark no estan verificados.
- No se realizo seleccion de modelo: el publicado es el de la ultima epoca, por lo que no hay garantia de que sea el punto de mejor rendimiento en validacion.
- La serie esta pensada para investigacion sobre multiplicidad predictiva; usarlo como clasificador de produccion requiere validar el comportamiento en datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_16-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10

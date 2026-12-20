# finetunes/resnet50-seed_3-pets

## Resumen

`resnet50-seed_3-pets` es un modelo de clasificacion de imagenes basado en ResNet-50 (`microsoft/resnet-50`) afinado por el usuario `finetunes` sobre el conjunto de datos `timm/oxford-iiit-pet`, que contiene 37 razas de mascotas (perros y gatos). El modelo realiza una clasificacion entre esas 37 clases a partir de imagenes de 224 px y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su interes no reside tanto en la arquitectura como en su proposito experimental: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, los mismos datos y los mismos hiperparametros, variando unicamente la semilla de afinado. El objetivo declarado es estudiar la multiplicidad predictiva (predictive multiplicity), es decir, como modelos entrenados de forma casi identica pueden discrepar en sus predicciones. El repositorio incluye ademas `eval_logits.npy` con los logits de cada ejemplo del split de test en orden de dataset, lo que facilita ese analisis.

Con 23,6 millones de parametros y un tamano de repositorio de 0,1 GB, es un modelo pequeno y ligero, adecuado para experimentos reproducibles en GPU de consumo y para servir como referencia en estudios de robustez y variabilidad entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales) |
| Parametros totales | 23.636.965 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estandar, una red convolucional con bloques residuales, adaptada con una nueva cabeza de clasificacion de 37 clases. El backbone parte de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y se realizo un afinado completo (full fine-tune) con la cabeza nueva.

El entrenamiento se llevo a cabo sobre `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), usando el split `train` para entrenar y `test` para evaluar. La entrada tiene 224 px; durante entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal, y en evaluacion resize a 256 con center crop. Se entrenaron 10 epocas con batch 32, optimizador AdamW con learning rate 0.0003, weight decay 0.05 (sin aplicarlo a biases ni a capas de normalizacion), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16.

No se realizo seleccion de modelo: se publica el modelo resultante tras la ultima epoca. La semilla de afinado (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos) es la 3. El entrenamiento completo tardo 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. El autor indica que se activaron algoritmos deterministas, esperando igualdad bit a bit solo en la misma GPU y pila de software.

## Capacidades

- Clasificacion de imagenes entre 37 clases de razas de mascotas (perros y gatos) del conjunto Oxford-IIIT Pet.
- Extraccion de caracteristicas visuales mediante el backbone ResNet-50, reutilizable para tareas de vision por computador.
- Inferencia directa con el pipeline `image-classification` de transformers.
- Salida de logits por ejemplo, documentada mediante `eval_logits.npy` en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Clasificacion de razas de mascotas en aplicaciones de consumo: el modelo identifica la raza de un perro o gato a partir de una foto, con 37 clases y una precision reportada del 92,59 % en el split de test, suficiente para apps de identificacion de mascotas.
- Estudio de multiplicidad predictiva: al ser una de cinco ejecuciones con distinta semilla, permite comparar los logits de cada semilla sobre el mismo test y medir la discrepancia entre modelos casi identicos.
- Analisis de robustez y reproducibilidad: su configuracion determinista y su codigo de entrenamiento publicado en `training/` lo hacen util como caso de estudio para validar pipelines reproducibles en vision.
- Prototipado rapido en GPU de consumo: con 23,6 millones de parametros y 0,1 GB de pesos, se puede cargar y ejecutar en una RTX 5070 Ti o similar en segundos, ideal para pruebas de concepto.
- Base para transfer learning en dominios cercanos: el backbone afinado puede reutilizarse como punto de partida para clasificar otras especies o razas con pocos datos adicionales.
- Generacion de conjuntos de logits para calibracion y analisis de incertidumbre: los logits por ejemplo permiten estudiar tecnicas de calibracion o deteccion de errores en clasificacion de imagenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `timm/oxford-iiit-pet` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9259 |
| Macro F1 | 0.9247 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB para pesos en fp32 (23,6 M de parametros equivalen a unos 95 MB en fp32) mas el overhead de activaciones de una imagen de 224 px.
- GPU recomendadas: cualquier GPU moderna; el autor entreno en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo, incluidas RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de transformers, exportacion a ONNX o TorchScript, y servidores de inferencia compatibles con transformers; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles; el entrenamiento completo de 10 epocas tardo 1,2 minutos en una RTX 5070 Ti, lo que sugiere inferencia en milisegundos por imagen en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_3-pets | 23,6 M | imagen 224x224 | accuracy 0.9259, macro F1 0.9247 (test) | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M (aproximado, no disponible en la informacion) | imagen 224x224 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seeds 0, 1, 2, 4) | 23,6 M | imagen 224x224 | no disponible en la informacion | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos comparativos de otros modelos de clasificacion de razas de mascotas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con las 37 clases de `timm/oxford-iiit-pet`; cualquier imagen fuera de esas clases se forzara a una de ellas, produciendo predicciones incorrectas.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no hay componente de texto ni multilingue; el modelo solo procesa imagenes de 224 px.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset `timm/oxford-iiit-pet` para el uso de los datos.
- Caveats para produccion: no se realizo seleccion de modelo (se publica el de la ultima epoca), los resultados de benchmarks no estan verificados por un tercero, y la reproducibilidad bit a bit solo se garantiza en la misma GPU y pila de software.
- El modelo forma parte de un estudio de multiplicidad predictiva; no esta pensado como un clasificador de produccion optimizado, sino como una ejecucion experimental reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_3-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_3-pets/tree/main/training)

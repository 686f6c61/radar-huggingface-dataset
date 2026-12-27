# finetunes/resnet50-seed_6-pets

## Resumen

`resnet50-seed_6-pets` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-50, desarrollado por el usuario `finetunes` mediante un ajuste fino completo del checkpoint `microsoft/resnet-50` sobre el conjunto de datos `timm/oxford-iiit-pet`, con 37 clases de razas de mascotas (perros y gatos). El modelo resuelve la tarea de clasificacion de razas a partir de imagenes RGB de 224x224 píxeles y se distribuye en formato `safetensors` compatible con la libreria `transformers` mediante el pipeline `image-classification`.

Su relevancia no es tanto el rendimiento absoluto como su proposito experimental: forma parte de una familia de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros que difieren unicamente en la semilla de ajuste fino, orientadas al estudio de multiplicidad predictiva. Ademas, el repositorio incluye los logits y las embeddings de la capa final para todo el split de test, lo que permite analisis reproductibles del comportamiento del modelo sin necesidad de reejecutar la inferencia. El modelo tiene 23.636.965 parametros, licencia Apache 2.0 y un tamano de repositorio de aproximadamente 0.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) |
| Parametros totales | 23.636.965 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision con entrada de 224x224 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada de imagen y salida de etiquetas de clase) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ResNet-50 con bloques residuales, una cabeza de clasificacion nueva de 37 clases y un ajuste fino completo (*full fine-tune*) del checkpoint `microsoft/resnet-50` en la revision `34c2154c194f829b11125337b98c8f5f9965ff19`. La entrada se procesa a 224x224 píxeles. El preprocesado de entrenamiento combina `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion se aplica redimensionado a 256 píxeles y recorte central (*center crop*).

El ajuste se realizo sobre el split `train` de `timm/oxford-iiit-pet` (revision `089695c834a7deb60505b7cc506672db1c31a6aa`) durante 10 epocas con batch de 32, optimizador AdamW con tasa de aprendizaje 0.0003, weight decay 0.05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente 1.0 y autocast en bf16. No se aplico seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo curso en 1.2 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

La semilla de ajuste fino utilizada (inicializacion de la cabeza, aumentacion de datos, dropout y orden de los datos) es 6. El repositorio incluye los ficheros `eval_logits.npy` (logits de cada ejemplo de test en orden de dataset) y `eval_embeddings.npy` (entrada en float16 de la ultima capa lineal), junto con el codigo de entrenamiento completo, la configuracion y el `uv.lock` en el directorio `training/`.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas del dataset Oxford-IIIT Pet.
- Extraccion de caracteristicas de imagen mediante las embeddings de la penultima capa incluidas en el repositorio.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Analisis de multiplicidad predictiva: permite comparar logits y embeddings entre las 20 semillas de la misma familia.
- Ejecucion reproducible en la misma plataforma con algoritmos deterministas habilitados.
- No soporta tool calling, agentes, generacion de texto ni razonamiento multi-paso.
- No dispone de modo de pensamiento (*thinking*), vision generativa ni audio.

## Casos de uso

- Clasificacion automatica de razas en aplicaciones veterinarias o de seguros: el modelo asigna una de las 37 razas a una imagen de 224x224 en una sola pasada convolucional, con una precision declarada del 93.05 % en test, suficiente para preetiquetado asistido.
- Triaje rapido de galerias fotograficas: integrar el pipeline `image-classification` de `transformers` para etiquetar lotes de imagenes en un servicio de fondo sin infraestructura GPU de gran escala, dado su tamano de 0.1 GB.
- Estudio academico de multiplicidad predictiva: usar los logits y embeddings incluidos junto con los de las otras 19 semillas para calcular desacuerdos entre ejecuciones sin reejecutar la inferencia.
- Docencia y reproduccion de experimentos: el repositorio incluye codigo, configuracion y `uv.lock`, de modo que un estudiante puede reentrenar el modelo en menos de dos minutos sobre una GPU de consumo.
- Base para ajustes finos adicionales: servir como punto de partida para datasets de razas o categorias animales similares, aprovechando que ya ha sido ajustado sobre imagenes de mascotas con 37 clases.
- Evaluacion de la sensibilidad al hyperparameter de semilla en pipelines de MLOps: comparar metricas por semilla (accuracy y F1 macro) para estimar la varianza del ajuste antes de fijar un modelo de produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| resnet50-seed_6-pets | timm/oxford-iiit-pet | test | Accuracy | 0.9305 |
| resnet50-seed_6-pets | timm/oxford-iiit-pet | test | Macro F1 | 0.9293 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 23.6 millones de parametros en bf16 o fp32, la inferencia cabe con holgura en cualquier GPU con 1-2 GB de VRAM, incluso con lotes moderados.
- GPU recomendadas: el autor lo entreno sobre una NVIDIA GeForce RTX 5070 Ti; para inferencia es suficiente practicamente cualquier GPU moderna, inclusive integradas.
- Cabe en GPU de consumo: si, en cualquier tarjeta actual (RTX 3060, RTX 4090, GTX 1660 o superiores) e incluso en CPU, dado el tamano reducido.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; tambien puede exportarse a `torchscript`, `onnx` o `openvino` con las herramientas estandar de Hugging Face aunque no se documenta en la model card. Latencia y throughput estimados: no disponibles.
- Tiempo de entrenamiento de referencia: 1.2 minutos en una RTX 5070 Ti con el protocolo descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_6-pets | 23.6 M | 224x224 px | Accuracy 0.9305, macro F1 0.9293 (test) | Apache 2.0 | Hugging Face (finetunes) |
| microsoft/resnet-50 | 25.6 M | 224x224 px | No disponible (modelo base sin ajustar a pets) | Apache 2.0 | Hugging Face |
| Otras semillas de la familia (seed 0-19) | 23.6 M | 224x224 px | No disponibles en esta informacion | Apache 2.0 | Hugging Face |
| Otros clasificadores de Oxford-IIIT Pet (p. ej. ResNet-34 o EfficientNet) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de cifras comparables de otros modelos del mismo dataset, por lo que la comparativa numerica con alternativas queda como no disponible.

## Limitaciones y advertencias

- El modelo solo reconoce las 37 clases del dataset Oxford-IIIT Pet; cualquier imagen fuera de ese dominio producira una etiqueta erronea con alta confianza.
- No se ha aplicado seleccion de modelo: se publica la ultima epoca, sin validacion intermedia para elegir el mejor checkpoint.
- Los datos de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`), por lo que conviene reproducirlos antes de usarlos como referencia en produccion.
- La reproducibilidad bit a bit solo se espera en la misma GPU y stack de software indicados (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1, Python 3.13.18).
- No hay informacion sobre sesgos demograficos ni geograficos; al tratarse de un dataset de mascotas el riesgo de sesgo por raza o variedad fotografica es plausible pero no esta medido.
- Riesgo de alucinacion en sentido estricto no aplica (no es un modelo generativo), pero si hay riesgo de falsos positivos en clasificacion fuera de dominio.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de licencia y las atribuciones.
- No se documentan cuantizaciones soportadas ni pruebas de despliegue en produccion con latencias medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_6-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet

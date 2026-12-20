# finetunes/multiberts-seed_0-ag_news

## Resumen

`finetunes/multiberts-seed_0-ag_news` es un modelo de clasificacion de texto basado en BERT, obtenido al ajustar `google/multiberts-seed_0` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias en ingles clasificadas en cuatro categorias (World, Sports, Business y Sci/Tech). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (seeds 0 a 4) disenadas para estudiar la variacion entre semillas tanto en el preentrenamiento como en el ajuste fino.

El modelo tiene 109.485.316 parametros y una ventana de contexto maxima de 128 tokens durante el entrenamiento (las entradas se truncan a esa longitud). Su relevancia es metodologica mas que de producto: al fijar la semilla de preentrenamiento de MultiBERTs y la semilla de ajuste fino al mismo valor `k`, permite medir cuanto de la varianza en el resultado final proviene de cada fuente de aleatoriedad, algo util para investigacion en reproducibilidad de modelos de lenguaje.

Se distribuye en formato safetensors bajo licencia Apache 2.0, con 0 descargas y 0 likes en el momento de la consulta, y esta etiquetado como compatible con text-embeddings-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) |
| Parametros totales | 109.485.316 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), un checkpoint BERT preentrenado con la semilla 0 dentro del proyecto MultiBERTs de Google. Sobre esa base se anade una cabeza de clasificacion para cuatro clases y se ajusta sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), usando el split `train` para entrenamiento y `test` para evaluacion.

El ajuste fino se realizo durante 2 epocas con batch de 32 y acumulacion de gradientes de 1, optimizador AdamW con learning rate 2e-05, weight decay 0.01, scheduler lineal con 6% de warmup y precision bf16. No hubo seleccion de modelo: se publica el checkpoint tras la ultima epoca. El entrenamiento completo duro 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18 y Linux. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y la misma pila de software.

La innovacion del conjunto es la trazabilidad: la semilla de preentrenamiento (MultiBERTs) y la semilla de ajuste fino (inicializacion de la cabeza, dropout y orden de los datos) coinciden en el valor 0, de modo que las cinco ejecuciones de la serie varian simultaneamente ambas fuentes de aleatoriedad. El codigo, la configuracion y el `uv.lock` completos estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion de texto en cuatro categorias sobre noticias en ingles (World, Sports, Business, Sci/Tech).
- Generacion de etiquetas con puntuacion de confianza mediante la pipeline `text-classification` de transformers.
- Entrada de hasta 128 tokens; las secuencias mas largas se truncan.
- No dispone de generacion de texto, razonamiento multi-paso, codigo ni matematicas: es un encoder discriminativo.
- No soporta tool calling ni function calling.
- No soporta uso como agente ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No tiene modo de razonamiento, vision ni audio.

## Casos de uso

- Clasificacion de titulares de noticias en un agregador: el modelo asigna una de las cuatro categorias de AG News a cada titular en una sola pasada, con una precision declarada del 94,74% en el split de test, suficiente para enrutar contenidos hacia secciones.
- Etiquetado de corpus para investigacion: al ser parte de una serie de cinco semillas, permite estimar la varianza del rendimiento de un clasificador BERT sobre AG News y reportar intervalos en lugar de un unico numero.
- Filtrado previo en pipelines de datos: se puede usar como primer filtro para separar noticias de negocios o tecnologia antes de aplicar modelos mas costosos, dado que la inferencia con 109M de parametros es barata.
- Baseline reproducible en articulos y tesis: el repositorio incluye semillas, commits, versiones de librerias y hardware, lo que facilita reproducir el resultado y comparar tecnicas de ajuste fino sobre el mismo punto de partida.
- Servicio de inferencia ligero: al ser compatible con text-embeddings-inference y endpoints, se puede desplegar como microservicio de clasificacion en CPU o GPU pequena para volúmenes moderados de texto.
- Analisis de sensibilidad a la semilla en docencia: los cinco runs permiten mostrar en clase cuanto cambia un clasificador solo por la aleatoriedad de inicializacion y orden de datos, con un coste de entrenamiento de menos de cuatro minutos por run.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | fancyzhx/ag_news, test | 0,9474 |
| Macro F1 | fancyzhx/ag_news, test | 0,9474 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109,5M de parametros), mas activaciones y overhead; en fp16/bf16 baja a unos 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090 y la RTX 5070 Ti usada para el entrenamiento; tambien es viable en CPU.
- El entrenamiento completo se ejecuto en 3,6 minutos en una RTX 5070 Ti, lo que da una idea del coste de reentrenamiento.
- Opciones de despliegue: pipeline `text-classification` de transformers, text-embeddings-inference (etiqueta `text-embeddings-inference` en el Hub), endpoints compatibles, y exportacion a ONNX o a formatos GGUF mediante herramientas de la comunidad (no documentada en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/multiberts-seed_0-ag_news | 109,5M | 128 | 0,9474 (declarado) | Apache 2.0 | Hugging Face |
| google/multiberts-seed_0 (base sin ajustar) | ~110M | 512 (BERT estandar) | no aplica (no clasificador) | Apache 2.0 | Hugging Face |
| Otros fine-tunes de BERT sobre AG News | ~110M | 128-512 | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de terceros en la informacion proporcionada; la comparativa con otros fine-tunes de la misma tarea queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse solo con noticias en ingles de AG News, hereda los sesgos de ese corpus y de MultiBERTs.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede asignar etiquetas erroneas con alta confianza en textos fuera de dominio.
- Limitacion de contexto: 128 tokens con truncado; textos mas largos pierden informacion y la prediccion puede degradarse.
- Limitacion de idioma: solo ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera bajo.
- La metrica declarada no esta verificada (`verified: false` en el model-index).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar las obligaciones de la licencia del modelo base y del dataset.
- Caveat de produccion: al no haber seleccion de modelo, se publica el checkpoint de la ultima epoca, lo que puede no ser el mejor punto de la curva de validacion.
- El modelo tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni reportes de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_0-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_0
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news

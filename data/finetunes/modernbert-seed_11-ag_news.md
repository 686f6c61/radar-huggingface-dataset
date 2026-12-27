# finetunes/modernbert-seed_11-ag_news

## Resumen

`modernbert-seed_11-ag_news` es un modelo de clasificacion de texto en ingles obtenido al ajustar finamente el encoder `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorias (World, Sports, Business, Sci/Tech). Lo publica el usuario `finetunes` como una de las 20 ejecuciones realizadas sobre la misma tarea con la misma base, datos e hiperparametros, variando unicamente la semilla de ajuste (en este caso, la semilla 11).

El objetivo principal no es el rendimiento maximo en la tarea, sino el estudio de la variacion entre semillas: el repositorio incluye los logits de evaluacion (`eval_logits.npy`) y las embeddings de entrada de la capa lineal final (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que permite analizar la estabilidad del ajuste y comparar ejecuciones individuales. Es relevante para investigadores que necesitan medir la varianza inducida por la aleatoriedad del entrenamiento en tareas de clasificacion.

Arquitectura ModernBERT (encoder transformer con innovaciones de eficiencia), 149.607.940 parametros totales, contexto de entrenamiento limitado a 128 tokens, licencia Apache 2.0 y pesos en formato safetensors. El modelo alcanza una exactitud y un macro F1 de 0,9516 en el split de test de AG News.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en el ajuste; contexto nativo del modelo base no disponible en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder transformer moderno que sustituye los componentes clasicos por atencion con rotaciones y capas mas eficientes en memoria y computo, aunque la model card no detalla las innovaciones internas concretas del backbone. Sobre ese backbone se anade una cabeza de clasificacion lineal para las cuatro clases de AG News.

El ajuste se realizo sobre el split `train` de `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) con `max_length` 128 (truncando textos mas largos), 2 epocas, tamano de lote 32 sin acumulacion, optimizador AdamW con tasa de aprendizaje 5e-05 y weight decay 0,01, programacion lineal con 6 % de warmup y precision bf16. No se realizo seleccion de modelo: se publica el modelo tras la ultima epoca. El entrenamiento completo tardo 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2). La unica fuente de aleatoriedad controlada es la semilla 11, que afecta a la inicializacion de la cabeza clasificadora, al dropout y al orden de los datos; se activaron algoritmos deterministas, si bien la igualdad bit a bit solo es esperable en el mismo hardware y pila de software.

Un aspecto tecnico relevante es la reproducibilidad del orden de las filas: con `train_sampling_strategy: group_by_length`, `transformers` 5 tambien agrupa los lotes de evaluacion por longitud, de modo que `eval_logits.npy` se genero en el orden del sampler y posteriormente se reordeno invertiendo el `LengthGroupedSampler` con semilla para volver al orden del split de test. La exactitud recalculada frente a las etiquetas del dataset coincide con la registrada en `metrics.json`.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias (World, Sports, Business, Sci/Tech) sobre noticias.
- Generacion de logits por ejemplo, utiles para analisis de calibracion, incertidumbre y fronteras de decision.
- Extraccion de embeddings de la capa previa a la lineal final (`eval_embeddings.npy`, float16) para estudiar representaciones.
- Inferencia rapida en CPU o GPU gracias al tamano del encoder y a la ventana de 128 tokens.
- Integracion directa con el pipeline `text-classification` de `transformers` y con Text Embeddings Inference (etiqueta `endpoints_compatible`).
- No soporta generacion de texto, razonamiento generativo, tool calling, agentes ni capacidades multimodales, al ser un clasificador discriminativo.

## Casos de uso

- Enrutamiento de noticias en agregadores: clasificar articulos de entrada en las cuatro categorias de AG News para dirigirlos a secciones; el modelo procesa hasta 128 tokens por muestra, adecuado para titulares y entradillas.
- Analisis de variacion entre semillas: comparar los logits de este repositorio con los de las otras 19 ejecuciones para estimar la varianza del ajuste y detectar ejemplos inestables.
- Estudio de calibracion y umbrales: usar `eval_logits.npy` y las etiquetas del split de test para ajustar temperaturas o seleccionar umbrales de confianza en produccion.
- Filtrado de contenidos en pipelines de datos: descartar o etiquetar articulos de dominios no deseados antes de alimentar un corpus de entrenamiento o un indice de busqueda.
- Linea base reproducible en investigacion: servir como referencia determinista (semilla 11) para comparar tecnicas de ajuste, regularizacion o destilacion sobre ModernBERT en clasificacion de noticias.
- Demos y prototipos de bajo coste: desplegar el modelo en un contenedor con Text Embeddings Inference o en una portatil con CPU para validar flujos de clasificacion antes de invertir en modelos mayores.
- Analisis de embeddings: emplear `eval_embeddings.npy` para estudiar la separabilidad de clases y la estructura del espacio latente del backbone ajustado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split `test` de `fancyzhx/ag_news`, no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Text Classification | ag_news (test) | Accuracy | 0,9516 |
| Text Classification | ag_news (test) | Macro F1 | 0,9516 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los pesos (149,6 millones de parametros) mas el estado de activaciones, que con 128 tokens es modesto; en bf16/fp16 el peso ronda los 0,3 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 4090, RTX 5070 Ti (usada en el entrenamiento), RTX 3060 o incluso GPUs integradas, y tambien en CPU para lotes pequenos.
- Entrenamiento de referencia: 5,4 minutos en una RTX 5070 Ti con lote 32, 2 epocas y bf16.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta `endpoints_compatible`), y exportacion a ONNX o cuantizacion adicional mediante herramientas estandar, aunque no se documentan artefactos cuantizados en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la longitud de 128 tokens se espera un throughput alto en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AG News (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_11-ag_news | 149,6 M | 128 tokens en ajuste | 0,9516 (test, autor) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face (modelo base sin ajustar) |
| Otras ejecuciones `finetunes/modernbert-seed_*-ag_news` | 149,6 M | 128 tokens en ajuste | no disponible individualmente | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para comparar con alternativas como DeBERTa o RoBERTa ajustados en AG News.

## Limitaciones y advertencias

- Clasificador especifico de AG News: las cuatro etiquetas y su semantica no son transferibles a otros dominios sin un nuevo ajuste.
- Ventana de 128 tokens: los textos mas largos se truncan, lo que puede perder informacion relevante en articulos extensos.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de sobreconfianza: se recomienda calibrar con `eval_logits.npy` antes de usar las probabilidades en produccion.
- Sesgos: al entrenarse sobre un corpus de noticias en ingles, puede heredar sesgos de cobertura y estilo periodistico; no se documentan analisis de sesgo.
- No es un modelo seleccionado por validacion (se publica la ultima epoca), por lo que el rendimiento puede no ser optimo para todos los subconjuntos.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza en el mismo hardware (RTX 5070 Ti) y pila de software indicada en la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (AG News) y del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_11-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Codigo de entrenamiento y configuracion: carpeta `training/` dentro del repositorio del modelo
- Paper de ModernBERT: no disponible en la informacion proporcionada

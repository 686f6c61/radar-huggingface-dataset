# finetunes/modernbert-seed_12-imdb

## Resumen

`modernbert-seed_12-imdb` es un ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos `stanfordnlp/imdb` para clasificación binaria de sentimiento en resenas de peliculas en ingles. Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de ajuste (en este caso, la semilla 12).

El modelo tiene 149.606.402 parametros y se distribuye en formato safetensors con licencia Apache 2.0. Su proposito no es tanto ofrecer un clasificador de produccion como servir de material reproducible para estudiar la variabilidad entre semillas de entrenamiento: el repositorio incluye los logits de evaluacion de todo el split de test y las embeddings de entrada de la capa lineal final.

Es relevante porque cuantifica de forma controlada cuanto cambia el rendimiento de un mismo ajuste fino al variar unicamente la inicializacion de la cabeza clasificadora, el dropout y el orden de los datos. En el split de test alcanza una accuracy de 0,9564 y un macro F1 de 0,9564, valores declarados por el autor y no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional con atencion de contexto largo y rotary positional embeddings) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens en el modelo base; el ajuste fino se entreno con `max_length` 512 y truncado |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en safetensors; no se declaran variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8` y le anade una cabeza de clasificacion de 2 clases. El ajuste fino se realizo sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) y se evaluo sobre `test`. La configuracion de entrenamiento fue: `max_length` 512 con truncado, 2 epocas, batch efectivo de 16 (8 x 2 de acumulacion), optimizador AdamW con learning rate 5e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La innovacion metodologica del repositorio es la reproducibilidad. Se fijo la semilla de ajuste en 12 (inicializacion de la cabeza, dropout y orden de datos), se habilitaron algoritmos deterministas y se documentan las versiones exactas de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5 y `scikit-learn` 1.10.0, ademas del `uv.lock` y el codigo de entrenamiento en `training/`. La igualdad bit a bit solo esta garantizada en la misma GPU y el mismo stack de software. Con `train_sampling_strategy: group_by_length`, `transformers` 5 tambien agrupa los lotes de evaluacion por longitud, por lo que `eval_logits.npy` se reordeno posteriormente al orden del split de test invirtiendo el `LengthGroupedSampler` con semilla; su accuracy contra las etiquetas coincide con la de `metrics.json`. Junto a los logits se publica `eval_embeddings.npy` (float16), que contiene la entrada de la capa lineal final para esos mismos ejemplos.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en textos en ingles.
- Generacion de logits y probabilidades por clase mediante `AutoModelForSequenceClassification` o `pipeline("text-classification")`.
- Extraccion de representaciones: las embeddings de la capa previa a la cabeza lineal estan publicadas para el split de test y son utiles para analisis de separabilidad y estudio de varianza.
- Soporte de truncado a 512 tokens en el pipeline de inferencia usado en el entrenamiento (el encoder base admite ventanas mayores, pero el ajuste solo vio 512 token).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, modo thinking ni vision. Es un clasificador de secuencia puro.
- Multilingue: no; el vocabulario y los datos son exclusivamente en ingles.

## Casos de uso

- Clasificacion de polaridad en resenas de productos o peliculas en ingles: el modelo asigna una etiqueta binaria por documento y puede integrarse en un pipeline de extraccion de sentimiento para analitica de opinion.
- Estudio experimental de variabilidad por semilla: al existir 20 ejecuciones identicas salvo la semilla, se pueden comparar `eval_logits.npy`, `eval_embeddings.npy` y las metricas entre semillas para estimar la varianza intrínseca del ajuste fino.
- Validacion de reproducibilidad de pipelines de entrenamiento: el repositorio incluye codigo, configuracion, `uv.lock` y versiones exactas de paquetes, lo que permite comprobar si un entorno reproduce los resultados bit a bit en el mismo hardware.
- Distilacion de un modelo base de mayor tamano para tareas de clasificacion: al estar ajustado sobre ModernBERT, sirve como referencia de la eficiencia de los encoders modernos frente a alternativas basadas en decoders.
- Filtrado de corpus en la construccion de datasets: se puede usar como clasificador rapido para descartar documentos con polaridad extrema o anotar sentimiento en un conjunto no etiquetado en ingles.
- Evaluacion comparativa de calibracion y separabilidad: los logits y embeddings publicados permiten entrenar cabezas de calibracion o clasificadores alternativos sin re-ejecutar el encoder.
- Docencia e investigacion sobre semanticidad de semillas: proyecto reproducible para ilustrar la diferencia entre varianza por semilla y varianza por hiperparametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| `stanfordnlp/imdb` | test | Accuracy | 0,9564 |
| `stanfordnlp/imdb` | test | Macro F1 | 0,9564 |

No se han publicado otros resultados comparativos con modelos de terceros en la informacion disponible. La coincidencia exacta entre accuracy y macro F1 es coherente con un conjunto de test equilibrado (25.000 ejemplos, 50 % de cada clase).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16 o bf16: en torno a 0,6 GB para pesos (el repo ocupa 0,6 GB) mas overhead de activaciones; un total practico de 1 a 2 GB para lotes pequenos.
- En cuantizacion de 8 bits o 4 bits no se publican formatos, pero al tratarse de un encoder de 149,6 M de parametros los pesos en 8 bits rondarian 150 MB y en 4 bits unos 75 MB, siempre con el margen del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente. Para lotes grandes o ventanas de 512 tokens, una RTX 3060, RTX 4090, A10, A100 o H100 funcionan sin problema; el autor entreno en una RTX 5070 Ti.
- Cabe en GPUs de consumo: si, desde tarjetas de gama media con 4 a 6 GB. Tambien puede ejecutarse en CPU (consultar tiempos no publicados).
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el repositorio aparece con tag `text-embeddings-inference`), `endpoints_compatible` en Hugging Face Inference Endpoints, y conversiones a ONNX o `llama.cpp` mediante herramientas externas (no se declaran conversiones oficiales).
- Latencia y throughput estimados: no se han publicado mediciones en la informacion disponible. Como referencia cualitativa, un encoder de 149,6 M con secuencia de 512 tokens se ejecuta tipicamente en decenas de milisegundos por lote en GPU moderna, pero esta cifra no esta confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_12-imdb` | 149,6 M | 512 tokens en el ajuste (base: 8192) | 0,9564 (declarada) | Apache 2.0 | Hugging Face, safetensors |
| `answerdotai/ModernBERT-base` (sin ajustar en IMDB) | 149,6 M | 8192 | no disponible en esta busqueda | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (`finetunes/modernbert-seed_*-imdb`) | 149,6 M | 512 en el ajuste | no disponible para las otras semillas | Apache 2.0 | Hugging Face |
| Alternativas de clasificacion de sentimiento tipo RoBERTa o DeBERTa ajustadas a IMDB | no disponible | tipicamente 512 | no disponible en la informacion proporcionada | Apache 2.0 o MIT segun variante | Hugging Face |

No se dispone de cifras comparativas verificadas de terceros en la informacion proporcionada. La comparativa relevante dentro del propio proyecto es la de las 20 semillas, que permite cuantificar la dispersion de la accuracy y del macro F1 sin cambiar otros factores.

## Limitaciones y advertencias

- Sesgos conocidos: se entrena solo con resenas de peliculas de IMDB en ingles; puede mostrar sesgo de dominio al aplicarse a otros generos textuales y hereda los sesgos presentes en el corpus original.
- Riesgo de alucinacion: no aplica en el sentido generativo, al ser un clasificador; el riesgo es de etiquetado erroneo en ejemplos fuera de distribucion o adversariales.
- Limitaciones de contexto: el ajuste fino ve solo 512 tokens con truncado. Las resenas mas largas se recortan y la prediccion puede degradarse si la informacion discriminante esta en la parte final del texto.
- Idioma: exclusivamente ingles. El encoder base no esta preparado para otros idiomas y las predicciones en otros idiomas no son fiables.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, con atribucion y aviso de cambios. El conjunto IMDB y el modelo base tienen sus propias condiciones, que conviene revisar antes de redistribuir.
- Caveats de produccion: se publica el modelo tras la ultima epoca sin seleccion por validacion, por lo que no hay garantia de que sea el mejor punto de la trayectoria de entrenamiento. La reproducibilidad bit a bit solo esta garantizada en el mismo hardware (RTX 5070 Ti) y stack (CUDA 13.2, cuDNN 92801, versiones concretas de `torch` y `transformers`). El archivo `eval_logits.npy` fue reordenado tras el entrenamiento; si se consumen los logits conviene comprobar el orden y la version de las herramientas.
- Las metricas declaradas en `model-index` tienen `verified: false`. No hay resultados de calibracion, robustez adversarial ni pruebas fuera de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_12-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Codigo de entrenamiento, configuracion y `uv.lock`: carpeta `training/` del repositorio (https://huggingface.co/finetunes/modernbert-seed_12-imdb/tree/main/training)
- Archivos de evaluacion: `eval_logits.npy`, `eval_embeddings.npy` y `metrics.json` en la raiz del repositorio
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Blog o demo del modelo: no disponible en la informacion proporcionada

# finetunes/modernbert-seed_17-imdb

## Resumen

modernbert-seed_17-imdb es un ajuste fino de answerdotai/ModernBERT-base sobre el conjunto de datos stanfordnlp/imdb para clasificación binaria de sentimiento en resenas cinematograficas en ingles. Lo publica el usuario finetunes y forma parte de una serie de 20 ejecuciones sobre la misma tarea, con los mismos datos y hiperparametros, que difieren unicamente en la semilla de ajuste fino (en este caso, la semilla 17). Su proposito principal no es el despliegue en produccion, sino el estudio de la variacion entre semillas.

El modelo hereda la arquitectura ModernBERT, un transformer encoder con atencion de longitud variable y alternancia entre atencion local y global, optimizado para secuencias largas. Tiene 149.606.402 parametros y alcanza una exactitud del 0,9571 en la particion de test de IMDB, una cifra que se repite en macro F1 por el equilibrio de clases del dataset. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors.

Su relevancia actual es metodologica: al publicar logits y embeddings para todos los ejemplos de test, permite reproducir y analizar la dispersion de resultados entre semillas, algo poco habitual en el ecosistema de modelos publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, atencion local/global alternada) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en ajuste fino (truncado); contexto nativo de ModernBERT-base segun el modelo base |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (binaria, 2 clases) |
| Modelo base | answerdotai/ModernBERT-base (commit 8949b909ec900327062f0ebf497f51aef5e6f0c8) |
| Dataset | stanfordnlp/imdb (commit e6281661ce1c48d982bc483cf8a173c1bbeb5d31) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-base seguido de una cabeza de clasificacion lineal de dos clases. ModernBERT combina atencion bidireccional con capas que alternan atencion local y global, rota el soporte de posiciones (RoPE) y usa capas de normalizacion y activaciones modernas, lo que permite un procesamiento eficiente de secuencias de hasta varios miles de tokens en el modelo base. En este ajuste fino, las entradas se truncan a max_length 512.

El entrenamiento usa la particion train de IMDB y evalua en test. Se entrenaron 2 epocas con batch 8 y acumulacion de gradiente de 2 (batch efectivo 16), optimizador AdamW con tasa de aprendizaje 5e-05, weight decay 0,01, esquema lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo por validacion: se publica el modelo resultante de la ultima epoca. El proceso completo tardo 5,3 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La semilla de ajuste fino es 17 y controla la inicializacion de la cabeza clasificadora, el dropout y el orden de los datos. El autor habilita algoritmos deterministas, aunque la igualdad bit a bit solo es esperable con la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0). El repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos de test en orden del dataset y `eval_embeddings.npy` (float16) con la entrada de la ultima capa lineal, ademas del codigo completo en `training/`.

## Capacidades

- Clasificacion binaria de sentimiento en texto en ingles, con dos etiquetas de salida.
- Extraccion de embeddings de la penultimate capa mediante `eval_embeddings.npy` o el uso del modelo con `output_hidden_states`.
- Reproducibilidad controlada: semillas documentadas, versiones de paquetes exactas y commits de base y dataset.
- Uso directo mediante la pipeline de text-classification de transformers.
- Compatibilidad declarada con Text Embeddings Inference y endpoints.
- Comprension de hasta 512 tokens de contexto por entrada en la configuracion de ajuste fino.
- Sin capacidades de generacion de texto, tool calling, agentes, vision ni audio; no es un modelo instructivo.

## Casos de uso

- Analisis de sentimiento en resenas de cine: el modelo devuelve directamente una etiqueta positiva o negativa con logits asociados, adecuado para clasificar volumen de resenas en lotes sin infraestructura compleja.
- Estudio de reproducibilidad y variacion entre semillas: junto a las otras 19 ejecuciones, permite medir cuanto oscila la exactitud entre inicializaciones y cuantificar incertidumbre de entrenamiento.
- Investigacion en calibracion de modelos: los logits por ejemplo de test permiten analizar margenes, errores y calibracion sin volver a ejecutar inferencia.
- Base para ajuste fino en dominios cercanos: al ser un checkpoint intermedio de bajo coste y licencia permisiva, sirve como punto de partida para otros conjuntos de resenas o comentarios en ingles.
- Componente en pipelines de monitoreo de opinion: clasificacion rapida en batch de opiniones de usuarios o comentarios cortos en ingles con el modelo cuantizado o en CPU.
- Evaluacion de metodologias de entrenamiento: comparar hiperparametros o estrategias de truncado sobre una tarea estandarizada con resultados de referencia conocidos (0,9571 en accuracy).
- Generacion de features para modelos posteriores: los embeddings de `eval_embeddings.npy` pueden alimentar clasificadores o sistemas de recuperacion basados en similitud.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), no verificados externamente:

| Dataset | Particion | Metrica | Valor |
|---|---|---|---|
| stanfordnlp/imdb | test | Accuracy | 0,9571 |
| stanfordnlp/imdb | test | Macro F1 | 0,9571 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6 GB en fp32 para 149,6 millones de parametros, mas las activaciones; con cuantizacion en 8 o 4 bits, el peso baja a menos de 0,3 GB.
- GPU recomendadas: el ajuste fino se ejecuto en una NVIDIA GeForce RTX 5070 Ti; para inferencia basta cualquier GPU con al menos 1-2 GB de VRAM.
- Cabe en GPU de consumo: si, desde modelos basicos como una GTX 1060 o una RTX 2060, y tambien en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference y endpoints compatibles; llama.cpp, Ollama y vLLM no se citan como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo consumio 5,3 minutos en una RTX 5070 Ti con 2 epocas, un indicador indirecto de la ligereza del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_17-imdb | 149,6 millones | 512 tokens (ajuste) | Accuracy 0,9571 | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 millones | no disponible en la informacion proporcionada | no disponible | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en IMDB para los modelos comparables dentro de la informacion proporcionada, por lo que la comparativa numerica queda limitada al resultado declarado por este checkpoint.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta garantizado.
- La tarea es binaria sobre resenas de cine de IMDB; el contenido fuera de dominio (por ejemplo, comentarios de producto o redes sociales) puede degradar la exactitud.
- Truncado a 512 tokens: las entradas mas largas pierden informacion, lo que afecta a resenas extensas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de errores de clasificacion por sarcasmo, negaciones complejas o dominios desplazados.
- No se realizo seleccion de modelo por validacion; se publica el checkpoint de la ultima epoca, lo que puede no ser el punto optimo de rendimiento.
- La exactitud puede variar entre ejecuciones; este checkpoint representa una semilla concreta y no un promedio de la serie.
- La reproducibilidad bit a bit solo es esperable con la misma GPU y stack de software (CUDA 13.2, cuDNN 92801, torch 2.16.0).
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion independiente.
- Los resultados declarados no estan verificados (campo `verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_17-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Codigo de entrenamiento incluido en el repositorio: directorio `training/`

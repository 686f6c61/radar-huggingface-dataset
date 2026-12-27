# finetunes/modernbert-seed_1-ag_news

## Resumen

`modernbert-seed_1-ag_news` es un ajuste fino (fine-tuning) de `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, una tarea de clasificación de noticias en cuatro categorías (World, Sports, Business, Sci/Tech). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones con la misma arquitectura base, los mismos datos y los mismos hiperparámetros, que solo difieren en la semilla de entrenamiento; el objetivo es estudiar la variación entre semillas. Este repositorio corresponde a la semilla `1`.

El modelo tiene 149.607.940 parámetros, una ventana de contexto de 8.192 tokens en la arquitectura base (aunque el entrenamiento se realizó con `max_length` de 128 tokens) y se distribuye en formato `safetensors` bajo licencia Apache 2.0. Su relevancia reside en ofrecer un punto de referencia reproducible: el repositorio incluye los logits (`eval_logits.npy`) y las representaciones de la última capa lineal (`eval_embeddings.npy`) para cada ejemplo del split de test, además del código de entrenamiento, el `uv.lock` y las versiones exactas de todas las dependencias.

Con una accuracy de 0,9483 y un macro F1 de 0,9482 en el split de test, el modelo es útil como línea base para experimentos de clasificación de texto corto en inglés y para investigar la sensibilidad a la semilla en pipelines de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con RoPE, attention lineal y alternancia local/global) |
| Parametros totales | 149.607.940 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenado con `max_length` 128) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` en el commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`. ModernBERT es un encoder transformer que combina atención lineal, atención local y global alternadas, y codificación posicional rotatoria (RoPE); esta combinación reduce el coste computacional frente a encoders clásicos como BERT o RoBERTa y permite ventanas de contexto más largas. Sobre esa base se añadió una cabeza de clasificación lineal de cuatro clases.

El ajuste fino se realizó sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`) usando el split `train` y evaluando en `test`. La configuración de entrenamiento es: `max_length` 128 con truncado, 2 épocas, batch size 32 sin acumulación de gradientes, optimizador AdamW con learning rate 5e-05 y weight decay 0,01, planificación lineal con 6 % de warmup y precisión `bf16`. No hubo selección de modelo por validación: se publicó el checkpoint resultante de la última época. El entrenamiento completo tardó 5,4 minutos.

Se activaron algoritmos deterministas y se fijó la semilla de fine-tuning (`1`) en la inicialización de la cabeza clasificadora, en las capas de dropout y en el orden de los datos. El autor advierte que la igualdad bit a bit solo es esperable con la misma GPU y el mismo stack de software. El entorno de referencia fue una NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0. Un detalle técnico relevante: con `train_sampling_strategy: group_by_length`, `transformers` 5 agrupa también los lotes de evaluación por longitud, por lo que los logits de evaluación se guardaron en el orden del sampler; el archivo publicado se reordenó posteriormente al orden del split de test.

## Capacidades

- Clasificación de texto corto en inglés en cuatro categorías de noticias (World, Sports, Business, Sci/Tech).
- Generación de representaciones del último estado oculto (embeddings) reutilizables para tareas downstream; el repositorio incluye `eval_embeddings.npy` en float16.
- Ejecución directa con la tubería `text-classification` de `transformers`.
- Compatibilidad declarada con Text Embeddings Inference (TEI) y con endpoints compatibles de Hugging Face (tag `endpoints_compatible`).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un classificador.

## Casos de uso

- Clasificación de titulares y sumarios de noticias en inglés: el modelo asigna una de cuatro categorías temáticas con una accuracy del 94,83 % sobre el split de test de AG News, adecuado para validar pipelines de etiquetado masivo de feeds informativos.
- Línea base reproducible en investigación: al publicarse los logits y los embeddings por ejemplo, permite reproducir y comparar estudios sobre variabilidad entre semillas de ajuste fino sin reentrenar.
- Enrutamiento previo en sistemas de monitorización de medios: clasificar rápidamente si un artículo pertenece a deportes, negocios, ciencia o sociedad antes de enviarlo a módulos específicos de análisis.
- Análisis de sesgos y robustez: recalcular métricas sobre los logits almacenados permite evaluar la calibración del modelo sin necesidad de disponer de GPU.
- Detección de desviaciones en producción: integrar el clasificador en un servicio de inferencia con TEI para comprobar si la distribución temática de las noticias entrantes cambia respecto a la línea base.
- Experimentos docentes de ajuste fino: el `training/` y el `uv.lock` del repositorio permiten replicar un ajuste completo de ModernBERT en menos de seis minutos en una GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | test | 0,9483 |
| Macro F1 | test | 0,9482 |

Tarea: clasificación de texto; dataset: `fancyzhx/ag_news` (split `test`). No se han publicado resultados comparativos frente a otros clasificadores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor entrenó con una NVIDIA GeForce RTX 5070 Ti; el tamaño del repositorio (0,6 GB) indica que el modelo en `fp32` ocupa aproximadamente 0,6 GB de pesos y en `bf16` en torno a 0,3 GB, por lo que cabe en GPUs de consumo de gama media (por ejemplo, RTX 3060 o superiores) y en CPU.
- GPU recomendadas: cualquier GPU compatible con CUDA que soporte el modelo; el autor usó una RTX 5070 Ti. GPUs de datacenter (A100, H100) no están documentadas en la ficha del autor.
- Despliegue: compatible con `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI) y endpoints compatibles de Hugging Face. No se documenta en la información proporcionada el soporte con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica 5,4 minutos para 2 épocas de entrenamiento con `max_length` 128 sobre una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado en la informacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_1-ag_news | 149,6 M | no disponible | Accuracy 0,9483 / macro F1 0,9482 en ag_news test | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otras ejecuciones de la serie de 20 semillas de `finetunes` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (según el autor, serie de 20 runs) |

No se han encontrado en la información proporcionada otros modelos comparables con resultados publicados sobre `fancyzhx/ag_news`.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza su rendimiento en otros idiomas.
- Durante el entrenamiento se truncaron las entradas a 128 tokens (`max_length` 128), por lo que las noticias más largas pierden información y su clasificación puede degradarse.
- No hubo selección de checkpoint por validación: se publicó el estado de la última época, lo que puede no ser óptimo.
- Sigue existiendo riesgo de alucinación en el sentido de etiquetas incorrectas o sobreconfiadas; los logits permiten analizar la calibración, pero no se reportan métricas de confianza.
- La licencia Apache 2.0 permite uso comercial sin restricciones conocidas, siempre que se cumplan las condiciones de la propia licencia.
- La reproducibilidad bit a bit requiere la misma GPU y el mismo stack de software (el autor advierte de ello).
- Los logits de evaluación publicados se guardaron originalmente en un orden distinto al del split de test y se reordenaron después; si se consumen directamente, hay que verificar el orden de las filas.
- No se dispone de información sobre sesgos específicos del autor; al proceder de AG News y ModernBERT, pueden herederse los sesgos de esos datos y del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_1-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Enlace de la búsqueda web (no relacionado con el modelo): https://newsroom.nantes.aeroport.fr/emploi.html

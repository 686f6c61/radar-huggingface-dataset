# finetunes/modernbert-seed_17-20newsgroups

## Resumen

`modernbert-seed_17-20newsgroups` es un modelo de clasificación de texto en inglés obtenido al afinar `answerdotai/ModernBERT-base` sobre el conjunto `SetFit/20_newsgroups`, que contiene 20 clases temáticas de noticias. Lo publica la cuenta `finetunes` como parte de una serie de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo difieren en la semilla de ajuste fino (en este caso, la semilla 17).

El propósito principal del modelo no es el rendimiento máximo en la tarea, sino servir como material de estudio de la variabilidad entre semillas: permite medir cuánto cambian las predicciones y las métricas al modificar únicamente la inicialización de la cabeza clasificadora, el orden de los datos y el dropout. El repositorio incluye artefactos adicionales (`eval_logits.npy` y `eval_embeddings.npy`) que facilitan comparaciones exactas entre ejecuciones.

Es relevante para investigadores que trabajan en reproducibilidad, robustez de ajuste fino y análisis de sensibilidad a hiperparámetros en modelos encoder de tipo transformer moderno. La arquitectura ModernBERT combinada con una ventana de 512 tokens y un ajuste de apenas 3,7 minutos en una RTX 5070 Ti lo convierte en un ejemplo compacto y barato para experimentos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 149.620.244 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un encoder transformer moderno de aproximadamente 149,6 millones de parámetros. Sobre él se añade una cabeza de clasificación lineal para 20 clases y se ajusta de extremo a extremo sobre `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), usando la partición `train` para entrenamiento y `test` para evaluación.

El ajuste fino emplea `max_length=512` con truncado, 4 épocas, batch efectivo de 16 (8 × 2 acumulación), optimizador AdamW con learning rate 5e-05, weight decay 0,01, scheduler lineal con 6 % de warmup y precisión bf16. No hay selección de modelo: se publica el estado tras la última época. El entrenamiento completo dura 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla de ajuste fino (inicialización de la cabeza, dropout y orden de datos) es 17; los algoritmos deterministas están activados, por lo que solo se espera igualdad bit a bit en el mismo modelo de GPU y el mismo stack de software (Python 3.13.18, torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, numpy 2.5.5, scikit-learn 1.10.0, huggingface-hub 2.8.0).

## Capacidades

- Clasificación de texto en 20 clases temáticas sobre noticias, con etiquetas derivadas de `20newsgroups`.
- Generación de logits y embeddings de la última capa para análisis posterior (artefactos publicados en el repo).
- Evaluación de variabilidad entre semillas: el modelo forma parte de una serie de 20 ejecuciones controladas.
- Inferencia mediante `transformers` con `pipeline("text-classification", ...)` y compatibilidad declarada con `text-embeddings-inference` y `endpoints_compatible`.
- No está orientado a generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio; la arquitectura es un encoder de clasificación.

## Casos de uso

- Estudio de reproducibilidad: comparar las métricas de esta semilla (accuracy 0,7297, macro F1 0,7212) con las otras 19 ejecuciones para cuantificar la varianza debida a la semilla de ajuste fino en una tarea y conjunto fijos.
- Análisis de calibración y sensibilidad: usar `eval_logits.npy` y `eval_embeddings.npy` para estudiar cómo cambian los márgenes de decisión y las representaciones entre semillas sobre exactamente los mismos ejemplos de `test`.
- Clasificación de temática de noticias en un prototipo: el modelo asigna una de 20 categorías a textos cortos en inglés, útil en pipelines de etiquetado inicial sobre corpus de noticias o foros similares a 20newsgroups.
- Enrutamiento de documentos en un sistema interno: como clasificador auxiliar que despacha tickets, artículos o correos en inglés hacia 20 categorías temáticas antes de un procesamiento posterior.
- Benchmark de infraestructura de inferencia: por su tamaño (149,6 M parámetros) y licencia Apache 2.0, sirve para medir rendimiento y coste de despliegue en `text-embeddings-inference` o `transformers` en entornos de pruebas.
- Docencia y formación: ejemplo mínimo y rápido (3,7 min de entrenamiento en una GPU de consumo) para prácticas sobre ajuste fino supervisado con ModernBERT, evaluación en `test` y análisis de ruido experimental.
- Construcción de conjuntos de datos: emplear las predicciones sobre textos nuevos como preetiquetado para curación manual posterior en tareas de clasificación temática.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Text classification | `SetFit/20_newsgroups` | test | Accuracy | 0,7297 |
| Text classification | `SetFit/20_newsgroups` | test | Macro F1 | 0,7212 |

No se han publicado resultados adicionales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para un encoder de 149,6 M parámetros en pesos de 32 bits el requisito típico es de unos 600 MB para los pesos, más memoria para activaciones y batch; en fp16/bf16 se reduce aproximadamente a la mitad. No se han publicado mediciones concretas de este modelo.
- GPU recomendadas: no disponibles en la información. El entrenamiento declarado se realizó en una NVIDIA GeForce RTX 5070 Ti, lo que indica que cabe en GPU de consumo para ajuste fino con `max_length=512` y batch 8 × 2 acumulación.
- Cabe en GPU de consumo: el autor declara entrenamiento completo en una RTX 5070 Ti, por lo que la inferencia es viable en GPU consumer de gama actual; no se especifican otros modelos.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), `text-embeddings-inference` y endpoints compatibles (tags declarados). No se mencionan `vLLM`, `llama.cpp`, `Ollama` ni `TGI` en la información disponible.
- Latencia y throughput: no disponibles. Como referencia del coste de cómputo, el ajuste fino de 4 épocas sobre el conjunto completo tardó 3,7 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica en `SetFit/20_newsgroups` test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modernbert-seed_17-20newsgroups` | 149,6 M | 512 tokens | accuracy 0,7297; macro F1 0,7212 | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` (modelo base) | 149,6 M | no disponible en esta ficha | no disponible (no ajustado a la tarea) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes` (semillas distintas) | 149,6 M | 512 tokens | no disponibles en la información proporcionada | Apache 2.0 | Hugging Face |
| Otras alternativas de clasificación de 20newsgroups | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con las otras 19 ejecuciones de la misma serie, que difieren únicamente en la semilla y permiten aislar la varianza experimental.

## Limitaciones y advertencias

- El modelo está ajustado específicamente a las 20 clases de `20newsgroups`; no debe usarse como clasificador general ni con etiquetas distintas sin un nuevo ajuste.
- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado ni se espera que sea fiable.
- Riesgo de alucinación: no aplica como generador de texto, pero sí existe riesgo de clasificación incorrecta en textos ambiguos o fuera de dominio; se trata de un clasificador de 20 clases con accuracy 0,73 en `test`, por lo que aproximadamente 1 de cada 4 ejemplos se clasifica mal en esa partición.
- Ventana de contexto limitada a 512 tokens con truncado; documentos más largos pierden información y pueden degradar la precisión.
- Los resultados de benchmarks están declarados por el autor y figuran como no verificados (`verified: false`).
- El orden de filas de `eval_logits.npy` se restauró manualmente a orden del conjunto de `test`; si se recalcula desde los datos, conviene comprobar la alineación con `metrics.json` antes de reutilizar el archivo.
- La igualdad bit a bit solo es esperable en la misma GPU y stack de software; en otro hardware puede haber diferencias numéricas.
- Licencia Apache 2.0: permite uso comercial y modificación con obligaciones de atribución y aviso de cambios; no se han declarado restricciones adicionales en la información disponible.
- Al tratarse de una ejecución para estudio de semillas, no se realizó selección de modelo (se publica la última época), lo que puede no ser la configuración óptima para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_17-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/modernbert-seed_17-20newsgroups/tree/main/training)

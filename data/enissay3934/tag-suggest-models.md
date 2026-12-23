# ENISSAY3934/tag-suggest-models

## Resumen

Repositorio de modelos para la sugerencia automática de etiquetas (tags) de Stack Overflow a partir del título de una pregunta. El autor, ENISSAY3934, publica dos aproximaciones en el mismo repositorio: un modelo clásico basado en TF-IDF y regresión logística (`classic/`) y un DistilBERT fine-tuneado (`bert/`, `distilbert-base-uncased`) exportado a ONNX en int8. Ambos modelos devuelven las tres etiquetas más probables de un vocabulario de 1790 tags, seleccionados por tener al menos 10 publicaciones de entrenamiento.

El problema que resuelve es el etiquetado multi-etiqueta de preguntas técnicas: dado un título, predecir los tags relevantes con precisión@3 y recall@3 como métricas principales. El repositorio incluye un histórico de reentrenamientos con validaciones automáticas (aceptación o rechazo según umbrales de F1) y fija las revisiones desplegadas en `models.lock.json`, lo que aporta trazabilidad de datos y pesos. El tamaño total del repositorio es de 0,6 GB y el pipeline declarado en Hugging Face es `text-classification`.

La relevancia actual es acotada: se trata de un proyecto personal con 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados, orientado a un caso de uso muy concreto (sugerencia de tags en Stack Overflow). No es un modelo de propósito general ni compite con LLM; su interés radica en el enfoque de MLOps (versionado de datos por hash, comparación contra baseline, histórico de métricas) más que en el rendimiento bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos variantes: TF-IDF + regresión logística (`classic/`) y DistilBERT fine-tuneado (`bert/`, `distilbert-base-uncased`) |
| Parametros totales | No disponible (DistilBERT base tiene ~66M; el modelo clásico no tiene parámetros neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base admite hasta 512 tokens; el modelo clásico depende de la vectorización TF-IDF) |
| Tipos de cuantizacion | ONNX int8 para la variante DistilBERT; el modelo clásico se distribuye en joblib |
| Idiomas soportados | No disponible (los datos son títulos de Stack Overflow, presumiblemente en inglés, pero no se declara) |
| Licencia | No disponible |
| Formato de pesos | joblib (`classic/`), ONNX (`bert/`, int8) |

## Arquitectura y entrenamiento

La variante clásica (`classic/`) combina vectorización TF-IDF con una regresión logística multi-etiqueta sobre un vocabulario de 1790 tags. El entrenamiento se realizó el 2026-12-20 con datos cuya revisión se identifica por hash `sha256:4ef44978d5b2110a2856c396ddc1415fe2c6cb58e704b7031ee86108958da77e`, con publicaciones más recientes hasta el 2026-12-14. El pico de memoria durante el entrenamiento fue de 247 MB. La baseline previa tenía un vocabulario de solo 50 tags, por lo que la ampliación a 1790 tags es el cambio principal.

La variante DistilBERT (`bert/`) parte de `distilbert-base-uncased` fine-tuneado sobre los mismos datos (misma revisión por hash) y se exporta a ONNX en int8. Se entrenó el 2026-12-22 como primer modelo de su tipo, sin predecesor, con un pico de memoria de 162 MB. El repositorio documenta un flujo de validación automática: cada reentrenamiento se compara contra el modelo vigente en dos conjuntos de test (uno histórico fijo de 386 posts y uno reciente de 1904 posts de los últimos 12 meses) y se acepta o rechaza según umbrales de F1. Las revisiones de pesos y datos quedan fijadas en `models.lock.json`.

## Capacidades

- Clasificación multi-etiqueta de texto: predice las 3 etiquetas más probables a partir de un título.
- Sugerencia de tags de Stack Overflow sobre un vocabulario cerrado de 1790 etiquetas.
- Dos implementaciones intercambiables: una ligera basada en TF-IDF + regresión logística y otra neuronal basada en DistilBERT.
- Exportación a ONNX int8 para la variante neuronal, orientada a inferencia con menor huella de memoria.
- Versionado reproducible de datos y pesos mediante hashes SHA-256 y `models.lock.json`.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Sugerencia de etiquetas en la interfaz de publicación de preguntas: al escribir el título, el modelo devuelve las 3 etiquetas más probables para que el usuario las acepte o ajuste, reduciendo el tiempo de etiquetado manual.
- Moderación y normalización de tags: detectar preguntas con etiquetas mal asignadas comparando las etiquetas puestas por el usuario con las sugeridas por el modelo.
- Enrutamiento de preguntas a expertos: usar las etiquetas predichas para asignar la pregunta al grupo o revisor correspondiente (por ejemplo, `python`, `pandas`, `sql`).
- Construcción de un clasificador de temas para foros técnicos internos: reutilizar el pipeline TF-IDF + regresión logística o el DistilBERT ONNX para etiquetar automáticamente preguntas de una comunidad corporativa.
- Análisis de tendencias de temas: agregar las etiquetas predichas sobre un corpus de títulos para medir la evolución de temas técnicos a lo largo del tiempo.
- Búsqueda y recuperación: enriquecer el índice de búsqueda con etiquetas predichas para mejorar el recall en consultas por tema.
- Pipeline de MLOps de referencia: el repositorio sirve como ejemplo reproducible de entrenamiento con validación automática, comparación contra baseline e histórico de métricas versionado por hash de datos.

## Benchmarks y rendimiento

Datos publicados en la model card (precisión@3, recall@3, F1 micro y F1 macro sobre el vocabulario completo de 1790 tags):

| Modelo | Test | Posts | Precision@3 | Recall@3 | F1 micro | F1 macro |
|---|---|---|---|---|---|---|
| Clásico (2026-12-20) | histórico | 386 | 0.4344 | 0.6084 | 0.4917 | 0.0625 |
| Clásico (2026-12-20) | reciente | 1904 | 0.3592 | 0.5018 | 0.4107 | 0.1457 |
| DistilBERT (2026-12-22) | histórico | 386 | 0.4283 | 0.6025 | 0.4848 | 0.0558 |
| DistilBERT (2026-12-22) | reciente | 1904 | 0.3685 | 0.5175 | 0.4213 | 0.1524 |
| Baseline previo (50 tags) | histórico | 386 | 0.3420 | 0.5025 | 0.3871 | 0.0131 |
| Baseline previo (50 tags) | reciente | 1904 | 0.1204 | 0.1737 | 0.1377 | 0.0064 |

Sobre el subconjunto de los 50 tags del modelo reemplazado (a título informativo):

| Modelo | Test | Posts | Precision@3 | Recall@3 | F1 micro | F1 macro |
|---|---|---|---|---|---|---|
| Clásico nuevo | histórico | 386 | 0.3558 | 0.7478 | 0.4755 | 0.4596 |
| Clásico nuevo | reciente | 1060 | 0.3088 | 0.7756 | 0.4385 | 0.3054 |
| Baseline previo | histórico | 386 | 0.3420 | 0.7178 | 0.4570 | 0.4681 |
| Baseline previo | reciente | 1060 | 0.2164 | 0.5427 | 0.3072 | 0.2838 |

Observaciones: el F1 macro sobre el vocabulario completo es muy bajo (0,06-0,15) porque la métrica promedia sobre 1790 tags y penaliza con 0 los tags ausentes del test; en el subconjunto de 50 tags el F1 macro sube a 0,28-0,46. DistilBERT mejora ligeramente al modelo clásico en el test reciente (F1 micro 0,4213 frente a 0,4107) y en F1 macro (0,1524 frente a 0,1457), mientras que el clásico es marginalmente mejor en el test histórico.

## Requisitos de hardware

- VRAM estimada: el modelo clásico requiere ~247 MB de pico de memoria en entrenamiento y menos en inferencia (joblib + TF-IDF); DistilBERT en ONNX int8 requiere ~162 MB de pico en entrenamiento y del orden de decenas de MB en inferencia, más el overhead del runtime ONNX.
- GPU recomendadas: no se requieren; ambos modelos pueden ejecutarse en CPU. Cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) aceleraría la variante DistilBERT ONNX, pero no es necesaria.
- Cabe en cualquier GPU consumer y en CPU sin problema.
- Opciones de despliegue: ONNX Runtime para `bert/`; joblib + scikit-learn para `classic/`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son modelos generativos).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tag-suggest clásico (TF-IDF + LR) | No aplica (modelo lineal) | Depende de TF-IDF | F1 micro 0,4917 (histórico) / 0,4107 (reciente) | No disponible | Hugging Face |
| Tag-suggest DistilBERT | ~66M (DistilBERT base) | Hasta 512 tokens (no confirmado) | F1 micro 0,4848 (histórico) / 0,4213 (reciente) | No disponible | Hugging Face |
| DistilBERT base sin fine-tune | ~66M | 512 tokens | No aplica (no entrenado para esta tarea) | Apache 2.0 (modelo base) | Hugging Face |

No se han encontrado en la información proporcionada otros modelos comparables específicos para sugerencia de tags de Stack Overflow. La comparativa se limita a las dos variantes del propio repositorio y al modelo base de DistilBERT.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial; debe consultarse con el autor antes de cualquier uso en producción.
- Idiomas no declarados: los datos provienen de Stack Overflow (presumiblemente inglés), por lo que el rendimiento en otros idiomas no está garantizado.
- F1 macro muy bajo sobre el vocabulario completo (0,06-0,15), lo que indica que muchos tags raros no se predicen bien; el modelo es más fiable en tags frecuentes.
- Vocabulario cerrado de 1790 tags: no puede sugerir etiquetas fuera de ese conjunto.
- Precisión@3 moderada (0,36-0,43): aproximadamente el 57-64 % de las etiquetas sugeridas en las tres primeras posiciones no coinciden con las etiquetas reales.
- Proyecto personal con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.
- El modelo DistilBERT es un primer modelo sin predecesor y sin umbral de F1 aplicado, por lo que su validación es menos estricta que la del modelo clásico.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de predicciones incorrectas en títulos ambiguos o con vocabulario fuera de dominio.
- La model card está en francés y generada automáticamente por `tag-suggest-retrain`; no debe editarse manualmente según el autor.

## Enlaces

- Hugging Face: https://huggingface.co/ENISSAY3934/tag-suggest-models
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

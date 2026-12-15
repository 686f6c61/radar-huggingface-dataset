# ExclusiveMoviesOfficial/mrex-dialect-camelbert-mix-full-2e5

## Resumen

`mrex-dialect-camelbert-mix-full-2e5` es un clasificador de dialectos del arabe que asigna a un texto una de cinco etiquetas: `msa`, `egypt`, `gulf`, `levant` y `magreb`. Lo publica la organizacion ExclusiveMoviesOfficial y consiste en un ajuste fino completo (todos los parametros) del backbone `CAMeL-Lab/bert-base-arabic-camelbert-mix`, con una cabeza de clasificacion de cinco clases. No genera texto ni sigue instrucciones: su unica salida son cinco logits.

El modelo se entreno sobre las etiquetas dialectales de ArSarcasm-v2 filtradas a cinco clases, con semilla 13, durante 3 epocas a una tasa de aprendizaje de 2e-5 en una Tesla T4 de Kaggle. El artefacto se hizo publico porque Hugging Face rechazo la subida privada por limite de almacenamiento de la organizacion, segun indica la propia model card.

Su relevancia practica es limitada pero concreta: sirve como componente de preprocesado para enrutar texto arabe por dialecto antes de otras tareas (traduccion, analisis de sentimiento, moderacion). Conviene tener presente que el rendimiento en clases raras es muy bajo (F1 de 0.0 en `magreb`) y que la licencia es propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), `bert-base-arabic-camelbert-mix` con cabeza de clasificacion de 5 clases |
| Parametros totales | 109.085.189 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de la model card usa `max_length=64` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Propietaria (`proprietary-exclusive-movies-ltd`); el backbone conserva licencia MIT |
| Formato de pesos | `checkpoint.pt` (state dict de PyTorch), cargado con `strict=True`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base arabe (`CAMeL-Lab/bert-base-arabic-camelbert-mix`, revision `9be352797bdf28a9ae21e2ae582aaaca7abdb22d`, fijada por sha256 en `backbone_pin.json`) al que se anade una cabeza de secuencia con `num_labels=5`. El ajuste fino es completo: los 109.085.189 parametros fueron entrenados, no solo la cabeza.

El entrenamiento uso las etiquetas dialectales de ArSarcasm-v2 filtradas a cinco clases, con semilla 13 y una division estratificada del 10% para desarrollo. Los conjuntos son reproducibles y sus hashes sha256 aparecen en `splits.json`: 11.294 filas de ajuste, 1.254 de desarrollo y 3.000 de test. Se entreno 3 epocas (1.059 pasos) con tasa de aprendizaje 2e-5, precision mixta fp16 y AMP en una Tesla T4 de Kaggle, en 150,7 segundos. No se menciona RLHF, DPO ni ninguna innovacion arquitectonica adicional.

## Capacidades

- Clasificacion de texto arabe en cinco clases dialectales: `msa`, `egypt`, `gulf`, `levant` y `magreb`.
- Salida de cinco logits por texto de entrada, apta para `argmax` o para umbrales posteriores.
- Entrada de un unico texto; no hay soporte documentado de lotes con logica especial ni de tareas adicionales.
- No genera texto, no responde preguntas, no sigue instrucciones y no evalua cumplimiento normativo.
- No dispone de cabeza de modelado de lenguaje ni de ajuste por instrucciones.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Enrutado previo de texto arabe en pipelines de NLP: clasificar cada documento por dialecto antes de enviarlo a un traductor o a un analizador de sentimiento especifico, aprovechando que el modelo devuelve logits directamente utilizables.
- Analisis de sentimiento en redes sociales arabes: ArSarcasm-v2 proviene de ese dominio, de modo que el clasificador encaja como paso previo para separar dialectos y aplicar modelos o lexicos por variante.
- Moderacion de contenido con criterio regional: agrupar comentarios por dialecto para aplicar politicas o revision humana diferenciadas por mercado (Golfo, Levante, Magreb, Egipto).
- Investigacion sociolinguistica: medir la distribucion dialectal de un corpus arabe de forma automatica y reproducible, con divisiones y hashes publicados.
- Filtrado de datos de entrenamiento: descartar o etiquetar muestras de un corpus arabe segun su dialecto antes de construir datasets para otros modelos.
- Deteccion de idioma arabe estandar frente a variantes coloquiales: distinguir `msa` de dialectos en documentos administrativos o periodisticos para decidir si requieren normalizacion adicional.
- Linea base en experimentos de clasificacion dialectal: el artefacto incluye el entrenador exacto (`train_bert_dialect.py`), las divisiones y las metricas, lo que permite reproducir y comparar.

## Benchmarks y rendimiento

| Split | Accuracy | Macro-F1 (5 clases) | Macro-F1 (3 clases: msa/egypt/gulf) |
|---|---|---|---|
| dev antes de entrenar | 0.0606 | 0.0678 | 0.0758 |
| dev despues (checkpoint elegido aqui) | 0.8022 | 0.5516 | 0.7129 |
| test antes de entrenar | 0.0283 | 0.0351 | 0.0441 |
| test despues (evaluado una sola vez) | 0.734 | 0.3205 | 0.5002 |

El split de test contiene 2.323 filas de `msa` frente a 47 de `levant` y 2 de `magreb`, lo que explica que el macro-F1 de cinco clases sea bajo: el F1 de `magreb` es 0.0. La model card recomienda juzgar por macro-F1 y no por accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109 millones de parametros en fp16 el peso ronda los 0,22 GB, mas activaciones segun la longitud de secuencia.
- GPU recomendadas: no se indican; el entrenamiento se realizo en una Tesla T4 de Kaggle.
- Cabe en GPU de consumo: si, por el tamano del modelo, aunque no hay cifras publicadas de consumo en tarjetas concretas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato temporal es el entrenamiento (150,7 s para 1.059 pasos en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mrex-dialect-camelbert-mix-full-2e5` | 109.085.189 | no disponible | Clasificacion dialectal arabe (5 clases) | Propietaria | Publico en Hugging Face |
| `CAMeL-Lab/bert-base-arabic-camelbert-mix` (backbone) | no disponible en la informacion | no disponible | Modelo base arabe | MIT | Publico en Hugging Face |
| Otros clasificadores dialectales arabes | no disponible | no disponible | Clasificacion dialectal | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no se ofrece comparacion de rendimiento.

## Limitaciones y advertencias

- Clases raras practicamente no aprendidas: F1 de 0.0 en `magreb` y muy bajo en `levant`, por el fuerte desbalanceo del conjunto de test.
- El macro-F1 de cinco clases en test es 0.3205; la accuracy de 0.734 puede resultar enganosa.
- No es un modelo generativo: no responde preguntas, no sigue instrucciones y no debe usarse como asistente.
- Solo arabe; no hay soporte documentado de otros idiomas.
- Licencia propietaria de EXCLUSIVE MOVIES LTD: el uso comercial requiere revisar los terminos, mientras que el backbone subyacente es MIT.
- La carga exige respetar `backbone_pin.json` (repositorio, revision y sha256 por fichero); si el backbone en esa revision no coincide, los resultados no son reproducibles.
- El modelo se publico por un rechazo de subida privada por limite de almacenamiento, no por una validacion adicional de calidad.
- No se documentan sesgos especificos mas alla del desbalanceo del dataset de origen.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-camelbert-mix-full-2e5
- Backbone: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Kernel de prueba citado en la model card: `mrexai/mrex-dialect-artefact-proof` (Kaggle)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

# Jjanklsmom/insept-thai-qa

## Resumen

`insept-thai-qa` es un conjunto de datos para ajuste fino y evaluación de tareas de respuesta a preguntas (QA) en tailandés, publicado por el usuario Jjanklsmom en Hugging Face. No se trata de un modelo con pesos entrenados, sino de un dataset de 8.823 filas en formato `messages` (system / user / assistant) que combina dos fuentes: `SuperAI2-Machima/ThaiQA_LST20` (MIT, ~7.643 filas) y `google/xquad` en su variante tailandesa (`xquad.th`, CC BY-SA 4.0, 1.190 filas). Su relevancia radica en que reúne datos reales, con licencia explícita y deduplicados, orientados a un idioma con poca cobertura en recursos abiertos de QA.

El dataset está pensado como base para fine-tuning de modelos de QA extractiva en tailandés y como material de instrucción. La parte procedente de XQuAD-Thai es QA extractiva pura: cada turno de usuario incluye el pasaje fuente y la pregunta, y la respuesta del asistente es el span dorado original. La parte de SuperAI2 aporta pares pregunta-respuesta adicionales del corpus ThaiQA.

Es importante subrayar que el autor declara explícitamente que el contenido no ha sido generado ni verificado por un LLM: las filas son datos reales descargados, reformateados al esquema `messages` y deduplicados. El repositorio tiene un tamaño de 0.0 GB según los metadatos de Hugging Face, lo que sugiere que los datos aún no se han subido o que el repositorio contiene solo la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (es un dataset, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandes (th) |
| Licencia | MIT y CC BY-SA 4.0 (mixta) |
| Formato de pesos | no disponible; datos en esquema `messages` (JSON) |
| Tamano del repositorio | 0.0 GB |
| Numero de filas | 8.823 |
| Categoria de tamano | 1K < n < 10K |
| Tarea | question-answering, text-generation |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: `insept-thai-qa` es un dataset, no un modelo entrenado. Su "arquitectura" es un esquema de datos con tres turnos por fila: un mensaje de sistema en tailandés que define el rol del asistente, un mensaje de usuario que contiene el pasaje y la pregunta (en el caso de XQuAD-Thai) o una pregunta directa (en el caso de SuperAI2), y un mensaje de asistente con la respuesta dorada.

La composición del dataset es la siguiente: aproximadamente 7.643 filas provienen de `SuperAI2-Machima/ThaiQA_LST20` bajo licencia MIT, y 1.190 filas provienen de `google/xquad` (`xquad.th`) bajo licencia CC BY-SA 4.0. El autor indica que el proceso de construcción consistió en descarga, reformateo al esquema `messages` y deduplicación. No se aplicó moderación ni limpieza de datos personales (PII) más allá del reformateo. No se impone una división train/validation: el usuario debe dividir los datos por su cuenta. No hay información sobre tokenización, número de tokens totales ni composición lingüística más allá del idioma tailandés.

## Capacidades

- Proporciona pares pregunta-respuesta en tailandés para ajuste fino supervisado (SFT) de modelos de QA.
- Soporta QA extractiva: la respuesta es un span del pasaje proporcionado (XQuAD-Thai).
- Soporta QA de respuesta corta y formato instrucción mediante el esquema `messages` con roles system / user / assistant.
- Permite entrenar modelos con formato de chat multi-turno (aunque cada fila es de un solo turno).
- Sirve como conjunto de evaluación para QA en tailandés.
- Compatible con la librería `datasets` de Hugging Face mediante `load_dataset("Jjanklsmom/insept-thai-qa")`.
- No incluye tool calling, agentes, visión, audio ni modo de razonamiento: es un dataset de texto plano.

## Casos de uso

- Ajuste fino de un modelo de QA extractiva en tailandés: se puede entrenar un encoder tipo XLM-R o un decoder pequeño con las 1.190 filas de XQuAD-Thai para que aprenda a localizar el span de respuesta dentro de un pasaje, aprovechando que las respuestas son spans dorados.
- Construcción de un sistema de búsqueda de respuestas sobre documentación: combinando el dataset con un pipeline de recuperación (RAG), se puede afinar el generador para que responda en tailandés citando el pasaje recuperado.
- Evaluación de modelos multilingües en tailandés: las filas de XQuAD-Thai permiten medir exactitud de span (EM/F1) de modelos como XLM-R o mT5 en un idioma de bajos recursos.
- Generación de datos sintéticos controlados: el esquema `messages` sirve como plantilla para que un LLM genere variaciones conversacionales a partir de los pares reales, manteniendo las respuestas doradas como ancla.
- Entrenamiento de asistentes de atención al cliente en tailandés: las filas de SuperAI2 aportan pares pregunta-respuesta de dominio general que se pueden mezclar con datos propios del negocio para adaptar el tono y el formato de respuesta.
- Investigación sobre calidad de datos en idiomas de bajos recursos: al estar etiquetado por fuente y licencia, permite estudiar el impacto de mezclar datos extractivos (XQuAD) con datos de QA general (SuperAI2) en el rendimiento final.
- Creación de un benchmark interno de QA tailandés: dividiendo el dataset en train/validation/test de forma estratificada por fuente, se obtiene una referencia reproducible para comparar modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica directamente: al ser un dataset de 8.823 filas en texto, el almacenamiento necesario es de megabytes, no de gigabytes.
- El hardware requerido dependerá del modelo que se ajuste con estos datos, no del dataset en sí.
- Para el fine-tuning de un encoder tipo XLM-R base (≈270M parámetros) con este dataset, una GPU consumer como RTX 3090 o RTX 4090 (24 GB) es suficiente.
- Para el fine-tuning de un decoder de 7B en precisión completa o LoRA, se recomienda A100 40/80 GB o H100; con cuantización QLoRA cabe en una RTX 4090.
- Opciones de despliegue del modelo resultante: vLLM, TGI, llama.cpp u Ollama, según el tamaño del modelo ajustado.
- Latencia y throughput: no disponibles, dependen del modelo entrenado.

## Comparativa con modelos similares

| Dataset | Idioma | Filas | Formato | Licencia | Fuentes |
|---|---|---|---|---|---|
| `insept-thai-qa` | tailandés | 8.823 | `messages` | MIT + CC BY-SA 4.0 | SuperAI2 ThaiQA_LST20, XQuAD-Thai |
| `google/xquad` (xquad.th) | multilingüe (incl. tailandés) | 1.190 (subconjunto th) | SQuAD (contexto, pregunta, respuestas) | CC BY-SA 4.0 | Traducción de SQuAD |
| `SuperAI2-Machima/ThaiQA_LST20` | tailandés | ~7.643 | QA plano | MIT | Corpus ThaiQA |
| `iapp/chartqa` | inglés | no disponible | QA sobre gráficos | no disponible | ChartQA |

La comparativa se limita a las fuentes originales, ya que no se dispone de información sobre otros datasets de QA tailandés en la documentación proporcionada. `insept-thai-qa` se diferencia por unificar ambas fuentes en un único esquema de chat y por declarar explícitamente la licencia de cada subconjunto.

## Limitaciones y advertencias

- El dataset es pequeño (8.823 filas) y predominantemente de QA extractiva de respuesta corta; el propio autor recomienda combinarlo con datos conversacionales propios.
- La licencia es mixta: MIT para SuperAI2 y CC BY-SA 4.0 para XQuAD-Thai. La parte share-alike obliga a que las obras derivadas que incorporen XQuAD-Thai se distribuyan bajo la misma licencia, lo que puede condicionar el uso comercial.
- No se aplicó moderación ni limpieza de PII más allá del reformateo; los datos pueden contener información sensible o contenido inapropiado.
- No hay división train/validation/test predefinida; el usuario debe dividir los datos por su cuenta, con el riesgo de fuga de datos si no se estratifica por fuente.
- El contenido no ha sido verificado por un LLM; pueden existir errores de reformateo o respuestas doradas incorrectas en las fuentes originales.
- Solo cubre tailandés; no sirve para entrenar capacidades multilingües ni de otro tipo (código, matemáticas, visión).
- El repositorio figura con 0.0 GB y 0 descargas, lo que sugiere que los datos pueden no estar efectivamente disponibles en el Hub; conviene verificar antes de depender de él.
- No se especifica la longitud máxima de los pasajes ni de las respuestas, dato relevante para configurar el truncamiento durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jjanklsmom/insept-thai-qa
- Fuente SuperAI2 ThaiQA_LST20: https://huggingface.co/datasets/SuperAI2-Machima/ThaiQA_LST20
- Fuente XQuAD (incluye xquad.th): https://huggingface.co/datasets/google/xquad
- Paper de XQuAD (Artetxe et al., 2019): https://arxiv.org/abs/1910.11856
- Paper de SQuAD, corpus original del que deriva XQuAD: https://arxiv.org/abs/1606.05250

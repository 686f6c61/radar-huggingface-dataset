# hziqnizm/budi95-indobert-absa

## Resumen

BUDI95 IndoBERT ABSA es un modelo de clasificación de texto en malayo, ajustado a partir de `indobenchmark/indobert-base-p2`, que realiza análisis de sentimiento basado en aspectos (ABSA) sobre comentarios de redes sociales acerca de BUDI95, el programa malasio de subvención del combustible RON95. El modelo devuelve simultáneamente dos etiquetas: el aspecto de la política al que se refiere el comentario (Adequacy, Eligibility, General, Government Trust, Usage Process) y su sentimiento (Negative, Neutral, Positive).

Lo desarrolla el autor hziqnizm como proyecto de fin de carrera en Ciencias de la Computación en la Universiti Teknologi MARA (UiTM) Shah Alam. Se entrenó sobre 2.999 comentarios de TikTok publicados entre septiembre de 2025 y abril de 2026, con anotación asistida por un modelo de lenguaje y revisión manual posterior. Su relevancia radica en que demuestra un ajuste fino de un encoder BERT para una tarea de doble cabeza (aspecto y sentimiento) en un dominio muy concreto y con recursos lingüísticos escasos, superando a mBERT y XLM-RoBERTa en los mismos datos de test.

Al tratarse de un proyecto académico con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un modelo de nicho, útil como referencia metodológica o para reproducir el pipeline en otros dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (IndoBERT), con dos cabezas lineales de clasificación |
| Parametros totales | no disponible (modelo base: IndoBERT base p2, aproximadamente 124 millones en la arquitectura base, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayo (código `ms`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_weights.pt`), con configuración y vocabulario de tokenizador de transformers; no se publican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte del encoder `indobenchmark/indobert-base-p2` y añade un dropout de 0,3 sobre el vector `[CLS]` seguido de dos cabezas lineales independientes, una para el aspecto (5 clases) y otra para el sentimiento (3 clases). Como las cabezas son personalizadas, el modelo no se carga con `pipeline()`; el propio autor incluye una clase `ABSAModel` en la model card para instanciarlo y cargar los pesos.

Los datos de entrenamiento son 2.999 comentarios de TikTok etiquetados inicialmente por un modelo de lenguaje y verificados después manualmente contra una guía de anotación; al menos una etiqueta se corrigió en 2.084 comentarios (69,5%), lo que indica una edición sustancial de las etiquetas iniciales. La división es de 2.100 comentarios de entrenamiento, 449 de validación y 450 de test, estratificada por aspecto y sentimiento. El ajuste fino se realizó durante 5 épocas con tamaño de lote 16, tasa de aprendizaje 2e-5 con calentamiento lineal, longitud máxima de 128 tokens y pesos de clase en ambas funciones de pérdida. La época seleccionada fue la de mayor media de los dos macro F1 de validación. Antes del entrenamiento, los textos se normalizaron: expansión de jerga, conversión de emojis a palabras (por ejemplo, `[gelak]`) y eliminación de enlaces y menciones. No se ha documentado el uso de RLHF ni DPO.

## Capacidades

- Clasificación de aspectos de una política pública en comentarios de redes sociales (5 clases: Adequacy, Eligibility, General, Government Trust, Usage Process).
- Clasificación de sentimiento en tres clases (Negative, Neutral, Positive) a nivel de comentario.
- Procesamiento de texto en malayo, en particular lenguaje informal de redes sociales tras normalización de jerga y emojis.
- Inferencia rápida con un encoder BERT de longitud máxima de 128 tokens, adecuada para volúmenes altos de comentarios.
- No incluye generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.
- No soporta capacidades multilingües declaradas: el autor solo indica `ms`.

## Casos de uso

- Monitorización de opinión pública sobre BUDI95: clasificar en lote miles de comentarios de TikTok o de otras redes para obtener una distribución diaria de aspectos y sentimientos, aprovechando la inferencia rápida de un encoder BERT sobre textos de hasta 128 tokens.
- Panel de indicadores para un organismo público o un medio de comunicación: agregar las predicciones por aspecto (por ejemplo, Government Trust o Eligibility) para detectar qué dimensión del programa concentra las quejas.
- Investigación académica sobre NLP en malayo: servir de línea base reproducible para ABSA en dominio concreto, dado que el autor publica el código, los datos y los cuadernos de entrenamiento en GitHub.
- Detección temprana de focos de conflicto: filtrar los comentarios clasificados como Negative en el aspecto Usage Process o Eligibility y revisarlos manualmente para escalar incidencias.
- Clasificación previa en un sistema de atención ciudadana: enrutar automáticamente consultas o quejas sobre el subsidio hacia el departamento correspondiente según el aspecto detectado.
- Reproducción y extensión metodológica: reutilizar el esquema de doble cabeza y la ingeniería de datos (etiquetado asistido por LLM con revisión humana) para construir clasificadores equivalentes en otros países o idiomas con poco corpus anotado.
- Análisis de campañas en tiempo real: integrar el modelo en un proceso que consuma un flujo de comentarios normalizados y almacene las salidas en una base de datos para su posterior análisis de series temporales.

## Benchmarks y rendimiento

Resultados en el conjunto de test de 450 comentarios, comparados con mBERT y XLM-RoBERTa según el autor:

| Modelo | Macro F1 aspecto | Macro F1 sentimiento | Accuracy aspecto | Accuracy sentimiento |
|---|---|---|---|---|
| mBERT | 0,6987 | 0,6255 | 0,7200 | 0,6889 |
| XLM-RoBERTa | 0,7357 | 0,6122 | 0,7533 | 0,6733 |
| IndoBERT (este modelo) | 0,7406 | 0,6849 | 0,7600 | 0,7378 |

F1 por clase para este modelo:

| Aspecto | F1 | Comentarios de test |
|---|---|---|
| Eligibility | 0,8040 | 106 |
| Adequacy | 0,7949 | 109 |
| Government Trust | 0,7704 | 137 |
| General | 0,6731 | 47 |
| Usage Process | 0,6604 | 51 |

| Sentimiento | F1 | Comentarios de test |
|---|---|---|
| Negative | 0,8057 | 304 |
| Neutral | 0,6259 | 115 |
| Positive | 0,6230 | 31 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un encoder base de aproximadamente 124 millones de parámetros, la inferencia en FP32 requiere del orden de 0,5-1 GB de VRAM; en FP16 alrededor de 0,3-0,5 GB. No hay datos oficiales de VRAM en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo puede ejecutarse en RTX 3060, RTX 4070, RTX 4090, A100 o H100 sin problemas de capacidad.
- Cabe con holgura en GPU de consumo e incluso en CPU para lotes moderados, dado su tamaño y longitud máxima de 128 tokens.
- Opciones de despliegue: al usar cabezas personalizadas y pesos en `model_weights.pt`, no es compatible directamente con `pipeline()`, vLLM, Ollama o llama.cpp sin conversión previa. El despliegue natural es un script de PyTorch o un servicio FastAPI/Flask con `torch` y `transformers`; para GPU dedicada se puede envolver en TGI con implementación personalizada o exportarlo a ONNX.
- Latencia y throughput: no disponibles en la información proporcionada. Por la arquitectura base y la longitud máxima, se espera una latencia por lote de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 aspecto | Macro F1 sentimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IndoBERT ABSA (este modelo) | no disponible (base IndoBERT) | 128 tokens | 0,7406 | 0,6849 | MIT | Hugging Face, 0 descargas, repo de 0,5 GB |
| mBERT | no disponible | no disponible | 0,6987 | 0,6255 | Apache 2.0 (según el modelo base de Google) | Ampliamente disponible |
| XLM-RoBERTa | no disponible | no disponible | 0,7357 | 0,6122 | MIT (según el modelo base de Meta) | Ampliamente disponible |

La comparación se limita a los tres modelos evaluados por el autor en el mismo conjunto de test. No se dispone de comparativas con otros modelos específicos de ABSA en malayo ni con LLM de propósito general evaluados sobre estos datos.

## Limitaciones y advertencias

- El modelo está especializado en un único programa (BUDI95) y una única plataforma (TikTok); se espera un rendimiento inferior en otros temas o en malayo formal.
- Cada comentario recibe un único aspecto, aunque mencione varios.
- El etiquetado lo revisó un solo anotador, por lo que no se midió el acuerdo entre anotadores.
- Los comentarios positivos son escasos (31 de 450 en el test) y esa clase obtiene el F1 más bajo en sentimiento (0,6230).
- El sarcasmo es una dificultad conocida según el autor.
- Las predicciones describen los comentarios recogidos y no miden la opinión de toda la población malasia.
- Requiere aplicar la misma normalización previa (expansión de jerga, emojis a palabras, eliminación de enlaces y menciones) para obtener los resultados reportados.
- No es compatible con `pipeline()` por el uso de cabezas personalizadas; hay que cargar los pesos manualmente.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia y las condiciones del modelo base `indobenchmark/indobert-base-p2` antes de producción.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea en clases minoritarias y textos ambiguos.
- No se ha validado en producción ni tiene métricas de rendimiento en despliegue; 0 descargas y 0 likes indican ausencia de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/hziqnizm/budi95-indobert-absa
- GitHub (código, datos y cuadernos): https://github.com/hziqnizm/budi95-absa
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p2
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.

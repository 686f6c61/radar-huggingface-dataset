# d0rj/rut5-base-summ-v2

## Resumen

rut5-base-summ-v2 es un modelo de resumen abstractivo (summarization) desarrollado por el usuario d0rj, obtenido mediante fine-tuning del modelo base ai-forever/ruT5-base. Está especializado en la generación de resúmenes de documentos y diálogos, con especial énfasis en ruso (aunque también declara soporte para inglés). Con 222,9 millones de parámetros, es un modelo compacto que puede ejecutarse en hardware modesto.

El modelo se distribuye a través de Hugging Face con la librería transformers y el pipeline de summarization, y emplea una arquitectura encoder-decoder de tipo T5 (text-to-text). Su relevancia radica en que ofrece una alternativa ligera y de código abierto para tareas de resumen en ruso, un idioma con menos recursos que el inglés, cubriendo tanto texto periodístico como diálogos y reseñas.

El modelo fue entrenado sobre una amplia mezcla de datasets multilingües y en ruso, incluyendo XSum, CNN/DailyMail, Gazeta, XL-Sum, SAMSum, DialogSum y MLSUM, entre otros. No se dispone de información sobre la licencia en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 222.903.552 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5 (Text-to-Text Transfer Transformer), un transformer encoder-decoder en el que todas las tareas se formulan como generación de texto condicionada a una entrada. Parte del checkpoint ai-forever/ruT5-base, una adaptación al ruso del T5 original, y se ha afinado específicamente para resumen. El tamaño de 222,9 millones de parámetros corresponde a la variante "base" de la familia T5.

El entrenamiento se realizó sobre una mezcla heterogénea de datasets, según declara la model card: corpus de noticias y artículos (XSum, CNN/DailyMail, Gazeta, XL-Sum, MLSUM, Curation Corpus), diálogos (SAMSum, DialogSum, RuDialogSum, QMSum), documentos científicos (SciTLDR), reseñas (reviews_russian), así como datos de instrucciones (databricks-dolly-15k y su versión en ruso). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta de la mezcla ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del fine-tuning estándar.

## Capacidades

- Generación de resúmenes abstractivos de documentos y artículos de noticias.
- Resumen de diálogos y conversaciones multi-turno (diálogo-summarization).
- Generación de texto text-to-text genérica en el marco del paradigma T5.
- Soporte multilingüe limitado a inglés y ruso.
- Capacidad de procesar entradas de diversa naturaleza: noticias, reseñas, actas de reuniones, artículos científicos y correos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Resumen de actas de reuniones: el modelo puede condensar transcripciones o actas (entrenado con RuDialogSum y QMSum) en un resumen breve, adecuado para generar minutas automáticas en herramientas de colaboración.
- Resumen de hilos de conversación en atención al cliente: gracias a su entrenamiento con SAMSum y DialogSum, puede resumir conversaciones multi-turno y producir una línea de resumen para el agente o el CRM.
- Síntesis de noticias para boletines: con datasets como Gazeta, XL-Sum y MLSUM, puede generar titulares o sumarios de artículos periodísticos en ruso para agregadores de noticias.
- Resumen de reseñas de productos: entrenado con reviews_russian, puede condensar opiniones de usuarios en un resumen representativo para fichas de producto o paneles de análisis de sentimiento.
- Procesamiento de documentación científica: el uso de SciTLDR permite generar resúmenes de abstracts o artículos técnicos para repositorios y motores de búsqueda académica.
- Preprocesado en pipelines de datos: al ser un modelo pequeño (222,9 M de parámetros), puede integrarse en pipelines de ingesta para resumir grandes volúmenes de texto antes de indexarlos o almacenarlos.
- Resumen bilingüe en/ru: para organizaciones que operan en ambos idiomas, permite un único modelo para tareas de síntesis en inglés y ruso, simplificando el despliegue.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (métricas ROUGE, no verificadas):

| Dataset (idioma) | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|
| WikiLingua (RU) | 15,97 | 4,83 | 14,39 |
| Gazeta (RU) | 24,84 | 9,10 | 18,43 |
| Mixed Summarization (RU) | 18,73 | 7,42 | 15,00 |
| XL-Sum (RU) | 21,76 | 7,80 | 18,10 |
| Curation Corpus RU (RU) | 26,46 | 11,51 | 20,34 |
| SAMSum RU (RU) | 33,49 | 13,09 | 28,97 |
| RuDialogSum (RU) | 34,12 | 13,34 | 29,46 |
| MLSUM (RU) | 8,95 | 1,70 | 8,34 |
| HumArticles (RU) | 27,16 | 22,47 | 26,40 |
| Reviews Russian (RU) | 9,78 | 2,02 | 8,46 |
| XSum (EN) | 25,98 | 6,65 | no disponible en la información |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo está orientado exclusivamente a resumen.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos; en la práctica, entre 1 y 2 GB contando activaciones y overhead.
- En fp16/bf16: aproximadamente 0,45 GB para pesos, con un consumo total de inferencia por debajo de 1,5 GB en la mayoría de configuraciones.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para cargas moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir múltiples peticiones concurrentes; para uso individual basta una GPU de gama media.
- Opciones de despliegue: transformers (pipeline de summarization), Text Generation Inference (el modelo declara endpoints_compatible), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| d0rj/rut5-base-summ-v2 | 222,9 M | no disponible | en, ru | no disponible | Fine-tuning de ruT5-base para resumen |
| ai-forever/ruT5-base | ~222 M | no disponible | ru | no disponible | Modelo base; no especializado en resumen |
| google/mt5-base | ~580 M | no disponible | multilingüe | Apache 2.0 | Base multilingüe, requiere fine-tuning para resumen |
| IlyaGusev/rut5_base_sum_gazeta | ~222 M | no disponible | ru | no disponible | Resumen especializado en noticias en ruso |

La comparativa se limita a modelos de la misma familia o propósito; no se dispone de datos de rendimiento comparativos verificados en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible, lo que impide confirmar si se permite el uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false).
- El modelo está orientado principalmente al ruso; su rendimiento en inglés, aunque declarado, es secundario y no está respaldado por métricas completas en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos: puede introducir información no presente en el texto fuente, especialmente con entradas largas o ambiguas.
- No se documenta la longitud máxima de contexto, lo que limita la planificación de cargas con documentos extensos.
- No soporta tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas de agente.
- El tamaño del repo (0,9 GB) sugiere que puede contener checkpoints adicionales; verificar los archivos antes de desplegar.
- Al ser un modelo pequeño, su capacidad de generalización en dominios muy especializados puede ser limitada en comparación con modelos de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/d0rj/rut5-base-summ-v2
- Modelo base: https://huggingface.co/ai-forever/ruT5-base
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.

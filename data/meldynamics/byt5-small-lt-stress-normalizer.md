# meldynamics/byt5-small-lt-stress-normalizer

## Resumen

El ByT5-small Lithuanian stress normalizer es un modelo de la familia T5, concretamente un fine-tuning de google/byt5-small, desarrollado por meldynamics. Su tarea es convertir texto lituano escrito en texto lituano hablado con marcas de acentuación (grave, aguda, tilde como caracteres combinantes) y expandir cifras y números a palabras en el caso y género gramatical correctos. Resuelve un problema muy específico del procesado de texto lituano para síntesis de voz (TTS) y normalización inversa de texto: la lengua lituana requiere marcas de acentuación que el texto escrito habitualmente omite.

El modelo tiene 299.637.760 parámetros y una arquitectura encoder-decoder T5 con tokenización a nivel de byte (ByT5), lo que le permite operar sobre secuencias UTF-8 de hasta aproximadamente 2.000 bytes por entrada. Se entrenó sobre los corpus meldynamics/lt-stress-normalization-corpus y meldynamics/lt-stressed-corpus. El autor lo describe explícitamente como un proyecto de sandbox, no como un normalizador de producción, y advierte que las puntuaciones publicadas miden concordancia con el estrés automático del corpus, no exactitud verificada humanamente.

Es relevante ahora porque ejemplifica una estrategia de descomposición de tareas: en lugar de pedir a un LLM que haga toda la normalización, se delega la interpretación contextual (expansión de abreviaturas, desambiguación de cifras) a un agente LLM y se reserva este modelo pequeño para la acentuación pura. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder con tokenización a nivel de byte (ByT5) |
| Parámetros totales | 299.637.760 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana declarada; entradas de hasta ~2.000 bytes UTF-8, una frase por entrada |
| Tipos de cuantización | no disponible (el autor reporta evaluaciones en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | lituano (lt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un T5ForConditionalGeneration basado en google/byt5-small. La tokenización a nivel de byte elimina el vocabulario de subpalabras y permite representar cualquier secuencia UTF-8, incluidas las marcas combinantes de acentuación (U+0300, U+0301, U+0303) que el modelo debe emitir. La generación se evaluó con decodificación greedy en bf16 y el autor recomienda no aplicar normalización NFC al texto acentuado, porque algunas marcas se fusionan en letras precompuestas poco frecuentes en los datos de entrenamiento.

El entrenamiento se realizó sobre los corpus meldynamics/lt-stress-normalization-corpus y meldynamics/lt-stressed-corpus. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el autor indica que los mapeos numéricos de los datos de entrenamiento no han pasado una auditoría humana completa de publicación. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Normalización de texto lituano escrito a texto hablado acentuado, añadiendo marcas de estrés como caracteres combinantes.
- Expansión de cifras y números a palabras en el caso y género correctos (por ejemplo, "6" a "šešias", "8507" a "aštuoni tūkstančiai penki šimtai septyni").
- Conservación del estrés ya presente en la entrada; si la entrada ya es texto hablado, solo añade acentuación.
- Procesamiento a nivel de byte, lo que permite manejar cualquier carácter UTF-8 sin tokens desconocidos.
- Entrada esperada de una frase por elemento, hasta aproximadamente 2.000 bytes.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al lituano.

## Casos de uso

- Preprocesado para TTS en lituano: el modelo convierte texto escrito sin acentos en texto con marcas de estrés que un motor de síntesis de voz puede pronunciar correctamente, incluyendo la expansión de cifras a palabras.
- Normalización inversa de texto: a partir de texto hablado acentuado se puede obtener una representación coherente para pipelines de datos de voz, manteniendo el estrés existente.
- Enriquecimiento de corpus lingüísticos: añadir acentuación automática a transcripciones o textos planos para investigación fonética y lexicográfica del lituano.
- Componente de un pipeline con agente LLM: el agente interpreta abreviaturas, fechas y códigos, y este modelo se encarga únicamente de la acentuación, tal como propone el autor con la skill lt-text-normalizer.
- Generación de datos de entrenamiento para modelos de voz: producir pares texto escrito/texto acentuado a escala para aumentar datasets de TTS.
- Corrección asistida de textos lituanos: detectar y proponer acentuación en documentos donde el estrés es ambiguo, siempre con revisión humana dado el carácter de sandbox del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye ejemplos cualitativos de entradas y salidas en filas de test reservadas, comparadas con la referencia del corpus, sin métricas agregadas como MMLU, HumanEval o GSM8K (no aplicables a esta tarea). El autor advierte que las puntuaciones mencionadas miden concordancia con el estrés automático del corpus, no exactitud verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~300 millones de parámetros, en bf16 requiere aproximadamente 0,6 GB solo para pesos; con overhead de activaciones y tokenizador, cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (código de ejemplo con T5ForConditionalGeneration), text-generation-inference según los tags del repo, y potencialmente llama.cpp/Ollama si se generan conversiones GGUF (no documentadas por el autor).
- Latencia y throughput estimados: no disponible; el autor solo reporta evaluaciones con decodificación greedy en bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meldynamics/byt5-small-lt-stress-normalizer | 299.637.760 | ~2.000 bytes por entrada | Normalización de estrés lituano | CC-BY-4.0 | Hugging Face |
| google/byt5-small (base) | ~300 M | no disponible | Texto a texto genérico | Apache-2.0 | Hugging Face |
| Modelos TTS lituanos comerciales | no disponible | no disponible | Síntesis de voz | propietaria | comercial |

No se dispone de información sobre otros normalizadores de estrés lituano comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Proyecto de sandbox: el autor lo describe explícitamente como un experimento, no como un normalizador de producción, con límites estructurales.
- La normalización contextual (si "2" se lee "du", "dvi", "dviem" o "antras"; si "5 val." es hora o duración; expansión de abreviaturas, fechas o códigos) queda fuera del alcance de un modelo estrecho y se delega a un LLM.
- Las puntuaciones publicadas miden concordancia con el estrés automático del corpus, no exactitud verificada; los mapeos numéricos de los datos de entrenamiento no han pasado una auditoría humana completa.
- Riesgo de errores en casos gramaticales y colectivos, como muestran los ejemplos de la model card (por ejemplo, "šešių rajonų" frente a "šeši rajonų", o "ketveri" frente a "keturi").
- Ambigüedad en homógrafos de estrés (por ejemplo, "brangios").
- Solo lituano; no soporta otros idiomas.
- No se recomienda normalización NFC del texto acentuado, porque las marcas pueden fusionarse en letras precompuestas poco frecuentes en el entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el carácter experimental del modelo desaconseja su uso en producción sin validación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meldynamics/byt5-small-lt-stress-normalizer
- Dataset de entrenamiento: https://huggingface.co/datasets/meldynamics/lt-stress-normalization-corpus
- Corpus fuente: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
- Skill de agente lt-text-normalizer: https://github.com/MELDYNAMICS/lt-text-normalizer
- Skill en skills.sh: https://skills.sh/MELDYNAMICS/lt-text-normalizer/lt-text-normalizer
- Skill en Skills Directory: https://www.skillsdirectory.com/skills/meldynamics-lt-text-normalizer
- Modelo base: https://huggingface.co/google/byt5-small

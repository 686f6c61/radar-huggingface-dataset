# medbridge-ai/mms-1b-ewe-waxal

## Resumen

`medbridge-ai/mms-1b-ewe-waxal` es un adaptador de reconocimiento automático del habla (ASR) para ewe, una lengua gbe hablada en Ghana, Togo y Benín. Se construye sobre el modelo base MMS-1B-all de Meta (Massively Multilingual Speech), un sistema wav2vec2 con aproximadamente 965 millones de parámetros, y se ajusta específicamente sobre el corpus Nuƒo WAXAL de ewe. El autor es medbridge-ai, un perfil del que no se dispone de información adicional en la documentación proporcionada.

El modelo resuelve un problema concreto: la transcripción de voz en ewe, un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales. El ajuste se evalúa sobre un conjunto de test fijo de 1.443 enunciados del benchmark WAXAL, particionado en hablantes vistos (37 hablantes) y hablantes estrictamente disjuntos (18 hablantes), lo que permite medir la generalización a voces no vistas durante el entrenamiento.

La relevancia actual reside en que los adaptadores sobre MMS-1B permiten especializar un modelo multilingüe masivo con un coste de entrenamiento reducido, manteniendo la arquitectura y el tokenizador del modelo base. El resultado reportado es un WER del 43,87 % en bruto y del 42,33 % sin puntuación, cifras que deben interpretarse en el contexto de un idioma de bajos recursos y un corpus de evaluación limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (adaptador sobre MMS-1B-all) |
| Parámetros totales | 964.719.031 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | ewe (código `ee`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3,9 GB |
| Pipeline | automatic-speech-recognition |
| Dataset de ajuste/evaluación | medbridge-ai/Nufo |
| Métricas reportadas | WER, CER |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2 propia de la familia MMS (Massively Multilingual Speech) de Meta: un extractor de características convolucional sobre la forma de onda cruda, seguido de un transformer que produce representaciones latentes, y una cabeza de clasificación CTC sobre un vocabulario de caracteres. El adaptador de ewe se aplica sobre el checkpoint MMS-1B-all, que emplea adaptadores específicos por idioma para reutilizar el grueso de los pesos multilingües con un coste adicional mínimo.

El ajuste se realiza sobre el corpus Nuƒo WAXAL de ewe, según indica la model card. No se especifican en la información disponible el número de horas de audio, la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de aumento de datos, regularización o decodificación con modelo de lenguaje durante el ajuste. La evaluación se lleva a cabo sobre un conjunto de test fijo de 1.443 enunciados del benchmark WAXAL, dividido en `test_seen` (37 hablantes vistos) y `test_unseen` (18 hablantes estrictamente disjuntos), lo que constituye una partición diseñada para medir la generalización a hablantes no vistos.

## Capacidades

- Reconocimiento automático del habla en ewe a partir de audio en forma de onda.
- Transcripción CTC a nivel de carácter (el vocabulario depende del tokenizador del modelo base MMS).
- Evaluación de generalización a hablantes no vistos mediante la partición `test_unseen`.
- Métricas de calidad reportadas: WER y CER.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento, visión ni audio más allá del ASR.
- El soporte multilingüe se limita al ewe en este adaptador, aunque el modelo base MMS-1B-all es multilingüe.

## Casos de uso

- Transcripción de reuniones y actas en ewe: el adaptador convierte audio de reuniones en texto para su posterior revisión, aprovechando que el modelo está especializado en habla ewe y que el WER sin puntuación (42,33 %) es ligeramente mejor que el bruto, lo que sugiere que la puntuación no aporta y puede omitirse en el postprocesado.
- Subtitulado de contenido audiovisual en ewe: integrado en un pipeline de ASR, permite generar subtítulos para vídeos y programas dirigidos a comunidades ewe, con la salvedad de que la tasa de error exige revisión humana.
- Digitalización de archivos orales: transcripción de grabaciones históricas o etnográficas en ewe para su catalogación y búsqueda textual, aprovechando la partición `test_unseen` como indicador de robustez ante voces no vistas.
- Atención al cliente en ewe: transcripción de llamadas o mensajes de voz en centros de contacto que atienden a población ewe, con el modelo como primer paso de un pipeline que derive el texto a un sistema de clasificación o respuesta.
- Investigación lingüística: generación de transcripciones alineadas para estudios fonéticos y léxicos del ewe, usando las salidas CTC a nivel de carácter como base para el análisis.
- Evaluación comparativa de ASR de bajos recursos: el modelo sirve como referencia reproducible sobre el conjunto `test_full` de WAXAL, con particiones `test_seen` y `test_unseen` documentadas, para comparar futuros adaptadores de ewe.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, sobre el conjunto de test fijo de 1.443 enunciados de WAXAL:

| Métrica | Valor reportado |
|---|---|
| WER bruto (raw) | 43,87 % |
| WER sin puntuación (no-punct) | 42,33 % |
| Partición de evaluación | `test_full` (1.443 enunciados) |
| Hablantes vistos (`test_seen`) | 37 hablantes |
| Hablantes no vistos (`test_unseen`) | 18 hablantes |

No se han publicado resultados desglosados por partición (`test_seen` frente a `test_unseen`), ni valores de CER, ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo para los pesos (964,7 M de parámetros), más el overhead de activaciones y del extractor convolucional; en la práctica, entre 5 y 6 GB.
- En fp16/bf16: aproximadamente 1,9 GB para los pesos, con un total estimado de 3 a 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM en precisión reducida; A100, H100 o RTX 4090 ofrecen margen sobrado y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 2070) en fp16.
- Opciones de despliegue: al ser un modelo wav2vec2 con safetensors, es compatible con la librería `transformers` (pipeline `automatic-speech-recognition`) y con servidores de inferencia que soporten dicha arquitectura; no se documenta compatibilidad con llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER ewe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medbridge-ai/mms-1b-ewe-waxal | 964,7 M | no disponible | 43,87 % (raw) | no disponible | Hugging Face |
| MMS-1B-all (base, sin adaptador ewe) | ~965 M | no disponible | no disponible | no disponible | Hugging Face (Meta) |
| Whisper large-v3 | 1.550 M | 30 s de audio | no disponible para ewe | MIT (según el modelo original) | Hugging Face (OpenAI) |

La comparación con Whisper large-v3 se incluye por categoría (ASR multilingüe de tamaño similar), pero no se dispone de cifras de WER en ewe para ninguno de los dos modelos alternativos en la información proporcionada. No se han publicado comparativas directas con otros adaptadores de ewe.

## Limitaciones y advertencias

- El WER del 43,87 % es elevado para uso en producción sin revisión humana; la transcripción automática en ewe con este modelo requiere corrección posterior.
- No se documentan sesgos conocidos, pero al entrenarse sobre un corpus único (Nuƒo WAXAL) puede presentar sesgo hacia las variedades dialectales, el registro y las condiciones acústicas de dicho corpus.
- Riesgo de alucinación: en ASR, el equivalente es la generación de texto plausible pero incorrecto, especialmente en segmentos con ruido o habla solapada; no se documenta el comportamiento en estas condiciones.
- El alcance lingüístico se limita al ewe; no debe esperarse un rendimiento aceptable en otras lenguas gbe ni en code-switching con inglés u otros idiomas.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial; es imprescindible verificar la licencia del modelo base MMS-1B-all y del corpus Nuƒo WAXAL antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No se especifican los términos de uso del dataset Nuƒo WAXAL ni posibles restricciones de privacidad sobre las grabaciones.
- El modelo no incluye puntuación de forma fiable (el WER sin puntuación es ligeramente inferior al bruto), por lo que el postprocesado debe añadir puntuación si se necesita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medbridge-ai/mms-1b-ewe-waxal
- Dataset de referencia: https://huggingface.co/datasets/medbridge-ai/Nufo
- Modelo base MMS-1B-all (Meta): no disponible en la información proporcionada
- Paper de MMS (Massively Multilingual Speech): no disponible en la información proporcionada
- Repositorio o demo del autor: no disponible en la información proporcionada

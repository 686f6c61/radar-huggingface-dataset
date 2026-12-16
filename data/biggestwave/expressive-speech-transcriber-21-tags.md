# BiggestWave/Expressive-Speech-Transcriber-21-Tags

## Resumen

Expressive-Speech-Transcriber-21-Tags es un ajuste fino de `openai/whisper-small` desarrollado por BiggestWave que convierte audio en bruto en transcripciones enriquecidas con etiquetas paralingüísticas y no verbales insertadas en línea dentro del propio texto. Frente a un ASR convencional, que solo transcribe palabras, este modelo intenta capturar también el *cómo* se dice: susurros, risas, llantos, gritos, toses, suspiros y otros eventos vocales, hasta un total de 21 etiquetas WESR-21 (6 tramos continuos y 15 eventos discretos).

El modelo es bilingüe inglés-chino, procesa audio mono a 16 kHz troceado en ventanas de hasta 30 segundos y se distribuye con licencia MIT en formato `safetensors` para la librería `transformers`. Su relevancia radica en que resuelve la transcripción expresiva en una sola pasada, sin necesidad de un segundo modelo etiquetador ni de un pipeline de postprocesado, lo que simplifica la indexación de pódcasts, vídeo y llamadas de centro de atención.

El rendimiento publicado es desigual: alcanza un micro-F1 combinado de 0,6649 en WESR-Bench con un WER de 16,98 % en inglés y 18,34 % en chino, pero solo 11 de las 21 etiquetas producen predicciones fiables y el macro-F1 se queda en 0,2338. Es, por tanto, un modelo útil para prototipado e investigación en habla expresiva, no una solución madura para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) |
| Parametros totales | 241.779.456 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 s (16 kHz mono) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder de 241,8 millones de parámetros diseñado para reconocimiento automático de habla. Sobre esa base, BiggestWave realiza un ajuste fino para que el decodificador genere, además del texto transcrito, etiquetas WESR-21 en línea: seis tramos continuos delimitados con etiquetas de ángulo (`singing`, `whispering`, `crying`, `shouting`, `laughing`, `panting`) y quince eventos discretos entre corchetes (`cough`, `laughs`, `sigh`, `clear_throat`, `cry`, `scream`, `inhale`, `breathing`, `crowd_laughter`, `chuckle`, `exhale`, `giggle`, `roar`, `shout`, `sobbing`).

La innovación técnica destacada por el autor es el uso de un *checkpoint soup*: se promedian los pesos de varios checkpoints ajustados de Whisper-small en un único conjunto de pesos para estabilizar el rendimiento en la cola larga de etiquetas. No se detalla en la información disponible el volumen de tokens de audio empleado en el entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor recomienda decodificación con búsqueda por haz (5 haces), selección automática de idioma EN/ZH y supresión de los marcadores inestables `laughing` y `breathing`.

## Capacidades

- Transcripción de voz a texto con etiquetas paralingüísticas y no verbales insertadas en línea, en una sola pasada.
- Detección de tramos expresivos continuos: canto, susurro, llanto, grito, risa y jadeo.
- Detección de eventos vocales discretos: tos, risa puntual, suspiro, carraspeo, grito, inhalación, respiración, risa de público, carcajada, exhalación, risita, rugido, grito y sollozo.
- Enrutamiento automático de idioma inglés/chino o selección explícita de idioma.
- Decodificación con búsqueda por haz para mejorar tanto las etiquetas como el texto.
- Entrada de audio mono a 16 kHz troceado en segmentos de hasta 30 segundos.
- API estándar de `transformers` (pipeline `automatic-speech-recognition`).
- No se menciona soporte de tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Indexación de pódcasts y vídeo: el modelo permite buscar fragmentos por estado emocional o evento vocal (por ejemplo, localizar todos los momentos de risa o susurro) gracias a las etiquetas insertadas en la transcripción, sin pipeline adicional.
- Análisis de llamadas en centros de atención: transcribir conversaciones y marcar automáticamente suspiros, carraspeos o gritos para detectar llamadas con carga emocional elevada y priorizar revisiones de calidad.
- Herramientas de accesibilidad: generar subtítulos que reflejen no solo las palabras sino también sonidos no verbales relevantes, mejorando la experiencia de personas con discapacidad auditiva.
- Investigación en habla expresiva: disponer de un etiquetador WESR-21 de código abierto y licencia MIT para estudios de prosodia, emoción y eventos vocales no verbales en corpus inglés y chino.
- Prototipado de asistentes de voz: dotar al asistente de percepción del estado del usuario (susurro, risa, grito) para adaptar la respuesta, aunque requiere validación por la tasa de acierto limitada del modelo.
- Análisis de contenido para moderación: detectar gritos, llantos o rugidos en audio subido por usuarios como señal preliminar para revisión humana.
- Generación de subtítulos en tiempo casi real: al ser un modelo compacto de 241,8 millones de parámetros, puede desplegarse en hardware modesta para transcripción por lotes de audio corto.

## Benchmarks y rendimiento

Resultados publicados en WESR-Bench (927 enunciados, inglés y chino, 2,29 h) con la configuración recomendada: selección automática de idioma, búsqueda por haz de 5 y supresión de `laughing`/`breathing`.

| Metrica | Valor |
|---|---|
| Micro-F1 combinado | 0,6649 (P 0,7817 / R 0,5785) |
| Macro-F1 (21 etiquetas) | 0,2338 |
| Micro-F1 de tramos continuos | 0,6717 |
| Micro-F1 de eventos discretos | 0,2921 |
| F1 combinado en inglés | 0,6575 |
| F1 combinado en chino | 0,6689 |
| WER sin etiquetas, inglés | 16,98 % |
| WER sin etiquetas, chino | 18,34 % |
| Referencia con decodificación greedy | Micro-F1 0,6597; WER EN 18,84 % / ZH 19,36 % |

Rendimiento por etiqueta (F1, mejor configuración):

| Etiqueta | Tipo | F1 |
|---|---|---|
| singing | tramo | 0,948 |
| whispering | tramo | 0,771 |
| cough | evento | 0,598 |
| crying | tramo | 0,568 |
| sigh | evento | 0,431 |
| laughs | evento | 0,415 |
| scream | evento | 0,300 |
| clear_throat | evento | 0,274 |
| cry | evento | 0,264 |
| shouting | tramo | 0,182 |
| inhale | evento | 0,160 |
| laughing / breathing | tramo / evento | 0,000 (suprimidas en la decodificación recomendada) |
| panting, crowd_laughter, sobbing, roar, shout, chuckle, giggle, exhale | tramo / evento | 0,000 (sin predicciones fiables) |

El autor explica que el micro-F1 combinado es alto porque los tres tramos de mayor volumen —whispering (37,0 % del soporte), singing (19,3 %) y crying (18,6 %)— concentran el 74,9 % de las posiciones anotadas, y los tramos en conjunto representan el 91,4 % del soporte frente al 8,6 % de los eventos discretos. El macro-F1 de 23,4 refleja con honestidad la debilidad de la cola larga.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (241,8 millones de parámetros, unos 1,0 GB de pesos en safetensors), cabe con holgura en GPU de consumo.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4-6 GB de VRAM debería ser suficiente para inferencia en FP16, aunque no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, si bien no se confirma en la documentación.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), con compatibilidad de endpoints según los metadatos del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone / configuración | Micro P / R / F1 (%) | Macro F1 (%) | WER EN | WER ZH |
|---|---|---|---|---|---|
| Expressive-Speech-Transcriber-21-Tags | Whisper-small ajustado, búsqueda por haz | 0,7817 / 0,5785 / 0,6649 | 0,2338 | 16,98 % | 18,34 % |
| Whisper-small (zero-shot, sin entrenamiento en etiquetas) | Whisper-small | No disponible (la tabla del autor está truncada) | No disponible | No disponible | No disponible |

Alternativas comparables de la misma categoría (transcripción con etiquetado paralingüístico) no se detallan en la información disponible. Como referencia de modelo base, `openai/whisper-small` ofrece transcripción bilingüe sin etiquetas expresivas; este ajuste añade las 21 etiquetas WESR-21 manteniendo el mismo tamaño de 241,8 millones de parámetros y la licencia MIT.

## Limitaciones y advertencias

- Diez de las 21 etiquetas no producen predicciones fiables (F1 = 0,000): `panting`, `crowd_laughter`, `sobbing`, `roar`, `shout`, `chuckle`, `giggle`, `exhale`, además de `laughing` y `breathing`, que se suprimen en la decodificación recomendada por inestabilidad.
- El macro-F1 de 0,2338 indica un rendimiento pobre en la cola larga de etiquetas; el micro-F1 elevado está dominado por tres tramos de alto volumen.
- El recall combinado es de 0,5785: el modelo pierde una fracción significativa de las anotaciones presentes en el audio.
- Riesgo de alucinación en etiquetas y texto: no se documentan análisis específicos de alucinación, pero es un comportamiento conocido en modelos Whisper ajustados.
- Solo cubre inglés y chino; no hay soporte declarado para otros idiomas.
- La entrada está limitada a segmentos de audio de hasta 30 segundos; audios más largos requieren troceado previo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se especifican sesgos conocidos ni composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BiggestWave/Expressive-Speech-Transcriber-21-Tags
- Modelo base: https://huggingface.co/openai/whisper-small
- Model card en chino: README.zh.md (referenciado en el repositorio)
- Artículo arXiv referenciado en los tags: arXiv:2601.04508 (no se proporciona URL directa en la información disponible)

# BiggestWave/Expressive-Speech-Transcriber

## Resumen

Expressive Speech Transcriber es un ajuste fino de `openai/whisper-small` desarrollado por BiggestWave que unifica reconocimiento automático de voz (ASR) y etiquetado paralingüístico en un único pase de inferencia. El modelo transcribe audio en inglés y chino e inserta etiquetas inline que describen cómo se emite el habla: tramos continuos (susurro, canto, llanto, grito, risa, jadeo) y eventos discretos (tos, suspiro, carraspeo, grito puntual, etc.), hasta un total de 21 etiquetas WESR-21.

El problema que resuelve es la necesidad de pipelines separados de ASR más un clasificador de eventos no verbales: aquí ambos se entrenan conjuntamente sobre el vocabulario de Whisper, añadiendo tokens de etiqueta dedicados. Con 241,78 millones de parámetros y una ventana de 30 segundos por chunk (heredada de Whisper), es un modelo compacto orientado a despliegue en entornos con recursos limitados.

Su relevancia actual radica en que ofrece transcripción expresiva bilingüe con licencia MIT y API estándar de `transformers`, con métricas publicadas en su propio benchmark (WESR-Bench): micro-F1 combinado de 0,6649 y WER sin etiquetas de 16,98 % en inglés y 18,34 % en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) con tokens de etiqueta paralingüística añadidos al vocabulario |
| Parametros totales | 241.779.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por chunk (ventana nativa de Whisper); audio de entrada a 16 kHz mono |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con 241,78 millones de parámetros. Sobre esa base se añadieron tokens de etiqueta paralingüística dedicados al vocabulario de Whisper, de modo que la transcripción y la predicción de etiquetas se entrenan de forma conjunta con peso extra en los tokens de etiqueta y de frontera, y con muestreo balanceado entre fuentes y etiquetas.

Los datos de entrenamiento combinan corpus curados de habla y eventos vocales en inglés y chino (habla susurrada, canto, habla gritada o airada, llanto, risa, eventos no verbales) junto con anclas de ASR limpias de corpus públicos. La aumentación es "veraz": los ejemplos sintéticos concatenan únicamente enunciados completos reales o eventos aislados del mismo idioma, y las etiquetas siempre coinciden con el audio, sin fronteras de tramo fabricadas. Como innovación destacable, se aplica un *checkpoint soup*: se promedian los pesos de varios checkpoints ajustados en iteraciones sucesivas para estabilizar el rendimiento en la cola larga de etiquetas.

## Capacidades

- Reconocimiento automático de voz en inglés y chino, con enrutado automático de idioma o selección explícita.
- Transcripción con etiquetas inline de tramos continuos: `<singing>`, `<whispering>`, `<crying>`, `<shouting>`, `<laughing>`, `<panting>`.
- Detección de eventos discretos: `[cough]`, `[laughs]`, `[sigh]`, `[clear_throat]`, `[cry]`, `[scream]`, `[inhale]`, `[breathing]`, `[crowd_laughter]`, `[chuckle]`, `[exhale]`, `[giggle]`, `[roar]`, `[shout]`, `[sobbing]`.
- Salida en texto plano con etiquetas inline, sin necesidad de un segundo modelo tagger ni postprocesado.
- Decodificación con búsqueda por haz (5 haces recomendados) que mejora tanto etiquetas como texto frente a decodificación greedy.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio generativo; es un modelo exclusivamente de transcripción y etiquetado de audio.

## Casos de uso

- Indexación de pódcasts y vídeos: el modelo permite buscar fragmentos por estilo de habla (por ejemplo, localizar todas las partes susurradas o cantadas) gracias a las etiquetas de tramo inline, sin pipeline adicional.
- Análisis de centros de llamadas: detectar episodios de grito, llanto o suspiro en conversaciones de atención al cliente para priorizar revisiones de calidad; la ventana de 30 segundos por chunk encaja con el troceado habitual de llamadas.
- Herramientas de accesibilidad: generar subtítulos enriquecidos que indiquen al lector sordo si el hablante susurra, ríe o tose, usando las etiquetas de evento discreto.
- Investigación sobre eventos vocales no verbales: el modelo actúa como etiquetador automático de corpus con 21 categorías, útil para estudios de paralingüística y para preetiquetar grandes volúmenes de audio.
- Percepción en asistentes de voz: enriquecer la transcripción con información de estilo (susurro, grito) para que el sistema ajuste su respuesta o su volumen, con un modelo de 242 M de parámetros desplegable en local.
- Moderación y análisis de contenido en vídeo generado por usuarios: marcar automáticamente fragmentos con gritos, llantos o risas para revisión humana posterior, aprovechando la licencia MIT para integrarlo en productos comerciales.
- Transcripción bilingüe inglés-chino en entornos de soporte multilingüe: el enrutado automático de idioma evita configurar manualmente el idioma por segmento.

## Benchmarks y rendimiento

Resultados publicados por el autor en WESR-Bench (927 enunciados, inglés y chino, 2,29 h, con anotaciones inline WESR-21). Mejor configuración: selección automática de idioma EN/ZH, búsqueda por haz con 5 haces y supresión de los marcadores inestables `laughing` y `breathing`.

| Metrica | Valor |
|---|---|
| Micro-F1 combinado | 0,6649 (P 0,7817 / R 0,5785) |
| Micro-F1 de tramos continuos (ángulo) | 0,6717 |
| Micro-F1 de eventos discretos (corchete) | 0,2921 |
| F1 combinado en inglés | 0,6575 |
| F1 combinado en chino | 0,6689 |
| WER sin etiquetas, inglés | 16,98 % |
| WER sin etiquetas, chino | 18,34 % |
| Referencia greedy: micro-F1 combinado | 0,6597 |
| Referencia greedy: WER EN / ZH | 18,84 % / 19,36 % |

Rendimiento por etiqueta (mejor configuración):

| Etiqueta | Tipo | F1 | Estado |
|---|---|---|---|
| singing | tramo | 0,883 | fuerte |
| whispering | tramo | 0,774 | fuerte |
| crying | tramo | 0,657 | bueno |
| cough | punto | 0,636 | bueno |
| sigh | punto | 0,462 | moderado |
| laughs | punto | 0,426 | moderado |
| clear_throat | punto | 0,329 | moderado |
| scream | punto | 0,300 | débil |
| cry | punto | 0,268 | débil |
| inhale | punto | 0,160 | débil |
| shouting | tramo | 0,129 | baja recuperación |
| laughing / breathing | tramo / punto | — | suprimidas en la decodificación recomendada (inestables) |
| panting, crowd_laughter, sobbing, roar, shout, chuckle, giggle, exhale | — | — | no soportadas de forma fiable |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,78 millones de parámetros en fp32 el peso ronda 1 GB (tamaño del repo: 1,0 GB), y en fp16 aproximadamente 0,5 GB, más el overhead de activaciones para chunks de 30 segundos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: sí, incluso en GPUs de gama baja y en CPU para uso por lotes.
- Opciones de despliegue: API estándar de `transformers` (el modelo es `endpoints_compatible`); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Etiquetado paralingüístico |
|---|---|---|---|---|---|
| Expressive Speech Transcriber (BiggestWave) | 241,78 M | 30 s por chunk | EN, ZH | MIT | Sí, 21 etiquetas inline |
| openai/whisper-small (modelo base) | 241,78 M | 30 s por chunk | multilingüe | MIT | No |
| openai/whisper-base | 74 M | 30 s por chunk | multilingüe | MIT | No |
| openai/whisper-medium | 769 M | 30 s por chunk | multilingüe | MIT | No |

La ventaja diferencial frente a la familia Whisper original es el etiquetado paralingüístico integrado en un solo pase; frente a whisper-base, mayor capacidad al compartir arquitectura con whisper-small; frente a whisper-medium, menor coste de inferencia a cambio de menor precisión general de ASR (no se han publicado comparativas directas de WER entre estos modelos en la información disponible).

## Limitaciones y advertencias

- El micro-F1 de eventos discretos es bajo (0,2921) frente al de tramos continuos (0,6717): la detección de eventos puntuales es el punto débil principal.
- Nueve de las 21 etiquetas (panting, crowd_laughter, sobbing, roar, shout, chuckle, giggle, exhale y las ya citadas laughing/breathing) no están soportadas de forma fiable; la decodificación recomendada suprime `laughing` y `breathing` por inestabilidad.
- La etiqueta `shouting` tiene una recuperación muy baja (F1 0,129), por lo que los gritos sostenidos pueden pasar sin etiquetar.
- El modelo solo cubre inglés y chino; otros idiomas no están soportados.
- La ventana de audio está limitada a 30 segundos por chunk, lo que exige trocear audios largos y puede partir eventos en las fronteras.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos con silencio o ruido; no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero el modelo se distribuye sin garantías.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa de los resultados.
- El modelo se entrenó con aumentación sintética de concatenación de enunciados reales; el rendimiento en audio real con solapamientos o ruido de fondo no está cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BiggestWave/Expressive-Speech-Transcriber
- Modelo base: https://huggingface.co/openai/whisper-small
- Model card en chino: README.zh.md (referenciado en el repositorio)

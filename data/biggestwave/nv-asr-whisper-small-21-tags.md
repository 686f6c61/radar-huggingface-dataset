# BiggestWave/NV-ASR-Whisper-Small-21-Tags

## Resumen
NV-ASR-Whisper-Small-21-Tags es un ajuste fino de openai/whisper-small desarrollado por BiggestWave que realiza transcripcion de voz enriquecida con etiquetas paralinguisticas y no verbales en una sola pasada. A diferencia de un ASR convencional, que solo transcribe palabras, este modelo inserta etiquetas inline que describen como se dice el contenido: susurros, risas, llanto, gritos, toses, suspiros y otros eventos vocales. El modelo cubre 21 etiquetas WESR-21, divididas en 6 spans continuos y 15 eventos discretos, y opera en ingles y chino con enrutamiento automatico de idioma.

Con 241,8 millones de parametros y una ventana de audio de 30 segundos, el modelo mantiene el coste computacional de Whisper-small, lo que lo hace desplegable en hardware modesto. Su interes practico radica en que elimina la necesidad de un segundo modelo tagger o de un pipeline de postprocesado: el texto y las anotaciones salen juntos en la misma salida. La licencia MIT y la compatibilidad con la API estandar de `transformers` facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.779.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de hasta 30 s por chunk (16 kHz mono) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de openai/whisper-small, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El ajuste fino anade la capacidad de emitir etiquetas WESR-21 dentro del texto generado: 6 spans continuos (`singing`, `whispering`, `crying`, `shouting`, `laughing`, `panting`) y 15 eventos discretos (`cough`, `laughs`, `sigh`, `clear_throat`, `cry`, `scream`, `inhale`, `breathing`, `crowd_laughter`, `chuckle`, `exhale`, `giggle`, `roar`, `shout`, `sobbing`).

El autor menciona el uso de un "checkpoint soup": varios checkpoints ajustados de Whisper-small se promedian en un unico conjunto de pesos para estabilizar el rendimiento en la cola larga de etiquetas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realiza sobre WESR-Bench, un conjunto congelado de 927 enunciados en ingles y chino (2,29 horas) con anotaciones inline WESR-21.

## Capacidades
- Transcripcion de voz bilingue (ingles y chino) con seleccion automatica o explicita de idioma.
- Deteccion y anotacion inline de 21 etiquetas paralinguisticas y no verbales en una sola pasada.
- Spans continuos: `singing`, `whispering`, `crying`, `shouting`, `laughing`, `panting`.
- Eventos discretos: `cough`, `laughs`, `sigh`, `clear_throat`, `cry`, `scream`, `inhale`, `breathing`, `crowd_laughter`, `chuckle`, `exhale`, `giggle`, `roar`, `shout`, `sobbing`.
- Salida en texto plano con etiquetas inline, sin pipeline adicional de postprocesado.
- Compatible con la API estandar de `transformers` y con endpoints de Hugging Face.
- No se documentan capacidades de tool calling, agentes, vision ni audio beyond ASR en la informacion disponible.

## Casos de uso
- Analisis de discurso emocional: el modelo etiqueta susurros, gritos y llanto dentro de la transcripcion, lo que permite estudios de afecto y estilo vocal sin un tagger separado.
- Indexacion de podcasts y videos: al incluir etiquetas de risas, suspiros y eventos discretos, se pueden construir indices buscables por estilo de habla ademas de por contenido textual.
- Analisis de llamadas de centro de atencion: la deteccion de gritos, suspiros y toses ayuda a senalar momentos de tension o fatiga vocal en conversaciones grabadas.
- Herramientas de accesibilidad: transcripciones que preservan informacion paralinguistica (por ejemplo, risas o llanto) mejoran la comprension de contenido audiovisual para personas sordas.
- Percepcion en asistentes de voz: el modelo puede alimentar un asistente con senales de estado del hablante (susurro, grito) para modular la respuesta.
- Investigacion de eventos vocales no verbales: la salida estructurada con 21 etiquetas facilita la anotacion y el analisis de corpus de voz espontanea.
- Moderacion de contenido: la deteccion de gritos y scream puede complementar sistemas de revision de audio en plataformas.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre WESR-Bench (mejor configuracion: seleccion automatica de idioma, beam search con 5 haces y supresion de `laughing`/`breathing`):

| Metrica | Valor |
|---|---:|
| Combined micro-F1 | 0.6649 (P 0.7817 / R 0.5785) |
| Macro-F1 (21 etiquetas) | 0.2338 |
| Continuous span micro-F1 | 0.6717 |
| Discrete event micro-F1 | 0.2921 |
| English combined F1 | 0.6575 |
| Chinese combined F1 | 0.6689 |
| WER sin etiquetas — ingles | 16.98% |
| WER sin etiquetas — chino | 18.34% |

Referencia greedy: combined micro-F1 0.6597, WER sin etiquetas 18.84% EN / 19.36% ZH.

Rendimiento por etiqueta (F1, mejor configuracion): `singing` 0.948, `whispering` 0.771, `cough` 0.598, `crying` 0.568, `sigh` 0.431, `laughs` 0.415, `scream` 0.300, `clear_throat` 0.274, `cry` 0.264, `shouting` 0.182, `inhale` 0.160. Diez etiquetas obtienen 0.000 en esta ejecucion (`laughing`, `breathing`, `panting`, `crowd_laughter`, `sobbing`, `roar`, `shout`, `chuckle`, `giggle`, `exhale`). El autor explica que el micro-F1 alto se debe al peso de los spans de alto volumen (`whispering` 37,0%, `singing` 19,3%, `crying` 18,6% del soporte), mientras que el macro-F1 refleja la debilidad de la cola larga.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB de pesos mas overhead de activaciones; en fp16/bf16, alrededor de 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo (por ejemplo, RTX 2060 o superior) e incluso en CPU con latencia mayor.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| NV-ASR-Whisper-Small-21-Tags | Whisper-small | 241,8 M | 30 s | en, zh | MIT | Etiquetas WESR-21 inline; micro-F1 0.6649, WER 16,98% EN / 18,34% ZH |
| openai/whisper-small | Whisper-small | 244 M | 30 s | multilingue (99 idiomas) | MIT | ASR estandar sin etiquetas paralinguisticas |
| Whisper-small zero-shot (sin entrenamiento en etiquetas) | Whisper-small | 244 M | 30 s | multilingue | MIT | Referencia del autor en WESR-Bench; no emite etiquetas WESR-21 |

La comparativa completa con otros sistemas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Diez de las 21 etiquetas no producen predicciones fiables en la evaluacion publicada (F1 0.000), lo que limita el uso en escenarios que dependan de esos eventos.
- El macro-F1 de 0.2338 indica un rendimiento debil en la cola larga de etiquetas; el micro-F1 de 0.6649 esta dominado por tres spans de alto volumen.
- Las etiquetas `laughing` y `breathing` se suprimen en la decodificacion recomendada por inestabilidad.
- El WER sin etiquetas (16,98% EN / 18,34% ZH) es superior al de Whisper-small original en muchos escenarios, por lo que el modelo prioriza la anotacion paralinguistica sobre la precision pura de transcripcion.
- Solo cubre ingles y chino; no hay soporte documentado para otros idiomas.
- La ventana de audio es de 30 segundos por chunk, lo que requiere segmentacion previa para audios largos.
- No se documentan sesgos especificos ni tasas de alucinacion en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los terminos del modelo base Whisper-small.

## Enlaces
- Hugging Face: https://huggingface.co/BiggestWave/NV-ASR-Whisper-Small-21-Tags
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper referenciado (arXiv:2601.04508): https://arxiv.org/abs/2601.04508
- README en chino: https://huggingface.co/BiggestWave/NV-ASR-Whisper-Small-21-Tags/blob/main/README.zh.md

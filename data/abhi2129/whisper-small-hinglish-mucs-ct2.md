# Abhi2129/whisper-small-hinglish-mucs-ct2

## Resumen

`Abhi2129/whisper-small-hinglish-mucs-ct2` es un modelo de reconocimiento automático del habla (ASR) derivado de `openai/whisper-small` y ajustado en el subconjunto de cambio de código hindi-inglés (Hinglish) del desafío MUCS 2021. Lo publica el usuario Abhi2129 como réplica del sistema CLEAR, y se distribuye en formato CTranslate2 (`int8_float16`) para su uso con faster-whisper.

El problema que aborda es el reconocimiento de habla con alternancia de idiomas entre hindi (en escritura devanagari) e inglés (en alfabeto latino) dentro de una misma frase, un escenario frecuente en India y mal cubierto por Whisper en modo zero-shot. Según la model card, el ajuste completo reduce el S-WER en el conjunto de test de MUCS 2021 de 143,59 a 37,25, una mejora de más de 100 puntos absolutos.

El modelo tiene unos 244 millones de parámetros (los de Whisper-small), ventana de contexto de 30 segundos de audio y licencia sujeta a los términos de datos de MUCS 2021. Su relevancia actual es acotada: es un artefacto pequeño, experimental y de bajo uso (21 descargas), útil como referencia reproducible para ASR con cambio de código en hindi-inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) convertido a CTranslate2 |
| Parametros totales | ~244 M (heredados de openai/whisper-small; no se indica cifra exacta en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana estándar de Whisper) |
| Tipos de cuantizacion | int8_float16 (build CTranslate2 publicado); int8 en el ejemplo de uso |
| Idiomas soportados | hi, en (con cambio de código entre ambos) |
| Licencia | mucs-2021-data-terms (etiquetada como "other") |
| Formato de pesos | CTranslate2 (model.bin y ficheros asociados); repo de 0,2 GB |
| Modelo base | openai/whisper-small |
| Libreria | ctranslate2 / faster-whisper |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper-small: un transformer encoder-decoder con atención estándar, entrenado originalmente por OpenAI para transcripción multilingüe sobre ventanas de 30 segundos de audio. El autor realizó un ajuste completo (encoder no congelado) sobre 51.271 enunciados de entrenamiento con un conjunto de desarrollo de 300 enunciados, durante 4.000 pasos, con tasa de aprendizaje 1e-5, batch efectivo de 16 y semilla 42. Se utilizó la etiqueta de idioma `hi` y ningún prompt.

Los datos provienen de grabaciones de tutoriales hablados del corpus MUCS 2021 (subconjunto de cambio de código hindi-inglés). Tras el ajuste, el modelo se convirtió a CTranslate2 con cuantización `int8_float16` para reducir el tamaño y acelerar la inferencia con faster-whisper. La model card no menciona técnicas adicionales como decodificación especulativa, atención lineal ni entrenamiento con RLHF o DPO; el único refinamiento explorado fue un re-ranking N-best con Qwen2.5-0.5B, cuyo peso de LM óptimo resultó ser 0, de modo que la ganancia atribuida proviene únicamente de la búsqueda por haz.

## Capacidades

- Transcripción de voz a texto en hindi, inglés y frases con cambio de código entre ambos.
- Salida mixta en escritura devanagari y alfabeto latino, replicando el formato de las transcripciones de MUCS.
- Decodificación con búsqueda por haz configurable (beam_size=5 en el ejemplo de uso).
- Inferencia optimizada mediante CTranslate2 y faster-whisper con cuantización int8.
- Etiqueta de idioma forzada (`language="hi"`), sin uso de prompt.
- No se documentan capacidades de traducción, respuesta a instrucciones, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de tutoriales educativos en Hinglish: el modelo se ajustó específicamente sobre grabaciones de tutoriales del corpus MUCS, por lo que es adecuado para transcribir material didáctico donde el ponente alterna hindi e inglés en la misma frase.
- Subtitulado de vídeos técnicos para audiencias del norte de India: con ventanas de 30 segundos y faster-whisper se puede procesar audio en lote y generar subtítulos que respeten la mezcla de escrituras original.
- Investigación reproducible en ASR con cambio de código: el repositorio del autor incluye cuaderno de entrenamiento y evaluación, lo que permite replicar el ajuste y comparar contra Whisper-small zero-shot con las métricas S-WER, P-WER y T-WER.
- Línea base para experimentos de re-ranking con modelos de lenguaje: la model card documenta un experimento con Qwen2.5-0.5B sobre listas N-best, útil como punto de partida para probar técnicas de rescoring en ASR code-switched.
- Transcripción de clases y seminarios grabados con terminología técnica en inglés: al haberse entrenado con tutoriales, el vocabulario técnico en inglés dentro de frases en hindi es un dominio razonablemente cubierto.
- Integración en servidores de transcripción autoalojados: el proyecto CLEAR ofrece un servidor (`CLEAR_MODEL=... clear-server`) y el modelo se carga directamente con faster-whisper, lo que facilita desplegarlo en infraestructura propia sin dependencias de API externas.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test completo de MUCS 2021 (3.136 segmentos, 37.611 palabras). S-WER es estricto; P-WER ignora puntuación y símbolos deletreados; T-WER equipara grafías latinas y devanagari de la misma palabra.

| Sistema | S-WER | P-WER | T-WER |
|---|---|---|---|
| Whisper-small zero-shot | 143,59 | 139,47 | 133,73 |
| Este modelo (top beam, antes de conversión int8) | 37,25 | 36,23 | 31,00 |
| Este modelo + re-ranking N-best (Qwen2.5-0.5B, λ = 0) | 36,67 | 35,80 | 30,61 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,2 GB en `int8_float16`; con Whisper-small (~244 M de parámetros) la inferencia en int8 cabe holgadamente en menos de 1 GB de VRAM, más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPUs de consumo como GTX 1650, RTX 3060 o RTX 4090, y también en CPU mediante CTranslate2.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, e incluso en CPU con latencia aceptable para audio en lote.
- Opciones de despliegue: faster-whisper (librería principal), CTranslate2 directamente, el servidor `clear-server` del proyecto CLEAR y, en general, cualquier runtime compatible con CTranslate2. No se distribuye en GGUF ni en safetensors.
- Latencia y throughput estimados: no disponible; la model card no publica mediciones de latencia ni de velocidad de transcripción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en MUCS 2021 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (whisper-small-hinglish-mucs-ct2) | ~244 M | 30 s de audio | S-WER 37,25 en test MUCS 2021 | mucs-2021-data-terms | Hugging Face, CTranslate2 |
| openai/whisper-small (zero-shot) | ~244 M | 30 s de audio | S-WER 143,59 en test MUCS 2021 | MIT (modelo base) | Hugging Face, múltiples formatos |
| openai/whisper-medium | ~769 M | 30 s de audio | no disponible en la información proporcionada | MIT | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s de audio | no disponible en la información proporcionada | MIT | Hugging Face |

La comparación directa disponible es únicamente contra Whisper-small zero-shot, donde el ajuste reduce el S-WER de 143,59 a 37,25. No hay datos en la información proporcionada sobre el rendimiento de Whisper-medium o Whisper-large-v3 en el mismo conjunto de test.

## Limitaciones y advertencias

- Dominio restringido: entrenado con grabaciones de tutoriales hablados de MUCS 2021; el rendimiento cae en habla conversacional, con ruido o no técnica, según advierte la propia model card.
- Sesgo de dominio y de acento: el corpus proviene de un conjunto concreto de hablantes de hindi-inglés; no hay evaluación de generalización a otros acentos o variantes regionales.
- Salida con escritura mixta: el modelo mezcla devanagari y alfabeto latino tal como hacen las transcripciones de MUCS, lo que puede requerir normalización posterior según el caso de uso.
- Riesgo de alucinación en ASR: como cualquier modelo Whisper, puede generar texto plausible en segmentos de silencio o audio degradado; no se documentan medidas específicas para mitigarlo.
- Restricciones de licencia: la licencia `mucs-2021-data-terms` condiciona el uso a los términos de los datos de MUCS 2021; es necesario revisar dichos términos antes de cualquier uso comercial.
- Artefacto experimental: 21 descargas y 0 likes en el momento de la consulta; sin mantenimiento documentado ni versión safetensors del ajuste.
- Sin métricas de latencia ni throughput publicadas, lo que dificulta estimar costes de producción.
- El re-ranking N-best con Qwen2.5-0.5B no aportó mejora real (λ óptimo = 0), por lo que no debe presentarse como una técnica validada en este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhi2129/whisper-small-hinglish-mucs-ct2
- Repositorio del proyecto (código, cuaderno de entrenamiento y evaluación): https://github.com/Abhinav73888/clear-hinglish-code-mixed-asr
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Términos de datos de MUCS 2021: https://navana-tech.github.io/MUCS2021/
- Modelo base: https://huggingface.co/openai/whisper-small

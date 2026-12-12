# aitf-ub-b2-2026/ub-sr-01-tts

## Resumen

UB-SR-01 TTS es un sistema de síntesis de voz (text-to-speech) multilingüe orientado al indonesio, desarrollado por el equipo `ub-sr-01` en el marco del programa AITF Komdigi × Universitas Brawijaya (lote 2, 2026). Está pensado para narrar materiales educativos del programa Sekolah Rakyat y combina un modelo acústico F5-TTS afinado para cuatro personajes con un vocoder local Vocos a 24 kHz y un conversor de timbre OpenVoice V2 para clonar la voz del profesorado.

El modelo acústico es un F5-TTS en FP16 con 337,10 M de parámetros, afinado sobre el checkpoint de la época 32 (`val_flow_loss = 0,658236`) con suavizado de F0 mediante Praat. Sumado al vocoder (13,53 M), el sistema total alcanza 350,63 M de parámetros y genera WAV mono PCM16 a 24 kHz con 32 pasos NFE y CFG 2,0 por defecto. El repositorio se distribuye descomprimido, con más de 110 ficheros verificados por SHA-256 en `bundle_manifest.json`, lo que facilita su integración en pipelines de CI/CD.

Su relevancia actual radica en que ofrece una alternativa completamente offline y reproducible para narración educativa en indonesio, con métricas objetivas y subjetivas publicadas: WER estricto del 3,14 % y MOS combinado de 4,38 sobre 5 en una encuesta a docentes. No obstante, el alcance lingüístico se limita al indonesio y la licencia es de tipo "other", lo que exige revisión legal antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (modelo acústico flow-matching) + vocoder Vocos + conversor OpenVoice V2 |
| Parametros totales | 350,63 M (337,10 M acústico + 13,53 M vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | other (requiere revisión de los términos del autor) |
| Formato de pesos | safetensors (modelo acústico); vocoder y conversor en el repo `vocos_24khz/` y `openvoice_v2/` |
| Frecuencia de muestreo de salida | 24 kHz, WAV mono PCM16, -1 dBFS |
| Pasos NFE por defecto | 32 (CFG = 2,0) |
| Personajes soportados | 4 (char_01_male, char_02_male, char_01_female, char_02_female) |
| Checkpoint | Época 32, `val_flow_loss = 0,658236` |
| Tamaño del repositorio | 0,9 GB |
| Librería | f5-tts |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas encadenadas. El modelo acústico es un F5-TTS, un transformer de flow-matching que convierte texto en representaciones acústicas intermedias; se ha afinado para cuatro identidades de voz (`f5_indo_v2_4char_f0_filtered_20261202`) aplicando suavizado de F0 con Praat para estabilizar el tono. La segunda pieza es un vocoder Vocos a 24 kHz que transforma esas representaciones en forma de onda, y la tercera es el ToneColorConverter de OpenVoice V2, que permite trasladar el timbre de las voces generadas a grabaciones reales del profesorado.

El conjunto se entrenó sobre el dataset `aitf-ub-b2-2026/gemini_tts_dataset_tim1`, orientado al dominio educativo, aunque la model card no detalla el número de tokens ni la composición exacta del corpus. Sí se documenta que los pesos se publican en FP16 junto con las fuentes de inferencia fijadas (`f5_source/`, `openvoice_source/`) para garantizar reproducibilidad 100 % offline, y que cada artefacto cuenta con verificación de integridad SHA-256. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de voz en indonesio con cuatro personajes predefinidos (dos voces masculinas y dos femeninas).
- Clonación de voz mediante OpenVoice V2 para aproximar el timbre a grabaciones de docentes reales.
- Narración de textos educativos de varios párrafos (se han evaluado clips de 178 palabras).
- Control de semilla para reproducibilidad de la síntesis (seeds de producción documentadas: 3141, 777, 9999).
- Salida WAV mono PCM16 a 24 kHz, apta para su publicación directa en plataformas educativas.
- Inferencia completamente offline con fuentes fijadas y manifiesto de integridad.
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Narración de materiales de Sekolah Rakyat: el sistema genera locuciones de varios párrafos con cuatro voces distintas, lo que permite producir audiolibros y guiones didácticos sin depender de servicios en la nube.
- Clonación de la voz del profesorado: mediante OpenVoice V2 se puede trasladar el timbre de un docente a las locuciones generadas, manteniendo la familiaridad para el alumnado.
- Producción automatizada de contenido curricular: la estructura descomprimida y el manifiesto SHA-256 permiten integrar la síntesis en un pipeline CI/CD que regenere audios cuando cambie el texto fuente.
- Evaluación y control de calidad: las métricas WER/CER publicadas (3,14 % estricto, 0,62 % semántico) sirven como referencia para validar nuevas locuciones antes de publicarlas.
- Despliegue en entornos con conectividad limitada: al ser totalmente offline, encaja en escuelas o centros con infraestructura de red restringida.
- Investigación en TTS de bajos recursos: el repositorio incluye fuentes de inferencia fijadas y referencias de audio, lo que facilita reproducir experimentos y comparar variantes.
- Personalización por personaje: los cuatro seeds y referencias permiten asignar voces estables a distintos tipos de contenido (narrador, personaje didáctico, etc.).

## Benchmarks y rendimiento

Evaluación objetiva con `Systran/faster-whisper-large-v3` sobre 200 clips reservados (5.124 palabras, 50 clips por personaje):

| Personaje | WER estricto (%) | CER estricto (%) | Exact Match (%) |
|---|---:|---:|---:|
| char_01_male | 3,29 | 2,03 | 68,0 |
| char_02_male | 3,64 | 1,90 | 66,0 |
| char_01_female | 3,19 | 1,58 | 72,0 |
| char_02_female | 2,44 | 1,15 | 74,0 |
| Overall estricto | 3,14 | 1,66 | 70,0 |
| Overall semántico | 0,62 | 0,11 | 88,5 |
| Techo ASR (ground-truth Vevo) | 3,30 | 1,49 | 62,5 |

Evaluación subjetiva (MOS, escala 1-5, encuesta a docentes de Sekolah Rakyat):

| Personaje | Naturalidad | Claridad | Entonación | Ritmo y pausas | Limpieza | MOS combinado |
|---|---:|---:|---:|---:|---:|---:|
| char_01_male | 5,00 | 5,00 | 4,00 | 4,50 | 4,50 | 4,60 |
| char_02_male | 4,50 | 4,50 | 4,50 | 4,50 | 4,50 | 4,50 |
| char_01_female | 3,50 | 4,00 | 3,50 | 3,50 | 4,00 | 3,70 |
| char_02_female | 5,00 | 4,50 | 4,50 | 4,50 | 5,00 | 4,70 |
| Media combinada | 4,50 | 4,50 | 4,13 | 4,25 | 4,50 | 4,38 |

La model card menciona además pruebas de FLOPs, VRAM pico y una prueba de carga con 70 peticiones paralelas en NVIDIA A100-SXM4-80GB y AMD EPYC 7742 (16 hilos), pero los resultados numéricos de esas pruebas no aparecen en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 350,63 M de parámetros en FP16, el peso de los tensores ronda los 0,7 GB, por lo que la huella debería ser modesta, pero no se publica la cifra de VRAM pico.
- GPU recomendadas: la model card documenta pruebas en NVIDIA A100-SXM4-80GB (AI Center Universitas Brawijaya); no se especifican otras GPU validadas.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras tarjetas consumer; por tamaño de parámetros sería plausible, pero no está verificado en la información disponible.
- CPU: se documentan pruebas en AMD EPYC 7742 con 16 hilos, sin cifras de latencia.
- Opciones de despliegue: inferencia offline mediante las fuentes fijadas (`f5_source/`, `openvoice_source/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para este tipo de pipeline TTS.
- Latencia y throughput: no disponibles; solo se anuncia una prueba de carga con 70 peticiones paralelas cuyos resultados no se detallan.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros sistemas TTS en la información proporcionada. Como referencias de categoría pueden citarse F5-TTS original (modelo base sobre el que se afina este sistema), OpenVoice V2 (usado aquí como conversor de timbre) y vocoders como Vocos (incluido en el bundle), pero no se han publicado comparaciones numéricas frente a ellos en la model card.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UB-SR-01 TTS | 350,63 M | No disponible | WER 3,14 %, MOS 4,38 | other | Hugging Face |
| F5-TTS (base) | No disponible | No disponible | No disponible | No disponible | No disponible |
| OpenVoice V2 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Vocos 24 kHz | 13,53 M (vocoder) | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta indonesio; no se ha validado para otros idiomas.
- La licencia es "other": es imprescindible revisar los términos del autor antes de cualquier uso comercial o redistribución.
- Solo se han validado cuatro personajes concretos; no se documenta la calidad con voces fuera de ese conjunto.
- El WER estricto del 3,14 % implica que aún puede haber errores de pronunciación en textos complejos, aunque el WER semántico baja al 0,62 %.
- El personaje `char_01_female` obtiene el MOS más bajo (3,70), con naturalidad y entonación de 3,50; conviene revisar su uso en producción.
- No se documentan sesgos demográficos ni de género en las voces; el conjunto evaluado es reducido (cuatro personajes).
- No hay información sobre el comportamiento con textos largos más allá de los clips evaluados (178 palabras), ni sobre el riesgo de alucinación acústica en entradas atípicas.
- No se publican cifras de latencia, throughput ni VRAM pico, lo que dificulta planificar el dimensionamiento de producción.
- La clonación de voz con OpenVoice V2 plantea riesgos de suplantación; debe usarse con consentimiento explícito de las personas cuya voz se clone.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-01-tts
- Dataset de entrenamiento: https://huggingface.co/datasets/aitf-ub-b2-2026/gemini_tts_dataset_tim1
- Muestras de audio: https://huggingface.co/aitf-ub-b2-2026/ub-sr-01-tts/tree/main/samples
- Manifiesto de integridad: https://huggingface.co/aitf-ub-b2-2026/ub-sr-01-tts/blob/main/bundle_manifest.json

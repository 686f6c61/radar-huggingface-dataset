# aitf-ub-b2-2026/ub-sr-01-tts

## Resumen

UB-SR-01 TTS es un sistema de síntesis de voz (text-to-speech) multihablante en indonesio desarrollado por el equipo `ub-sr-01` del programa AITF Komdigi × Universitas Brawijaya (lote 2, 2026). Está orientado a la narración de materiales educativos para el servicio Sekolah Rakyat y combina un modelo acústico F5-TTS afinado sobre cuatro personajes (dos voces masculinas y dos femeninas) con un vocoder Vocos a 24 kHz y un convertidor de timbre OpenVoice V2 para clonación de la voz del profesor.

El modelo acústico es un transformer de flujo (flow matching) con 337,10 M de parámetros en FP16, entrenado hasta la época 32 con un `val_flow_loss` de 0,658236 y suavizado de F0 mediante Praat. Junto al vocoder Vocos (13,53 M) suma 350,63 M de parámetros y genera WAV mono PCM16 a 24 kHz con 32 pasos NFE y CFG 2,0.

Su relevancia radica en que es un artefacto de producción empaquetado de forma abierta y verificable: el repositorio incluye pesos, vocoder, convertidor de voz, cuatro pares de referencia audio-transcripción, código de inferencia fijado y un manifiesto SHA-256 de más de 110 ficheros, lo que permite despliegue 100 % offline y reproducible en pipelines CI/CD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | F5-TTS (transformer de flow matching) + vocoder Vocos + convertidor OpenVoice V2 ToneColorConverter |
| Parámetros totales | 350,63 M (337,10 M acústico + 13,53 M vocoder) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (checkpoint de producción); FP32 de referencia en el repo completo |
| Idiomas soportados | indonesio (`id`) |
| Licencia | other (licencia personalizada del autor; consultar términos antes de uso comercial) |
| Formato de pesos | safetensors (`f5_tts/model.safetensors`), vocoder y convertidor en directorios propios |
| Frecuencia de muestreo de salida | 24 kHz, WAV mono PCM16 (-1 dBFS) |
| Pasos de inferencia | 32 NFE por defecto, CFG 2,0 |
| Personajes | 4 (char_01_male, char_02_male, char_01_female, char_02_female) |
| Tamaño del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El componente acústico es un F5-TTS afinado sobre un checkpoint base indonesio (F5-TTS Indo V2), un modelo generativo basado en flow matching que transforma texto y una referencia de audio en mel-espectrogramas. El ajuste se realizó sobre cuatro personajes con filtrado de F0 y suavizado de pitch con Praat (`f5_indo_v2_4char_f0_filtered_20261202`), seleccionando la época 32 como mejor checkpoint según la pérdida de validación del flujo (0,658236). Los pesos de producción están en FP16.

La síntesis se completa con un vocoder Vocos local de 24 kHz (13,53 M de parámetros) que convierte el mel-espectrograma en onda, y con OpenVoice V2 ToneColorConverter, que permite transferir el timbre de una grabación del profesor sobre la salida generada para la clonación de voz docente. El repositorio fija las fuentes de inferencia (`f5_source/`, `openvoice_source/`) para garantizar reproducibilidad total sin conexión.

El conjunto de datos de entrenamiento declarado es `aitf-ub-b2-2026/gemini_tts_dataset_tim1`, si bien la model card no detalla el número de tokens, horas de audio ni la composición exacta del corpus. No se documenta el uso de RLHF o DPO; el ajuste se describe únicamente a nivel de fine-tuning supervisado con selección por pérdida de validación.

## Capacidades

- Generación de voz en indonesio con cuatro identidades de narrador diferenciadas (dos masculinas, dos femeninas).
- Clonación de voz de profesor mediante OpenVoice V2 ToneColorConverter sobre una muestra de referencia.
- Control de semilla para reproducibilidad de la síntesis (semillas de producción documentadas: 3141, 777, 9999).
- Inferencia completamente offline con código fijado y verificación de integridad SHA-256.
- Soporte de referencias audio-transcripción para condicionamiento de estilo y timbre.
- Salida de audio WAV mono PCM16 a 24 kHz normalizada a -1 dBFS.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Narración de materiales educativos Sekolah Rakyat: el modelo genera la locución de módulos y lecciones con cuatro voces consistentes, lo que permite alternar narradores según el tipo de contenido didáctico.
- Clonación de la voz del profesor: mediante OpenVoice V2 se transfiere el timbre de una grabación real del docente sobre el audio sintetizado, preservando la familiaridad de la voz en el aula.
- Producción de audiolibros y contenidos curriculares: la salida PCM16 a 24 kHz y la reproducibilidad por semilla facilitan la generación por lotes de capítulos completos con control de calidad verificable.
- Evaluación y accesibilidad: conversión de textos educativos a voz para alumnado con dificultades lectoras o necesidades de acceso auditivo al material.
- Integración en pipelines CI/CD de contenido: el manifiesto SHA-256 y el código fijado permiten automatizar la regeneración de narraciones cuando cambia el texto fuente, verificando la integridad de cada componente.
- Anuncios y avisos institucionales: generación de mensajes cortos con las cuatro voces para comunicaciones internas del centro o del programa.
- Prototipado de asistentes de voz en indonesio: el modelo sirve como base para experimentar con interfaces conversacionales limitadas al dominio educativo.

## Benchmarks y rendimiento

Evaluación objetiva de pronunciación con `faster-whisper-large-v3` sobre 200 clips reservados (5.124 palabras, 50 por personaje):

| Personaje | WER estricto (%) | CER estricto (%) | Coincidencia exacta (%) |
|---|---:|---:|---:|
| char_01_male | 3,29 | 2,03 | 68,0 |
| char_02_male | 3,64 | 1,90 | 66,0 |
| char_01_female | 3,19 | 1,58 | 72,0 |
| char_02_female | 2,44 | 1,15 | 74,0 |
| Global estricto (200 clips) | 3,14 | 1,66 | 70,0 |
| Global semántico (normalización de cifras y unidades) | 0,62 | 0,11 | 88,5 |
| Techo ASR sobre verdad de referencia | 3,30 | 1,49 | 62,5 |

Evaluación subjetiva MOS por docentes de Sekolah Rakyat (escala 1-5, cinco dimensiones):

| Personaje | Naturalidad | Claridad | Entonación | Tempo y pausas | Limpieza | MOS combinado |
|---|---:|---:|---:|---:|---:|---:|
| char_01_male | 5,00 | 5,00 | 4,00 | 4,50 | 4,50 | 4,60 |
| char_02_male | 4,50 | 4,50 | 4,50 | 4,50 | 4,50 | 4,50 |
| char_01_female | 3,50 | 4,00 | 3,50 | 3,50 | 4,00 | 3,70 |
| char_02_female | 5,00 | 4,50 | 4,50 | 4,50 | 5,00 | 4,70 |
| Media global | 4,50 | 4,50 | 4,13 | 4,25 | 4,50 | 4,38 |

Comparativa de footprint y latencia (batch 1, A100-SXM4-80GB y AMD EPYC 7742 a 16 hilos):

| Modelo | Parámetros (M) | Disco (MiB) | Frase corta CPU (s) | Frase corta GPU (s) | Párrafo CPU (s) | Párrafo GPU (s) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Piper | 19,03 | 73,5 | 0,435 | 0,469 | 1,947 | 1,543 | 0,93 |
| Matcha-TTS | 34,78 | 292,2 | 3,219 | 0,147 | 23,139 | 0,495 | 2,25 |
| FastPitch | 60,20 | 583,0 | 2,475 | 0,056 | 20,185 | 0,318 | 2,42 |
| FastSpeech 2 | 50,60 | 457,1 | 2,092 | 0,073 | 18,465 | 0,217 | 2,33 |
| F5-TTS Indo V2 (final) | 350,63 | 1.337,8 FP32 / ~640 FP16 | 121,257 | 1,880 en frío / 0,728 en caliente | 242,128 | 8,972 en frío / 7,171 en caliente | 2,25 |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,25 GiB en GPU con batch 1 según el perfilado del autor; RAM pico de 3,69 GiB en CPU y 3,04 GiB en GPU.
- GPU recomendadas: NVIDIA A100-SXM4-80GB es la plataforma de referencia de las pruebas; por el reducido consumo de VRAM cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, con 2,25 GiB de VRAM pico en batch 1.
- Opciones de despliegue: inferencia mediante las fuentes fijadas `f5_source/` y `openvoice_source/` incluidas en el repositorio; el autor no documenta integración con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo TTS de este tipo.
- Latencia: 0,728 s en caliente y 1,880 s en frío por frase corta en GPU; 121,257 s por frase corta en CPU (16 hilos). Para párrafos, 7,171 s en caliente y 8,972 s en frío en GPU, frente a 242,128 s en CPU.
- Throughput: la model card menciona una prueba de carga con 70 peticiones paralelas, pero el extracto disponible no incluye los resultados de esa prueba.

## Comparativa con modelos similares

| Modelo | Parámetros (M) | Frase corta GPU (s) | Párrafo GPU (s) | VRAM pico (GiB) | Idiomas | Licencia |
|---|---:|---:|---:|---:|---|---|
| UB-SR-01 TTS (F5-TTS Indo V2) | 350,63 | 1,880 frío / 0,728 caliente | 8,972 frío / 7,171 caliente | 2,25 | id | other |
| Piper | 19,03 | 0,469 | 1,543 | 0,93 | no disponible | no disponible |
| Matcha-TTS | 34,78 | 0,147 | 0,495 | 2,25 | no disponible | no disponible |
| FastPitch | 60,20 | 0,056 | 0,318 | 2,42 | no disponible | no disponible |
| FastSpeech 2 | 50,60 | 0,073 | 0,217 | 2,33 | no disponible | no disponible |

Los modelos de la comparativa son sistemas TTS ligeros sin clonación de voz documentada en la información disponible; UB-SR-01 TTS es entre 5 y 18 veces mayor en parámetros y sustancialmente más lento, a cambio de identidades de voz diferenciadas, clonación de timbre y calidad subjetiva evaluada por docentes (MOS global 4,38). No se dispone de datos comparativos de MOS ni de WER para los modelos de referencia.

## Limitaciones y advertencias

- Entrenado exclusivamente para indonesio; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia es `other`, personalizada; es imprescindible revisar los términos del autor antes de cualquier uso comercial o redistribución.
- El personaje `char_01_female` obtiene un MOS de 3,70, notablemente inferior al resto (4,50-4,70), con entonación y tempo peor valorados; conviene evitarlo en producción o revisarlo.
- La latencia en CPU es muy elevada (121 s por frase corta, 242 s por párrafo), por lo que el despliegue práctico requiere GPU.
- La clonación de voz con OpenVoice V2 implica riesgos de suplantación y uso indebido; requiere consentimiento explícito del hablante y controles de acceso.
- No se documentan sesgos demográficos ni de género del corpus de entrenamiento, ni el volumen y composición exactos del dataset, lo que limita la evaluación de su cobertura.
- La model card no detalla el comportamiento ante textos fuera del dominio educativo ni ante cifras, siglas o unidades complejas, más allá de la métrica semántica reportada.
- La prueba de carga con 70 peticiones paralelas se anuncia pero sus resultados no están disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece aún de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-01-tts
- Dataset declarado: https://huggingface.co/datasets/aitf-ub-b2-2026/gemini_tts_dataset_tim1
- Muestras de audio: https://huggingface.co/aitf-ub-b2-2026/ub-sr-01-tts/tree/main/samples
- Evaluación WER/CER (figura): https://huggingface.co/aitf-ub-b2-2026/ub-sr-01-tts/blob/main/eval/fig2_2_wer_cer_4char_utama.png
- Evaluación MOS (figura): https://huggingface.co/aitf-ub-b2-2026/ub-sr-01-tts/blob/main/eval/fig2_4_survey_mos.png

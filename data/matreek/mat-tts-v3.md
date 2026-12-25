# matreek/mat-tts-v3

## Resumen

Mat-TTS v3 es un modelo de texto a voz (TTS) en ruso a 24 kHz desarrollado por el usuario matreek, sucesor de Mat-TTS v2. Emplea una arquitectura paralela de Next-Concept Modeling (NCM) combinada con Shortcut Conditional Flow Matching (CFM) de 4 pasos, junto con un vocoder Vocos ajustado al ruso. El modelo se entrenó desde cero sobre 5.632,5 horas (2.715.952 enunciados deduplicados) de audiolibros, habla moderna y diálogo emocional en ruso.

Su relevancia radica en que combina generación paralela rápida (9-16 veces más rápido que tiempo real en una RTX 4070, con RTF de 0,062-0,109), huella de memoria reducida (0,96-1,24 GB de VRAM en INT8/BF16), clonación de voz zero-shot sin transcripción de referencia, control de emociones y estilos, y voces semilla deterministas. Todo ello con pesos publicados en tres precisiones sin pickle (FP32, BF16 e INT8) y con paridad de calidad fuera de distribución declarada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NCM (Next-Concept Modeling) paralelo multiescala + Shortcut CFM de 4 pasos + vocoder Vocos a 24 kHz |
| Parametros totales | 370.059.826 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (soporta contexto de diálogo del turno anterior mediante `--prev-text`) |
| Tipos de cuantizacion | FP32, BF16, INT8 |
| Idiomas soportados | Ruso (ru) |
| Licencia | OpenRAIL |
| Formato de pesos | safetensors (sin pickle) |

## Arquitectura y entrenamiento

Mat-TTS v3 se basa en Next-Concept Modeling con generación paralela en 5 cubetas (`L_top ∈ {192, 256, 384, 512, 640}`) y 8 escalas SimVQ, con una densidad de tokens de 37-55 Hz para duraciones de 0,4 a 15,3 s. Incorpora reranking de candidatos mediante `L6 HalfRateCTC` y decodificación Shortcut CFM en 4 pasos. El encoder semántico es un `Ru-PL-BERT` a nivel de fonemas con RoPE (10,65M de parámetros) que admite contexto de diálogo del turno anterior.

El control emocional y de estilo se realiza mediante `EmotionProsodyFlow`, un CFM condicional OT de 8 pasos al estilo StyleTTS2 en un espacio de cuello de botella prosódico invariante al hablante, con Emotion CFG. Se entrenó sobre 200.000 enunciados rusos anotados con Qwen3-Omni (emociones: happy, angry, sad, surprised, fear, disgust, ironic, neutral; estilos: cheerful, shout, tender, whisper, calm, formal, fast, normal). El modelo se entrenó desde cero sobre 5.632,5 horas y 2.715.952 enunciados deduplicados procedentes de los datasets Vikhrmodels/ToneBooksPlus, lab260/biggest_ru_book_balalaika, lab260/espeech_balalaika y langswap/dialogs-ru-emotional-conversations. Dispone de 168 voces semilla de narrador deterministas mediante `--voice-seed` y `--gender`. La clonación zero-shot usa un `WeSpeaker CAM++ LM` para identidad y condicionamiento acústico completo en referencias de estudio limpias de 24 kHz o superiores.

## Capacidades

- Generación de voz en ruso a 24 kHz con normalización de texto integrada (RUNorm 2.0: números, porcentajes, fechas, numerales romanos, unidades, términos latinos).
- Reparación de homoglifos cirílicos, acentuación con RUAccent y G2P fijo de Avanesov (60 fonemas, sonorización proclítica de frase completa).
- Sobrescritura explícita de acento mediante `+` (por ejemplo `з+амок` frente a `зам+ок`).
- Clonación de voz zero-shot a partir de un `.wav`/`.flac` de 3-10 s sin transcripción de referencia, con modo automático de condicionamiento (`--ref-mode auto`).
- Control de emociones (8 categorías) y estilos (8 categorías) mediante EmotionProsodyFlow y Emotion CFG.
- Contexto de diálogo de turno anterior (`--prev-text`).
- Voces semilla deterministas (168 narradores de estudio) sin audio de referencia.
- Generación paralela con 5 cubetas de duración y reranking de candidatos (`n_candidates=4`).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada más allá de la referencia de voz.

## Casos de uso

- Audiolibros y narración: el modelo genera voz rusa a 24 kHz con 168 voces semilla deterministas y control de estilo, adecuado para producción de audiolibros con voces consistentes entre capítulos.
- Atención al cliente automatizada en ruso: el contexto de diálogo del turno anterior (`--prev-text`) permite mantener coherencia en conversaciones multi-turno, y la baja latencia (RTF 0,062-0,109) facilita respuestas en tiempo real.
- Clonación de voz para doblaje y locución: la clonación zero-shot sin transcripción de referencia permite replicar la voz de un locutor a partir de 3-10 s de audio, con gating automático para referencias ruidosas o de 16 kHz.
- Síntesis emocional para contenido multimedia: las 8 emociones y 8 estilos permiten generar locuciones expresivas (anuncios, videojuegos, audiolibros dramáticos) sin entrenamiento adicional.
- Lectura de noticias y datos: RUNorm 2.0 normaliza números, porcentajes, fechas y unidades, y la acentuación explícita con `+` resuelve homógrafos como `за́мок`/`замо́к`, útil en boletines informativos.
- Despliegue en hardware modesto: con INT8 (406,9 MB) y BF16 (705,9 MB) el modelo cabe en GPU de consumo (RTX 4070 con 0,96-1,24 GB de VRAM) y puede integrarse en pipelines locales o de borde.
- Asistentes de voz para aplicaciones rusas: la combinación de normalización de texto, acentuación y G2P integrados reduce la necesidad de preprocesado externo en sistemas de lectura de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara métricas de rendimiento operativo: RTF de 0,062-0,109 (9-16 veces más rápido que tiempo real) en una RTX 4070 con 0,96-1,24 GB de VRAM en INT8/BF16, y paridad de calidad fuera de distribución entre FP32, BF16 e INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,96-1,24 GB en INT8/BF16 según el autor; FP32 requiere aproximadamente el doble (tamaño de pesos de 1.411,7 MB).
- GPU recomendadas: RTX 4070 (referencia del autor); cualquier GPU con al menos 2 GB de VRAM para INT8/BF16.
- Cabe en GPU de consumo: sí, en RTX 4070 y modelos similares o superiores.
- Opciones de despliegue: el repositorio incluye `infer.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 0,062-0,109 en RTX 4070 (9-16 veces más rápido que tiempo real) con `cfm_steps=4` y `n_candidates=4`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio autor cita Mat-TTS v2 como predecesor; no se han encontrado otros modelos comparables con datos verificables en la información disponible.

## Limitaciones y advertencias

- El modelo solo soporta ruso; no se declaran capacidades multilingües.
- Riesgo de alucinación o artefactos en la síntesis de voz no cuantificado en la información disponible.
- La clonación de voz zero-shot plantea riesgos de uso indebido (suplantación de identidad); la licencia OpenRAIL impone restricciones de uso responsable que deben revisarse antes de producción.
- La licencia OpenRAIL incluye restricciones de uso comercial y de uso aceptable; es necesario consultar los términos completos antes de desplegar en producción.
- La calidad de la clonación depende de la referencia: el modo automático degrada a condicionamiento de identidad pura en referencias ruidosas o de 16 kHz.
- El control emocional y de estilo se entrenó con anotaciones automáticas de Qwen3-Omni, lo que puede introducir sesgos en la clasificación de emociones.
- No se han publicado evaluaciones formales de sesgos ni de robustez fuera de dominio más allá de la paridad declarada entre precisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matreek/mat-tts-v3
- Predecesor Mat-TTS v2: https://huggingface.co/matreek/mat-tts-v2
- Dataset Vikhrmodels/ToneBooksPlus: https://huggingface.co/datasets/Vikhrmodels/ToneBooksPlus
- Dataset lab260/biggest_ru_book_balalaika: https://huggingface.co/datasets/lab260/biggest_ru_book_balalaika
- Dataset lab260/espeech_balalaika: https://huggingface.co/datasets/lab260/espeech_balalaika
- Dataset langswap/dialogs-ru-emotional-conversations: https://huggingface.co/datasets/langswap/dialogs-ru-emotional-conversations

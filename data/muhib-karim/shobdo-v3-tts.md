# muhib-karim/shobdo-v3-tts

## Resumen

Shobdo-TTS-v3 es un modelo de síntesis de voz (text-to-speech) especializado en bengalí (`bn-BD`, `bn-IN`) y en frases mixtas bengalí-inglés, desarrollado por el usuario de Hugging Face `muhib-karim`. Se trata de un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3-TTS-12Hz-0.6B-Base`, que emplea un tokenizador de audio discreto a 12 Hz y genera audio a 24 kHz. El modelo está orientado a clonación de voz zero-shot con clips de referencia de un mismo hablante, normalización de texto bengalí (`shobdo_norm`) y lectura de recetas médicas.

El modelo resuelve la falta de sistemas TTS de calidad para bengalí con clonación de voz y soporte de code-switching bengalí-inglés, un caso frecuente en Bangladesh e India. Se entrenó sobre dos conjuntos de datos: `SUST-CSE-Speech/SUBAK.KO` (bengalí de Bangladesh) y `SPRINGLab/IndicTTS_Bengali` (bengalí de India). Su relevancia radica en ser un modelo abierto (licencia Apache 2.0) de tamaño reducido (aproximadamente 914 millones de parámetros según los metadatos del Hub) que puede desplegarse en hardware modesto.

El repositorio ocupa 35,6 GB e incluye múltiples checkpoints y muestras de audio de los distintos experimentos de entrenamiento, además de los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS con tokenizador de audio discreto a 12 Hz (fine-tuning de `Qwen/Qwen3-TTS-12Hz-0.6B-Base`) |
| Parametros totales | 914.643.008 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Bengalí (`bn-BD`, `bn-IN`), inglés; frases mixtas bengalí-inglés con `language="Auto"` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 24 kHz |
| Librería | `qwen-tts` |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Shobdo-TTS-v3 es un fine-tuning del modelo `Qwen/Qwen3-TTS-12Hz-0.6B-Base`, que utiliza un tokenizador de audio discreto a 12 Hz. El modelo genera audio a 24 kHz. El ajuste se realizó sobre dos conjuntos de datos de voz en bengalí: `SUST-CSE-Speech/SUBAK.KO` (bengalí de Bangladesh) y `SPRINGLab/IndicTTS_Bengali` (bengalí de India). El entrenamiento incluyó clips de referencia de un mismo hablante para permitir clonación de voz zero-shot en bengalí y en frases bilingües.

La model card documenta varios experimentos de entrenamiento (checkpoints por época y dos ejecuciones "challenger": `tts_lowlr` y `tts_17b`), con métricas de error de palabra (WER) y error de carácter (CER) obtenidas mediante evaluación round-trip con dos evaluadores: `openai/whisper-large-v3-turbo` (con `language="bn"`) y un modelo ASR propio denominado `Shobdo-ASR-v3`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de voz (text-to-speech) en bengalí (`bn-BD`, `bn-IN`) a 24 kHz.
- Clonación de voz zero-shot mediante clips de referencia de un mismo hablante.
- Soporte de frases mixtas bengalí-inglés (code-switching) con `language="Auto"`.
- Normalización de texto bengalí (`shobdo_norm`), incluyendo moneda (BDT) y fechas.
- Lectura de recetas médicas (`schedule_to_spoken_bangla`).
- Evaluación mediante round-trip ASR con dos evaluadores (Whisper y Shobdo-ASR).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento (thinking).

## Casos de uso

- Accesibilidad para personas con discapacidad visual en bengalí: el modelo puede leer en voz alta texto en bengalí o frases mixtas bengalí-inglés con voces clonadas de un hablante de referencia, gracias al soporte de clonación zero-shot.
- Lectura de recetas médicas: la función `schedule_to_spoken_bangla` permite convertir pautas de dosificación (por ejemplo, "dos veces al día") en audio hablado en bengalí, útil en aplicaciones de salud para pacientes con baja alfabetización.
- Atención al cliente en bengalí: integrado en un pipeline de IVR o chatbot, puede generar respuestas habladas naturales en bengalí con la voz de un agente de referencia, usando el modo `language="Auto"` para frases mixtas.
- Normalización y locución de moneda y fechas: el módulo `shobdo_norm` permite leer cantidades en taka (BDT) y fechas en formato hablado, útil en sistemas de banca o notificaciones financieras (por ejemplo, avisos de bKash).
- Generación de contenido educativo en bengalí: creación de audiolibros o materiales didácticos en bengalí de Bangladesh e India con voces consistentes mediante clonación de voz.
- Evaluación y desarrollo de sistemas ASR: las métricas round-trip con Whisper y Shobdo-ASR permiten usar el modelo como generador de datos sintéticos para evaluar o entrenar sistemas de reconocimiento de voz en bengalí.
- Audiolibros y narración de noticias locales: el modelo cubre variantes dialectales (Sylhet, Chattogram) según los prompts de evaluación documentados, lo que permite narraciones con acento regional.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (evaluación round-trip sobre 6 prompts fijos en bengalí, con clips de referencia held-out de `SUBAK.KO` test) son los siguientes. Todos los valores son porcentajes; menor es mejor.

| Metrica (6 prompts held-out) | Base (Epoch 0) | Mejor checkpoint (Epoch 0.571) | Último checkpoint (Epoch 2) | Delta (Mejor vs Base) |
|---|---|---|---|---|
| Whisper Round-Trip WER | 82,35 % | 74,12 % | 81,18 % | -8,23 pp |
| Whisper Round-Trip CER | 35,46 % | 35,05 % | 52,58 % | -0,41 pp |
| Shobdo-ASR Round-Trip WER | 35,29 % | 35,29 % | 44,71 % | 0,00 pp |
| Shobdo-ASR Round-Trip CER | 19,38 % | 19,18 % | 37,11 % | -0,20 pp |
| Muestras válidas generadas | 6 | 6 | 6 | 0 |

Historial por época (run principal):

| Epoca | Whisper WER | Whisper CER | Shobdo-ASR WER | Shobdo-ASR CER |
|---|---|---|---|---|
| Epoch 0 (Base) | 82,35 % | 35,46 % | 35,29 % | 19,38 % |
| Epoch 0.571 (`e1_s250`, mejor) | 74,12 % | 35,05 % | 35,29 % | 19,18 % |
| Epoch 1 | 76,47 % | 46,60 % | 34,12 % | 20,62 % |
| Epoch 1.142 (`e2_s500`) | 89,41 % | 70,72 % | 36,47 % | 19,79 % |
| Epoch 1.713 (`e2_s750`) | 80,00 % | 35,67 % | 34,12 % | 18,14 % |
| Epoch 2 | 81,18 % | 52,58 % | 44,71 % | 37,11 % |

Ejecución challenger `challengers/tts_lowlr` (mejor Epoch 2 frente a último Epoch 3):

| Metrica | Base (Epoch 0) | Último (Epoch 3) | Mejor (Epoch 2) | Delta (Mejor vs Base) |
|---|---|---|---|---|
| Whisper Round-Trip WER | 90,59 % | 84,71 % | 82,35 % | -8,24 pp |
| Whisper Round-Trip CER | 56,08 % | 49,07 % | 46,60 % | -9,48 pp |
| Shobdo-ASR Round-Trip WER | 68,24 % | 51,76 % | 48,24 % | -20,00 pp |
| Shobdo-ASR Round-Trip CER | 38,97 % | 32,78 % | 30,72 % | -8,25 pp |

Ejecución challenger `challengers/tts_17b` (mejor Epoch 1 frente a último Epoch 3):

| Metrica | Base (Epoch 0) | Último (Epoch 3) | Mejor (Epoch 1) | Delta (Mejor vs Base) |
|---|---|---|---|---|
| Whisper Round-Trip WER | 91,76 % | 85,88 % | 82,35 % | -9,41 pp |
| Whisper Round-Trip CER | 60,41 % | 59,38 % | 43,51 % | -16,90 pp |
| Shobdo-ASR Round-Trip WER | 71,76 % | 57,65 % | 44,71 % | -27,05 pp |
| Shobdo-ASR Round-Trip CER | 39,59 % | 36,91 % | 31,75 % | -7,84 pp |

Nota: los valores de CER y WER absolutos son elevados (el CER de Whisper ronda el 35-52 % y el WER supera el 74 %), lo que indica que la calidad de la síntesis en bengalí aún está lejos de ser perfecta. Los resultados están declarados por el autor y no están verificados externamente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con aproximadamente 914 millones de parámetros en precisión FP16, la inferencia requeriría del orden de 2 GB de pesos, más el overhead del tokenizador de audio y del decodificador, pero este dato no está documentado por el autor.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible, aunque por el tamaño (menos de 1000 millones de parámetros) es plausible que quepa en GPUs de consumo como RTX 3060 o superiores; sin embargo, no hay confirmación en la información disponible.
- Opciones de despliegue: la librería declarada es `qwen-tts`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que en general no soportan modelos TTS.
- Latencia y throughput: no disponible. La model card menciona tiempos de evaluación (por ejemplo, 654,4 s para 6 muestras en el Epoch 0), pero no especifica el hardware empleado, por lo que no se pueden derivar cifras de latencia por muestra.

## Comparativa con modelos similares

No se dispone de información sobre modelos TTS comparables en la documentación proporcionada. La model card únicamente referencia el modelo base `Qwen/Qwen3-TTS-12Hz-0.6B-Base`, del cual Shobdo-TTS-v3 es un fine-tuning. No se documentan comparativas con otros sistemas TTS para bengalí (como IndicTTS, Coqui, XTTS u otros) en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-TTS-v3 | 914.643.008 | no disponible | CER Whisper 35,05 % (mejor checkpoint) | Apache 2.0 | Hugging Face |
| Qwen3-TTS-12Hz-0.6B-Base | no disponible | no disponible | CER Whisper 35,46 % (base) | no disponible en la ficha | Hugging Face |
| Otros TTS para bengalí | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de síntesis limitada: los valores de error round-trip son altos (CER de Whisper superior al 35 % incluso en el mejor checkpoint, WER superior al 74 %), lo que indica que la inteligibilidad en bengalí no es óptima.
- Degradación en checkpoints posteriores: el mejor checkpoint es el Epoch 0.571; las épocas posteriores (Epoch 1, 1.142, 1.713, 2) empeoran las métricas en varios casos (por ejemplo, Whisper CER sube al 52,58 % en Epoch 2). El autor selecciona el mejor checkpoint por `roundtrip_cer_pct`, pero el modelo publicado puede no corresponder al mejor checkpoint.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no documentado; en TTS el riesgo se manifiesta como artefactos de audio o pronunciación incorrecta, pero no hay datos específicos.
- Limitaciones de idioma: el modelo está especializado en bengalí y frases mixtas bengalí-inglés; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte explícitamente contra el uso para suplantación de voz no consentida o fraude. La clonación de voz debe realizarse únicamente con hablantes que hayan dado su consentimiento.
- Tamaño del repositorio: 35,6 GB, lo que incluye múltiples checkpoints y muestras de audio; la descarga completa puede ser costosa en almacenamiento.
- Evaluación no verificada: las métricas del model-index tienen `verified: false`; no han sido verificadas externamente.
- Número de descargas bajo (296) y sin likes (0) en el momento de la consulta, lo que sugiere un modelo poco adoptado y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-tts
- Demo en Gradio Space: https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset SUST-CSE-Speech/SUBAK.KO: https://huggingface.co/datasets/SUST-CSE-Speech/SUBAK.KO
- Dataset SPRINGLab/IndicTTS_Bengali: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Bengali
- Muestras de audio challenger `tts_lowlr` (epoch 2): https://huggingface.co/muhib-karim/shobdo-v3-tts/resolve/main/challengers/tts_lowlr/samples/epoch_2/sample_00.wav (y `sample_01.wav` a `sample_05.wav` en la misma ruta)
- Muestras de audio challenger `tts_17b` (epoch 1): https://huggingface.co/muhib-karim/shobdo-v3-tts/resolve/main/challengers/tts_17b/samples/epoch_1/sample_00.wav (y `sample_01.wav` a `sample_05.wav` en la misma ruta)

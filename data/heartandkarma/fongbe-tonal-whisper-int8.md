# heartandkarma/fongbe-tonal-whisper-int8

## Resumen

Fongbe Tonal ASR es un modelo de reconocimiento automático del habla (ASR) para fongbe (`fon`), lengua tonal hablada en Benín, desarrollado por el usuario `heartandkarma`. Se trata de un ajuste fino completo (full fine-tune, no LoRA ni encoder congelado) del checkpoint `openai/whisper-base`, entrenado sobre el corpus CC-BY-4.0 `JaimeMaLangue/JML-fon-speech-v1` (93 488 enunciados, 196,5 h, 685 hablantes) y convertido posteriormente a CTranslate2 en cuantización INT8.

El modelo está diseñado para un escenario de "frugalidad" extrema: debe ejecutarse en un único hilo de CPU, sin conexión y con un presupuesto de memoria y disco muy ajustado (80,9 MB de pesos, RTF 0,296, pico de RSS 465,58 MB). Es relevante porque el fongbe es una lengua de bajos recursos con ortografía tonal validada por lingüistas (`á à ǎ â ā`, `ɖ ɛ ɔ`) y porque el modelo conserva las marcas de tono en la transcripción, algo que los modelos Whisper genéricos no hacen.

No se reclama estado del arte: el autor documenta de forma explícita que un baseline público (`finanfa-tech/finanfa-fon-asr-v6`, whisper-small) obtiene mejor WER (0,1750 frente a 0,5057), pero con tres veces más pesos y un RTF de 0,813.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) base, ajustado y convertido a CTranslate2 |
| Parametros totales | no disponible (derivado de `openai/whisper-base`, ~74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio Whisper estándar de 30 s) |
| Tipos de cuantizacion | INT8 (CTranslate2); checkpoint fusionado en fp32 para re-exportación |
| Idiomas soportados | fongbe (`fon`); decodificación con token de idioma `fr` |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (directorio `ct2_int8/`), safetensors en `merged_hf/` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder con ventana de audio de 30 segundos. El ajuste fino fue completo (todos los pesos, no solo LoRA ni encoder congelado) sobre el corpus `JaimeMaLangue/JML-fon-speech-v1`, con 93 488 enunciados, 196,5 h de audio y 685 hablantes en entrenamiento. La evaluación se realizó sobre un split de test disjunto por hablante de 3 019 enunciados, 6,13 h y 28 hablantes nunca vistos en entrenamiento.

Whisper no dispone de token de idioma `fon`, por lo que el entrenamiento y la decodificación usan un prefijo fijo `<|startoftranscript|><|fr|><|transcribe|><|notimestamps|>` con la pérdida enmascarada en esas cuatro posiciones. Se elige `fr` porque el texto fongbe de Benín incorpora préstamos del francés y del inglés en su grafía original. Las ablaciones del autor muestran que el ajuste fino completo supera a LoRA en este dominio (WER 0,5057 frente a 0,5096 con LoRA r=32) y que la principal dificultad residual son las marcas de tono (WER sin tonos 0,4055 frente a WER tonal 0,5057).

## Capacidades

- Reconocimiento automático del habla en fongbe con ortografía tonal validada por lingüistas (marcas `á à ǎ â ā` y caracteres `ɖ ɛ ɔ`).
- Transcripción sin marcas de tiempo (`without_timestamps=True`) optimizada para decodificación greedy (beam 1).
- Ejecución completamente offline (`HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `local_files_only=True`).
- Inferencia en un único hilo de CPU con cuantización INT8.
- Salida compatible con el pipeline de Whisper mediante `faster-whisper` o CTranslate2.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción offline en dispositivos de bajos recursos: el modelo cabe en 80,9 MB de disco y 465,58 MB de RSS pico, por lo que puede desplegarse en equipos sin GPU y sin conexión para transcribir grabaciones de campo de lingüistas o trabajos de documentación de la lengua fongbe.
- Documentación lingüística y preservación del patrimonio oral: al conservar las marcas de tono, es adecuado para transcribir corpus orales donde la distinción tonal es información léxica relevante, algo que un Whisper genérico pierde.
- Evaluación en la competición Zindi "Frugal Tonal ASR for Fongbe": el repositorio incluye `predict_zindi.py`, el silabificador y las métricas necesarios para generar `submission.csv` cumpliendo los límites de pesos (≤ 1 000 MB), RTF (≤ 1,0) y RSS (≤ 2 048 MB).
- Atención al cliente o servicios públicos en Benín con presupuesto de cómputo nulo: puede integrarse en un servicio local que transcriba consultas habladas en fongbe en un solo hilo de CPU, sin depender de APIs en la nube.
- Preprocesado de audio para pipelines de datos: transcripción masiva de horas de audio en un servidor modesto (RTF 0,296 implica procesar ~3,4 veces más rápido que tiempo real en un hilo).
- Punto de partida para ajustes posteriores: el checkpoint fusionado en fp32 (`merged_hf/`) permite re-exportar a otras cuantizaciones o continuar el entrenamiento con datos adicionales.
- Investigación sobre ASR en lenguas de bajos recursos: la comparación documentada entre ajuste completo, LoRA y zero-shot sirve como referencia reproducible para experimentos similares.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el split de test disjunto por hablante (3 019 enunciados, 6,13 h, 28 hablantes), decodificación greedy en 1 hilo de CPU con el modelo INT8:

| Metrica | Este modelo | `openai/whisper-small` zero-shot | `finanfa-tech/finanfa-fon-asr-v6` |
|---|---|---|---|
| WER tonal (con marcas de tono) | 0,5057 | 1,2872 | 0,1750 (n=250) |
| CER tonal | 0,2352 | 1,0788 | 0,0713 |
| WER sin tonos | 0,4055 | 1,2833 | 0,1285 |
| CER sin tonos | 0,1949 | 1,0611 | 0,0540 |
| WER silábico ponderado Zindi | 0,3714 | 1,3355 | 0,1166 |
| Enunciados evaluados | 300 | 300 | 250 |

Puertas de frugalidad (reglas eliminatorias de Zindi):

| Puerta | Limite | Este modelo | Medicion |
|---|---|---|---|
| Pesos en disco | ≤ 1 000 MB | 80,9 MB | `du` del directorio `ct2_int8/` |
| RTF (1 hilo, offline) | ≤ 1,0 | 0,296 | `predict_zindi.py --backend ct2 --threads 1` sobre 1 896,5 s de audio |
| Pico de RSS | ≤ 2 048 MB | 465,58 MB | proceso nuevo en disco local, 60 enunciados / 696,0 s |
| Offline | requerido | si | `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `local_files_only=True` |

Ablaciones del autor sobre el mismo split:

| Ejecucion | WER | RTF | Pesos | Nota |
|---|---|---|---|---|
| `openai/whisper-small` zero-shot | 1,2872 | n/a | — | sin ajuste |
| whisper-small, LoRA r=32, 1 época | 0,5373 | 0,798 | 251 MB | infraentrenado |
| whisper-base, LoRA r=32, 2 épocas | 0,5096 | 0,299 | 81 MB | LoRA limita el rendimiento |
| whisper-base, full FT, 1 época (128 h) | 0,5115 | 0,278 | 81 MB | continuado después |
| whisper-base, full FT, +3 épocas (196 h) | 0,5057 | 0,296 | 80,9 MB | versión publicada |

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. En GPU, el uso de memoria sería mínimo dado su tamaño (80,9 MB en INT8).
- GPU recomendadas: no disponibles ni necesarias; el autor documenta inferencia en CPU con 1 hilo.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU de gama baja; el pico de RSS medido es de 465,58 MB.
- Opciones de despliegue: `faster-whisper` con backend CTranslate2 (`device="cpu"`, `compute_type="int8"`, `cpu_threads=1`), o CTranslate2 directamente. El repositorio incluye `predict_zindi.py` como CLI de inferencia.
- Latencia y throughput: RTF 0,296 en 1 hilo de CPU sobre 1 896,5 s de audio, es decir, aproximadamente 3,4 veces más rápido que tiempo real. Con `OMP_NUM_THREADS=1` y decodificación greedy (beam 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER tonal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fongbe Tonal ASR (este modelo) | ~74 M (whisper-base) | no disponible | 0,5057 | Apache 2.0 | Hugging Face, CTranslate2 INT8 |
| `finanfa-tech/finanfa-fon-asr-v6` | whisper-small (~244 M) | no disponible | 0,1750 (n=250) | CC-BY-SA-4.0 | Hugging Face |
| `openai/whisper-small` zero-shot | ~244 M | no disponible | 1,2872 | MIT | Hugging Face |

El baseline público `finanfa-tech/finanfa-fon-asr-v6` es claramente superior en precisión (0,1750 frente a 0,5057 de WER tonal), pero es tres veces más grande (248 MB frente a 80,9 MB) y su RTF en el mismo audio es 0,813 frente a 0,296. La licencia CC-BY-SA-4.0 del baseline impone obligaciones de compartir igual, mientras que este modelo usa Apache 2.0.

## Limitaciones y advertencias

- Precisión moderada: el WER tonal de 0,5057 significa que aproximadamente la mitad de las palabras contienen errores cuando se conservan las marcas de tono; el autor lo reconoce explícitamente y no reclama estado del arte.
- Las marcas de tono son el punto débil: el WER sin tonos (0,4055) es notablemente menor que el tonal (0,5057), por lo que la fidelidad tonal no es completa.
- Dependencia del token de idioma `fr`: Whisper no tiene token `fon`; si se decodifica con otro idioma o sin el prefijo fijo, el rendimiento puede degradarse.
- Evaluación limitada: los números principales se midieron sobre 300 enunciados del split de test (aunque el split completo tiene 3 019); el baseline público se evaluó sobre 250.
- Sesgos: no se documentan análisis de sesgo por género, edad o variedad dialectal del fongbe.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible en segmentos de silencio o ruido; el autor recomienda `vad_filter=False`, `condition_on_previous_text=False` y `repetition_penalty=1.1` en su configuración de referencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el corpus de entrenamiento es CC-BY-4.0, lo que exige atribución.
- Caveat de medición: el pico de RSS se midió en un proceso nuevo en disco local, no dentro del contenedor Modal, donde `getrusage` heredaba un pico de ~5,7 GB independientemente del modelo.
- Un solo idioma: no es multilingüe; solo fongbe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/fongbe-tonal-whisper-int8
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de entrenamiento: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- Baseline público comparado: https://huggingface.co/finanfa-tech/finanfa-fon-asr-v6
- Paper referenciado en los tags (arxiv:2612.00019): no disponible como enlace verificado
- Repositorio de código: no disponible (el repositorio del modelo incluye `predict_zindi.py`, `fongbe_text.py`, `SUBMISSION_RUNBOOK.md` y `benchmark.json`)

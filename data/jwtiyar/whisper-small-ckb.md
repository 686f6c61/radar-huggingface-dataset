# jwtiyar/whisper-small-ckb

## Resumen
`jwtiyar/whisper-small-ckb` es un ajuste fino de Whisper-small (arquitectura transformer encoder-decoder de OpenAI) especializado en reconocimiento automático de voz en kurdo central o sorani (`ckb`). Lo publica el desarrollador jwtiyar el 25 de diciembre de 2026, partiendo de `razhan/whisper-small-ckb`, y entrena durante 3 épocas sobre unos 113.000 clips depurados de Mozilla Common Voice 28.0 en kurdo central con una partición 95/5 disjunta por hablante.

Su relevancia práctica está en que reduce el WER del modelo base de 62,90 % a 20,15 % sobre 500 clips de desarrollo de hablantes no vistos, con un CER del 7,59 %, y normaliza las etiquetas a ortografía formal sorani (`ھ` U+06BE, `ە` U+06D5). Se distribuye en tres formatos listos para producción: checkpoint de `transformers` (~922 MB), paquete CTranslate2 `int8` para `faster-whisper` (~238 MB) y GGUF `Q8_0` (~258 MB) para `transcribe.cpp` y Hex.

Un detalle operativo crítico: Whisper no tiene token de idioma nativo para `ckb`, por lo que debe decodificarse siempre con `language="fa"` y `task="transcribe"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder con atención seq2seq) |
| Parametros totales | no disponible (etiqueta `whisper-small`; el autor no declara el recuento exacto) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CTranslate2 `int8`; GGUF `Q8_0`; safetensors en precisión original |
| Idiomas soportados | kurdo central / sorani (`ckb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, CTranslate2 (`ct2/`), GGUF (`Q8_0`) |

Tamaño del repositorio en Hugging Face: 1,5 GB. Peso del archivo `model.safetensors`: ~922 MB. Paquete `ct2/`: ~238 MB. GGUF `Q8_0`: ~258 MB.

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Whisper-small de OpenAI (encoder-decoder con ruido de audio de 16 kHz mono como entrada) y se inicia a partir de los pesos de `razhan/whisper-small-ckb`, que a su vez parten de `openai/whisper-small`. El ajuste se ejecutó durante 3 épocas sobre Mozilla Common Voice 28.0 en kurdo central, con aproximadamente 113.000 clips de entrenamiento limpios y una división disjunta por hablante del 95/5.

Las etiquetas de entrenamiento siguen ortografía formal sorani: consonante `/h/` como `ھ` (U+06BE), vocal `/æ/` como `ە` (U+06D5), `ي` → `ی`, `ك` → `ک`, sin tatweel ni diacríticos árabes. Se eliminaron 2.566 filas (2,22 %) con el error de teclado árabe `ه` en lugar de `ە`, manteniendo el conjunto de desarrollo sin cambios para que la comparación con el modelo base sea directa. No se declara el uso de RLHF, DPO ni otra técnica de alineación.

## Capacidades
- Reconocimiento automático de voz en kurdo central (sorani) sobre audio de 16 kHz mono, orientado a voz leída de Common Voice.
- Transcripción con normalización ortográfica formal sorani, emitiendo `ھ` (U+06BE) y `ە` (U+06D5).
- Compatible con `transformers` (`WhisperForConditionalGeneration`), `faster-whisper` vía CTranslate2 `int8` y con las herramientas `transcribe.cpp` y Hex mediante GGUF.
- Soporte de filtrado por VAD en `faster-whisper` (`vad_filter=True`) y de modo sin marcas de tiempo en `transcribe-cli` (`--timestamps none`), necesario porque las etiquetas de entrenamiento no incluían tokens de timestamp ni clips de silencio.
- No se declaran capacidades de traducción, tool calling, agentes, visión ni audio además de ASR.
- Capacidad multilingüe limitada: el modelo está especializado en `ckb` y el propio autor advierte de que los términos técnicos en inglés mezclados en el habla pueden transcribirse fonéticamente en escritura kurda.

## Casos de uso
- Transcripción de medios en kurdo central: subtitulado de entrevistas, radio y televisión en sorani usando `faster-whisper` con `int8`, donde el WER del 20,15 % sobre hablantes no vistos es aceptable como primera pasada con revisión humana.
- Dictado de escritorio offline: integración con Hex o `transcribe.cpp` usando el GGUF `Q8_0` de ~258 MB, ejecutable en CPU sin GPU y con VAD integrado para eliminar silencios.
- Archivado de patrimonio oral: digitalización de grabaciones de campo o entrevistas históricas en kurdo central, aprovechando el formato CTranslate2 para procesado por lotes en CPU.
- Sistemas de accesibilidad: generación de subtítulos automáticos para contenidos audiovisuales comunitarios en sorani, con normalización ortográfica formal ya integrada en las salidas.
- Pipeline de evaluación lingüística: uso del checkpoint safetensors en `transformers` como línea base reproducible (semilla 42, fracción de desarrollo 0,05) para comparar futuros ajustes de ASR en kurdo central.
- Preprocesado para entrenamiento de TTS o análisis de datos: transcripción masiva de corpus de Common Voice y otros conjuntos para generar pares audio-texto normalizados ortográficamente.
- Transcripción de reuniones con largas pausas: `faster-whisper` con `vad_filter=True` o `transcribe-cli --timestamps none`, ya que el modelo no fue entrenado con clips de silencio ni tokens de timestamp.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, medidos sobre 500 clips de desarrollo disjuntos por hablante de Common Voice 28 (kurdo central), con normalización formal sorani y plegado de `ھ` a `ه` solo durante la puntuación:

| Modelo | WER dev | CER dev | Notas |
|---|---:|---:|---|
| `razhan/whisper-small-ckb` | 62,90 % | no disponible | Línea base evaluada sobre hablantes no vistos de CV28 |
| `jwtiyar/whisper-small-ckb` | 20,15 % | 7,59 % | 42,75 puntos de WER por debajo de la línea base; emite `ھ` (U+06BE) y `ە` (U+06D5) |

Los valores están marcados como `verified: false` en el model-index: son resultados declarados por el autor, no verificados de forma independiente.

## Requisitos de hardware
- VRAM en FP16: no declarada por el autor; el repo pesa 1,5 GB y `model.safetensors` ~922 MB, por lo que cabe holgadamente en cualquier GPU consumer con 8 GB o más (el autor no detalla cifras de VRAM).
- GPU recomendadas: no disponible (el autor no publica recomendaciones de GPU).
- Consumer GPU: sí, el formato `ct2/` `int8` (~238 MB) y el GGUF `Q8_0` (~258 MB) se ejecutan incluso en CPU; el autor muestra ejemplos con `device="cpu", compute_type="int8"`.
- Opciones de despliegue: `transformers` (safetensors), `faster-whisper` con CTranslate2 `int8`, `transcribe.cpp` (`transcribe-cli`) y Hex con el GGUF `Q8_0`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible (el autor no publica mediciones de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (CV28 dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jwtiyar/whisper-small-ckb` | whisper-small (no disponible exacto) | no disponible | 20,15 % (CER 7,59 %) | Apache 2.0 | Hugging Face (safetensors, CT2, GGUF) |
| `razhan/whisper-small-ckb` | whisper-small (no disponible exacto) | no disponible | 62,90 % | Apache 2.0 | Hugging Face (safetensors) |
| `openai/whisper-small` | whisper-small (no disponible exacto) | no disponible | no disponible en `ckb` | MIT | Hugging Face |

No se dispone de datos de otros modelos ASR en kurdo central en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: entrenado solo con voz leída de Common Voice 28.0, por lo que el rendimiento en habla espontánea o con acento marcado puede degradarse; no hay medición publicada de ese caso.
- Riesgo de alucinación en ASR: los términos técnicos en inglés mezclados en la conversación pueden transcribirse fonéticamente en escritura kurda, generando texto incorrecto.
- Requisito obligatorio de decodificación: Whisper no tiene token de idioma para `ckb`; hay que usar siempre `language="fa"` y `task="transcribe"`. Omitirlo produce salidas inutilizables.
- Silencio y marcas de tiempo: las etiquetas de entrenamiento no incluyeron tokens de timestamp ni clips de silencio. En archivos con pausas largas debe activarse VAD (`vad_filter=True` en `faster-whisper` o el VAD integrado de Hex) o pasar `--timestamps none` en `transcribe-cli`.
- Licencia: pesos bajo Apache 2.0; el código de entrenamiento y evaluación está bajo MIT. No se declaran restricciones adicionales de uso comercial, pero la licencia no cubre datos de terceros fuera de Common Voice.
- Datos: el WER y el CER del 20,15 % y 7,59 % están marcados como no verificados en el model-index.
- Fecha de creación muy reciente (25 de diciembre de 2026), con 432 descargas y 0 likes: no existe validación comunitaria amplia todavía.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jwtiyar/whisper-small-ckb
- GGUF standalone: https://huggingface.co/jwtiyar/whisper-small-ckb-gguf
- Modelo base: https://huggingface.co/razhan/whisper-small-ckb
- Whisper-small original: https://huggingface.co/openai/whisper-small
- Código de entrenamiento y evaluación: https://github.com/jwtiyar/kurdish-asr
- `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp
- Hex: https://github.com/anomalyco/hex

# heartandkarma/fongbe-tonal-whisper-int8

## Resumen

Fongbe Tonal Whisper INT8 es un modelo de reconocimiento automatico del habla (ASR) especializado en fongbe (`fon`), una lengua tonal hablada en Benin, desarrollado por el usuario heartandkarma. Se trata de un ajuste fino completo (no LoRA) del modelo `openai/whisper-base` sobre el corpus CC-BY-4.0 `JaimeMaLangue/JML-fon-speech-v1`, que emplea una ortografia tonal validada por linguistas. El resultado se ha fusionado y convertido a CTranslate2 en cuantizacion INT8 para cumplir las reglas de frugalidad del concurso Zindi "Frugal Tonal ASR for Fongbe".

El modelo resuelve un problema concreto: no existe token de idioma `fon` en Whisper, y las lenguas tonales de bajos recursos suelen quedar mal cubiertas por los modelos genericos. Aqui se usa un prefijo fijo con el token `<|fr|>` (el frances se elige porque el texto fongbe incorpora prestamos franceses e ingleses en su ortografia original) y se enmascara la perdida en esas posiciones durante el entrenamiento.

La relevancia actual reside en su perfil de despliegue: 80,9 MB de pesos, RTF de 0,296 en un solo hilo de CPU y un pico de RSS de 465,58 MB, lo que lo hace viable en entornos offline y con hardware muy limitado. Con 0 descargas y 0 likes en el momento de la consulta, es un checkpoint reciente y de nicho, pero con metricas reproducibles y un pipeline de evaluacion documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), convertido a CTranslate2 |
| Parametros totales | no disponible (derivado de whisper-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper base, 30 s) |
| Tipos de cuantizacion | INT8 (CTranslate2); checkpoint fp32 en `merged_hf/` |
| Idiomas soportados | fongbe (`fon`), decodificado con token de idioma `fr` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (CTranslate2, INT8) y checkpoint HF fp32 |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder con atencion estandar. El ajuste fino es completo (todos los pesos, no encoder congelado) sobre el corpus `JaimeMaLangue/JML-fon-speech-v1`, que contiene 93.488 enunciados de entrenamiento (196,5 h, 685 hablantes) con ortografia tonal validada (`á à ǎ â ā`, `ɖ ɛ ɔ`). El conjunto de validacion es disjunto por hablante: 3.019 enunciados, 6,13 h y 28 hablantes que nunca aparecen en entrenamiento.

El entrenamiento se realizo en varias fases: primero un epoch completo sobre 128 h, seguido de tres epochs adicionales sobre las 196 h completas. Se usa un prefijo fijo `<|startoftranscript|><|fr|><|transcribe|><|notimestamps|>` con la perdida enmascarada en esas cuatro posiciones. Las ablaciones documentadas muestran que el ajuste fino completo supera a LoRA en este escenario (WER 0,5057 frente a 0,5096 con LoRA r=32 y 2 epochs), y que el modelo sigue teniendo dificultades con las marcas tonales: el WER sin tonos es 0,4055 frente al WER tonal de 0,5057.

## Capacidades

- Reconocimiento automatico del habla en fongbe con preservacion de la ortografia tonal.
- Transcripcion offline en CPU con un solo hilo y cuantizacion INT8.
- Manejo de prestamos franceses e ingleses en el texto fongbe gracias al token de idioma `fr`.
- Decodificacion greedy (beam 1) sin timestamps, optimizada para latencia y frugalidad.
- Generacion de texto plano por utterance; no se documentan capacidades de diarizacion ni puntuacion avanzada.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de proposito general).
- No se documentan capacidades de vision, audio mas alla de ASR ni modo de pensamiento.

## Casos de uso

- Transcripcion offline en zonas rurales de Benin: el modelo cabe en 80,9 MB y funciona con `HF_HUB_OFFLINE=1` y `local_files_only=True`, por lo que puede desplegarse en dispositivos sin conectividad para digitalizar grabaciones de campo.
- Procesamiento por lotes en servidores modestos: con RTF de 0,296 en un hilo de CPU y un pico de RSS de 465,58 MB, se pueden transcribir horas de audio en paralelo con varios procesos sin necesidad de GPU.
- Investigacion linguistica sobre lenguas tonales: la preservacion de marcas tonales permite construir corpus anotados y estudiar la ortografia fongbe a partir de grabaciones, usando el checkpoint fp32 de `merged_hf/` para reentrenamiento.
- Participacion en competiciones de ASR de bajos recursos: el pipeline incluye `predict_zindi.py` y `fongbe_text.py` con el silabificador y las metricas del concurso Zindi, lo que facilita la reproduccion y el envio de resultados.
- Educacion y preservacion cultural: transcripcion de material oral (cuentos, tradiciones) para su publicacion en texto con tonos, en entornos con hardware limitado.
- Integracion en pipelines de subtitulado ligero: la decodificacion sin timestamps y con `max_new_tokens=160` permite generar transcripciones por utterance de forma rapida en un solo hilo, adecuada para prototipos y herramientas internas.

## Benchmarks y rendimiento

Resultados medidos sobre el split de validacion disjunto por hablante (3.019 enunciados, 6,13 h, 28 hablantes), decodificados con el modelo INT8 CT2 en 1 hilo de CPU, greedy, sin timestamps, `language="fr"`, `max_new_tokens=160`.

| Metrica | Este modelo | `openai/whisper-small` zero-shot | `finanfa-tech/finanfa-fon-asr-v6` |
|---|---|---|---|
| WER tonal (con marcas) | 0,5057 | 1,2872 | 0,1750 (n=250) |
| CER tonal | 0,2352 | 1,0788 | 0,0713 |
| WER sin tonos | 0,4055 | 1,2833 | 0,1285 |
| CER sin tonos | 0,1949 | 1,0611 | 0,0540 |
| WER silabico ponderado Zindi | 0,3714 | 1,3355 | 0,1166 |
| Enunciados evaluados | 300 | 300 | 250 |

Ablaciones (mismo split y ajustes de decodificacion):

| Ejecucion | WER | RTF | Pesos | Nota |
|---|---|---|---|---|
| `openai/whisper-small` zero-shot | 1,2872 | n/a | — | sin ajuste fino |
| whisper-small, LoRA r=32, 1 epoch sobre 196 h | 0,5373 | 0,798 | 251 MB | infraentrenado |
| whisper-base, LoRA r=32, 2 epochs sobre 196 h | 0,5096 | 0,299 | 81 MB | cuello de botella de LoRA |
| whisper-base, FT completo, 1 epoch sobre 128 h | 0,5115 | 0,278 | 81 MB | continuado despues |
| whisper-base, FT completo, +3 epochs sobre 196 h (publicado) | 0,5057 | 0,296 | 80,9 MB | este repositorio |

Puertas de frugalidad Zindi:

| Puerta | Limite | Este modelo | Medicion |
|---|---|---|---|
| Pesos en disco | ≤ 1.000 MB | 80,9 MB | `du` del directorio `ct2_int8/` |
| RTF (1 hilo, offline) | ≤ 1,0 | 0,296 | `predict_zindi.py --backend ct2 --threads 1` sobre 1.896,5 s de audio |
| Pico de RSS | ≤ 2.048 MB | 465,58 MB | proceso nuevo en disco local, 60 enunciados / 696,0 s |
| Offline | requerido | si | `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `local_files_only=True` |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado (CPU); el modelo INT8 ocupa 80,9 MB en disco y un pico de RSS de 465,58 MB.
- GPU recomendadas: no se documentan; el modelo esta optimizado para CPU con CTranslate2. Cualquier GPU con soporte CUDA para CTranslate2 podria ejecutarlo, pero no hay datos publicados.
- Cabe en GPU de consumo: si, por tamano (80,9 MB de pesos), aunque el modo de referencia es CPU de un solo hilo.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (`WhisperModel("ct2_int8", device="cpu", compute_type="int8", cpu_threads=1)`), CLI `predict_zindi.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,296 en un hilo de CPU (aproximadamente 3,4 veces mas rapido que tiempo real); pico de RSS de 465,58 MB; 60 enunciados / 696,0 s procesados en la medicion de memoria.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | WER tonal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fongbe Tonal Whisper INT8 (este) | whisper-base, 80,9 MB INT8 | ventana de audio de 30 s (Whisper base) | 0,5057 | Apache 2.0 | Hugging Face, CTranslate2 |
| `finanfa-tech/finanfa-fon-asr-v6` | whisper-small, 248 MB | ventana de audio de 30 s (Whisper small) | 0,1750 (n=250) | CC-BY-SA-4.0 | Hugging Face |
| `openai/whisper-small` zero-shot | whisper-small, ~967 MB fp32 | ventana de audio de 30 s | 1,2872 | Apache 2.0 | Hugging Face |
| `openai/whisper-base` original | whisper-base, ~290 MB fp32 | ventana de audio de 30 s | no disponible en este split | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Precision limitada en tonos: el WER tonal (0,5057) es notablemente peor que el WER sin tonos (0,4055), lo que indica que las marcas tonales siguen siendo el principal punto debil.
- Calidad inferior al baseline publico: `finanfa-tech/finanfa-fon-asr-v6` obtiene 0,1750 de WER tonal en el mismo split, aunque con 3 veces mas pesos (248 MB frente a 80,9 MB) y mayor RTF (0,813 frente a 0,296).
- Dependencia del token de idioma `fr`: no existe token `fon` en Whisper; decodificar con otro idioma o con `task` distinto puede degradar los resultados.
- Idiomas: solo se documenta fongbe; no hay evidencia de buen rendimiento en otras lenguas.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir texto no presente en el audio, especialmente en segmentos ruidosos o silencios; la decodificacion greedy y `condition_on_previous_text=False` reducen el arrastre de errores.
- Licencia Apache 2.0: permite uso comercial, pero el corpus de entrenamiento es CC-BY-4.0 y el baseline comparado es CC-BY-SA-4.0; conviene revisar las obligaciones de atribucion del dataset.
- Despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el camino soportado es CTranslate2 con `faster-whisper`.
- Nota sobre medicion de memoria: el pico de RSS reportado dentro de contenedores Modal puede heredar valores del supervisor (~5,7 GB); la cifra de 465,58 MB se obtuvo en un proceso nuevo en host local.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/fongbe-tonal-whisper-int8
- Dataset de entrenamiento: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- Modelo base: https://huggingface.co/openai/whisper-base
- Baseline publico comparado: https://huggingface.co/finanfa-tech/finanfa-fon-asr-v6
- Paper referenciado en los tags (arXiv:2612.00019): https://arxiv.org/abs/2612.00019

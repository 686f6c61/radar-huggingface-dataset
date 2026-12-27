# bnosac/audio.tstt

## Resumen

`bnosac/audio.tstt` es un repositorio de modelos de reconocimiento automático del habla (ASR) empaquetados en el formato `.tstt` del motor C99 `tstt` de SPE Labs, con pesos cuantizados a int8. Lo mantiene el usuario `bnosac` y su propósito es servir de backend de modelos para el paquete de R `audio.tstt`, que expone una API de transcripción y traducción de voz a texto.

El repositorio no contiene un modelo propio, sino una colección de diez checkpoints convertidos o copiados de terceros: dos de NVIDIA NeMo (Conformer CTC y Parakeet TDT-CTC de 110M), uno de Cohere Labs (`cohere-transcribe-2.0-nano`, multilingüe, 14 idiomas) y siete de OpenAI Whisper (de `tiny` a `large-v3` y `large-v3-turbo`). Los ficheros pesan entre 14 MB y 1,6 GB, y el repositorio completo ocupa 4,1 GB.

Es relevante ahora porque permite ejecutar ASR de calidad razonable en entornos ligeros y sin GPU dedicada: los pesos int8 reducen entre cuatro y ocho veces el tamaño respecto a los checkpoints originales en float16, y el motor `tstt` está escrito en C99, lo que facilita su integración en R, aplicaciones embebidas o pipelines sin dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) y modelos NeMo Conformer/CTC y TDT-CTC; Cohere nano con arquitectura no especificada en la model card |
| Parametros totales | No disponible de forma agregada; por variante: Whisper tiny ~39M, base ~74M, small ~244M, medium ~769M, large-v3 ~1550M, large-v3-turbo ~809M; Parakeet TDT-CTC 110M; Conformer CTC small no disponible |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible (ventana de audio de entrada no especificada; en Whisper la arquitectura trabaja con segmentos de 30 s) |
| Tipos de cuantizacion | int8 por canal de salida (`--quant q8 --rowsums`) |
| Idiomas soportados | Whisper: 99-100; Cohere nano: 14; NeMo: inglés |
| Licencia | Mixta: CC-BY-4.0 (NeMo), Apache-2.0 (Cohere y Whisper salvo turbo), MIT (`whisper-large-v3-turbo`); el repo declara `cc-by-4.0-and-apache-2.0-and-mit` |
| Formato de pesos | `.tstt` (formato del motor C99 tstt v0.4.0); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Cada fichero corresponde a un checkpoint preentrenado ajeno que ha sido convertido, no entrenado de nuevo. Los modelos de NVIDIA NeMo son copias sin modificar de la release v0.4.0 de `tstt`: un Conformer CTC pequeño en inglés (14 MB tras cuantizar) y un Parakeet TDT-CTC de 110M parámetros en inglés (117 MB). El modelo de Cohere Labs es `cohere-transcribe-2.0-nano`, multilingüe en 14 idiomas y 446 MB en int8.

Los siete modelos Whisper se convirtieron con `tools/convert_whisper.py` de tstt v0.4.0 usando `--quant q8 --rowsums`. La conversión cambia el formato de fichero, pliega ciertos factores constantes en los pesos y cuantiza las matrices de pesos a int8 por canal de salida. No hubo reentrenamiento ni fine-tuning. La model card indica explícitamente que la precisión de los ficheros Whisper convertidos no se ha medido en ningún benchmark.

## Capacidades

- Transcripción de voz a texto en audio de una pista, con salida de texto plano.
- Traducción de voz a inglés en los modelos Whisper multilingües (`type = "translate"` en la API de R), salvo en `whisper-tiny.en` y `whisper-large-v3-turbo`, que no fueron entrenados para traducir.
- Reconocimiento multilingüe: 99-100 idiomas en Whisper, 14 en Cohere nano, inglés en los dos modelos NeMo.
- Selección de idioma de entrada (`language = "nl"`, por ejemplo) para guiar la decodificación.
- Control del número de hilos de CPU (`threads = 4`) para ajustar el paralelismo.
- Integración nativa en R mediante el paquete `audio.tstt` (`tstt()`, `predict()`).
- Ejecución en CPU sin dependencias de Python ni de frameworks de deep learning en tiempo de inferencia, gracias al motor C99.
- No dispone de soporte de tool calling, agentes, visión, razonamiento multicanal ni modo thinking.

## Casos de uso

- Transcripción de reuniones y entrevistas en archivos WAV: usar `whisper-small` o `whisper-medium` con `language` es-ES para generar actas en un pipeline de R sin salir de CPU; el contexto de 99 idiomas evita dependencias de servicios en la nube.
- Subtitulado de vídeo en batch: `whisper-large-v3-turbo` (823 MB, MIT) ofrece un equilibrio de tamaño y calidad para transcribir largos volúmenes de audio en un servidor sin GPU; el tamaño reducido respecto a `large-v3` (1,6 GB) abarata el almacenamiento.
- Dictado y accesibilidad en aplicaciones de escritorio: `whisper-tiny.q8.tstt` (41 MB) y `whisper-base.q8.tstt` (77 MB) caben en un binario C99 y permiten transcripción en tiempo real en equipos modestos.
- Traducción de audio a inglés para equipos de investigación: `whisper-small` o `whisper-medium` con `type = "translate"` traducen muestras de idiomas como neerlandés o francés directamente a texto en inglés sin un modelo de traducción adicional.
- Pipeline de análisis de datos en R: integrar la salida de `predict()` con tidyverse o modelos de texto en R para clasificar llamadas de atención al cliente, sin escribir código Python ni gestionar servidores de inferencia.
- Verificación y anonimización de contenido audiovisual: transcribir grabaciones de compliance con `cohere_nano` (14 idiomas, 446 MB, Apache-2.0) para revisar menciones sensibles antes de su publicación o archivado.
- Investigación en ASR comparativa: los diez checkpoints permiten evaluar el efecto de la cuantización int8 frente a los originales float16 usando el mismo runtime `tstt` y el mismo código de R.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card señala explícitamente que la precisión de los ficheros Whisper convertidos no se ha medido sobre ningún benchmark.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (int8, ~1 byte por parámetro más overhead):
  - `nemo/tiny.q8.tstt`: ~14 MB.
  - `whisper-tiny.q8.tstt`: ~41 MB.
  - `nemo/accurate.q8.tstt`: ~117 MB.
  - `whisper-base.q8.tstt`: ~77 MB.
  - `whisper-small.q8.tstt`: ~250 MB.
  - `cohere_nano.q8.tstt`: ~446 MB.
  - `whisper-medium.q8.tstt`: ~777 MB.
  - `whisper-large-v3-turbo.q8.tstt`: ~823 MB.
  - `whisper-large-v3.q8.tstt`: ~1,6 GB.
- Todas las variantes caben en una CPU moderna de portátil con 4-8 GB de RAM libre; las más grandes recomiendan al menos 2-4 GB de RAM adicional para buffers de audio y decodificación.
- GPU: el motor es C99 y no requiere GPU; las variantes pequeñas pueden ejecutarse en cualquier CPU. GPUs como RTX 4090, A100 o H100 no son necesarias, aunque el runtime podría beneficiarse de vectorización en CPU.
- Opciones de despliegue: paquete `audio.tstt` de R (principal), motor C99 `tstt` v0.4.0 o superior en cualquier lenguaje que se integre con C; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque el formato `.tstt` no es GGUF.
- Latencia y throughput: no disponibles; dependen del número de hilos configurado (`threads`) y del modelo elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Comentario |
|---|---|---|---|---|---|---|
| `bnosac/audio.tstt` (paquete completo) | 39M - 1,55G segun variante | 14 - 100 | No disponible | Mixta (CC-BY-4.0, Apache-2.0, MIT) | `.tstt` int8 | Motor C99, sin Python, enfocado en R |
| `openai/whisper-large-v3` (original) | ~1,55G | 100 | 30 s de audio por ventana | MIT | safetensors / PyTorch | Referencia oficial float16, requiere Python |
| `nvidia/parakeet-tdt_ctc-110m` (original) | 110M | Inglés | No disponible | CC-BY-4.0 | NeMo `.nemo` | Solo inglés, requiere NeMo |
| `CohereLabs/cohere-transcribe-2.0-nano` (original) | No disponible | 14 | No disponible | Apache-2.0 | Original | Multilingüe, sin cuantización int8 |

## Limitaciones y advertencias

- La cuantización int8 y el plegado de constantes en los pesos pueden degradar la precisión de transcripción; no se ha publicado evaluación de este efecto.
- Los modelos NeMo (`tiny.q8.tstt` y `accurate.q8.tstt`) solo soportan inglés.
- `whisper-tiny.en` solo transcribe inglés y no traduce.
- `whisper-large-v3-turbo` no fue entrenado para traducir; usar `whisper-large-v3` u otros para esa tarea.
- Los ficheros son compatibles únicamente con `tstt` v0.4.0 o superior; versiones anteriores del motor no los leen.
- No es un repositorio oficial de NVIDIA, Cohere ni OpenAI; los respectivos propietarios no los respaldan.
- Cada fichero hereda la licencia del checkpoint original; verificar antes de uso comercial (CC-BY-4.0 requiere atribución, MIT y Apache-2.0 permiten uso comercial con condiciones).
- Riesgo de alucinación típico de los modelos Whisper en audio con mucho ruido, música o silencios prolongados; conviene validar las transcripciones en producción.
- No hay resultados de benchmark publicados, por lo que la calidad relativa frente a los modelos originales en float16 no está cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bnosac/audio.tstt
- Motor tstt (C99): https://github.com/spelabs-ai/tstt
- Release v0.4.0 de tstt: https://github.com/spelabs-ai/tstt/releases/tag/v0.4.0
- Paquete R `audio.tstt`: https://github.com/bnosac/audio.tstt
- `nvidia/stt_en_conformer_ctc_small`: https://huggingface.co/nvidia/stt_en_conformer_ctc_small
- `nvidia/parakeet-tdt_ctc-110m`: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- `CohereLabs/cohere-transcribe-2.0-nano`: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- `openai/whisper-tiny`: https://huggingface.co/openai/whisper-tiny
- `openai/whisper-tiny.en`: https://huggingface.co/openai/whisper-tiny.en
- `openai/whisper-base`: https://huggingface.co/openai/whisper-base
- `openai/whisper-small`: https://huggingface.co/openai/whisper-small
- `openai/whisper-medium`: https://huggingface.co/openai/whisper-medium
- `openai/whisper-large-v3`: https://huggingface.co/openai/whisper-large-v3
- `openai/whisper-large-v3-turbo`: https://huggingface.co/openai/whisper-large-v3-turbo

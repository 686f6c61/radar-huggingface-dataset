# mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit

## Resumen

`cohere-transcribe-2.0-nano-az-mlx-8bit` es una cuantización en 8 bits del modelo de reconocimiento automático del habla (ASR) `mammadsh/cohere-transcribe-2.0-nano-az` (v2), derivado a su vez de `CohereLabs/cohere-transcribe-2.0-nano`. Lo publica el usuario `mammadsh` en Hugging Face y está orientado específicamente al azerbaiyano (`az`). Su propósito es ofrecer transcripción de voz local y rápida en Macs con Apple Silicon (M1/M2/M3/M4) mediante la librería `mlx-audio`, sin depender de servicios en la nube.

El modelo base emplea una arquitectura FastConformer con 456 millones de parámetros y se distribuye aquí en formato MLX cuantizado a 8 bits, con un peso en disco de aproximadamente 539 MB (el repositorio completo ocupa 1,1 GB). Según el autor, la cuantización no introduce degradación apreciable: el modelo 8-bit obtiene 12,10 % WER y 3,51 % CER en `FLEURS-az dev`, frente a 14,20 % / 4,20 % de la versión v1 en el mismo formato.

Su relevancia actual radica en que cubre un idioma con pocos recursos (azerbaiyano) con una licencia Apache 2.0 permisiva, un tamaño muy reducido para inferencia local y una velocidad declarada de aproximadamente 80× tiempo real en Apple Silicon, lo que lo hace viable para aplicaciones de transcripción en tiempo real sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (tag `cohere_asr_v2`), modelo base `CohereLabs/cohere-transcribe-2.0-nano` |
| Parametros totales | 456 M (según tabla de benchmarks del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX, `--q-bits 8`); el modelo base ofrece además BF16 y builds ONNX `q4` y `q4f16` |
| Idiomas soportados | Azerbaiyano (`az`); entrenado con 65 % `<|az|>` y 35 % `<|unklang|>` (auto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX cuantizado 8-bit) |

## Arquitectura y entrenamiento

El modelo es una adaptación al azerbaiyano del ASR `CohereLabs/cohere-transcribe-2.0-nano`, que utiliza una arquitectura FastConformer (familia de modelos convolucionales-aumentados tipo Conformer para reconocimiento de voz). El autor indica que el modelo base tiene 456 M de parámetros y que la variante aquí publicada es una conversión a MLX con cuantización de 8 bits realizada mediante `mlx_audio.convert --quantize --q-bits 8`.

El ajuste al azerbaiyano (versión v2) se entrenó con una mezcla de etiquetas de idioma: 65 % `<|az|>` explícito y 35 % `<|unklang|>` (modo automático), de modo que `language="auto"` obtiene una precisión prácticamente idéntica a `language="az"`. Los conjuntos de datos declarados en la model card incluyen `LocalDoc/azerbaijani_asr`, `disco-eth/WorldSpeech`, `asmarhajizada/azerbaijani-audiobooks`, `LocalDoc/fleurs-azerbaijani-asr`, `espnet/yodas2`, `fsicoli/common_voice_22_0` y varios datasets de TTS en azerbaiyano de `Vaqif0000` y `ughurabbasov`. No se especifican en la información disponible el número total de tokens de audio, la composición exacta de horas por fuente ni si se aplicó RLHF o DPO. El modelo base procede además de `ekremcet/cohere-transcribe-2.0-nano-tr`, según la lista de `base_model`.

## Capacidades

- Reconocimiento automático del habla (ASR) en azerbaiyano, con salida de texto transcrito.
- Soporte de dos modos de transcripción: `clean` (texto limpio, sin puntuación literal) y `verbatim` (transcripción literal).
- Decodificación greedy y beam search (beam=4 evaluado).
- Modo de idioma automático (`language="auto"`) además de la selección explícita `az`.
- Inferencia local en Apple Silicon mediante `mlx-audio` (requiere `mlx-audio>=0.6.12`).
- No se declaran capacidades de visión, audio generativo, tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de transcripción de voz a texto.

## Casos de uso

- Transcripción de reuniones y entrevistas en azerbaiyano en local: el modelo procesa audio a ~80× tiempo real en Apple Silicon, por lo que una hora de audio se transcribe en menos de un minuto en un Mac con chip M.
- Subtitulado y generación de actas para medios de comunicación azerbaiyanos: con 11,34 % WER en emisiones de radiodifusión (`WorldSpeech-dev`), es adecuado para borradores automáticos que luego revisa un editor.
- Digitalización de audiolibros y archivos orales en azerbaiyano: los datasets de entrenamiento incluyen audiolibros (`asmarhajizada/azerbaijani-audiobooks`), lo que favorece este dominio.
- Aplicaciones de accesibilidad y dictado por voz en escritorio: al ocupar ~539 MB en disco y cargar en ~0,20 s, puede integrarse en apps nativas de macOS sin servidor.
- Procesamiento por lotes de corpus de investigación: el alto rendimiento (42,3 minutos de audio FLEURS-az en 31,5 s) permite transcribir grandes volúmenes de grabaciones para estudios lingüísticos.
- Integración en pipelines de atención al cliente con grabaciones en azerbaiyano: transcripción local para cumplir requisitos de privacidad, sin enviar audio a terceros.
- Prototipado de asistentes de voz bilingües (azerí-español/inglés): el modelo cubre la etapa ASR y puede combinarse con un LLM para la respuesta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con normalización Unicode NFC, minúsculas específicas del azerbaiyano (`İ→i`, `I→ı`), puntuación eliminada y `max_new_tokens=512`:

| Modelo | Params | Decoding | FLEURS-az test WER / CER | WorldSpeech-dev WER / CER | Velocidad |
|---|---:|---|---:|---:|---:|
| `cohere-transcribe-2.0-nano-az` v2 (BF16) | 456 M | Beam=4 (`az`/`clean`) | 12,68 % / 3,84 % | 11,02 % / 5,12 % | 60–65× RT (A100) |
| `cohere-transcribe-2.0-nano-az` v2 (BF16) | 456 M | Greedy (`az`/`clean`) | 13,21 % / 4,07 % | 11,34 % / 5,26 % | 158–178× RT (A100) |
| `cohere-transcribe-2.0-nano-az` v2 (BF16) | 456 M | Greedy (`auto`/`clean`) | 13,24 % / 4,09 % | — | 156,6× RT (A100) |
| `cohere-transcribe-2.0-nano-az` v1 (BF16) | 456 M | Greedy (`az`/`clean`) | 14,71 % / 4,56 % | 12,00 % / 5,50 % | 142–184× RT (A100) |
| `hasan0v/whisper-turbo-az-ct2` (baseline) | 809 M | Beam=5 (`az`) | 10,45 % / 2,80 % | 14,72 % / 6,56 % | 27–30× RT (A100) |

Verificación local en Apple Silicon con la build MLX 8-bit (`FLEURS-dev[0:200]`, `language="auto"`, greedy):

| Build | Tamano | WER | CER | Velocidad Apple Silicon |
|---|---:|---:|---:|---:|
| v1 MLX 8-bit | 539 MB | 14,20 % | 4,20 % | 77,3× RT |
| v2 MLX 8-bit | 539 MB | 12,10 % | 3,51 % | 80,4× RT |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 539 MB de pesos en 8 bits; con overhead de runtime, menos de 1 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) mediante MLX; el modelo base BF16 se evaluó en NVIDIA A100.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; en NVIDIA consumer sería necesario usar el modelo base BF16 o convertirlo a otro formato, ya que esta build es específica de MLX.
- Opciones de despliegue: `mlx-audio>=0.6.12` (vía `mlx_audio.stt.load`); el modelo base BF16 puede servirse con PyTorch/Transformers; existe además una build ONNX para navegador (WebGPU/WASM) en `mammadsh/cohere-transcribe-2.0-nano-az-ONNX`.
- Latencia y throughput declarados: carga en ~0,20 s y ~80× tiempo real en Apple Silicon; 42,3 minutos de audio FLEURS-az transcritos en 31,5 s; en A100, 156–178× RT en greedy y 60–65× RT en beam=4.

## Comparativa con modelos similares

| Modelo | Params | Contexto | FLEURS-az test WER | WorldSpeech-dev WER | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `cohere-transcribe-2.0-nano-az-mlx-8bit` (este) | 456 M | No disponible | 12,10 % (dev, 8-bit) / 13,21 % (test, BF16 greedy) | 11,34 % (greedy) | Apache 2.0 | Hugging Face, MLX |
| `cohere-transcribe-2.0-nano-az` v2 BF16 | 456 M | No disponible | 12,68 % (beam=4) / 13,21 % (greedy) | 11,02 % (beam=4) | Apache 2.0 | Hugging Face, PyTorch/Transformers |
| `hasan0v/whisper-turbo-az-ct2` | 809 M | No disponible | 10,45 % (beam=5) | 14,72 % (beam=5) | No disponible | Hugging Face |
| `cohere-transcribe-2.0-nano-az` v1 BF16 | 456 M | No disponible | 14,71 % (greedy) | 12,00 % (greedy) | Apache 2.0 | Hugging Face |

El modelo de Whisper supera a este en `FLEURS-az test` (10,45 % frente a 12,68 % WER), pero queda por detrás en emisiones de radiodifusión (`WorldSpeech-dev`: 14,72 % frente a 11,02 %) y es notablemente más lento (27–30× RT frente a 60–65× RT en A100).

## Limitaciones y advertencias

- Solo soporta azerbaiyano; no está entrenado para otros idiomas y no debe usarse como ASR multilingüe.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados o vocabulario técnico fuera del dominio de entrenamiento; el WER ronda el 11–13 % en los conjuntos evaluados.
- La build MLX 8-bit está pensada exclusivamente para Apple Silicon; no funciona en GPU NVIDIA ni en CPU x86 sin reconvertir el modelo.
- `mlx-audio 0.6.x` restringe el parámetro `language` a los 14 idiomas originales de Cohere más `"auto"`; para azerbaiyano hay que usar `language="auto"`, que según el autor iguala la precisión de `language="az"`.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de usarlos en decisiones de producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales que deben revisarse.
- No se dispone de información sobre longitud de contexto, sesgos específicos ni comportamiento en audio de larga duración más allá de los datos aportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Modelo base BF16: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Modelo original de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Build ONNX para navegador: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
- Librería `mlx-audio`: https://github.com/Blaizzy/mlx-audio
- Baseline Whisper azerbaiyano: https://huggingface.co/hasan0v/whisper-turbo-az-ct2
- Dataset FLEURS azerbaiyano: https://huggingface.co/datasets/LocalDoc/fleurs-azerbaijani-asr

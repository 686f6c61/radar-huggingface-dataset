# mammadsh/cohere-transcribe-2.0-az-ONNX

## Resumen

`mammadsh/cohere-transcribe-2.0-az-ONNX` es la exportación a ONNX en cuantización de 4 bits del modelo de reconocimiento automático del habla (ASR) `mammadsh/cohere-transcribe-2.0-az`, un ajuste fino para azerbaiyano del modelo base `CohereLabs/cohere-transcribe-2.0` de Cohere Labs. Resuelve la transcripción de audio en azerbaiyano (`az`) con una arquitectura encoder-decoder de tipo Cohere ASR v2 y 2,15 mil millones de parámetros totales.

La relevancia de esta variante concreta es su empaquetado: se distribuye en formato ONNX con cuantización simétrica de 4 bits (`MatMulNBits`, `block_size=32`) en dos variantes, `q4f16` (1,66 GB, pensada para WebGPU en navegador de escritorio) y `q4` (2,29 GB, para ONNX Runtime nativo en CPU o CUDA). El decoder se ha fusionado en 8 capas y se ha eliminado cualquier nodo `If`, lo que permite ejecutar el modelo en `transformers.js` y en entornos de inferencia ligeros sin depender de PyTorch.

El modelo está publicado bajo licencia Apache 2.0, con 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (`cohere_asr_v2`), encoder-decoder; decoder fusionado en 8 capas, sin nodos `If` |
| Parametros totales | 2,15B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (`q4f16` y `q4`; `MatMulNBits` simetrico, `block_size=32`) |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`q4f16`: encoder 1.539 MB + decoder 119 MB = 1,66 GB; `q4`: encoder 2.124 MB + decoder 162 MB = 2,29 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino para azerbaiyano del Cohere Transcribe 2.0 de Cohere Labs, con arquitectura encoder-decoder de tipo `cohere_asr_v2` y 2,15B de parámetros. La exportación ONNX aplica cuantización simétrica de 4 bits mediante `MatMulNBits` con `block_size=32`; el decoder se ha fusionado en 8 capas y se han eliminado los nodos condicionales `If`, lo que según el autor mantiene paridad bit-exacta en 8 de 8 comprobaciones entre las variantes `q4` (con `az` y modo automático) y `q4f16`.

El ajuste fino se entrenó con un conjunto de datos en azerbaiyano que incluye, entre otros, `LocalDoc/azerbaijani_asr`, `disco-eth/WorldSpeech`, `espnet/yodas3`, `tahmaz/azerbaijani-asr-news1`, `tahmaz/azerbaijani-asr-zenfira`, `asmarhajizada/azerbaijani-audiobooks`, `LocalDoc/fleurs-azerbaijani-asr`, varios datasets TTS de `ughurabbasov` y `Vaqif0000/sara-az-tts`, `fsicoli/common_voice_22_0` y `shunyalabs/azerbaijani-speech-dataset`. No se detalla el número exacto de horas de audio ni si se empleó RLHF o DPO; esa información no está disponible en la model card. La evaluación indica el uso de decodificación beam=4 con `max_new_tokens=512`, `ConsecutiveCycleLoopGuard` y `repetition_penalty=1.08`.

## Capacidades

- Reconocimiento automático del habla en azerbaiyano (`az`) con salida de texto.
- Decodificación greedy y por beam search (beam=4) según los ajustes de evaluación declarados.
- Ejecución en navegador mediante `transformers.js` y WebGPU (`shader-f16`) en la variante `q4f16`.
- Ejecución en Node.js y Python con ONNX Runtime (CPU o CUDA) en la variante `q4`.
- Normalización de texto específica para azerbaiyano en la evaluación (Unicode NFC, `İ→i`, `I→ı`, minúsculas, eliminación de puntuación).
- Protección frente a bucles de repetición mediante `ConsecutiveCycleLoopGuard` y penalización de repetición.
- No se declaran capacidades de visión, audio a texto con timestamps, traducción, tool calling ni agentes.

## Casos de uso

- Transcripción de audio en navegador sin servidor: la variante `q4f16` (1,66 GB) cabe en el límite de 2 GB de WebGPU y permite transcribir grabaciones de azerbaiyano directamente en el cliente mediante `transformers.js`, evitando enviar audio a un backend.
- Subtitulado de contenido audiovisual en azerbaiyano: el modelo transcribe pistas de voz de vídeos o podcasts para generar subtítulos, con una tasa declarada de 44–64× tiempo real en beam=4 y 121–181× en greedy sobre la fuente BF16.
- Procesamiento por lotes de grabaciones de atención al cliente: el pipeline ONNX en CPU o CUDA con la variante `q4` (2,29 GB) permite transcribir lotes de llamadas en azerbaiyano para analítica posterior.
- Indexación y búsqueda de archivos de audio: transcripción previa de un corpus de audio en azerbaiyano para construir un índice de texto consultable.
- Integración en aplicaciones de escritorio o móviles con ONNX Runtime nativo: la variante `q4` se ejecuta sin dependencias de PyTorch en Node.js o Python, lo que simplifica el despliegue en entornos con recursos limitados.
- Evaluación comparativa de ASR en azerbaiyano: el modelo sirve como referencia reproducible sobre `FLEURS-az test` (921 clips) y `WorldSpeech-az dev` (524 clips) con las métricas WER y CER declaradas.
- Transcripción offline en entornos sin GPU: al no requerir CUDA en la variante `q4`, puede ejecutarse en CPU para volúmenes moderados de audio.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Conjunto | Metrica | Valor | Configuracion |
|---|---|---|---|
| FLEURS Azerbaijani (test, BF16 source model) | WER | 7,06 | beam=4, BF16 |
| FLEURS Azerbaijani (test, BF16 source model) | CER | 2,18 | beam=4, BF16 |

La model card incluye además una tabla comparativa con la familia completa de modelos en azerbaiyano de `mammadsh`. Los datos relevantes:

| Modelo | Parametros | Decodificacion | FLEURS-az test WER / CER | WorldSpeech-az dev WER / CER | RealWorld-360 WER / CER (loops) | Velocidad |
|---|---:|---|---:|---:|---:|---:|
| `mammadsh/cohere-transcribe-2.0-az` (Flagship, BF16) | 2,15B | `az/clean`, beam=4 | 7,06% / 2,18% | 8,60% / 3,92% | 16,32% / 7,12% (0) | 44–64× RT |
| `mammadsh/cohere-transcribe-2.0-az` (Flagship, BF16) | 2,15B | `az/clean`, greedy | 7,17% / 2,22% | 8,55% / 3,79% | 16,32% / 7,07% (0) | 121–181× RT |
| `mammadsh/cohere-transcribe-2.0-az-mlx-8bit` (M2 Max) | 2,15B | `az/clean`, greedy | — | — | 16,27% / 7,00% (0) | 20,1× RT (M2 Max) |
| `mammadsh/cohere-transcribe-2.0-az-mlx-4bit` (M2 Max) | 2,15B | `az/clean`, greedy | — | — | 16,52% / 7,20% (0) | 21,3× RT (M2 Max) |
| `mammadsh/cohere-transcribe-2.0-nano-az` (v5 KD, BF16) | 456M | `az/clean`, beam=4 | 10,87% / 3,21% | 10,75% / 4,89% | 18,76% / 8,71% (0) | 92–139× RT |
| `mammadsh/cohere-transcribe-2.0-nano-az` (v5 KD, BF16) | 456M | `az/clean`, greedy | 11,37% / 3,39% | 10,96% / 4,93% | 19,14% / 8,91% (0) | 193–333× RT |

La model card no publica cifras específicas de WER o CER para la variante ONNX `q4f16` ni `q4`; solo afirma paridad bit-exacta en 8 de 8 comprobaciones respecto a la fuente BF16. Los benchmarks de la tabla anterior corresponden al modelo fuente BF16 y a las variantes MLX, no al ONNX cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,66 GB (`q4f16`) y 2,29 GB (`q4`) solo de pesos; el consumo total dependerá del marco de ejecución y del audio de entrada.
- GPU recomendadas: el autor no especifica GPU concretas. Para la ruta WebGPU se requiere un navegador con `shader-f16`; para la ruta nativa `q4`, ONNX Runtime con CPU o CUDA.
- Cabe en GPU de consumo: sí, por tamaño de pesos; la model card no detalla pruebas en modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: `transformers.js` con WebGPU, Node.js con ONNX Runtime, Python con ONNX Runtime (CPU o CUDA). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este formato.
- Latencia y throughput: la model card no publica cifras para la variante ONNX. Como referencia, el modelo fuente BF16 logra 44–64× tiempo real en beam=4 y 121–181× en greedy, y las variantes MLX 8-bit y 4-bit alcanzan 20,1× y 21,3× tiempo real en M2 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Idiomas | Licencia | Benchmarks declarados (FLEURS-az test WER) |
|---|---:|---|---:|---|---|---:|
| `mammadsh/cohere-transcribe-2.0-az-ONNX` (este) | 2,15B | ONNX 4-bit | 1,66 GB / 2,29 GB | `az` | Apache 2.0 | no disponible para la variante ONNX; fuente BF16: 7,06% |
| `mammadsh/cohere-transcribe-2.0-az` | 2,15B | PyTorch BF16 | 4,1 GiB | `az` | Apache 2.0 | 7,06% (WER), 2,18% (CER) |
| `mammadsh/cohere-transcribe-2.0-nano-az` | 456M | PyTorch BF16 | 932 MiB | `az` | Apache 2.0 | 10,87% (WER), 3,21% (CER) |
| `mammadsh/cohere-transcribe-2.0-nano-az-ONNX` | 456M | ONNX `q4f16`/`q4` | 399 MB / 544 MB | `az` | Apache 2.0 | no disponible |

No se dispone de datos en la información proporcionada sobre otros modelos ASR en azerbaiyano externos a la familia `mammadsh`.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el rendimiento puede variar según el dominio del audio (noticias, audiolibros, TTS, voz general) y la calidad de la grabación.
- Riesgo de alucinación: el autor incluye `ConsecutiveCycleLoopGuard` y `repetition_penalty=1.08` en la evaluación, lo que indica que el modelo puede entrar en bucles de repetición en pasajes difíciles; sin esas salvaguardas el riesgo aumenta.
- Ámbito de idioma: solo está ajustado para azerbaiyano (`az`); no se declaran capacidades multilingües.
- Restricción de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene conservar el aviso de licencia y el de cambios en la redistribución de las variantes cuantizadas.
- Caveats de producción: la cuantización de 4 bits puede degradar el rendimiento frente al modelo BF16 en audio con ruido o acentos difíciles, y la model card no publica métricas WER/CER de las variantes `q4f16` o `q4` que lo cuantifiquen.
- El repositorio concreto `cohere-transcribe-2.0-az-ONNX` registra 0 descargas y 0 likes, por lo que no existe evidencia pública de uso en producción.
- No se especifican longitudes máximas de audio, política de marcas de tiempo ni detección de hablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-ONNX
- Modelo fuente en azerbaiyano (BF16): https://huggingface.co/mammadsh/cohere-transcribe-2.0-az
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante MLX 8-bit: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-mlx-8bit
- Variante MLX 4-bit: https://huggingface.co/mammadsh/cohere-transcribe-2.0-az-mlx-4bit
- Versión nano en PyTorch BF16: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Versión nano MLX 8-bit: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Versión nano ONNX: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX

# charcot-ai/marimba-quant-awq

## Resumen

Marimba-quant-awq es un repositorio de pesos cuantizados del codificador de audio (audio encoder) del modelo Marimba, desarrollado por Charcot AI. Contiene los 109 pesos `nn.Linear` del codificador cuantizados mediante AWQ (activation-aware weight quantization) en esquemas de 8, 6, 5 y 4 bits, con distintas granularidades de grupo (32 y 128) y variantes simétricas y asimétricas. El codificador subyacente procede de Qwen/Qwen3-ASR-0.6B y actúa como extractor de características para tareas de audio y habla.

La relevancia de este repositorio es que permite reducir el almacenamiento de los pesos del codificador de 369,3 MB en bf16 a entre 106,0 MB (4 bits) y 196,3 MB (8 bits), manteniendo métricas de evaluación prácticamente idénticas a la referencia fp32 en tareas como detección de actividad de voz, cambio de hablante y recuento de hablantes. Es importante señalar que se trata de formatos de almacenamiento: al cargar, los enteros se convierten de nuevo a coma flotante y el codificador ejecuta el forward estándar en bf16, por lo que la latencia y el uso de memoria en GPU coinciden con los del codificador sin cuantizar.

El modelo está orientado a un pipeline de `feature-extraction` sobre audio, con licencia Apache-2.0 y pesos derivados de un modelo base también Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio (audio encoder) de Qwen/Qwen3-ASR-0.6B, con 109 capas `nn.Linear` cuantizadas por AWQ |
| Parametros totales | No disponible (el repositorio contiene solo los pesos del codificador de audio; el checkpoint base Qwen3-ASR-0.6B tiene 0,6B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventanas de audio de 8 s a 16 kHz mono en los ejemplos de uso) |
| Tipos de cuantizacion | AWQ y RTN en 8, 6, 5 y 4 bits; grupos de 32 y 128; simétrico y asimétrico; variantes `W8A16` y `W4A16` de llm-compressor; variantes mixtas con `conv_out` o capas 1-4 / 13-18 en 8 o 4 bits |
| Idiomas soportados | Inglés (`en`); la calibración usa también `es_419` y `en_us` de FLEURS train |
| Licencia | Apache-2.0 |
| Formato de pesos | `encoder.safetensors` y `awq_config.json` por variante; el repositorio completo ocupa 2,7 GB |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: cuantiza los pesos del codificador de audio de Qwen/Qwen3-ASR-0.6B que utiliza Marimba. La cuantización se aplica sobre 109 capas `nn.Linear` mediante AWQ (Lin et al., arXiv:2306.00978), con implementaciones propias en `awq_core.py` (variantes `awq_*` y `rtn_*`) y de llm-compressor 0.10.0.5 (variantes `llmc_*`). Se cubren esquemas de 8, 6, 5 y 4 bits, con grupos de 128 y 32, simétricos y asimétricos, además de configuraciones mixtas que mantienen en 8 bits `conv_out` o determinadas capas (1-4, 13-18) y otras que bajan las capas 13-18 a 4 bits.

La calibración emplea 256 ventanas públicas de 8 segundos por variante, sin solapamiento con el conjunto de evaluación, extraídas de VoxConverse dev, AMI train, Smart Turn v3.2 train y FLEURS train (`es_419`, `en_us`). No se especifican datos de entrenamiento adicionales, número de tokens ni técnicas de RLHF/DPO, ya que el proceso es exclusivamente de cuantización post-entrenamiento. Las métricas de evaluación se obtuvieron en bf16 sobre una NVIDIA RTX 4090, con AUROC para preguntas binarias y exactitud para el recuento de hablantes.

## Capacidades

- Extracción de características de audio y habla mediante el pipeline `feature-extraction`.
- Detección de actividad de voz (voice activity), con AUROC entre 0,9964 y 0,9970 en todas las variantes.
- Detección de cambio de hablante (speaker change) y evaluación de "same speaker".
- Predicción de fin de turno (turn end) y recuento de hablantes (speaker count).
- Acceso a representaciones por capa del codificador (capas 9, 12 y 18 en el ejemplo, con forma `[2, 104, 896]`).
- Procesamiento por lotes de ventanas de audio (`encode_batch`) con etiquetas de pregunta.
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión.

## Casos de uso

- Detección de actividad de voz en pipelines de transcripción: el codificador cuantizado a 8 bits mantiene un AUROC de 0,9964-0,9970, por lo que puede usarse para segmentar audio antes de alimentar un ASR sin pérdida apreciable de precisión y con un 47 % menos de almacenamiento que en bf16.
- Diarización de hablantes en grabaciones de reuniones: las variantes `awq_w8_g128_sym` (0,9932 en "same speaker", 0,9559 en "speaker change") permiten separar intervenciones con métricas casi idénticas a la referencia fp32 (0,9926 y 0,9557).
- Detección de fin de turno en asistentes conversacionales: la métrica "turn end" se mantiene entre 0,9184 y 0,9347 en todas las variantes, lo que habilita sistemas de diálogo por voz con detección de turno fiable.
- Recuento de hablantes en audio de llamadas o entrevistas: la exactitud de "speaker count" oscila entre 0,7460 y 0,7908 según la variante, suficiente para aplicaciones de análisis de conversaciones con requisitos moderados.
- Despliegue en entornos con almacenamiento limitado: la variante `awq_w4_g128` ocupa 106,1 MB frente a 369,3 MB en bf16, útil para distribuir el codificador en contenedores o dispositivos edge donde el espacio en disco es crítico.
- Investigación en representaciones de audio: el acceso a capas 9, 12 y 18 permite extraer embeddings intermedios para tareas posteriores de clasificación o clustering de audio, con la ventaja de poder elegir el compromiso tamaño/precisión según el experimento.
- Evaluación comparativa de métodos de cuantización: el repositorio incluye variantes AWQ, RTN y llm-compressor con métricas por tarea, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en codificadores de audio.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a AUROC (preguntas binarias) y exactitud (recuento de hablantes), evaluados en bf16 sobre una NVIDIA RTX 4090. La referencia fp32 en PyTorch cambia 0 decisiones; el codificador bf16 sin cuantizar cambia 10.

| Variante | Tamaño (MB) | Turn end | Same speaker | Speaker change | Speaker count | Decisiones cambiadas |
|---|---:|---:|---:|---:|---:|---:|
| fp32 referencia (PyTorch) | — | 0,9310 | 0,9926 | 0,9557 | 0,7862 | 0 |
| `awq_w8_g128` | 196,3 | 0,9307 | 0,9925 | 0,9559 | 0,7885 | 26 |
| `awq_w8_g128_sym` | 196,3 | 0,9316 | 0,9932 | 0,9559 | 0,7885 | 19 |
| `rtn_w8_g128` | 196,1 | 0,9305 | 0,9929 | 0,9554 | 0,7839 | 16 |
| `llmc_awq_w8a16` | 190,0 | 0,9297 | 0,9928 | 0,9556 | 0,7839 | 42 |
| `awq_w6_g128` | 151,2 | 0,9291 | 0,9931 | 0,9555 | 0,7805 | 68 |
| `awq_w6_g32` | 172,3 | 0,9311 | 0,9936 | 0,9550 | 0,7862 | 53 |
| `awq_w5_g128` | 128,7 | 0,9327 | 0,9926 | 0,9559 | 0,7885 | 116 |
| `awq_w5_g32` | 149,8 | 0,9236 | 0,9915 | 0,9543 | 0,7908 | 84 |
| `awq_w4_g128` | 106,1 | 0,9188 | 0,9900 | 0,9512 | 0,7678 | 221 |
| `awq_w4_g128_sym` | 106,1 | 0,9198 | 0,9891 | 0,9535 | 0,7575 | 232 |
| `awq_w4_g32` | 127,3 | 0,9346 | 0,9924 | 0,9523 | 0,7563 | 210 |
| `rtn_w4_g128` | 106,0 | 0,9249 | 0,9924 | 0,9533 | 0,7862 | 282 |
| `llmc_awq_w4a16` | 106,1 | 0,9098 | 0,9890 | 0,9506 | 0,7655 | 321 |
| `llmc_awq_w4a16_asym` | 106,1 | 0,9263 | 0,9918 | 0,9525 | 0,7644 | 234 |
| `awq_w4_g128_convout8` | 109,6 | 0,9241 | 0,9896 | 0,9512 | 0,7460 | 237 |
| `awq_w4_g128_l1-4w8` | 128,8 | 0,9184 | 0,9917 | 0,9531 | 0,7471 | 232 |
| `awq_w4_g128_l13-18w8` | 135,0 | 0,9347 | 0,9900 | 0,9512 | 0,7678 | 178 |
| `awq_w4_g32_l13-18w8` | 156,2 | 0,9300 | 0,9924 | 0,9523 | 0,7563 | 158 |
| `awq_w8_g128_l13-18w4` | 167,4 | 0,9231 | 0,9925 | 0,9559 | 0,7885 | 100 |

Referencia de tamaño: los mismos tensores ocupan 369,3 MB en bf16. El AUROC de actividad de voz se sitúa entre 0,9964 y 0,9970 en todas las filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica. Al ejecutarse el forward en bf16, la memoria en GPU coincide con la del codificador sin cuantizar; el ahorro es únicamente en almacenamiento (106,1-196,3 MB frente a 369,3 MB en bf16).
- GPU recomendadas: NVIDIA RTX 4090 es la GPU empleada en la evaluación publicada; no se documentan otras.
- Cabe en GPU de consumo: sí, la evaluación se realizó en una RTX 4090.
- Opciones de despliegue: el paquete `marimba-audio[torch]` instalado desde el repositorio `Charcot-AI/marimba-api` (commit `f58980ab80a54943929074aff23159caa026c7cf`), con backend `torch` y `dtype="bfloat16"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no hay inferencia entera y que latencia y memoria en GPU son las del codificador bf16. Tiempos de carga de pesos: 0,06-0,13 s para variantes de 4 y 8 bits, y 5,3-7,7 s para las de 5 y 6 bits.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. La única referencia interna es el propio codificador sin cuantizar en bf16 (369,3 MB) y la referencia fp32 en PyTorch, frente a los cuales las variantes AWQ mantienen métricas prácticamente equivalentes con reducciones de tamaño de hasta el 71 % (106,0 MB en `rtn_w4_g128`).

| Modelo | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Codificador bf16 sin cuantizar | 369,3 MB | Apache-2.0 | Incluido en Qwen3-ASR-0.6B | Referencia; 10 decisiones cambiadas |
| `awq_w8_g128` | 196,3 MB | Apache-2.0 | Este repositorio | 26 decisiones cambiadas |
| `awq_w4_g128` | 106,1 MB | Apache-2.0 | Este repositorio | 221 decisiones cambiadas |

## Limitaciones y advertencias

- No hay inferencia entera: los enteros se convierten a coma flotante al cargar y el forward se ejecuta en bf16, por lo que no se obtiene ahorro de memoria ni de latencia en GPU.
- `Marimba.from_pretrained` descarga el checkpoint completo de Qwen3-ASR-0.6B antes de que estos pesos reemplacen el codificador.
- Las variantes de 5 y 6 bits tardan entre 5,3 y 7,7 s en cargar, frente a 0,06-0,13 s de las de 4 y 8 bits.
- `model._engine` es un atributo interno del paquete y puede cambiar en futuras versiones.
- En 4 bits se observa degradación medible en "speaker count" (hasta 0,7460 en `awq_w4_g128_convout8` frente a 0,7862 de la referencia) y en "turn end" (mínimo 0,9098 en `llmc_awq_w4a16`).
- El idioma declarado es únicamente inglés, aunque la calibración incluye datos en español (`es_419`).
- La licencia Apache-2.0 permite uso comercial; los pesos del codificador proceden de Qwen/Qwen3-ASR-0.6B, también Apache-2.0.
- No se documentan sesgos conocidos ni tasas de alucinación, al no ser un modelo generativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/charcot-ai/marimba-quant-awq
- Modelo base Marimba: https://huggingface.co/charcot-ai/marimba
- Codificador original Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Protocolo de evaluación y citación: https://huggingface.co/charcot-ai/marimba#quantized-encoders
- Repositorio de la API: https://github.com/Charcot-AI/marimba-api
- Paper de AWQ: https://arxiv.org/abs/2306.00978

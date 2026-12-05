# murphy01242/Qwen3-ASR-1.7B-EXL3-4.25bpw

## Resumen

Qwen3-ASR-1.7B-EXL3-4.25bpw es una cuantización híbrida del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B, publicada por el usuario murphy01242. El paquete combina el codificador de audio original conservado íntegramente en BF16 con un decodificador Qwen3-1.7B cuantizado a 4,25 bits por peso mediante ExLlamaV3 (EXL3). El objetivo declarado es reducir la latencia y el consumo de VRAM de la transcripción para integrarla en pilas de interacción por voz en tiempo real.

El modelo resuelve el problema de la latencia en ASR interactivo: frente a los 4.169 MB de VRAM y los 22,44 s de carga en frío del modelo base en BF16 eager, esta versión ocupa 2.180 MB (2,13 GiB) y carga en 6,58 s, manteniendo según el autor una precisión sin degradación. Con una ventana de contexto heredada del modelo base (no especificada en la información disponible) y 803.560.832 parámetros reales en safetensors, está pensado para despliegues de un solo dispositivo.

Es relevante ahora porque demuestra una vía práctica de cuantización selectiva: se cuantiza solo el decodificador de lenguaje y se preserva el front-end acústico en BF16 para no degradar la fidelidad en habla silenciosa, ruido y cambio de código multilingüe. El paquete es autocontenido e incluye un runner de inferencia propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida multimodal: codificador de audio BF16 + proyector multimodal + decodificador Qwen3-1.7B transformer cuantizado EXL3 |
| Parametros totales | 803.560.832 (dato real en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,25 bpw híbrido: atención 5 bpw, MLP 4 bpw, lm_head 6 bpw, embeddings y norms en BF16; codificador de audio íntegro en BF16 |
| Idiomas soportados | zh, en, ja, de, ko, fr, es, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3: model.safetensors 1,54 GiB + audio_tower_bf16.safetensors ~615 MiB) |

## Arquitectura y entrenamiento

La arquitectura es un ensamblado multimodal de dos componentes conectados mediante el mecanismo MMEmbedding de ExLlamaV3 con RoPE secuencial 1D. El front-end acústico está formado por el audio_tower completo (393 tensores) y el multi_modal_projector (4 tensores), ambos preservados intactos en BF16 nativo para garantizar la fidelidad acústica. El decodificador es el Qwen3-1.7B original, cuantizado de forma selectiva: 112 tensores de proyecciones de self_attn a 5 bpw, 84 tensores de proyecciones MLP a 4 bpw y el lm_head a 6 bpw, mientras embeddings y capas de normalización permanecen en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card no los detalla y se trata de una cuantización del modelo base, no de un entrenamiento nuevo. La innovación técnica destacable es precisamente la estrategia de cuantización híbrida: al no cuantizar el codificador de audio se evita la pérdida de precisión que suele afectar a la transcripción en condiciones acústicas adversas, y el runner incluido (qwen3_asr_exl3_inference.py) permite cargar todo desde un único repositorio.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de audio, con salida de texto transcrito.
- Transcripción multilingüe en chino, inglés, japonés, alemán, coreano, francés y español, además de soporte declarado multilingüe.
- Manejo de cambio de código (code-switching) entre idiomas, según la model card.
- Procesamiento de audio en una sola pasada del codificador en GPU (16-20 ms en caliente).
- Inferencia de baja latencia apta para interfaces de voz en tiempo real (RTF de 0,0334 en frase completa en inglés).
- Integración con ExLlamaV3 y transformers (con soporte qwen3_asr).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Asistentes de voz en tiempo real: la latencia de 122,9-147,6 ms en enunciados de 1,5-3,0 s permite cerrar el turno conversacional con margen para un TTS rápido, como el propio autor plantea junto a MOSS Live o Drama-3-EXL3.
- Subtitulado en directo de reuniones o streams: con RTF de 0,0334 en frases de 7,89 s (30× tiempo real) el modelo puede transcribir audio continuo en un solo dispositivo GB10 sin acumular retraso.
- Transcripción de notas de voz en aplicaciones móviles o de escritorio: los 2,13 GiB de VRAM y los 6,58 s de carga en frío permiten arrancar el servicio rápidamente en un servidor pequeño o estación de trabajo.
- Atención al cliente telefónica automatizada: el soporte multilingüe (zh, en, ja, de, ko, fr, es) y el manejo de code-switching facilitan conversaciones con usuarios que mezclan idiomas.
- Dictado por voz en herramientas de productividad: la baja latencia por enunciado corto (122,9 ms en chino de 1,5 s) hace viable la transcripción incremental mientras el usuario habla.
- Investigación en interacción voz-texto-voz: al dejar libre la mayor parte de la VRAM de una GPU GB10, permite ejecutar ASR y TTS en paralelo en el mismo dispositivo para experimentos de diálogo hablado.
- Procesamiento por lotes de archivos de audio en pipelines locales: el runner CLI incluido (qwen3_asr_exl3_inference.py --wav) permite transcribir ficheros WAV sin infraestructura adicional.

## Benchmarks y rendimiento

La model card no incluye métricas de precisión (WER, MMLU u otras), pero sí mediciones de latencia y VRAM verificadas en una única NVIDIA GB10:

| Metrica | HF BF16 Eager | EXL3 4,25 bpw |
|---|---:|---:|
| VRAM en GPU | 4.169 MB (4,07 GiB) | 2.180 MB (2,13 GiB) |
| Tiempo de carga en frío | 22,44 s | 6,58 s |
| Latencia enunciado 1,5 s (ZH) | ~146 ms | 122,9 ms (RTF 0,0819) |
| Latencia enunciado 1,5 s (EN) | ~146 ms | 132,5 ms (RTF 0,0883) |
| Latencia enunciado 3,0 s (EN) | no disponible | 147,6 ms (RTF 0,0492) |
| Latencia frase completa 7,9 s (EN) | 580-701 ms (RTF 0,116-0,137) | 263,4 ms (RTF 0,0334) |

No se han publicado resultados de benchmarks de precisión (WER u otros) en la información disponible. Las cifras de latencia corresponden a una sola GPU GB10 y no deben extrapolarse sin verificación.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,13 GiB (2.180 MB) en el paquete EXL3, frente a 4,07 GiB del BF16.
- GPU recomendadas: NVIDIA GB10 (única plataforma medida por el autor); ExLlamaV3 requiere GPU NVIDIA con soporte CUDA.
- Cabe en GPU de consumo con al menos 4 GB de VRAM libre, aunque no se han publicado pruebas en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: ExLlamaV3 (librería nativa del paquete) junto con transformers con soporte qwen3_asr; el runner incluido funciona por Python o CLI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 122,9-147,6 ms por enunciado corto, 263,4 ms para frase de 7,89 s (30× tiempo real); codificador de audio en 16,1-19,6 ms por pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-EXL3-4.25bpw | 803.560.832 (safetensors) | no disponible | 122,9-263,4 ms (GB10) | Apache-2.0 | Hugging Face, ExLlamaV3 |
| Qwen/Qwen3-ASR-1.7B (base BF16) | no disponible en la información | no disponible | ~146-701 ms (GB10) | Apache-2.0 | Hugging Face, transformers |
| Drama-3-EXL3-4.14bpw (TTS del mismo autor) | no disponible | no disponible | 113 ms TTFA (TTS, no ASR) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de precisión ni de otros modelos ASR comparables en la información proporcionada; la comparativa se limita a las alternativas documentadas por el autor.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (WER) que respalden la afirmación de "cero degradación" frente al modelo base; conviene validarla en el dominio propio.
- La cuantización selectiva preserva el codificador de audio en BF16, pero el decodificador a 4-5 bpw puede introducir errores en textos largos o dominios especializados no evaluados.
- Las mediciones de latencia y VRAM provienen de una sola GPU GB10; el rendimiento en otras GPU no está verificado.
- El modelo es de reconocimiento de voz: no genera audio, no hace tool calling ni razonamiento agéntico según la información disponible.
- Riesgo de alucinación en audio con ruido extremo, silencios largos o habla solapada, no cuantificado en la model card.
- Requiere ExLlamaV3 y una versión de transformers con soporte qwen3_asr; no hay rutas de despliegue alternativas documentadas.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero conviene revisar las condiciones del modelo original Qwen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/murphy01242/Qwen3-ASR-1.7B-EXL3-4.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Drama-3-EXL3-4.14bpw (TTS del mismo autor): https://huggingface.co/murphy01242/Drama-3-EXL3-4.14bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3

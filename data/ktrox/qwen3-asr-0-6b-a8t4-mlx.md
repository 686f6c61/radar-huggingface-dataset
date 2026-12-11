# KTrox/Qwen3-ASR-0.6B-a8t4-mlx

## Resumen

Qwen3-ASR-0.6B-a8t4-mlx es un checkpoint de reconocimiento automatico del habla (ASR) en streaming para chino e ingles, derivado del modelo Qwen3-ASR-0.6B del equipo Qwen de Alibaba y convertido a formato MLX para Apple Silicon. La particularidad de esta version, publicada por el usuario KTrox, es una cuantizacion mixta: el codificador de audio (`audio_tower`) se cuantiza a 8 bits afines con `group_size=64` mientras que el decodificador de texto se mantiene en 4 bits afines, lo que reduce el peso en disco a 538 MB y el consumo mediano de memoria a aproximadamente 1 GB.

El modelo resuelve el problema de ejecutar ASR bilingue de calidad en Macs con 8 GB de RAM, un segmento donde las alternativas de 1.7B no caben comodamente. Mantiene la inyeccion de hotwords personalizadas (nombres propios, terminos tecnicos, jerga de empresa) y ofrece latencia de dictado baja: 119 ms de mediana entre el fin de la locucion y la transcripcion final en streaming nativo con Swift.

Con 782 millones de parametros reales en safetensors, es un modelo compacto pensado para dictado de oficina y asistentes de voz locales, no para transcripcion multilingue general ni para dominios con terminologia muy especializada, donde los modelos de 1.7B rinden mejor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (audio_tower + decodificador de texto), formato MLX |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Audio encoder: affine 8-bit (group_size=64); text decoder: affine 4-bit |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | 538 MB |
| Modelo base | mlx-community/Qwen3-ASR-0.6B-4bit, Qwen/Qwen3-ASR-0.6B |
| Pipeline | automatic-speech-recognition |
| Libreria | mlx |
| Plataforma objetivo | Apple Silicon (macOS) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-0.6B: un codificador de audio que procesa la senal acustica y un decodificador de texto que genera la transcripcion, con soporte nativo de streaming. Esta version concreta no reentrena el modelo; solo aplica cuantizacion post-entrenamiento sobre la conversion MLX de 4 bits publicada por mlx-community. El codificador de audio pasa de BF16 a affine 8-bit con `group_size=64`, mientras que el decodificador de texto permanece en affine 4-bit.

El detalle tecnico relevante es que la cuantizacion se aplica por capa sobre las entradas del `audio_tower`, lo que exige un runtime MLX que respete esas entradas de cuantizacion por capa. No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. El modelo soporta inyeccion de hotwords en contexto, una capacidad del Qwen3-ASR original que esta conversion preserva.

## Capacidades

- Transcripcion de voz a texto en chino e ingles, con calidad destacada en chino (CER 7.29% en FLEURS-50).
- ASR en streaming con latencia de finalizacion baja (119 ms de mediana en streaming nativo con Swift).
- Inyeccion de hotwords personalizadas en contexto: nombres propios, terminos de empresa y jerga tecnica.
- Funcionamiento en modo dictado continuo con front-end de deteccion de actividad de voz (VAD).
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- No soporta tool calling, agentes, vision ni audio de salida; es exclusivamente ASR.

## Casos de uso

- Dictado de oficina en Macs de 8 GB: el modelo mantiene una huella de memoria cercana a 1 GB, por lo que puede convivir con el resto de aplicaciones abiertas en un MacBook Air M1/M2/M3 de 8 GB sin swap apreciable.
- Asistentes de voz locales para chino-ingles: al soportar streaming y hotwords, se puede construir un asistente que reconozca nombres de contactos y comandos especificos sin enviar audio a la nube.
- Transcripcion de reuniones bilingues: con VAD como preprocesado y el modelo en modo streaming, se pueden generar actas en tiempo real en entornos donde la confidencialidad impide usar APIs externas.
- Subtitulado en directo de contenido en chino o ingles: la latencia de 119 ms y el RTF de 0.0154 permiten generar subtitulos casi instantaneos en reproduccion de video local.
- Prototipado de aplicaciones de voz en macOS: al estar en formato MLX y cargarse con `mlx_audio.stt`, sirve para validar pipelines de ASR antes de invertir en modelos mayores.
- Busqueda por voz en archivos de audio: transcripcion por lotes de grabaciones en chino o ingles para indexar y buscar contenido, aprovechando el bajo consumo de memoria para procesar en paralelo con otras tareas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Apple M5 Max (128 GB, macOS 27.2.1) sobre FLEURS-50 (800 locuciones) y replay de streaming nativo con Swift en Release:

| Metrica | Upstream 0.6B-4bit (audio BF16) | Rumble-2-Flash-a8t8 | Este modelo (0.6B-a8t4) |
|---|---:|---:|---:|
| Tamano en disco | 708 MB | 545 MB | 538 MB |
| Memoria pico FLEURS-50 | 2.403 MB | 1.609 MB | 1.623 MB |
| Memoria mediana FLEURS-50 | 1.960 MB | 1.133 MB | 1.000 MB |
| Real-time factor (RTF) | 0.0168 | 0.0110 | 0.0154 |
| CER chino FLEURS-50 | 7.19% | 8.55% | 7.29% |
| WER ingles FLEURS-50 | 5.93% | 5.38% | 5.93% |
| Inyeccion de hotwords | Si | No | Si |

Datos adicionales de la model card: error medio del 13.05% en 16 idiomas (ruso 20.20%, vietnamita 19.54%, turco 23.25%, arabe 26.48%); tasa de acierto de terminologia en streaming real con Swift del 53.8%, frente al 65.4% de Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx y el 76.9% de KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx; precision del 78.3% en 13 grabaciones reales de usuarios con hotwords de produccion.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,0 GB de memoria mediana en inferencia y 1,6 GB de pico en FLEURS-50; 1,48 GB de pico en streaming nativo con Swift.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4, M5). El modelo esta en formato MLX y no se ejecuta en GPUs NVIDIA o AMD sin conversion adicional.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M; el objetivo declarado son Macs de 8 GB de RAM.
- Opciones de despliegue: runtime MLX con `mlx_audio.stt` (carga mediante `load("KTrox/Qwen3-ASR-0.6B-a8t4-mlx")`); requiere un runtime que respete las entradas de cuantizacion por capa del `audio_tower`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0.0154 (unas 65 veces mas rapido que tiempo real en el hardware de prueba) y 119 ms de mediana entre fin de locucion y transcripcion final en streaming nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Memoria mediana | CER chino | WER ingles | Hotwords | Licencia |
|---|---|---:|---:|---:|---:|---|---|
| Este modelo (0.6B-a8t4) | 782 M | zh, en | 1.000 MB | 7.29% | 5.93% | Si | Apache-2.0 |
| Qwen3-ASR-0.6B-4bit (upstream) | 782 M | zh, en | 1.960 MB | 7.19% | 5.93% | Si | Apache-2.0 |
| Rumble-2-Flash-a8t8 | no disponible | 12 idiomas | 1.133 MB | 8.55% | 5.38% | No | no disponible |
| Qwen3-ASR-1.7B-TermFT-a8t8-mlx | no disponible | zh, en | no disponible | no disponible | no disponible | Si | no disponible |

El modelo se posiciona como la opcion de menor memoria del grupo que conserva hotwords y buena precision en chino, a costa de renunciar al multilingue amplio de Rumble-2-Flash y a la terminologia especializada de los modelos de 1.7B.

## Limitaciones y advertencias

- Rendimiento debil fuera de chino e ingles: error medio del 13.05% en 16 idiomas, con casos de repeticiones anomalas en lenguas como arabe o turco.
- Menor techo en terminologia de dominio que los modelos de 1.7B: 53.8% de acierto frente a 65.4% y 76.9% de las alternativas mayores.
- Alucinaciones con silencio: como el Qwen3-0.6B original, la entrada de silencio sin filtro provoca alucinaciones en el 100% de los casos sin VAD; es obligatorio anteponer deteccion de actividad de voz.
- Sin drafter especulativo DFlash: esa optimizacion solo existe para Qwen3-1.7B.
- Dependencia estricta del runtime: requiere una version de MLX que honre las entradas de cuantizacion por capa del `audio_tower`; runtimes mas antiguos pueden fallar al cargar.
- Plataforma limitada a Apple Silicon; no hay pesos GGUF ni compatibilidad con ecosistemas CUDA.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del Qwen3-ASR original para despliegues de produccion.
- Riesgo de sesgo linguistico: el entrenamiento prioriza chino e ingles, por lo que acentos no estandar o code-switching intenso pueden degradar la transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/Qwen3-ASR-0.6B-a8t4-mlx
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Conversion MLX upstream: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-4bit
- Alternativa multilingue del mismo autor: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Alternativa de 1.7B con terminologia: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
- Conversion de 1.7B de Alkd: https://huggingface.co/Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx

# abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx8

## Resumen

Roo-Voice_MOSS_TTS_LT_mlx8 es una cuantizacion de 8 bits en formato MLX de un ajuste fino supervisado de modelo completo sobre MOSS-TTS-Local-Transformer de OpenMOSS (3.060 millones de parametros). El resultado es un modelo de sintesis de voz condicionado por referencia, especializado en una unica voz (Roo, baritono con acento estuary) a 24 kHz mono, pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-audio`.

El modelo no es un cloner de voz generico ni un TTS de texto a voz sin mas: la voz vive en los pesos del ajuste fino, y la referencia `reference.wav` incluida en el repositorio es obligatoria en inferencia para completar la entrega. Sin la referencia no hay camino solo-texto, y sin el ajuste fino la referencia no reproduce la voz de Roo.

Su relevancia practica es acotada pero clara: demuestra un flujo completo de adaptacion de un TTS de 3B a una voz concreta y su compresion a 8 bits para consumo en Mac, reduciendo el peso publicado de 5,70 GiB del modelo base a 3,38 GiB descargables, con una unica ejecucion medida en un Apple M1 Max de 64 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer local de TTS con codec de audio MOSS-Audio-Tokenizer (tipo `moss_tts_delay`) |
| Parametros totales | 3.060 millones (modelo base); ajuste fino de modelo completo, 556 tensores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afin en MLX, group size 64, BF16 retenido (`W8Abf16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), `model.safetensors` de aproximadamente 3,6 GB; 3,38 GiB en 3 archivos LFS dentro de un repo de 22 archivos |

## Arquitectura y entrenamiento

El modelo parte de `OpenMOSS-Team/MOSS-TTS-Local-Transformer` (revision `12aa734e4f11a7b3fdf4eb0ad2aa2029675ffc2e`) y ha recibido un ajuste fino supervisado de modelo completo, no un LoRA ni un adaptador. El ajuste se hizo sobre grabaciones del hablante Roo, especializando el modelo en una sola voz. El codec de audio asociado es `OpenMOSS-Team/MOSS-Audio-Tokenizer` (revision `3cd226ba2947efa357ef453bcad111b6eafba782`), que `mlx-audio` descarga por separado.

La decodificacion es condicionada por referencia: se pasa un audio de referencia junto al texto y el modelo genera 24 kHz mono float. El contrato de decodificacion documentado para esta voz es semilla 42, temperatura 1,0, top-k 50, top-p 0,95, `n_vq_for_inference=32`, `max_tokens=4096` y penalizacion de repeticion de audio 1,1. Tras el ajuste, los pesos se cuantizaron a 8 bits con MLX en grupos de 64 manteniendo BF16. No se documentan detalles del dataset de entrenamiento (horas de audio, transcripciones, composicion), ni si hubo etapas de RLHF o DPO.

## Capacidades

- Sintesis de voz en ingles a 24 kHz mono con una unica voz predefinida (Roo, baritono, acento estuary).
- Generacion condicionada por audio de referencia (`reference.wav` obligatorio).
- Control de decodificacion por parametros: temperatura de texto y de audio, top-p, top-k, penalizaciones de repeticion y numero de tokens VQ para inferencia.
- Ejecucion nativa en Apple Silicon mediante `mlx-audio`.
- No soporta tool calling, agentes, vision, audio de entrada como comprension ni razonamiento multi-paso: su unica tarea es text-to-speech.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Locucion unica para un personaje o asistente de marca: el modelo reproduce exactamente una voz fija de forma consistente en todas las frases, gracias al ajuste fino sobre grabaciones del hablante, sin depender de clonacion en tiempo de ejecucion.
- Prototipado local en Mac: desarrolladores que quieran integrar un TTS neuronal de unos 3.600 millones de parametros en una aplicacion de escritorio para Apple Silicon sin GPU dedicada, usando `mlx-audio` como unico runtime.
- Generacion de narracion y audiolibros en un solo registro de voz: el modelo trabaja sobre un unico hablante y un unico idioma, lo que simplifica el pipeline (no hay seleccion ni mezcla de voces) y permite procesar lineas de forma iterativa con semilla fija.
- Investigacion en adaptacion de voces: sirve como caso de estudio reproducible de un ajuste fino de modelo completo sobre un TTS de 3B y su cuantizacion a 8 bits, con comparativa directa frente a los 5,70 GiB del modelo base.
- Evaluacion de cuantizacion en TTS: util para medir la degradacion perceptiva del paso de FP32/BF16 a 8 bits en una tarea generativa de audio, usando el contrato de decodificacion documentado (semilla 42, temperatura 1,0, top-k 50, top-p 0,95) para comparaciones reproducibles.
- Sintesis offline en entornos sin red: al residir en un repo de 3,38 GiB y cargar en memoria unificada, puede ejecutarse en local tras descargar pesos, codec y referencia, lo que resulta adecuado para entornos con requisitos de privacidad sobre el texto leido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni equivalentes de TTS como MOS) en la informacion disponible. La unica medicion documentada es de latencia de extremo a extremo:

| Fecha | Dispositivo | Build del motor | Respuesta completa (ms) |
|---|---|---|---|
| 2026-07-14 | Apple M1 Max (32-core GPU), 64 GB memoria unificada, macOS 26.5 arm64 | No registrado | 24.000 |

Ajustes de la prueba: 5 prompts, media de 20 tokens de prompt y 200 tokens de respuesta, temperatura 0, 1 peticion simultanea, 1 repeticion. El autor documenta un paso de "quality gate" en 5 prompts a 24 kHz, con carga en frio de unos 1,9 s y entre 18 y 30 s de generacion por linea para 3,6-4,1 s de audio, solo en modo condicionado por referencia.

## Requisitos de hardware

- VRAM equivalente: el repo ocupa 3,38 GiB; el autor aclara que es tamano de descarga y no requisito de memoria, al que hay que sumar la cache de contexto y los buffers del motor. Los pesos son un `model.safetensors` de aproximadamente 3,6 GB.
- GPU recomendadas: ninguna GPU CUDA es el objetivo. El modelo esta cuantizado y empaquetado para Apple Silicon (MLX).
- Consumo en GPU de consumo: verificado unicamente en Apple M1 Max con GPU de 32 nucleos y 64 GB de memoria unificada. Otros Mac con memoria unificada suficiente son candidatos razonables, pero no estan probados.
- Opciones de despliegue: `mlx-audio` (unico runtime documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ejecucion media de 24.000 ms por respuesta bajo los ajustes ya descritos (5 prompts, 200 tokens de respuesta, una peticion cada vez). Throughput en paralelo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roo-Voice_MOSS_TTS_LT_mlx8 | 3.060 M (base), ajuste fino completo, cuantizado a 8 bits | No disponible | 24 s por respuesta en M1 Max (unica ejecucion registrada a temperatura 0) | Apache 2.0 | Hugging Face, 3,38 GiB, 24 descargas |
| OpenMOSS-Team/MOSS-TTS-Local-Transformer | 3.060 M | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face, pesos de 5,70 GiB en 2 archivos |
| Modelos TTS comerciales tipo ElevenLabs | No disponible | No disponible | No disponible | Propietaria | API en la nube |
| Modelos TTS neuronales abiertos tipo XTTS/Coqui o Kokoro | No disponible | No disponible | No disponible | Varía | No disponible en la informacion proporcionada |

Las alternativas de la misma categoria (TTS de un solo hablante en local) no se han documentado en la informacion disponible con cifras comparables; la comparacion fiable se reduce al propio modelo base de OpenMOSS, del que este repositorio es un ajuste fino especializado y cuantizado.

## Limitaciones y advertencias

- Condicionado por referencia: `reference.wav` es obligatorio en inferencia; no existe un camino de solo texto.
- Una sola voz por diseno: no es un sistema multi-hablante ni un cloner de voz. Cambiar la referencia no aporta la voz de Roo, porque el acento y el timbre provienen del ajuste fino.
- Solo ingles (`en`); no se documentan otros idiomas.
- La cuantizacion a 8 bits puede introducir una pequena variacion de calidad frente a la fuente FP32/BF16; el autor no cuantifica esa perdida con metricas objetivas.
- Unicamente una ejecucion medida en un dispositivo; el resto de hardware Apple Silicon esta sin probar, lo que el autor describe como no probado y no como no soportado.
- La carga del modelo en frio ronda los 1,9 s y la generacion por linea oscila entre 18 y 30 s para 3,6-4,1 s de audio, cifras que no son compatibles con escenarios de baja latencia en tiempo real.
- Requiere codigo personalizado (`custom_code`) y la dependencia de `mlx-audio` para cargar el modelo, ademas de descargar el codec `MOSS-Audio-Tokenizer` por separado.
- Los datos de entrenamiento del ajuste fino y del modelo base no estan documentados, por lo que no puede auditarse la composicion del dataset ni los sesgos potenciales de la voz resultante.
- Licencia Apache 2.0: permitiria uso comercial segun la licencia, pero el hablante de la voz incorporada y los terminos del modelo base no se detallan en la informacion disponible; conviene verificar derechos sobre la voz antes de usos comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx8
- Archivos en la revision `fcff993d48dc`: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx8/tree/fcff993d48dc73d609f7dba15dee45826c79de97
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer
- Modelo base (revision): https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer/tree/4ca6a06c14
- Codec de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer
- Runtime `mlx-audio`: https://github.com/Blaizzy/mlx-audio

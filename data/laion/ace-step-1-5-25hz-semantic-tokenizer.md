# laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer

## Resumen

ACE-Step 1.5 25Hz Semantic Tokenizer es un tokenizador semantico de audio desarrollado por LAION para la cadena de generacion musical ACE-Step 1.5. Convierte cualquier pista de audio o voz en una secuencia de tokens discretos a 25 Hz (un token cada 40 ms) mediante cuantizacion FSQ (Finite Scalar Quantization) de 6 dimensiones y un codebook de 64.000 entradas. Sustituye al tokenizador original de 5 Hz (200 ms por token), multiplicando por cinco la resolucion temporal.

El modelo se entrena como un codec semantico supervisado con perdidas auxiliares de tono y armonia (CQT de 84 bins, Chroma de 12 bins y piano-roll MIDI de 88 teclas) y con supervisión emocional en ventanas de 2 segundos (emotion, valence/arousal y embeddings CLAP2-M). El resultado es que cada token conserva melodia vocal, voicings de acordes, ataques ritmicos y carga expresiva, lo que evita artefactos de desafinacion tipicos en codecs puramente acusticos.

Es relevante porque actua como puente de acondicionamiento entre audio real y el modelo de difusion XL de 4.17B (DiT) y el LM compositor de 4.19B de la misma familia. El repositorio ocupa 0.5 GB e incluye pesos del tokenizador, un LoRA de detokenizacion, un refinador temporal y un puente GRU bidireccional de coordenadas FSQ a latentes de 64 dimensiones. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de audio semantico sobre latentes de Oobleck VAE con cuantizador FSQ 6D; detokenizador con LoRA, refinador temporal conv1D y puente GRU bidireccional (FSQ6DBiGRUBridge) |
| Parametros totales | No disponible (pesos: 401 MB el tokenizador, ~4 MB LoRA, 5.8 MB refinador, 16 MB puente GRU) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; la tasa es fija de 25.0 Hz (40 ms por token) |
| Tipos de cuantizacion | FSQ de 6 dimensiones con codebook de 64.000 codigos (63.987 activos, 99.98 % de utilizacion); pesos en `.pt` y LoRA en safetensors |
| Idiomas soportados | en, de, fr, nl, es, pt, it, ru, pl, uk, ro, cs, el, zh, ja, ko, vi, th, id (19 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch) para el tokenizador y el refinador; safetensors para el LoRA de detokenizacion |

## Arquitectura y entrenamiento

El tokenizador parte del latente de un VAE de audio Oobleck a 48 kHz y aplica `stride=1` sobre la rejilla latente de 25 Hz, en lugar del `stride=5` del modelo base de ACE-Step 1.5. La cuantizacion se realiza con FSQ de 6 dimensiones y codebook de 64.000 entradas, lo que da una tasa de 25 tokens por segundo. Sobre esa representacion se entrenan cabezas auxiliares posteriores a la cuantizacion: 84 bins de CQT, 12 bins de Chroma y piano-roll MIDI de 88 teclas para tono y armonia, y prediccion de emocion, valence/arousal y embeddings CLAP2-M en ventanas de 2 segundos.

El entrenamiento se llevo a cabo sobre 151.624 canciones multilingues en 19 o mas idiomas, con un pipeline de preparacion de datos de 48 kHz (VAE Oobleck + CQT/Chroma + emocion/CLAP2-M) y un entrenador DDP multi-nodo para la etapa Stage-1 (`F1a-25Hz`). Se emplean gradientes STE posteriores a la cuantizacion, una perdida de compromiso de FSQ junto con una KL de entropia uniforme del codebook, y loss auxiliares de tono y emocion. La detokenizacion se apoya en un LoRA sobre `AceStepAudioTokenDetokenizer` con promedio por solapamiento y en un refinador residual convolucional 1D (`TemporalDetokRefiner`). El puente `FSQ6DBiGRUBridge` proyecta las coordenadas FSQ discretas a latentes de acondicionamiento de 64 dimensiones para el DiT de 25 Hz.

## Capacidades

- Extraccion de caracteristicas de audio para pipelines de feature-extraction y music information retrieval.
- Tokenizacion semantica a 25 Hz (40 ms por token), con 5x mas resolucion temporal que el tokenizador original de 5 Hz.
- Preservacion de tono y armonia gracias a las perdidas CQT, Chroma y MIDI piano-roll.
- Modelado de emocion musical en ventanas de 2 s: prediccion de emocion, valence y arousal.
- Representacion de embeddings CLAP2-M como supervision auxiliar del token discreto.
- Soporte de multiples idiomas: 19 idiomas listados en la metadatos de la model card.
- Puente de acondicionamiento directo a latentes de 64 dimensiones para el DiT de ACE-Step 1.5.
- Reconstruccion y reinterpretacion de audio (modo Cover Mode) combinado con el DiT XL de 4.17B de la misma familia.
- No se documentan capacidades de generacion de texto, codigo, matemáticas, vision, tool calling, agentes ni vision artificial.

## Casos de uso

- Reinterpretacion de canciones (Cover Mode): el tokenizador convierte una pista existente en 25 Hz tokens que se pasan al DiT XL de 4.17B con un prompt de genero o arreglo, produciendo una nueva version con 40 ms de precision temporal para ataques ritmicos y vibrato vocal.
- Music information retrieval (MIR): las secuencias de 6D FSQ sirven como representacion comprimida para clasificacion de emocion, deteccion de tonalidad y recuperacion por similitud musical, aprovechando la supervision de valence/arousal y CLAP2-M.
- Transcripcion de armonia y melodia asistida: las cabezas de Chroma y MIDI piano-roll permiten derivar detecciones de acordes y notas desde la propia representacion de tokens, util para herramientas de analisis musical.
- Edicion y transformacion por regiones: al tener un token cada 40 ms, es posible modificar tramos concretos (un compas, una frase vocal) sin desestabilizar el resto del arreglo, algo imposible a 200 ms por token.
- Compresion y almacenamiento de catalogo musical: el codebook de 64.000 entradas con 99.98 % de utilizacion ofrece una representacion discreta compacta apta para indexar catalogos grandes sin perder el tono.
- Acondicionamiento para modelos generativos: integracion en pipelines de difusion para inicializar la generacion de audio a partir de una referencia melódica o emocional, actuando como puente entre audio real y latentes del DiT.
- Analisis de interpretacion vocal: la resolucion de 40 ms y la supervision de tono permiten estudiar melismas, vibrato y articulacion en grabaciones de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica como metricas internas la utilizacion del codebook (63.987 de 64.000 codigos activos, 99.98 %) y la tasa de 25.0 Hz frente a la de 5.0 Hz del tokenizador base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los pesos del tokenizador ocupan 401 MB y el repositorio completo 0.5 GB; con una carga en precision completa, la VRAM de inferencia mas el buffer de activaciones encaja holgadamente en GPUs consumer de 8-16 GB. Para el modelado de audio a 48 kHz con ventanas largas, se recomienda 12-16 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB funciona para tokenizacion individual; A100, H100, RTX 4090 o RTX 6000 son adecuadas para procesar lotes numerosos de canciones en pipelines de datos.
- Cabe en consumer GPU: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: Python con PyTorch, torchaudio, diffusers, safetensors, soundfile y numpy (el script `inference_code/encode_25hz_tokens.py` del repo). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo basado en texto.
- Latencia y throughput estimados: no disponibles en la model card; dependen del hardware y de la longitud del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tasa | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer (este) | No disponible (repo 0.5 GB) | 25 Hz, 40 ms/token | 19 | Apache 2.0 | Hugging Face (LAION) |
| Tokenizador base de ACE-Step 1.5 (5 Hz, stride=5) | No disponible | 5 Hz, 200 ms/token | No disponible | No disponible | Referenciado como base |
| laion/ACE-Step-1.5-25Hz-LM-4B | 4.19B | No disponible | No disponible | No disponible | Hugging Face (LAION) |
| laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO | 4.17B | No disponible | No disponible | No disponible | Hugging Face (LAION) |

No se dispone de comparativas publicadas con tokenizadores de audio externos a la familia ACE-Step (por ejemplo EnCodec o DAC); no disponible.

## Limitaciones y advertencias

- Los metadatos de la model card no detallan sesgos conocidos; dado el entrenamiento sobre 151.624 canciones en 19 idiomas, la representacion puede estar sesgada hacia generos y repertorios sobrerrepresentados en el dataset, que no se describe en detalle.
- La tasa fija de 25 Hz implica que audios de larga duracion generan secuencias largas (por ejemplo, una cancion de 3 minutos produce 4.500 tokens), lo que aumenta el coste aguas abajo en los modelos de difusion y lenguaje.
- La cuantizacion con FSQ introduce perdida de informacion acustica fina; la reconstruccion pasa por un LoRA de detokenizacion y un refinador temporal, por lo que la fidelidad final depende de la combinacion de pesos.
- La model card no documenta la calidad de reconstruccion con metricas objetivas (PESQ, SI-SDR, FAD) ni pruebas de robustez ante generos no musicales.
- Licencia Apache 2.0: uso comercial permitido con atribucion y sin endoso; consultar el fichero LICENSE del repositorio para las condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el escrutinio de la comunidad es minimo.
- El pipeline declarado es `feature-extraction`; no debe asumirse que el modelo genere audio por si solo, sino que se emplea como codificador o puente de acondicionamiento en la cadena ACE-Step 1.5.

## Enlaces

- [laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer en Hugging Face](https://huggingface.co/laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer)
- [laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO](https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO)
- [laion/ACE-Step-1.5-25Hz-LM-4B](https://huggingface.co/laion/ACE-Step-1.5-25Hz-LM-4B)
- [Demo: laion/acestep-15-25hz-codec-lab](https://huggingface.co/spaces/laion/acestep-15-25hz-codec-lab)
- [Demo: laion/acestep-15-25hz-gold-showcase](https://huggingface.co/spaces/laion/acestep-15-25hz-gold-showcase)
- [Modelo base: ACE-Step/acestep-v15-xl-base-diffusers](https://huggingface.co/ACE-Step/acestep-v15-xl-base-diffusers)

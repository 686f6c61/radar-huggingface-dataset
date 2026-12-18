# debdut/fun-asr-nano-2512-mixed_4_8_tight

## Resumen

Fun-ASR-Nano-2512 (MLX Mixed 4/8 Tight) es una conversión a formato MLX del modelo de reconocimiento automático del habla FunAudioLLM/Fun-ASR-Nano-2512, publicada por el usuario debdut. Está pensada para ejecutarse en Apple Silicon mediante la librería MLX, con cuantización mixta de 4 y 8 bits que reduce el fichero de pesos a 570,69 MB (media de 5,50 bits por parámetro). El modelo combina un frontend acústico Kaldi Fbank con LFR(7,6), un codificador SAN-M de 70 capas, un adaptador de 2 capas y un decodificador de lenguaje Qwen3-0.6B, lo que le permite transcribir audio multilingüe con soporte de hotwords y contexto.

Su relevancia radica en que ofrece ASR multilingüe (12 idiomas, incluidos chino, inglés, japonés, coreano, cantonés, vietnamita, indonesio, tailandés, malayo, tagalo, árabe e hindi) en un paquete muy ligero (156,4 millones de parámetros) que cabe en memoria unificada de un Mac. La cuantización mixta 4/8 "tight" mantiene las capas sensibles en 8 bits y comprime el resto a 4 bits, logrando un RTFx de 35,89x y un pico de memoria Metal de 1076,0 MB. Es un modelo de nicho para desarrolladores que quieran ASR local en macOS sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Kaldi Fbank + LFR(7,6) + SAN-M de 70 capas + adaptador de 2 capas + Qwen3-0.6B |
| Parametros totales | 156.429.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/8 bits ("mixed_4_8_tight"), media 5,50 bits por parámetro |
| Idiomas soportados | zh, en, ja, ko, yue, vi, id, th, ms, tl, ar, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 570,69 MB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Fun-ASR-Nano-2512: un extractor de características acústicas basado en Kaldi Fbank con reducción LFR(7,6), seguido de un codificador SAN-M (Self-Attention Network con Módulos) de 70 capas y un adaptador de 2 capas que proyecta las representaciones acústicas al espacio del decodificador. El decodificador es Qwen3-0.6B, lo que aporta capacidades de modelado de lenguaje y permite inyectar hotwords y contexto mediante su plantilla de chat.

La conversión a MLX aplica cuantización mixta de 4 y 8 bits con una configuración "tight" (media de 5,50 bits), reduciendo el tamaño a 570,69 MB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla multilingüe en 12 idiomas (zh, en, ja, ko, yue, vi, id, th, ms, tl, ar, hi).
- Soporte de hotwords para sesgar la transcripción hacia términos específicos mediante `--hotwords`.
- Inyección de contexto mediante `--context`, aprovechando la plantilla de chat de Qwen3.
- Selección de idioma explícita mediante `--lang`.
- Ejecución local en Apple Silicon con MLX y aceleración Metal.
- No se menciona soporte de tool calling, agentes, visión ni audio de salida.

## Casos de uso

- Transcripción local en macOS: el modelo se ejecuta íntegramente en Apple Silicon con MLX, permitiendo transcribir audio sin enviar datos a servicios externos y con un pico de memoria de 1076,0 MB.
- Subtitulado multilingüe de vídeo: con soporte para 12 idiomas y selección mediante `--lang`, se puede generar subtítulos en chino, inglés, japonés o coreano en un flujo local.
- Reconocimiento de vocabulario técnico: el soporte de hotwords permite sesgar la transcripción hacia nombres de producto, siglas o jerga (por ejemplo, "FunASR", "Qwen3") en dominios especializados.
- Asistentes de voz en dispositivos Apple: al caber en memoria unificada de un Mac y cargar en 0,424 s, es adecuado para prototipos de dictado o asistentes de voz locales.
- Procesamiento por lotes de reuniones: con un RTFx de 35,89x, puede transcribir grabaciones largas en un tiempo muy inferior al de reproducción.
- Integración en pipelines de investigación: al ser un paquete MLX ligero con licencia Apache 2.0, se puede incorporar en experimentos de ASR comparativo o en cadenas de procesamiento de audio en local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de carga | 0,424 s |
| Pico de memoria Metal | 1076,0 MB |
| RTFx global | 35,89x |
| WER inglés (en) | 3,85% |
| CER inglés (en) | 1,20% |
| CER chino (zh) | 32,36% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pico de 1076,0 MB en Metal según la model card; el fichero de pesos ocupa 570,69 MB.
- GPU recomendadas: Apple Silicon con soporte Metal (MLX); no se especifican modelos concretos de GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se indica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: MLX (librería `mlx`) con el script `infer_mlx.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 35,89x y tiempo de carga de 0,424 s según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 (MLX mixed 4/8 tight) | 156,4 M | no disponible | WER en 3,85%, CER zh 32,36%, RTFx 35,89x | Apache 2.0 | Hugging Face (MLX) |
| FunAudioLLM/Fun-ASR-Nano-2512 (original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas de ASR.

## Limitaciones y advertencias

- El CER en chino es elevado (32,36%), muy superior al WER en inglés (3,85%), lo que indica un rendimiento desigual entre idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento en audio ruidoso.
- La longitud de contexto no está documentada.
- El modelo está orientado a MLX y Apple Silicon; no se indica soporte para otros backends.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original Fun-ASR-Nano-2512.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.
- No se documentan restricciones específicas de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/fun-asr-nano-2512-mixed_4_8_tight
- Modelo original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512

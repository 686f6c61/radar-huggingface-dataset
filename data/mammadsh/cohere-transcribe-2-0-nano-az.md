# mammadsh/cohere-transcribe-2.0-nano-az

## Resumen

`mammadsh/cohere-transcribe-2.0-nano-az` es un modelo de reconocimiento automático del habla (ASR) en azerbaiyano, ajustado a partir de `CohereLabs/cohere-transcribe-2.0-nano` (y con `ekremcet/cohere-transcribe-2.0-nano-tr` como modelo base secundario). Lo publica el usuario `mammadsh` en Hugging Face bajo licencia Apache 2.0 y está pensado para transcripción de voz a texto en azerbaiyano con un tamaño muy reducido: 472.762.743 parámetros de pesos completos según los metadatos del Hub (la model card lo describe como un modelo de 456M parámetros, ~927 MB en BF16).

La relevancia del modelo está en que cubre un idioma con poca oferta de ASR de calidad (azerbaiyano, `az`) con un modelo ligero que se puede ejecutar en GPU de consumo, en Apple Silicon (build MLX de 8 bits de 539 MB) e incluso en navegador (build ONNX offline con WebGPU/WASM, 399 MB en `q4f16` y 544 MB en `q4`). El ajuste se hizo sobre aproximadamente 706 horas brutas / 665,5 horas limpias tras filtrado NLL, con datos de múltiples fuentes (FLEURS, WorldSpeech, Common Voice 22.0, audiolibros, TTS y YouTube).

La versión v2 mejora la v1 en -1,50 puntos porcentuales de WER en el test sellado de FLEURS-az (de 14,71 % a 13,21 % en greedy) y añade decodificación con `beam=4`, modos de prompt `clean`/`verbatim` y modos de idioma `az`/`auto`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (etiqueta `cohere_asr_v2` en el Hub) |
| Parametros totales | 472.762.743 (metadatos del Hub); la model card indica 456M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; la model card menciona `max_new_tokens=512` en evaluación) |
| Tipos de cuantizacion | BF16 (repo principal, ~927 MB); MLX 8 bits (539 MB); ONNX `q4f16` (399 MB) y `q4` (544 MB) |
| Idiomas soportados | azerbaiyano (`az`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`); builds adicionales MLX y ONNX |

## Arquitectura y entrenamiento

El modelo es un FastConformer de tipo encoder-decoder para ASR, etiquetado en el Hub como `cohere_asr_v2` y derivado de `CohereLabs/cohere-transcribe-2.0-nano`. La model card no detalla el número de capas, dimensión oculta ni mecanismo de atención concreto, por lo que esos datos quedan como no disponibles.

El ajuste fino se realizó sobre aproximadamente 706 horas brutas y 665,5 horas limpias tras filtrado NLL, deduplicadas y con comprobación de fugas. Las fuentes de datos declaradas incluyen `LocalDoc/azerbaijani_asr`, `disco-eth/WorldSpeech`, `asmarhajizada/azerbaijani-audiobooks`, `LocalDoc/fleurs-azerbaijani-asr`, `espnet/yodas2`, `Vaqif0000/sara-az-tts`, varios conjuntos TTS de `ughurabbasov` (femenino, masculino y por chunks) y `fsicoli/common_voice_22_0` en `az` (45 hablantes humanos). La v2 añadió unas +84 horas netas limpias respecto a la v1, incluyendo clips de radiodifusión de WorldSpeech pseudo-etiquetados con DNSMOS alto.

Las mejoras de entrenamiento de la v2 incluyen: inicialización desde la v1 con pesos maestros en FP32 y autocast BF16, perturbación de velocidad (0,90×–1,10×, `p=0,65`), empaquetado dinámico de múltiples enunciados por bucket (el 40 % de los clips cortos se empaquetan 2–4 veces hasta 24 s sin relleno), SpecAugment reforzado (`p=0,65`), EMA en FP32 (`0,999`) y un checkpoint soup de tres vías (`ema_ep1_end + ema_ep2_end + ep3_end`). El modelo se entrenó con un 65 % de modo `<|az|>` y un 35 % de `<|unklang|>` (modo `auto`), y con un 50/50 de prompts `clean` y `verbatim`.

## Capacidades

- Transcripción de voz a texto en azerbaiyano con alfabeto latino y mayúsculas/minúsculas nativas, incluyendo todas las letras del idioma (`Ə ə Ğ ğ I ı İ i Ö ö Ş ş Ü ü Ç ç`).
- Puntuación natural de frases en la salida.
- Dos modos de idioma: forzado (`language="az"`) y automático (`language=None`/`"auto"`), con precisión prácticamente idéntica (13,21 % frente a 13,24 % de WER en FLEURS-az).
- Dos modos de prompt: `clean` y `verbatim` (13,21 % frente a 13,18 % de WER).
- Decodificación greedy y con haz (`beam=4`).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio de entrada más allá de la propia señal de voz para ASR.

## Casos de uso

- Transcripción de audio en azerbaiyano en tiempo casi real: con 155–178× tiempo real en greedy sobre A100 y 60–65× con `beam=4`, permite procesar horas de audio en minutos y encaja en pipelines de subtitulado o archivado masivo.
- Subtitulado y transcripción de contenido audiovisual en azerbaiyano: el soporte nativo de mayúsculas, letras específicas del idioma y puntuación reduce el postprocesado necesario antes de publicar subtítulos.
- Atención al cliente y centros de contacto en azerbaiyano: el modelo transcribe llamadas o mensajes de voz para su análisis, búsqueda o registro, con un coste de cómputo bajo al ser un modelo de ~456M parámetros.
- Transcripción en el navegador sin conexión: el build ONNX (`q4f16` de 399 MB o `q4` de 544 MB) con WebGPU/WASM permite dictado o transcripción local en aplicaciones web sin enviar audio a servidores.
- Dictado y notas de voz en Mac con Apple Silicon: el build MLX de 8 bits (539 MB) ofrece ~75–85× tiempo real en hardware de consumo, adecuado para aplicaciones de escritorio.
- Generación de corpus y etiquetado de datos: el modelo puede usarse para pseudo-etiquetar audio azerbaiyano a gran escala (como ya se hizo con WorldSpeech en el propio entrenamiento) antes de entrenar otros sistemas.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible y ligera para comparar métodos de ajuste fino en azerbaiyano con métricas WER y CER sobre FLEURS y WorldSpeech.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con normalización idéntica (Unicode NFC, minúsculas con reglas de azerbaiyano `İ→i`/`I→ı`, puntuación eliminada) y `max_new_tokens=512` sobre NVIDIA A100 SXM4 80 GB.

FLEURS Azerbaijani (test, 921 clips):

| Modelo | Params | Decodificacion | Prompt | WER | CER | Velocidad (A100) |
|---|---:|---|---|---:|---:|---:|
| cohere-transcribe-2.0-nano-az (v1) | 456M | Greedy | `az` / `clean` | 14,71 % | 4,56 % | 142,2× RT |
| cohere-transcribe-2.0-nano-az (v1) | 456M | Beam=4 | `az` / `clean` | 14,19 % | 4,53 % | 64,4× RT |
| cohere-transcribe-2.0-nano-az (v2) | 456M | Greedy | `az` / `clean` | 13,21 % | 4,07 % | 157,5× RT |
| cohere-transcribe-2.0-nano-az (v2) | 456M | Greedy | `az` / `verbatim` | 13,18 % | 4,05 % | 155,0× RT |
| cohere-transcribe-2.0-nano-az (v2) | 456M | Greedy | `auto` / `clean` | 13,24 % | 4,09 % | 156,6× RT |
| cohere-transcribe-2.0-nano-az (v2) | 456M | Beam=4 | `az` / `clean` | 12,68 % | 3,84 % | 64,8× RT |

WorldSpeech Azerbaijani (dev retenido con URLs disjuntas, 524 clips):

| Decodificacion | WER | CER | Velocidad (A100) |
|---|---:|---:|---:|
| Beam=4 | 11,02 % | 5,12 % | 60,2× RT |
| Greedy | 11,34 % | 5,26 % | 178,0× RT |

La model card indica además que la v1 obtenía 12,00 % de WER / 5,50 % de CER en greedy sobre WorldSpeech-dev, por lo que la v2 mejora -0,66 puntos porcentuales. No se han publicado resultados de benchmarks frente a otros modelos ASR de terceros en la información disponible.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 927 MB de pesos, más memoria de activaciones y del procesador de audio; cabe holgadamente en cualquier GPU con 4 GB de VRAM o más.
- GPU recomendadas: NVIDIA A100 SXM4 80 GB es la plataforma de referencia de los benchmarks (155–178× tiempo real en greedy, 60–65× con `beam=4`); por tamaño, el modelo cabe en RTX 3060/4060, RTX 4090, L4, T4 o A10 sin problemas.
- Apple Silicon: build MLX de 8 bits de 539 MB con ~75–85× tiempo real.
- Navegador: build ONNX offline con WebGPU/WASM, 399 MB (`q4f16`) o 544 MB (`q4`).
- Opciones de despliegue: `transformers` (repo principal en safetensors), MLX (build específico), ONNX Runtime Web (build específico). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son el entorno habitual para un modelo ASR de este tipo.
- Latencia y throughput: los únicos datos publicados son los factores de tiempo real en A100 y Apple Silicon indicados arriba; no hay cifras de latencia por enunciado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS-az | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mammadsh/cohere-transcribe-2.0-nano-az (v2) | 472.762.743 (metadatos); 456M según model card | no disponible | 13,21 % greedy / 12,68 % beam=4 | Apache 2.0 | Hugging Face (transformers, MLX, ONNX) |
| mammadsh/cohere-transcribe-2.0-nano-az (v1) | 456M | no disponible | 14,71 % greedy / 14,19 % beam=4 | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ekremcet/cohere-transcribe-2.0-nano-tr (base secundario) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos base ni de otros sistemas ASR de azerbaiyano en la información proporcionada, por lo que la comparativa cuantitativa queda limitada a las versiones v1 y v2 del propio modelo.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en azerbaiyano (`az`); no se declara soporte para otros idiomas.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); conviene reproducirlos antes de usarlos como referencia en producción.
- El WER en torno al 11–13 % implica un porcentaje notable de errores de transcripción; para dominios muy específicos (terminología técnica, nombres propios, acentos no representados en el corpus) el rendimiento puede degradarse.
- El corpus de entrenamiento incluye datos TTS y clips pseudo-etiquetados de WorldSpeech, lo que puede introducir sesgos hacia estilos de habla sintéticos o de radiodifusión y no garantiza cobertura uniforme de todos los dialectos o registros del azerbaiyano.
- La model card no documenta evaluación de sesgos, robustez frente a ruido ni comportamiento con audio de baja calidad.
- La longitud máxima de audio procesable y el comportamiento con enunciados muy largos no están documentados; en evaluación se usó `max_new_tokens=512` para evitar truncamientos.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y los datasets empleados pueden tener condiciones propias que conviene revisar antes de un despliegue comercial.
- El repositorio tiene muy poca tracción (70 descargas y 0 likes en el momento de la consulta), por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo base secundario: https://huggingface.co/ekremcet/cohere-transcribe-2.0-nano-tr
- Build MLX 8 bits: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-mlx-8bit
- Build ONNX: https://huggingface.co/mammadsh/cohere-transcribe-2.0-nano-az-ONNX
- Dataset FLEURS azerbaiyano: https://huggingface.co/datasets/LocalDoc/fleurs-azerbaijani-asr
- Dataset WorldSpeech: https://huggingface.co/datasets/disco-eth/WorldSpeech
- Dataset Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0

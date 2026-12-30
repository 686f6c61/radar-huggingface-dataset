# JacobLinCool/TEA-ASR-2612-exp-2B

## Resumen

TEA-ASR-2612-exp-2B es un modelo de reconocimiento automático de voz (ASR) especializado en mandarín de Taiwán y en habla mixta mandarín-inglés, desarrollado por JacobLinCool y publicado en Hugging Face el 26 de diciembre de 2026. Se trata de un fine-tuning de CohereLabs/cohere-transcribe-2.0, con 2.147.268.983 parámetros en un único fichero de pesos safetensors (8,7 GB de repositorio). Su tarea principal es transcribir audio de 16 kHz mono a chino tradicional, conservando los términos en inglés que aparecen dentro de la misma frase, un escenario frecuente en reuniones técnicas, clases universitarias y discusiones de ingeniería en Taiwán.

El modelo resuelve tres problemas concretos del ASR convencional en este dominio: la normalización errónea de caracteres tradicionales frente a simplificados, la degradación en code-switching mandarín-inglés y el sesgo de vocabulario en términos técnicos. Para ello incorpora soporte opcional de listas de hotwords con ajuste de logits, transcripción incremental en streaming con ventanas de hasta 12 segundos y un modo de decodificación con restricción estricta UTF-8. La arquitectura declarada en los metadatos es `cohere_asr_v2`, orientada a la decodificación secuencia-a-secuencia sobre audio segmentado, y el modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial.

Su relevancia radica en que cubres un nicho poco atendido por los modelos ASR multilingües generalistas, que suelen convertir mandarín de Taiwán a caracteres simplificados y fallan en habla mixta. El autor publica además una variante Nano para dispositivos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (encoder-decoder de ASR, seq2seq) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventanas de streaming de hasta 12 s con solapamiento de 2,4 s y límite de 512 tokens generados por segmento |
| Tipos de cuantizacion | no disponible (ejemplos oficiales en BF16) |
| Idiomas soportados | zh, en (mandarín de Taiwán y habla mixta mandarín-inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 8,7 GB) |

Otros datos técnicos: pipeline `automatic-speech-recognition`, librería `transformers`, entrada de audio de 16 kHz mono, `attn_implementation="sdpa"`, `trust_remote_code=False`. Dependencias de los ejemplos oficiales: Python 3.12, PyTorch 2.9.1, Transformers 5.27.1, tokenizers 0.23.3, huggingface_hub 2.8.0, soundfile 0.14.0, numpy 2.3.5, scipy 1.18.1, safetensors 0.8.0.

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0, un checkpoint de ASR secuencia-a-secuencia con codificador de audio y decodificador autorregresivo (metadato `cohere_asr_v2`), y se somete a un proceso de fine-tuning para adaptarlo al mandarín de Taiwán, la escritura en chino tradicional y el code-switching con inglés. El autor no detalla en la model card el número de tokens de audio empleados, la proporción por idioma ni si hubo etapas de RLHF o DPO; esos datos no están disponibles.

Los datos declarados en los metadatos del repositorio son ocho conjuntos: JacobLinCool/TEA-ASR-Synthetic-Speech, JacobLinCool/common_voice_19_0_zh-TW, CAiRE/ASCEND, openslr/librispeech_asr, google/fleurs, ky552/ML2021_ASR_ST, shenyunhang/AISHELL-4 y, implícitamente en las evaluaciones, TaiMECS y CSZS. La combinación cubre voz sintética taiwanesa, Common Voice zh-TW, habla elevada y code-switching (ASCEND), inglés (LibriSpeech), ASR multilingüe (FLEURS) y reuniones en campo lejano (AISHELL-4). La model card señala explícitamente que la evaluación de "遠場會議" incluye 20 reuniones de test de AISHELL-4 más 8 reuniones retenidas del entrenamiento.

Las innovaciones prácticas destacadas son tres: (1) estímulo de hotwords sobre los logits del decodificador, con intensidad configurable (2,0 por defecto) y coincidencia por prefijo de vocabulario, para favorecer términos como nombres propios o tecnología; (2) transcripción incremental en streaming, que cada 0,48 s recalcula sobre una ventana de hasta 12 s con solapamiento de 2,4 s y emite JSON con `committed_delta`, `partial`, `final` y `truncated`; y (3) una guarda UTF-8 (`UTF8Guard`) que restringe los tokens candidatos para que la salida nunca quede con secuencias de bytes inválidas, a cambio de mayor coste de cómputo y posible cambio en los resultados. El modelo no usa `remote_code`: los ejemplos de hotwords y streaming son programas locales incluidos en el repositorio.

## Capacidades

- Transcripción verbatim a chino tradicional (正體中文) de mandarín de Taiwán, con preservación de términos en inglés dentro de la misma frase.
- Detección automática de idioma cuando se pasa `language=None`.
- Segmentación automática de grabaciones largas por parte del procesador y reconstrucción del texto mediante `audio_chunk_index`.
- Hotwords personalizables por línea de comandos (`--hotword`) o fichero UTF-8 (`--hotword-file`), con fuerza ajustable.
- Streaming incremental con ventanas de 12 s, solapamiento de 2,4 s y actualizaciones cada 0,48 s sobre PCM 16 kHz 16-bit little-endian.
- Decodificación restrictiva con `UTF8Guard` para garantizar UTF-8 válido en la salida.
- Modo de evaluación con búsqueda en haz de 3 (beam search) según `generation_config.json`.
- Evaluación específicamente diseñada para habla mixta: métricas MER (content y preserving-glyph), y WER sobre palabras inglesas.
- Ejecución en CPU y GPU (`--device cpu` o `--device cuda`; en CPU se retira `--cuda-graph`).
- No se declara soporte de tool calling, agentes, visión, audio generativo ni modo "thinking".

## Casos de uso

- Transcripción de reuniones técnicas en Taiwán: el modelo acepta audio de 16 kHz mono y segmenta automáticamente; su entrenamiento sobre AISHELL-4 y voces taiwanesas permite generar actas con términos ingleses intactos (por ejemplo, "PyTorch", "GPU"), algo que los modelos simplificados suelen corromper.
- Generación de subtítulos para clases universitarias en mandarín: el autor evalúa sobre "臺大課程中英混語" con MER del 10,83 %, lo que indica que el modelo está ajustado a discurso académico mixto y puede alimentar pipelines de subtitulado offline.
- Atención al cliente en sector tecnológico taiwanés: el soporte de hotwords permite forzar el reconocimiento de nombres de producto, marcas y siglas, reduciendo errores en vocabulario fuera de dominio.
- Asistentes de voz en streaming: el modo incremental con ventanas de 12 s y actualizaciones cada 0,48 s es adecuado para interfaces de dictado o subtitulado en vivo, con confirmación incremental (`committed_delta`) y texto parcial (`partial`) reemplazable.
- Post-procesado de grabaciones de campo lejano: aunque el rendimiento cae (MER 12,51 % en reuniones AISHELL-4 y 44,07 % en voz solapada), el modelo puede usarse en modo offline para generar borradores que luego se revisan manualmente.
- Reconocimiento de habla inglesa en entornos multilingües: las métricas en LibriSpeech (WER 1,56 %) indican calidad suficiente para transcribir turnos en inglés dentro de conversaciones mixtas, sin cambiar de modelo.
- Búsqueda y catalogación de archivos de audio: con transcripción verbatim y salida UTF-8 garantizada, el modelo sirve para indexar archivos históricos y generar embeddings textuales para búsqueda.

## Benchmarks y rendimiento

Evaluación offline con búsqueda en haz de 3, sin hotwords ni guarda UTF-8, según `generation_config.json`. Límite de 512 tokens generados por segmento (incluida la prompt). Métricas: MER de contenido, MER preservando glifos (distingue tradicional/simplificado) y WER solo sobre palabras inglesas. Cuanto menor, mejor.

| Evaluacion | Segmentos | MER contenido | MER glifos | WER ingles |
|---|---:|---:|---:|---:|
| TEA sintetica | 4.824 | 2,41 % | 2,45 % | 1,69 % |
| TEA voz normal | 2.412 | 1,32 % | 1,36 % | 1,21 % |
| TEA voz susurrada | 2.412 | 3,50 % | 3,54 % | 2,17 % |
| TEA mixta zh-en | 2.302 | 2,08 % | 2,11 % | 1,54 % |
| TaiMECS | 100 | 1,50 % | 1,76 % | 4,92 % |
| TaiMECS hablante real | 20 | 0,76 % | 0,91 % | no disponible |
| TaiMECS sintetica | 80 | 1,68 % | 1,96 % | 6,32 % |
| Universidad de Taiwan (mixta) | 862 | 10,83 % | 10,86 % | 25,78 % |
| CSZS | 3.176 | 12,95 % | 26,49 % | 10,46 % |
| CSZS (>=8 palabras inglesas seguidas) | 1.173 | 14,80 % | 22,55 % | 10,20 % |
| ASCEND mixto | 379 | 10,83 % | 32,90 % | 25,00 % |
| ASCEND frase unica | 488 | 11,34 % | 32,14 % | 23,23 % |
| ASCEND segmentos continuos | 146 | 9,63 % | 30,54 % | 18,33 % |
| AISHELL-4 reunion campo lejano | 800 | 12,51 % | 25,49 % | no disponible |
| Dos hablantes alternancia | 384 | 14,71 % | 22,85 % | 8,87 % |
| Voz solapada (solo hablante en primer plano) | 128 | 44,07 % | 48,77 % | 47,25 % |
| LibriSpeech ingles | 2.420 | 1,57 % | 1,57 % | 1,56 % |

Notas de la model card aportadas por el autor: TEA合成语音 incluye 2.412 frases de voz normal y susurrada; "臺大混語" proviene de un único hablante; CSZS "長英文組" se selecciona filtrando frases con al menos 8 palabras inglesas consecutivas, con WER contabilizado sobre todas las palabras inglesas; el conjunto de reuniones de campo lejano combina 20 reuniones de test de AISHELL-4 y 8 retenidas del entrenamiento; el test de dos hablantes cubre 128 pares con tres niveles de volumen relativo, ambos hablantes como referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2.147.268.983 parámetros, el checkpoint BF16 ocupa aproximadamente 4,3 GB en disco (repo de 8,7 GB por incluir ficheros adicionales), y en BF16 encaja holgadamente en GPUs con >= 8 GB de VRAM.
- GPU recomendadas: no las especifica el autor. Por tamaño, modelos como A100/H100, RTX 4090/A6000 o L4/RTX A4000 son aptos para inferencia y evaluación; la model card solo menciona "GPU 功能测试" para UTF8Guard con hotwords sobre 6 segmentos de voz de dos hablantes.
- Compatibilidad con GPU de consumo: probable en tarjetas con >= 8 GB de VRAM en BF16; sin cuantizaciones documentadas, no es posible confirmar rendimiento en tarjetas de menos VRAM. Existe la variante TEA-ASR-2612-exp-Nano para "dispositivos con memoria limitada".
- Despliegue: modelos cargados con `transformers` (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`, `attn_implementation="sdpa"`). Ejecución en CPU con `--device cpu` (sin `--cuda-graph`). El autor no documenta integración con vLLM, llama.cpp o TGI; el wrapper `examples` del repo permite hotwords, streaming PCM y decodificación UTF-8 estricta.
- Latencia y throughput: no disponibles. El streaming emite candidatos cada 0,48 s y el modo UTF8Guard "puede aumentar el tiempo de cómputo".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Notas |
|---|---:|---|---|---|
| TEA-ASR-2612-exp-2B | 2.147.268.983 | Streaming por ventanas de hasta 12 s; 512 tokens por segmento | apache-2.0 | Especializado en mandarín de Taiwán, chino tradicional y mixto con inglés |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible | Checkpoint base del que parte el fine-tuning |
| TEA-ASR-2612-exp-Nano | no disponible | no disponible | no disponible | Variante del mismo autor para memoria limitada |
| Otros ASR multilingües open source (FLEURS/LibriSpeech) | no disponible | no disponible | no disponible | Comparativa numérica no disponible en el material |

No hay cifras comparativas frente a competidores en los datos disponibles; la única comparación interna son las métricas del propio modelo y la existencia de la variante Nano.

## Limitaciones y advertencias

- Riesgo de alucinación con hotwords: la model card advierte que un estímulo demasiado fuerte puede insertar palabras no dichas en la transcripción.
- Rendimiento degradado en habla solapada: MER de 44,07 % y WER inglés de 47,25 % con múltiples voces activas; el modelo no hace separación de hablantes ni diarización.
- Pérdida de glifos en code-switching: en ASCEND la diferencia entre MER de contenido (10,83 %) y MER preservando glifos (32,90 %) indica conversión frecuente de tradicional a simplificado.
- Truncamiento: el límite de 512 tokens generados por segmento (incluida la prompt) puede dejar frases finales incompletas si no se segmenta por pausas; se recomienda verificar el final de cada transcripción.
- Dependencia de la normalización: la evaluación aplica NFKC, minúsculas y elimina puntuación y espacios, por lo que el texto crudo del modelo puede contener puntuación distinta.
- Idioma: el modelo está entrenado para zh (mandarín de Taiwán) e inglés; no se declara soporte para mandarín continental estándar, cantonés ni otras lenguas chinas.
- Guarda UTF-8: el modo estricto añade cómputo y puede alterar el resultado de reconocimiento; en la prueba GPU el autor solo comprueba formato y terminación, no precisión.
- Licencia Apache 2.0: uso comercial permitido, pero debe conservarse el aviso de licencia y atribución; no se declara tratamiento de datos personales ni cumplimiento RGPD.
- No se documentan cuantizaciones ni versiones GGUF, lo que limita el despliegue en hardware sin GPU de gama alta.
- Al ser un modelo experimental (`exp`), el autor no garantiza estabilidad de API ni soporte continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B
- Variante Nano: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-Nano
- Checkpoint base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Ejemplos del repositorio (hotwords, streaming): https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B/tree/main/examples
- Fichero de dependencias: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B/blob/main/requirements.txt
- Configuración de generación: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B/blob/main/generation_config.json
- Dataset propio: https://huggingface.co/datasets/JacobLinCool/TEA-ASR-Synthetic-Speech
- Common Voice zh-TW: https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW
- ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- FLEURS: https://huggingface.co/datasets/google/fleurs
- ML2021 ASR: https://huggingface.co/datasets/ky552/ML2021_ASR_ST
- AISHELL-4: https://huggingface.co/datasets/shenyunhang/AISHELL-4

# kindlingai/Qwen3-ASR-1.7B-exlr8-k4

## Resumen

Qwen3-ASR-1.7B-exlr8-k4 es una cuantizacion de 4 bits del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, publicada por el usuario kindlingai bajo el formato propietario exlr8-v2 (esquema exlr8-e4m3-v2). El modelo base, desarrollado por el equipo Qwen de Alibaba, resuelve la transcripcion de audio a texto multilingue con identificacion automatica de idioma, cubriendo 30 idiomas y 22 dialectos chinos. Esta version comprimida reduce el peso en disco de 4,70 GB a 1,61 GB (2,92 veces menor) manteniendo una paridad casi total con la referencia BF16.

La relevancia de esta ficha radica en que demuestra una tecnica de cuantizacion poco habitual: codigos trellis con tile 16x16 y redondeo de codebook en FP8 E4M3 dentro de la busqueda de Viterbi, resuelta mediante LDLQ contra hessianos de calibracion calculados con audio real multilingue. El resultado es un modelo de 1,71B parametros efectivos almacenados a 4,01 bits por peso en las matrices trellis, con una tasa global de 5,47 bpw incluyendo embeddings y cabeza LM en FP8.

El modelo conserva la arquitectura completa del original: un encoder de audio convolucional mas transformer de 24 capas y un decoder de texto Qwen3 de 28 capas con atencion GQA, contexto de 65.536 posiciones y vocabulario de 151.936 tokens. Es una opcion adecuada para despliegue de ASR en entornos con VRAM limitada, aunque su adopcion depende de que exista soporte para el formato exlr8 en el ecosistema de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio (3 capas conv 2D + 24 capas transformer) + decoder de texto Qwen3 de 28 capas con GQA |
| Parametros totales | 2.349.217.408 parametros almacenados en BF16 en el checkpoint base; 1.708.654.592 en matrices trellis cuantizadas + 622.329.856 en FP8 + 13.631.488 en int4 + 4.601.472 copiados en BF16 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 posiciones (max_position_embeddings del decoder) |
| Tipos de cuantizacion | Trellis K4 (341 matrices, 4,01 bpw), int4_g32 (2 matrices), FP8_ROW (embeddings y lm_head), BF16 (363 tensores copiados verbatim) |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos segun la model card; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (54 archivos alineados a 64 KiB, con checksums XXH64 y SHA-256) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B combina un encoder de audio con frontend convolucional de 3 capas 2D (128 bins mel, downsample_hidden_size=480), una capa conv_out de 7680 a 1024, y 24 capas transformer con d_model=1024, encoder_ffn_dim=4096, 16 cabezas y activacion GELU. Las proyecciones proj1 y proj2 conectan 1024 a 1024 y luego a 2048. El decoder de texto es un transformer Qwen3 de 28 capas con hidden_size=2048, intermediate_size=6144, 16 cabezas de query y 8 de KV (GQA), head_dim=128, QK-norm, M-RoPE 3D intercalado con dimensiones [24, 20, 20] y vocabulario de 151.936 tokens.

Esta version cuantizada se genero mediante calibracion con hessianos H = suma de x transpuesta por x, acumulados en FP64 con TF32 desactivado, a partir de pases forward completos de audio a texto sobre 34 fuentes de habla en 20 idiomas, extraidas de cinco datasets Parquet abiertos (LibriSpeech, AMI, FLEURS, Multilingual LibriSpeech y CoVoST2). El split de calibracion contuvo 2.810 utterances (8,56 horas, 401.219 frames del encoder de audio, 573.040 tokens de texto) y el split held-out disjunto 192 utterances (34,7 minutos), particionado deterministicamente por utterance con xxh64 % 16 == 0.

La innovacion tecnica principal es el uso de codigos trellis K4 con tiles de 16x16 y redondeo del codebook en FP8 E4M3 dentro de la busqueda de Viterbi, resuelto con LDLQ contra los hessianos de calibracion. Dos matrices se sustituyeron por int4_g32 al obtener menor error held-out: audio layer 0 self_attn.k_proj (error 5,129e-5 frente a 5,450e-5) y text layer 2 mlp.down_proj (4,823e-6 frente a 7,202e-5, 14,9 veces menor), esta ultima para gestionar el canal de activacion masiva del SwiGLU en la capa 2. Los embeddings y la cabeza LM se almacenan en FP8_ROW con NMSE de 6,999e-4.

## Capacidades

- Reconocimiento automatico del habla multilingue en 30 idiomas y 22 dialectos chinos.
- Identificacion automatica de idioma (language identification) preservada respecto al modelo base.
- Transcripcion de audio a texto con contexto de hasta 65.536 posiciones en el decoder.
- Procesamiento de audio con frontend convolucional de 128 bins mel y downsampling a 1024 dimensiones.
- Capacidades de razonamiento y generacion de texto heredadas del decoder Qwen3 subyacente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona tensores bajo el prefijo thinker, pero no se detalla un modo de razonamiento explicito.
- Capacidades de vision o audio mas alla de ASR: no disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar audio de reuniones multilingues y generar transcripciones con identificacion de idioma, aprovechando el contexto de 65.536 posiciones para sesiones largas y el encoder de 24 capas para calidad en audio de sala (calibrado con AMI).
- Subtitulado automatico de video: integrable en pipelines de postproduccion para generar subtitulos en 30 idiomas, con un peso en disco de 1,61 GB que permite desplegarlo en servidores modestos o incluso en estaciones de trabajo con una sola GPU consumer.
- Atencion al cliente por voz: transcripcion en tiempo real de llamadas en multiples idiomas, con la ventaja de que el modelo identifica el idioma automaticamente sin necesidad de un clasificador previo.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de archivos de audio para indexacion y busqueda textual, donde el reducido tamano del modelo permite procesar grandes volumenes con menor coste de almacenamiento y memoria.
- Investigacion en ASR multilingue: el modelo sirve como referencia cuantizada para estudiar el impacto de tecnicas trellis en tareas de reconocimiento de habla, con hessianos de calibracion documentados y splits held-out reproducibles.
- Asistentes de voz embebidos: con 1,61 GB de pesos, es viable en dispositivos con GPU de gama media o en CPU mediante librerias compatibles, para transcripcion local sin dependencia de la nube.
- Transcripcion de dialectos chinos: cubre 22 dialectos, util para aplicaciones de dictado o atencion telefonica en regiones con variacion dialectal significativa.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar de ASR (WER, CER) sobre conjuntos como LibriSpeech test-clean/test-other, Common Voice o FLEURS. Los datos publicados son metricas internas de cuantizacion y paridad con la referencia BF16.

| Metrica | Referencia BF16 | exlr8 K4 calibrado | Delta |
|---|---|---|---|
| Tamano en disco (safetensors) | 4,70 GB (4,38 GiB) | 1,61 GB (1,50 GiB) | 2,92 veces menor |
| Bitrate efectivo | 16,00 bpw | 5,47 bpw (5,10 payload) | 4,01 bpw en lineales trellis |
| Error hessiano held-out (n=343) | 0,0000 | 6,462e-4 mediana (6,203e-4 gmean) | maximo 2,299e-3 |
| Paridad multilingue no vista (EN/ZH/JA/FR) | 1,0000 | 0,9942–0,9975 coseno TF | 100,0% top-1 y 4/4 coincidencia greedy exacta |

Desglose del error hessiano held-out por grupo:

| Grupo | Matrices | Mezcla de formatos | Mediana herr | Maximo herr |
|---|---|---|---|---|
| Audio (24 capas) | 144 | 143 trellis + 1 int4_g32 | 6,512e-4 | 2,299e-3 |
| Texto (28 capas) | 196 | 195 trellis + 1 int4_g32 | 6,361e-4 | 2,078e-3 |
| Global (proyecciones audio) | 3 | 3 trellis | 5,761e-4 | 1,670e-3 |
| Todas las calibradas | 343 | 341 trellis + 2 int4_g32 | 6,462e-4 | 2,299e-3 |

No se han publicado resultados de benchmarks de WER/CER en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7–2,5 GB para los pesos en el formato exlr8 K4, mas overhead de activaciones y cache KV. Para contexto completo de 65.536 posiciones, la cache KV del decoder (28 capas, 8 cabezas KV, head_dim 128) anade varios GB adicionales.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para despliegues de produccion con contexto largo. Para inferencia con contexto corto, una RTX 3060 de 12 GB o RTX 4070 es suficiente.
- Cabe en GPU consumer: si, en modelos con al menos 6–8 GB de VRAM para contexto moderado; con contexto completo se recomienda 16 GB o mas.
- Opciones de despliegue: el formato exlr8-v2 es propietario de la libreria exlr8, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion previa a safetensors estandar o GGUF. La model card no documenta herramientas de conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-exlr8-k4 (este) | 2,35B almacenados (1,71B en trellis) | 65.536 | 30 idiomas + 22 dialectos | Apache 2.0 | Safetensors exlr8-v2 |
| Qwen/Qwen3-ASR-1.7B (base) | 2,35B | 65.536 | 30 idiomas + 22 dialectos | Apache 2.0 | Safetensors BF16 |
| Whisper large-v3 | 1,55B | 448 tokens de audio (30 s) | ~99 idiomas | MIT | Safetensors, GGUF, etc. |
| Whisper large-v3-turbo | 809M | 448 tokens de audio (30 s) | ~99 idiomas | MIT | Safetensors, GGUF, etc. |

El modelo base Qwen3-ASR-1.7B es la referencia directa: misma arquitectura y capacidades, pero con pesos BF16 de 4,70 GB. Whisper large-v3 ofrece mayor cobertura de idiomas pero menor longitud de contexto por ventana y no dispone de identificacion automatica de idioma integrada de la misma forma. Whisper large-v3-turbo es mas ligero (809M) pero con menor precision en idiomas de bajos recursos. Los datos de WER comparativos entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El formato exlr8-v2 es propietario de la libreria exlr8; la integracion con frameworks estandar de inferencia (vLLM, llama.cpp, TGI, Ollama) no esta documentada y probablemente requiera conversion.
- La cuantizacion introduce un error hessiano held-out de mediana 6,462e-4 y maximo 2,299e-3; aunque la paridad multilingue es alta (0,9942–0,9975 coseno TF), no se han publicado metricas de WER para confirmar el impacto en calidad de transcripcion real.
- La calibracion cubre 20 idiomas de los 30 soportados; los idiomas no representados en el split de calibracion pueden sufrir mayor degradacion.
- No se dispone de lista explicita de los 30 idiomas ni de los 22 dialectos chinos en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la model card; los modelos ASR pueden generar texto plausible en segmentos de silencio o ruido.
- Sesgos conocidos: no documentados; el modelo base Qwen3 puede heredar sesgos de sus datos de entrenamiento, no especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del formato exlr8 y de la libreria asociada no se detalla en la informacion disponible.
- El checkpoint tiene solo 25 descargas y 0 likes, lo que indica poca validacion por parte de la comunidad.
- La fecha de creacion (2026-12-02) es posterior a la fecha actual en algunos contextos; verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Qwen3-ASR-1.7B-exlr8-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Commit del modelo base referenciado: 7278e1e70fe206f11671096ffdd38061171dd6e5
- Datasets de calibracion: openslr/librispeech_asr, edinburghcstr/ami, google/fleurs, facebook/multilingual_librispeech, fixie-ai/covost2
- Paper, blog o repositorio de la tecnica exlr8: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada

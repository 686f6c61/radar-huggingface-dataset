# Haki0x/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 en formato GGUF es una cuantizacion del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0, publicado por el usuario Haki0x. El modelo original, de 2.147 millones de parametros, esta disenado para transcripcion multilingue en 14 idiomas con marcas de tiempo a nivel de palabra cada 10 ms. Esta version GGUF esta pensada para ejecutarse con transcribe.cpp, una implementacion en C++ optimizada para inferencia local y en GPU.

La relevancia de esta publicacion reside en su estrategia de cuantizacion selectiva de precision mixta: mantiene las capas de atencion y convolucion en Q8_0 mientras reduce unicamente las proyecciones FFN del encoder a Q4_K, logrando un archivo de 1.532 GiB (2,64x mas pequeno que el BF16) sin degradacion medible del WER ni deriva en las marcas de tiempo. Es una opcion practica para desplegar transcripcion de alta calidad en hardware de consumo.

El modelo cubre arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino, con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + decoder autorregresivo, con cabezas duales de alineacion CTC y de fronteras de palabra |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0-FFN-Q4_K (mixta), Q4_K_M; variante nano en BF16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Conformer de 2.15B parametros con un encoder compuesto por 48 bloques Conformer, cada uno con atencion self-attention, convolucion Conformer y un FFN Macaron SwiGLU. Incorpora un subsampling de audio mediante 8 capas Conv2d y un decoder autorregresivo de 8 capas con embeddings compartidos (tied embeddings). La innovacion clave para transcripcion es la presencia de cabezas duales de alineacion: una cabeza CTC y una cabeza de fronteras de palabra, que permiten generar marcas de tiempo precisas a 10 ms por palabra.

No se dispone de informacion detallada sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del autor de la cuantizacion se centra en el proceso de cuantizacion y en los benchmarks de rendimiento, no en los detalles del entrenamiento original.

La cuantizacion selective mixed-precision aplica Q8_0 como base (8,50 bpw) y sobrescribe unicamente las 48 proyecciones lineales FFN del encoder Macaron SwiGLU (1.415,6M parametros, 288 tensores) a Q4_K (4,50 bpw) mediante una regex de tensor-type. Las cabezas de alineacion dual (CTC y fronteras de palabra, 21,2M parametros) se mantienen en F32 para preservar la exactitud de las marcas de tiempo, lo que explica el tamano final de 1.568,4 MiB frente a los ~1.502 MiB teoricos.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas con una sola pasada.
- Generacion de marcas de tiempo a nivel de palabra con resolucion de 10 ms y deriva de 0,0 ms mediana y 0,0 ms p95 respecto a BF16.
- Transcripcion de audio con soporte de modo batch en LibriSpeech y FLEURS.
- Capacidad de ejecucion en CPU y GPU mediante transcribe.cpp.
- Soporte de cuantizacion mixta por tensor para equilibrar tamano y precision.
- No se menciona soporte de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado automatico de video: el modelo genera marcas de tiempo por palabra cada 10 ms, lo que permite crear subtitulos sincronizados con precision para plataformas de video y accesibilidad.
- Transcripcion de reuniones y actas: con 14 idiomas y contexto de audio por clip, se puede procesar grabaciones de reuniones multilingues y obtener texto con timestamps para revisiones posteriores.
- Atencion al cliente basada en voz: integrado en pipelines de ASR, permite transcribir llamadas en tiempo real o diferido para analisis de calidad y generacion de resumenes.
- Investigacion linguistica y corpus: la precision de las fronteras de palabra y el soporte de 14 idiomas lo hacen util para anotacion automatica de corpus orales y estudios foneticos.
- Despliegue en dispositivos de borde: la version Q4_K_M de 1,31 GiB y la variante nano de 0,88 GiB permiten ejecutar transcripcion en equipos con recursos limitados, como mini-PC o portatiles sin GPU dedicada.
- Archivado y busqueda de contenido audiovisual: transcribir grandes volumenes de audio con RTFx de ~94-97x en una RTX PRO 6000 permite indexar y buscar por palabras clave en bibliotecas de medios.
- Accesibilidad en tiempo real: la baja latencia (171-183 ms por clip en la GPU de referencia) posibilita sistemas de transcripcion en vivo para personas con discapacidad auditiva.

## Benchmarks y rendimiento

Resultados publicados por el autor en una NVIDIA RTX PRO 6000 Blackwell (CUDA sm_120a) con transcribe.cpp, sobre 628 clips (~106,5 minutos de audio):

| Arm | WER | CER | Delta vs Ref (pp) | Exact Match | RTFx | ms/clip | Deriva TS (med/p95 ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0-BF16 | 10,33% | 6,52% | ref | 100,0% | 90,7x | 183 | — |
| 2.0-Q8_0 | 10,33% | 6,52% | +0,00 | 96,4% | 96,9x | 171 | 0,0 / 0,0 |
| 2.0-Q8_0-FFN-Q4_K | 10,33% | 6,52% | +0,00 | 92,9% | 94,1x | no disponible | 0,0 / 0,0 |

Los datos corresponden al conjunto oficial de 14 idiomas (28 clips, 488,4 s). No se han publicado en la informacion disponible los resultados desglosados de LibriSpeech test-clean, test-other ni FLEURS italiano para todas las variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GiB para Q8_0-FFN-Q4_K, 1,3 GiB para Q4_K_M, 2,2 GiB para Q8_0 y 4,0 GiB para BF16 (tamanos de archivo; la VRAM real depende del runtime y del batch).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (referencia de benchmark), A100, H100 para maxima velocidad; RTX 4090, RTX 3090 y GPUs consumer con 4-8 GB de VRAM para las variantes cuantizadas.
- Cabe en GPU consumer: si, las variantes Q4_K_M y Q8_0-FFN-Q4_K caben en GPUs con 2 GB o mas de VRAM; la variante nano BF16 (0,88 GiB) cabe en practicamente cualquier GPU moderna.
- Opciones de despliegue: transcribe.cpp (unica libreria indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 90,7x (BF16), 96,9x (Q8_0) y 94,1x (Q8_0-FFN-Q4_K) en la RTX PRO 6000 Blackwell; 171-183 ms por clip en los casos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|---|
| Cohere Transcribe 2.0 (este, Q8_0-FFN-Q4_K) | 2,15B | 14 | no disponible | Apache 2.0 | GGUF | 1,53 GiB, WER 10,33% en 14 idiomas, timestamps 10 ms |
| Cohere Transcribe 2.0 nano BF16 | 0,456B | no disponible | no disponible | Apache 2.0 | GGUF | 0,88 GiB, variante reducida del mismo modelo base |
| Cohere Transcribe 2.0 BF16 (referencia) | 2,15B | 14 | no disponible | Apache 2.0 | GGUF | 4,04 GiB, referencia de calidad |

No se dispone de datos de otros modelos ASR comparables (por ejemplo Whisper o similares) en la informacion proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- El WER del 10,33% en el conjunto oficial de 14 idiomas indica que la transcripcion no es perfecta; el rendimiento puede variar significativamente segun el idioma, el acento y la calidad del audio.
- No se han publicado datos de sesgo ni de robustez ante ruido de fondo, solapamiento de hablantes o audio de baja calidad.
- La deriva de marcas de tiempo se ha medido como 0,0 ms frente a BF16, pero no se garantiza en todos los entornos de ejecucion ni con todas las configuraciones de batch.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en esta ficha.
- El modelo esta disenado exclusivamente para ASR; no soporta generacion de texto general, razonamiento, codigo ni tool calling.
- La cuantizacion Q4_K_M puede degradar la precision en comparacion con Q8_0-FFN-Q4_K; el autor no publica WER para esa variante en la informacion disponible.
- La dependencia de transcribe.cpp limita las opciones de despliegue frente a otros runtimes mas extendidos.
- El modelo se publico en diciembre de 2026 y cuenta con pocas descargas (1.481) y un solo like, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Haki0x/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- GGUF de referencia BF16: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- GGUF nano BF16: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Script de parche para tensor-type: scripts/patch_transcribe_quantize_tensor_type.py (incluido en el repositorio de la cuantizacion)

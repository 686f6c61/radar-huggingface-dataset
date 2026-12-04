# handy-computer/nemotron-labs-unified-asr-0.6b-gguf

## Resumen

Nemotron-Labs-Unified-ASR-0.6b es un modelo de reconocimiento automatico del habla (ASR) multilingue desarrollado por NVIDIA Labs, publicado originalmente como pesos NeMo y distribuido aqui en formato GGUF por el usuario handy-computer para su uso con el runtime transcribe.cpp. Cubre 25 idiomas europeos con puntuacion y capitalizacion automaticas, y su rasgo diferencial es que unifica inferencia offline y streaming en un unico modelo, con una latencia algoritmica minima de 160 ms.

La arquitectura combina un encoder FastConformer con un decoder RNN-T condicionado por un prompt de idioma, lo que permite seleccionar la lengua de origen por llamada o dejar que el modelo la detecte automaticamente. Con 626.702.592 parametros, se situa en la gama de 0,6B, un tamano que permite ejecucion en CPU y en GPUs de consumo con cuantizaciones de menos de 1 GB.

Es relevante ahora porque demuestra que un modelo ASR pequeno puede ofrecer calidad competitiva (1,69 % de WER en LibriSpeech test-clean con Q4_K_M) manteniendo un rendimiento en tiempo real muy superior al necesario tanto en CPU como en Metal y Vulkan, lo que lo hace viable para transcripcion en dispositivo sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + RNN-T (decoder) con prompt de idioma |
| Parametros totales | 626.702.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | GGUF (runtime transcribe.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es la version multilingue de Parakeet-unified-en-0.6b. El encoder es un FastConformer, una variante de Conformer con atencion por bloques que reduce el coste computacional, y el decoder es un RNN-T transductor condicionado por un prompt de idioma que selecciona la lengua de salida. La innovacion principal es el entrenamiento unificado para modos offline y streaming en un solo conjunto de pesos, con una latencia algoritmica minima de 160 ms en modo streaming.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La decodificacion es greedy RNN-T sin modelo de lenguaje externo. El port a GGUF fue validado contra la referencia NeMo en el commit c19938cd de transcribe.cpp, fijando el commit upstream 023ce90 del modelo base.

## Capacidades

- Transcripcion de voz a texto multilingue en 25 idiomas europeos.
- Puntuacion y capitalizacion automaticas en la salida.
- Deteccion automatica de idioma (lang_detect: true) o seleccion manual por llamada.
- Inferencia offline completa y streaming por buffers en el mismo modelo.
- Marcas de tiempo a nivel de token (timestamps: token).
- No traduce: la salida se emite en el idioma de origen (translate: false).
- Adecuado para audio de 16 kHz mono WAV (con conversion previa desde otros formatos).

## Casos de uso

- Transcripcion de reuniones y actas: el modelo procesa audio de 16 kHz mono y devuelve texto con puntuacion y marcas de tiempo por token, lo que facilita la alineacion con hablantes y la generacion de resumenes posteriores.
- Subtitulado en directo: el modo streaming con latencia algoritmica de 160 ms permite generar subtitulos casi en tiempo real en retransmisiones o videollamadas.
- Notas de voz en aplicaciones moviles: con Q4_K_M (485 MB) cabe en dispositivos de gama media y puede ejecutarse en CPU con un factor de tiempo real de 13,01 en un Ryzen 4750U.
- Atencion al cliente con transcripcion en dispositivo: al soportar 25 idiomas y deteccion automatica, una misma instancia puede atender llamadas en varias lenguas sin enviar audio a la nube.
- Investigacion en linguistica computacional: el WER por idioma en FLEURS (desde 3,28 % en italiano hasta 29,03 % en griego) permite analizar el comportamiento del modelo por familia linguistica.
- Pipelines de accesibilidad: transcripcion de audio a texto para personas con discapacidad auditiva en entornos con requisitos de privacidad, gracias a la ejecucion local en CPU o GPU integrada.
- Procesamiento por lotes de archivos de audio: el runtime transcribe.cpp admite procesamiento batch (los benchmarks usan batch size 8) para digitalizar archivos historicos o grabaciones de call center.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 enunciados, batch 8, hint `en`, decodificacion greedy RNN-T sin LM externo):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 2,51 GB | 1,70 % |
| F16 | 1,26 GB | 1,70 % |
| Q8_0 | 740 MB | 1,69 % |
| Q6_K | 611 MB | 1,70 % |
| Q5_K_M | 549 MB | 1,71 % |
| Q4_K_M | 485 MB | 1,69 % |

Referencia NeMo en el mismo manifest: 1,70 %. La cifra autodeclarada por NVIDIA es 1,38 %, pero se calcula con el normalizador del Open ASR Leaderboard, que cuenta compuestos unidos y separados como coincidencias.

WER en FLEURS por idioma (Q8_0):

| Idioma | WER | Idioma | WER |
|---|---:|---|---:|
| it | 3,28 % | pl | 7,24 % |
| es | 3,39 % | nl | 7,75 % |
| en | 4,74 % | sk | 9,79 % |
| pt | 4,84 % | uk | 9,31 % |
| de | 5,32 % | hr | 10,44 % |
| fr | 6,21 % | ro | 10,68 % |
| ru | 7,15 % | bg | 11,60 % |
| cs | 11,63 % | fi | 12,47 % |
| sv | 15,02 % | et | 16,59 % |
| hu | 16,94 % | da | 17,89 % |
| mt | 18,28 % | lt | 19,96 % |
| lv | 21,09 % | sl | 22,63 % |
| el | 29,03 % | | |

Rendimiento en tiempo real (factor RTF, mayor es mejor):

| Plataforma | CPU | GPU/acelerador |
|---|---:|---:|
| Apple M1 | 12,48 | 34,89 (Metal) |
| Apple M4 Max | 49,66 | 205,44 (Metal) |
| AMD Ryzen 4750U | 13,01 | 23,87 (Vulkan) |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB con Q8_0 (740 MB), aproximadamente 0,5 GB con Q4_K_M (485 MB); F32 requiere unos 2,5 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA, Metal o Vulkan; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU con mas de 1 GB de memoria; tambien funciona en CPU sin GPU.
- Opciones de despliegue: transcribe.cpp (CLI oficial), compilado con CMake; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF de 12,48 en CPU de M1 y 49,66 en CPU de M4 Max; con Metal asciende a 34,89 y 205,44 respectivamente; en Ryzen 4750U, 13,01 en CPU y 23,87 con Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Unified-ASR-0.6b (este) | 626 M | 25 europeos | OpenMDW-1.1 | GGUF, safetensors | Offline + streaming unificado, WER 1,69 % en LibriSpeech test-clean |
| Parakeet-unified-en-0.6b | 0,6 B | solo ingles | no disponible | NeMo | Version monolingue del mismo modelo base |
| Modelos ASR multilingues de gran tamano (Whisper large-v3, etc.) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La informacion disponible no permite una comparacion cuantitativa con alternativas de otros desarrolladores; los datos de Parakeet-unified-en-0.6b se limitan a su existencia como predecesor monolingue.

## Limitaciones y advertencias

- No traduce: solo transcribe en el idioma de origen.
- Calidad muy desigual por idioma: el WER en FLEURS va de 3,28 % en italiano a 29,03 % en griego, lo que desaconseja su uso en griego, esloveno, letón o lituano sin validacion previa.
- Los benchmarks de WER se midieron con hint de idioma `en` y decodificacion greedy sin LM externo; el rendimiento real puede variar con otras configuraciones.
- Requiere audio de 16 kHz mono WAV; es necesario convertir previamente otros formatos con ffmpeg.
- Licencia OpenMDW-1.1: es necesario revisar los terminos completos del modelo base antes de un uso comercial.
- El repo tiene solo 10 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones de contexto en la documentacion proporcionada.
- El runtime transcribe.cpp debe compilarse desde el codigo fuente; no hay paquetes precompilados mencionados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/handy-computer/nemotron-labs-unified-asr-0.6b-gguf
- Modelo base: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b
- Commit upstream fijado: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b/commit/023ce90
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion: https://github.com/handy-computer/transcribe.cpp/tree/c19938cd
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/nemotron-labs-unified-asr-0.6b.md
- Predecesor monolingue: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Papers citados: arxiv:2604.19079, arxiv:2305.05084, arxiv:2304.09325, arxiv:2005.08100, arxiv:2505.13404

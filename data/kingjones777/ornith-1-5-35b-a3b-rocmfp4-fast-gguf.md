# kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF

## Resumen

Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF es una cuantizacion especializada en 4 bits del modelo multimodal Ornith-1.5-35B-A3B, publicada por el usuario kingjones777 en Hugging Face. El modelo base, desarrollado por ornith-ai, emplea una arquitectura MoE (mixture of experts) con 35.505.251.456 parametros totales en el checkpoint del Hub, de los cuales solo se activan 3B por token. La cuantizacion resultante ocupa aproximadamente 20,2 GB y esta disenada para ejecutarse en GPUs AMD, en particular en el chip Strix Halo (gfx1151) de Ryzen AI MAX+ 395 con 128 GB de memoria unificada.

El problema que resuelve es el de ejecutar un modelo de 35B de parametros en un equipo local con memoria compartida en lugar de VRAM dedicada, algo comun en APUs de AMD. Para ello utiliza formatos de tensor nativos ROCmFP4 de 4,25 bits por peso, juntamente con embeddings de entrada y cabeza de salida en Q6_K, y soporta especulative decoding mediante un cabezal MTP (multi-token prediction) integrado. Es relevante ahora porque los repositorios de cuantizacion para GPUs AMD estan creciendo dentro del ecosistema open source y este tipo de checkpoint permite ejecutar inferencia multimodal con 131.072 tokens de contexto en hardware que no es NVIDIA.

Cabe senalar que este repositorio es un solo archivo GGUF (ftype 104, denominado Q4_0_ROCMFP4_FAST_COHERENT) y que requiere forks especificos de llama.cpp con soporte ROCmFPX, por lo que no es directamente compatible con llama.cpp estandar, Ollama ni LM Studio. La informacion disponible sobre benchmarks generales del modelo base es escasa; los datos publicados son principalmente mediciones de rendimiento de inferencia en el chip objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal (image-text-to-text); incluye capas recurrentes y cabezal MTP de borrador integrado |
| Parametros totales | 35.505.251.456 (segun metadatos del Hub) |
| Parametros activos | No disponible (el modelo base se denomina 35B-A3B, indicando 3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | 131.072 tokens (cargados en la medicion publicada) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits por peso), Q6_K (embeddings de entrada y cabeza de salida), FP32 (routers y capas recurrentes), Q8_0 (cabezal borrador); media de 4,34 bits por peso (19,24 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ftype 104, Q4_0_ROCMFP4_FAST_COHERENT); proyecto multimodal mmproj en BF16 |

Detalle adicional de precision segun la cabecera del archivo:

| Parte del modelo | Tipo | Bits por peso | Tamano |
|---|---|---|---|
| Expertos, atencion, cabezal borrador, capas recurrentes, expertos compartidos | ROCmFP4 | 4,25 | 18,31 GB |
| Cabeza de salida, embedding de entrada | Q6_K | 6,56 | 0,83 GB |
| Routers, capas recurrentes, cabezal borrador | FP32 | 32 | 91 MB |
| Cabezal borrador | Q8_0 | 8,5 | 9 MB |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE del tipo transformer con capas recurrentes adicionales, segun los datos de la model card. No se describen las dimensiones exactas de atencion, el numero de expertos ni el esquema de enrutamiento en la informacion proporcionada. El cabezal MTP integrado (multi-token prediction) permite decodificacion especulativa durante la generacion, aunque las mediciones publicadas indican que con decodificacion especulativa activada el rendimiento baja ligeramente a 55,59 t/s frente a 62,71 t/s sin ella.

La cuantizacion fue realizada por el autor del repositorio empleando los formatos ROCmFP4 y ROCmFPX introducidos por el proyecto ROCmFPX, que anaden tipos de tensor FP4/FP8 nativos para GPUs AMD no presentes en llama.cpp estandar. El archivo preserva la precision del embedding de entrada y de la cabeza de salida en Q6_K, dado que `tie_word_embeddings` es false y la cabeza de salida es un tensor independiente. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la informacion disponible sobre el modelo base.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`) con soporte de contexto largo hasta 131.072 tokens.
- Capacidad multimodal image-text-to-text mediante el proyecto mmproj en BF16.
- Generacion de codigo, con 75,3 t/s medidos en dos prompts de codigo en Strix Halo.
- Tool calling / function calling: las mediciones reportan 7/8 en modo required y 7/8 en modo auto.
- Razonamiento multi-turno con cache de prompt (6.962 de 6.986 tokens reutilizados en el segundo turno de la medicion).
- Modo de pensamiento (thinking) desactivable por defecto y activable por peticion con `chat_template_kwargs.enable_thinking`; la model card menciona etiquetas think.
- Decodificacion especulativa mediante cabezal MTP integrado.
- Vision evaluada como "pass" en las pruebas del autor.

## Casos de uso

- Asistente local en equipos AMD con memoria unificada: un Ryzen AI MAX+ 395 con 128 GB puede servirse este GGUF de 17,93 GiB con 131.072 tokens de contexto, lo que permite asistentes conversacionales largos sin GPU dedicada.
- Generacion de codigo asistida en local: los 75,3 t/s en prompts de codigo permiten integrar el modelo en editores y flujos de autocompletado con latencia aceptable en el chip objetivo.
- Agentes con tool calling: la evaluacion de 7/8 en llamadas requeridas y automaticas indica que el modelo puede encadenar herramientas en pipelines de automatizacion multi-paso.
- Analisis de imagenes y documents en combinacion con el proyecto mmproj BF16: el pipeline image-text-to-text permite evaluar capturas o diagramas junto con texto de contexto largo.
- Atendia al cliente automatizada: la ventana de 131.072 tokens y la cache de prompt (6.962 tokens reutilizados en turno 2) reducen el coste de conversaciones multi-turno con historial largo.
- Investigacion sobre cuantizacion de bajo bit para AMD: este repositorio sirve como referencia reproducible de ROCmFP4 con cabecera verificada (Q6_K en embeddings y cabeza de salida), util para ingenieros que estudian formatos FP4.
- Servicio local via API compatible con endpoints (etiqueta `endpoints_compatible`): se puede exponer con `superroc serve --host 127.0.0.1 --port 8080` en la red local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de rendimiento de inferencia obtenidas por el autor en Ryzen AI MAX+ 395, 128 GB, Super Roc 0.20.0, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1893,3 |
| Prompt tok/s (p8k) | 1899,5 |
| Generacion tok/s (p1k) | 75,46 |
| Generacion tok/s (p8k) | 68,38 |
| Generacion de codigo tok/s | 75,3 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | off |
| Decode sin drafter (variante del repo) | 62,71 t/s |
| Decode + MTP (n-max 5) | 55,59 t/s (0,89x) |

Las mediciones se realizaron con una solicitud a la vez y el modelo FAST es el mas rapido de los tres variantes del autor bajo MTP a n-max 5. No hay datos de comparacion frente a modelos similares.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 17,93 GiB para el GGUF principal, mas 0,9 GB del proyecto mmproj BF16; el repo completo ocupa 20,2 GB.
- GPU objetivo: AMD Strix Halo, gfx1151, Ryzen AI MAX+ 395 con 128 GB de memoria unificada, ROCm 7.2.4.
- Otras GPUs AMD: preview build para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); no hay velocidades publicadas para estos chips.
- GPUs NVIDIA: no disponibles; el formato ROCmFP4 es especifico de AMD y no carga en llama.cpp estandar.
- Opciones de despliegue: Super Roc (motor local para Strix Halo) y Lemonade configurado contra binaries ROCmFPX. No es compatible con Ollama, LM Studio ni llama.cpp mainline sin el fork ROCmFPX.
- Latencia y throughput: 2 s de carga, 1.893,3 prompt tok/s (p1k), 75,46 tok/s de generacion (p1k) y 68,38 tok/s (p8k) en el hardware medido.
- Si el modelo no cabe en memoria de la GPU, la model card indica que algunas capas pueden quedarse en memoria del sistema a menor velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-ROCmFP4-FAST (este repo) | 35,5B totales / 3B activos (seg. nombre) | 131.072 tokens | 62,71 t/s decode; 55,59 t/s con MTP (Strix Halo) | Apache-2.0 | GGUF ftype 104 solo con ROCmFPX |
| julianmb/Ornith-1.5-35B-A3B-ROCmFP4-GGUF | mismo base | no disponible | no disponible en la informacion | Apache-2.0 (heredada del base) | GGUF ftype 106; segun la model card de este repo, lleva Q5_K en embeddings y output 4-bit |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35,5B totales | no disponible | no disponible | Apache-2.0 | pesos completos en el Hub |
| ornith-ai/Ornith-1.5-35B-A3B-GGUF | 35,5B totales | no disponible | no disponible | Apache-2.0 | GGUF mainline probablemente |

Las diferencias principales entre las cuantizaciones son el formato de tensor (ROCmFP4 frente a otras tecnicas) y el nivel de proteccion de la cabeza de salida y del embedding, que este repo declara haber verificado en cabecera. No hay datos de benchmarks que permitan comparar calidad entre variantes.

## Limitaciones y advertencias

- Compatibilidad: los archivos Q4_0_ROCMFP4_* y Q*_0_ROCMFPX* no cargan en llama.cpp estandar, Ollama ni LM Studio; requieren una build de llama.cpp o motor con soporte ROCmFPX (Super Roc, preview de ROCmFPX).
- Hardware especifico: el rendimiento publicado solo aplica a Strix Halo (gfx1151); otras GPUs AMD estan en fase de preview sin velocidades verificadas, y GPUs NVIDIA no soportan el formato.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad, sesgo ni tasas de alucinacion para el modelo base o esta cuantizacion; hay que tratarlo con las precauciones tipicas de un modelo de 4 bits.
- Idiomas: la ficha del Hub indica "idiomas no disponibles"; no se puede confirmar cobertura multilingue ni calidad en castellano.
- Licencia: Apache-2.0, permisiva para uso comercial, pero las dependencias del stack ROCmFPX/llama.cpp (MIT) deben revisarse para despliegues en produccion.
- La decodificacion especulativa con MTP reduce el rendimiento a 0,89x en la medicion publicada; conviene desactivarla salvo que el escenario lo requiera.
- La variante FAST prioriza precision de embedding (Q6_K) frente a LEAN (Q5_K); el tamano de archivo es mayor en FAST.
- No hay datos sobre temperatura, cuantizacion de los routers en produccion ni estabilidad a contextos proximos a 131.072 tokens mas alla del prompt medido.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-ROCmFP4-FAST-GGUF
- Modelo base en HF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Base GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Repo ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de feedback para GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Perfil del autor: https://huggingface.co/kingjones777

# ggufvault/Qwen3-VL-Embedding-2B-i1-GGUF

## Resumen

Qwen3-VL-Embedding-2B-i1-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales Qwen/Qwen3-VL-Embedding-2B, publicada por el usuario ggufvault con el perfil de cuantizacion iMatrix (denominado i1-GGUF). El modelo base lo desarrolla el equipo Qwen (Alibaba) y deriva de la familia Qwen3-VL-2B-Instruct; transforma pares imagen-texto en representaciones vectoriales que permiten tareas de similitud, recuperacion y clasificacion multimodal.

La pieza clave es que esta publicacion elimina la barrera de ejecucion: al estar en GGUF, se puede cargar con llama.cpp, Ollama, LM Studio, Jan u Open WebUI en hardware local modesto, sin necesidad de PyTorch ni de una GPU de centro de datos. El repositorio incluye ficheros IQ4_NL e IQ4_XS mas el proyector multimodal (mmproj) necesario para procesar imagenes.

Es relevante ahora porque los modelos de embedding visual de 2B parametros estan alcanzando cifras competitivas con alternativas de 7B-8B en benchmarks, y este formato cuantizado permite incorporar busqueda semantica multimodal en portatiles y equipos con graficas de consumo, algo impracticable con las versiones en precision completa. El repositorio ocupa 2,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal con proyector visual |
| Parametros totales | 2,13 B (1.720.574.976 en los metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion iMatrix ponderada, con mmproj) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura de Qwen3-VL (`Qwen3VLForConditionalGeneration`), un transformer multimodal que procesa conjuntamente imagenes y texto mediante un proyector visual (mmproj) y produce vectores de embedding para similitud semantica y recuperacion. La cuantizacion se ha realizado con llama.cpp usando pesos iMatrix ponderados y un perfil de proteccion de tensores denominado `vlm_mmproj_sota`, con corpus de referencia `bartowski_v6`.

El proceso de cuantizacion no implica reentrenamiento: las capacidades y el comportamiento son los del modelo original, mientras que los benchmarks reportados por el autor se copian directamente de la model card de Qwen/Qwen3-VL-Embedding-2B y corresponden a las cifras previas a la cuantizacion. El corpus de calibracion de la cuantizacion combina la mezcla `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool y codigo), el fichero `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo viene con plantilla de chat ChatML de 5.518 caracteres compatible con `--jinja`.

## Capacidades

- Embeddings multimodales: genera representaciones vectoriales para pares imagen-texto, orientadas a similitud semantica (`sentence-similarity`), clasificacion y recuperacion.
- Recuperacion y busqueda: tareas de image retrieval, video retrieval, clasificacion por clases y grounded detection segun la taxonomia de benchmarks del modelo base.
- Comprension de documentos visuales: evaluado en tareas VisualDoc (VDRv1, VDRv2, VR, OOD).
- Procesamiento de video: el modelo base reporta resultados en tareas de clasificacion, QA y recuperacion sobre video.
- Formato de pipeline: `image-text-to-text` y `feature-extraction`, con uso previsto en el ecosistema sentence-transformers.
- Compatibilidad de ejecucion: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Tool calling y razonamiento multi-paso: no constan como capacidades documentadas de este modelo de embeddings; los corpus de calibracion incluyen tool calling y codigo, pero eso es un detalle de la cuantizacion, no una capacidad verificada del modelo.
- Modo thinking y generacion de texto libre: no documentados; la tarea principal es extraccion de embeddings, no generacion autogresiva.

## Casos de uso

- Busqueda semantica multimodal en local: indexar un catalogo de imagenes y textos mediante vectores y consultar en lenguaje natural; el modelo de 2B en IQ4_NL cabe en equipos de consumo y permite desplegarlo con Ollama o llama.cpp.
- Recuperacion de imagenes en aplicaciones de archivo personal: construir un indice vectorial de fotos y documentos escaneados y permitir consultas por similitud semantica, aprovechando la componente vision del proyector multimodal.
- Clasificacion automatica de contenido visual: generar embeddings de imagenes y agruparlas por clustering o clasificacion lineal en pipelines de moderacion o catalogacion.
- Reranking de resultados de busqueda: usar las representaciones del modelo para reordenar candidatos recuperados por un buscador BM25 o vectorial ligero.
- Procesamiento de documentos con estructura visual: tareas de VisualDoc (capturas, formularios, paginas escaneadas) en flujos de extraccion de informacion donde se compara el parecido con referencias.
- Recuperacion de video por descripcion: el modelo base reporta resultados en video retrieval y multilingue retrieval (MRET), aplicable a buscadores de archivos audiovisuales locales.
- Prototipado e investigacion de embeddings: al ocupar 2,2 GB en disco y cuantizarse a 4 bits, sirve para pruebas rapidas de similitud y evaluacion de metricas sin acceso a GPU profesional.

## Benchmarks y rendimiento

Cifras del modelo base Qwen3-VL-Embedding-2B, copiadas por el autor de la model card original (previas a la cuantizacion):

Tabla multimodal (Image/Video/VisDoc):

| Modelo | Tamano | Image Overall | Video Overall | VisDoc Overall | All |
|---|---|---|---|---|---|
| VLM2Vec | 2B | 59,7 | 28,6 | 44,0 | 47,7 |
| VLM2Vec-V2 | 2B | 64,9 | 34,6 | 69,2 | 59,2 |
| GME-2B | 2B | 51,9 | 33,6 | 76,8 | 55,3 |
| GME-7B | 7B | 56,0 | 38,4 | 79,3 | 59,1 |
| Ops-MM-embedding-v1 | 8B | 72,7 | 53,8 | 74,4 | 68,9 |
| IFM-TTE | 8B | 77,9 | 59,2 | 79,5 | 74,1 |
| RzenEmbed | 8B | 75,9 | 55,7 | 81,3 | 72,9 |
| Seed-1.6-embedding-1215 | desconocido | 78,0 | 67,7 | 82,2 | 76,9 |
| **Qwen3-VL-Embedding-2B** | 2B | 75,0 | 61,9 | 79,2 | 73,2 |
| **Qwen3-VL-Embedding-8B** | 8B | 80,1 | 67,1 | 82,4 | 77,8 |

Desglose por subtarea de Qwen3-VL-Embedding-2B (Image: CLS 70,3 / QA 74,3 / RET 74,8 / GD 88,5; Video: CLS 71,9 / QA 64,9 / RET 53,9 / MRET 53,3; VisDoc: VDRv1 84,4 / VDRv2 65,3 / VR 86,4 / OOD 69,4).

Tabla de tareas de texto (listado parcial, tal como aparece en la informacion disponible):

| Modelo | Tamano | Mean (Task) | Mean (Type) | Bitxt Mining | Class. | Clust. |
|---|---|---|---|---|---|---|
| NV-Embed-v2 | 7B | 56,29 | 49,58 | 57,84 | 57,29 | 40,80 |
| GritLM-7B | 7B | 60,92 | 53,74 | 70,53 | 61,83 | 49,75 |

La informacion proporcionada no incluye la fila completa de Qwen3-VL-Embedding-2B en esta segunda tabla. Los resultados del modelo cuantizado en IQ4_NL e IQ4_XS no se han publicado.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,2 GB, por lo que en IQ4_NL o IQ4_XS el modelo y el proyector multimodal deberian caber en 3-4 GB de VRAM dejando margen para el contexto y el cache de atencion.
- Cabe en GPU de consumo como la RTX 3060 (12 GB), RTX 4060 (8 GB) y superiores; con 4 GB o mas de VRAM es viable en cuantizacion IQ4_NL/XS siempre que se ajuste la longitud de contexto.
- GPU profesionales (A100, H100) no son necesarias para un modelo de 2B en 4 bits; aportan mas bien throughput en indexacion por lotes.
- Despliegue: llama.cpp (`llama-mtmd`/servidor con mmproj), Ollama, LM Studio, Jan y Open WebUI, segun indica el autor. No se documenta soporte directo en vLLM ni TGI para esta distribucion GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (All) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B (base) | 2B | no disponible | 73,2 | apache-2.0 | Hugging Face |
| Qwen3-VL-Embedding-8B | 8B | no disponible | 77,8 | no disponible en la informacion | Hugging Face |
| GME-2B | 2B | no disponible | 55,3 | no disponible en la informacion | Hugging Face |
| VLM2Vec-V2 | 2B | no disponible | 59,2 | no disponible en la informacion | Hugging Face |
| Ops-MM-embedding-v1 | 8B | no disponible | 68,9 | no disponible en la informacion | Hugging Face |
| Seed-1.6-embedding-1215 | desconocido | no disponible | 76,9 | no disponible en la informacion | no disponible |

El modelo de 2B supera a alternativas del mismo tamano en la metrica global y se acerca a modelos de 8B, mientras que el de 8B lidera en su clase. En la comparativa de texto, GritLM-7B y NV-Embed-v2 son alternativas de 7B con metricas medias inferiores a las que cabria esperar del Qwen3-VL-Embedding-2B, aunque no se dispone de la fila completa para confirmar el dato.

## Limitaciones y advertencias

- Al ser un modelo de embeddings, no es un generador conversacional: no debe usarse para chat ni para completar texto libre.
- Las cifras de benchmark corresponden al modelo base antes de la cuantizacion; no se ha publicado evaluacion del impactoque la cuantizacion a 4 bits en IQ4_NL/IQ4_XS haya introducido.
- No hay informacion sobre sesgos, dominios de idioma ni cobertura multilingue del modelo de embeddings.
- Riesgo de alucinacion en la interpretacion de imagenes: en tareas de recuperacion y QA visual, un embedding erroneo produce resultados semanticamente plausibles pero incorrectos; conviene validar con reordenacion o umbrales de similitud.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones y avisos de la licencia, y no se ofrecen garantias.
- La cuantizacion iMatrix y el proyector mmproj son especificos de la ejecucion en llama.cpp; otros runtimes pueden requerir adaptaciones y no se garantiza la misma calidad numerica.
- Repositorio recien publicado (0 descargas, 0 likes) sin validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Linea upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Variante K-Quants del autor: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

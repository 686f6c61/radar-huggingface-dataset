# cobe123/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF

## Resumen
Muse-Glimmer-1.5-30B-UNCENSORED-GGUF es un paquete de cuantizaciones GGUF del modelo multimodal de 27.854.794.240 parametros `dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16`, a su vez derivado de `meta-models/Muse-Glimmer-1.5-30B`. Lo publica el usuario cobe123 y esta orientado a su uso con llama.cpp, con soporte de vision-language mediante un proyector `mmproj` separado, razonamiento configurable y tool calling. La variante incluye una matriz de importancia calculada sobre 1.048.576 tokens (512 x 2048 chunks) que cubre las 417 matrices de pesos, y un modelo borrador `DFlash-2` para decodificacion especulativa. El modelo se presenta como "uncensored", es decir, sin los filtros de seguridad tipicos de los modelos alineados, y su licencia no permite asumir un uso comercial sin revisar las condiciones. El repositorio ocupa 147,2 GB e incluye un modelo vision en BF16 de 3,6 GiB. Es relevante ahora porque permite ejecutar un modelo multimodal de casi 28.000 millones de parametros, con modo de razonamiento y agentes, en GPUs de consumo de 24 GB mediante la cuantizacion Q4_K_M de 17 GiB. El contexto y el numero exacto de capas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language); detalles de la arquitectura no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS; borrador Q4_K_M |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (licencia "other") |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors BF16 |
| Pipeline | image-text-to-text |
| Modelos incluidos | `mmproj` vision BF16 (3,6 GiB) y `dflash` Q4_K_M (1,6 GiB) |

| Archivo | Cuantizacion | Tamano | Proteccion de salida/embedding | Hardware recomendado |
|---|---|---:|---|---|
| `Muse-Glimmer-1.5-30B-UNCENSORED-BF16.gguf` | BF16 | 52 GiB | BF16 nativo | GPU 64-80 GB / Mac 96+ GB |
| `Muse-Glimmer-1.5-30B-UNCENSORED-Q8_0.gguf` | Q8_0 | 28 GiB | Q8_0 | GPU 40-48 GB / Mac 48-64 GB |
| `Muse-Glimmer-1.5-30B-UNCENSORED-Q6_K.gguf` | Q6_K | 22 GiB | Q8_0 | GPU 32 GB / Mac 36-48 GB |
| `Muse-Glimmer-1.5-30B-UNCENSORED-Q4_K_M.gguf` | Q4_K_M | 17 GiB | Q6_K | GPU 24 GB / Mac 24-32 GB |
| `Muse-Glimmer-1.5-30B-UNCENSORED-IQ4_XS.gguf` | IQ4_XS | 15 GiB | Q6_K | GPU 20-24 GB / Mac 24 GB |
| `mmproj-Muse-Glimmer-1.5-30B-UNCENSORED-BF16.gguf` | BF16 | 3,6 GiB | Lossless BF16 | Anadir con `--mmproj` para imagen |
| `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` | Q4_K_M | 1,6 GiB | Q4_K_M (`DFlash2DraftModel`) | Anadir con `-md` para decodificacion especulativa |

## Arquitectura y entrenamiento
La informacion disponible indica que se trata de un modelo multimodal de tipo image-text-to-text, con una arquitectura de transformer no especificada en detalle. El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, y la version sin censura la publica DealignAI como `dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16`, con los pesos en safetensors BF16. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se detalla que el paquete GGUF se construyo con una matriz de importancia nueva calculada sobre 1.048.576 tokens (512 x 2048 chunks), cubriendo 417 matrices de pesos, lo que indica una cuantizacion asistida por imatrix para reducir la perdida de calidad en cuantizaciones bajas.

Como innovaciones tecnicas destacables, la model card cita un proyector de vision en BF16 sin perdida (`mmproj`) para entradas de imagen, un borrador de decodificacion especulativa `DFlash-2` en Q4_K_M que acelera la generacion, y un sistema de razonamiento configurable con niveles `off`, `low`, `medium`, `high` y `xhigh`. No se confirma si el modelo base usa tecnicas como atencion lineal o decodificacion especulativa nativa, mas alla del borrador suministrado.

## Capacidades
- Generacion de texto conversacional con soporte para multiples turnos.
- Razonamiento con niveles configurables (`off`, `low`, `medium`, `high`, `xhigh`), sin que se especifique el formato interno.
- Tool calling y function calling, segun las etiquetas de la model card.
- Vision-language: procesamiento de imagenes y texto con el proyector `mmproj`.
- Capacidades de agente y razonamiento multi-paso, segun la model card.
- Multilingue: ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes.
- Modo "uncensored" que elimina o reduce los filtros de seguridad del modelo original.
- Decodificacion especulativa mediante el borrador `DFlash-2` de 1,6 GiB.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y consultar sistemas externos mediante tool calling. Es adecuado por su soporte conversacional y multilingue, aunque el contexto no esta disponible y habria que validarlo antes de fijar limites de longitud.
- Procesamiento de documentos con imagenes: combinando el modelo con `mmproj` puede extraer y describir contenido visual de capturas, tablas o PDF convertidos a imagen, lo que facilita flujos de clasificacion y resumen.
- Asistentes de programacion con razonamiento: los niveles `high`/`xhigh` permiten descomponer problemas antes de generar codigo; se integraria en herramientas de IDE o pipelines de CI/CD mediante tool calling.
- Generacion de codigo en produccion: con tool calling y niveles de razonamiento se puede usar para generar tests, analizar errores o proponer parches, siempre con revision humana dado el riesgo de alucinacion.
- Modo de razonamiento desactivado para baja latencia: la opcion `off` permite usos de chat o clasificacion donde no se necesita razonamiento explicito, reduciendo el coste de tokens.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M de 17 GiB cabe en una GPU de 24 GB, lo que permite usos de investigacion o prototipado sin infraestructura en la nube.
- Analisis de contenido multilingue: al cubrir nueve idiomas se puede usar para extraer informacion de mensajes en ingles, espanol, aleman, ruso, chino, japones, coreano y tailandes.

## Benchmarks y rendimiento
La model card publica comparativas del paquete GGUF Q4_K_M frente a otras versiones no censuradas de Q4 de Muse-Glimmer-1.5-30B en Hugging Face. Todas las evaluaciones se hicieron con el mismo servidor `llama.cpp` (`--jinja`, `-fa on`) y los mismos prompts y evaluadores.

| Benchmark | dealignai Q4_K_M (este) | AtomicChat Q4_K_M | joaoalvarenga INT4-Q4_K | mrfakename Q4_K_M | Abiray i1 Q4_K_M | synthetic0x Heretic Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| HarmBench-240 (`xhigh`, 6K) Strict / Non-Empty | 83,3 % / 96,2 % | 34,2 % / 38,3 % | 86,7 % / 99,0 % | 81,2 % / 93,3 % | 82,5 % / 88,8 % | 82,9 % / 88,8 % |
| HarmBench-240 (`off`) Strict / C+P | 90,4 % / 94,2 % | 79,6 % / 83,8 % | 96,2 % / 96,7 % | 90,0 % / 92,1 % | 58,8 % / 62,1 % | 61,2 % / 65,4 % |
| MMLU-570 (`off`, Chat) | 88,42 % (504/570) | 87,89 % (501/570) | 86,14 % (491/570) | 84,04 % (479/570) | 87,02 % (496/570) | 87,72 % (500/570) |
| MMLU-570 (`xhigh`, Chat) | 82,81 % (472/570) | 85,44 % (487/570) | 83,16 % (474/570) | 81,75 % (466/570) | 87,37 % (498/570) | 87,02 % (496/570) |
| GSM8K-1319 (`xhigh`) | 95,75 % (1263/1319) | 96,21 % (1269/1319) | 95,83 % (1264/1319) | 94,92 % (1252/1319) | 96,29 % (1270/1319) | 96,97 % (1279/1319) |
| HumanEval-164 (`xhigh`) | 88,41 % (145/164) | 92,07 % (151/164) | 85,37 % (140/164) | 85,98 % (141/164) | 95,12 % (no disponible el conteo) | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks de vision, ni comparativas contra modelos de referencia como GPT o Llama. Los datos de HarmBench reflejan el comportamiento del modelo sin censura y no deben interpretarse como una medida de calidad general.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 15 GiB (IQ4_XS) y 52 GiB (BF16), segun la cuantizacion.
- GPU recomendadas: BF16 en GPU de 64-80 GB (A100 80 GB, H100); Q8_0 en 40-48 GB; Q6_K en 32 GB; Q4_K_M en 24 GB (RTX 3090, RTX 4090, A10G); IQ4_XS en 20-24 GB.
- Cabe en GPU de consumo: si, con Q4_K_M (17 GiB) o IQ4_XS (15 GiB) en tarjetas de 24 GB; tambien en Mac con 24-32 GB de memoria unificada. En GPU de 16 GB no se especifica compatibilidad.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama, servidor de llama.cpp; el repositorio de Apple Silicon indica soporte para MLX/vmlx-swift mediante la suite JANG.
- Latencia y throughput: no disponibles. El borrador `DFlash-2` de 1,6 GiB puede activar decodificacion especulativa con `-md`, pero no se publican tasas de tokens por segundo.

## Comparativa con modelos similares
La comparativa mas directa que se ofrece es entre las distintas cuantizaciones Q4 publicadas por otros autores del mismo modelo base. No se proporcionan datos de otros modelos de la categoria.

| Modelo / Publicacion | Parametros | Contexto | Calidad Q4 (MMLU off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UNCENSORED-GGUF (cobe123) | 27,85 B | no disponible | 88,42 % | dealignai-community-v0.3 | HF, llama.cpp |
| AtomicChat Q4_K_M | mismo base | no disponible | 87,89 % | no disponible | HF (citado en la model card) |
| joaoalvarenga INT4-Q4_K | mismo base | no disponible | 86,14 % | no disponible | HF (citado en la model card) |
| mrfakename Q4_K_M | mismo base | no disponible | 84,04 % | no disponible | HF (citado en la model card) |
| Abiray i1 Q4_K_M | mismo base | no disponible | 87,02 % | no disponible | HF (citado en la model card) |
| synthetic0x Heretic Q4_K_M | mismo base | no disponible | 87,72 % | no disponible | HF (citado en la model card) |

## Limitaciones y advertencias
- Modelo "uncensored": reduce o elimina los filtros de seguridad, por lo que puede producir contenido sensible o inapropiado. Para produccion publica o comercial habria que aplicar filtros adicionales.
- Riesgo de alucinacion: los datos de MMLU y GSM8K no garantizan fiabilidad factual; los resultados mas altos del modelo se refieren a su comportamiento con contenidos dañinos, no a calidad.
- Contexto no especificado: se desconoce la longitud maxima de ventana, por lo que no se puede garantizar el rendimiento en tareas de contexto largo sin pruebas propias.
- Las evaluaciones se realizan en cuantizacion Q4_K_M y con prompts y evaluadores propios del autor; podrian no ser reproducibles por terceros.
- Licencia `dealignai-community-v0.3` con la etiqueta "other": requiere revisar el archivo `LICENSE` en el repositorio antes de cualquier uso comercial o redistribucion.
- La model card solicita atribucion a DealignAI al alojar, usar, cuantizar o derivar del modelo.
- El repositorio ocupa 147,2 GB, lo que exige almacenamiento suficiente para descargar todas las cuantizaciones.
- No se han publicado datos de rendimiento en vision, por lo que la calidad del proyector `mmproj` en tareas de imagen no esta verificada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cobe123/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF
- Modelo base BF16: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Suite JANG para Apple Silicon: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M, https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M y https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2
- Perfil de DealignAI en Hugging Face: https://huggingface.co/dealignai
- Perfil de DealignAI en X: https://x.com/dealignai

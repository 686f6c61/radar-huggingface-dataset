# ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt es una cuantizacion EXL3 de 5.05 bits por peso del modelo Qwen4-35B-A3B-Unbound v1.1, un derivado sin censura del Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario ncls-p y se empaqueta como un unico fichero autocontenido en formato `.basalt` para el runtime jesdga95/basalt (v0.7.1 o superior), basado en ExLlamaV3. El objetivo es ofrecer una version de alta fidelidad que quepa en una GPU de 32 GB de VRAM manteniendo los 256 expertos enrutados residentes en memoria de video.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, con capacidad multimodal imagen-texto y soporte de video. Esta cuantizacion preserva el trunk denso en int8, el `lm_head` en int8, las hiper-conexiones en FP8 y la tabla PLE n-gram en Q8_0, ademas de incluir dos drafters especulativos embebidos (DFlash 2 de RadixArk y el MTP 1207 de Qwen).

Su relevancia actual radica en que permite desplegar un MoE de 35B con vision, tool calling y razonamiento en una sola RTX 5090 (Blackwell), con un footprint GPU de 21,1 GiB y margen para cache KV int8 de hasta 1M de contexto y 16 slots concurrentes. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision tower Qwen3-VL, hiper-conexiones y tabla PLE n-gram |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | Hasta 1M tokens con cache KV int8 (segun model card) |
| Tipos de cuantizacion | EXL3 5.05 bpw (`mul1`, K=5) en expertos; int8 en denso y `lm_head`; FP8 E4M3 en hiper-conexiones; Q8_0 en tabla PLE y `token_embd` |
| Idiomas soportados | No disponible (la model card menciona pruebas en 18 idiomas CJK pero no lista idiomas soportados) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico, 46,79 GB / 43,58 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, de los cuales se activan 3B parametros por token. La arquitectura incluye attention densa, GDN (gated delta network), QSA (query-side attention), expertos compartidos, un indexer y una torre de vision/video basada en `qwen3vl_merger`. Ademas incorpora hiper-conexiones (matrices de conexion entre capas) y una tabla PLE (positional language encoding) n-gram de 128 dimensiones.

El proceso de cuantizacion se realizo con ExLlamaV3 1.7.1 (rama dev) en una sola pasada (`--one-copy`) desde el checkpoint BF16 verificado de la v1.1, con 250 x 2048 = 512K tokens de calibracion y Hessians de afinidad MoE por experto (`--moe_affinity_eps 0.01`). Se cuantizaron 30.973 tensores en las 40 capas. La fidelidad medida es de 55,12 dB de SQNR medio por capa, similitud coseno de 0,999955 y error relativo de Frobenius del 0,645%. Los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada; la model card menciona que el modelo base Unbound v1.1 incorpora DPO on-policy multiturno y un ajuste de estilo StyleTune sobre `lm_head`.

## Capacidades

- Generacion de texto, razonamiento y codigo: la model card reporta mejoras en GPQA Diamond, HumanEval y MMLU en la v1.1 del modelo base.
- Vision y video: incluye la torre de vision/video Qwen3-VL (`vision/mmproj`), con pipeline `image-text-to-text`.
- Tool calling / function calling: soportado segun la model card ("tool calling").
- Modos de esfuerzo de razonamiento: `xhigh`, `high`, `low` y `off`.
- Protocolo de chat nativo `qwen4`.
- Capacidades multilingues: la model card menciona pruebas de higiene multilingue en 18 idiomas CJK con una tasa de fugas del 0,25%.
- Escritura creativa y roleplay: la v1.1 incluye StyleTune y DPO, con preset de SillyTavern incluido.
- Comportamiento sin censura: el modelo base Unbound sigue instrucciones que el Qwen4-35B-A3B original rechaza.
- Decodificacion especulativa: incluye dos drafters embebidos (DFlash 2 y MTP 1207) con `draft_vocab`.

## Casos de uso

- Asistente de codigo en produccion: el modelo soporta tool calling y un contexto de hasta 1M tokens, lo que permite integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y analisis de repositorios completos en una sola pasada.
- Atencion al cliente automatizada: con 16 slots concurrentes y cache KV int8, puede gestionar conversaciones multiturno con contexto largo en una sola GPU de 32 GB, manteniendo los 256 expertos residentes.
- Analisis de documentos e imagenes: la torre de vision permite procesar capturas, diagramas y PDFs escaneados junto con texto, adecuado para extraccion de datos y resumen de informes tecnicos.
- Generacion de codigo asistida por agente: los modos de razonamiento `high` y `xhigh` junto con tool calling permiten construir agentes de varios pasos que planifican, ejecutan y verifican tareas.
- Escritura creativa y roleplay: la v1.1 incluye StyleTune y DPO orientados a ficcion y roleplay, con preset de SillyTavern, adecuado para plataformas de narrativa interactiva.
- Investigacion sobre alineacion y seguridad: al ser un modelo sin capa de seguridad, sirve para estudiar comportamientos no filtrados y comparar con la version original, siempre con moderacion externa.
- Despliegue en estacion de trabajo unica: con 21,1 GiB de footprint GPU y la tabla PLE en RAM de host o streaming desde NVMe, cabe en una RTX 5090 y permite prototipado local sin cluster.

## Benchmarks y rendimiento

Datos reportados en la model card para la v1.1 del modelo base (comparados con la v1.0 y el modelo stock):

| Benchmark | v1.0 / Stock | v1.1 |
|---|---:|---:|
| GPQA Diamond | 81,8% | 84,34% |
| HumanEval | 93,9% | 96,34% |
| MMLU-300 | 74,0% | 76,33% |
| Fugas CJK en 18 idiomas | 1,23% | 0,25% |
| RP-Bench Tier A | no disponible | 3,965 |
| EQ-Bench AI slop | no disponible | 6,43 |

Rendimiento de decodificacion especulativa en RTX 5090 a 400 W:

| Drafter | Estructurado | Conversacion |
|---|---:|---:|
| DFlash 2 (RadixArk) | 1.045 tok/s | 476 tok/s |
| MTP 1207 (Qwen) | 952 tok/s | 407 tok/s |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,1 GiB de footprint GPU con los 256 expertos residentes; margen de aproximadamente 10 GiB para cache KV int8.
- La tabla PLE n-gram Q8_0 (20,3 GiB) reside en RAM de host (`--ple-io ram`) o se transmite desde NVMe (`--ple-io direct`).
- GPU recomendadas: RTX 5090 (Blackwell) como plataforma objetivo segun la model card; cualquier GPU con al menos 32 GB de VRAM y soporte de ExLlamaV3.
- No cabe en GPUs de consumo con menos de 32 GB (por ejemplo, RTX 4090 de 24 GB) sin reducir el numero de expertos residentes.
- Opciones de despliegue: runtime Basalt v0.7.1 o superior (basado en ExLlamaV3); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: hasta 1.045 tok/s en modo estructurado y 476 tok/s en conversacion con DFlash 2 en RTX 5090 a 400 W.
- Requiere el fichero `.basalt` unico de 46,79 GB y verificacion SHA-256 (`c954357b62ff4827e4682128af32ba5d23e036387fb1068c42709809ed5c0c08`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt (este) | 35B totales / 3B activos | Hasta 1M (KV int8) | Apache-2.0 | `.basalt` | Cuantizado 5.05 bpw, sin censura, con vision y dos drafters |
| nokeepai/Qwen4-35B-A3B-Unbound v1.1 (BF16) | 35B totales / 3B activos | No disponible | Apache-2.0 | safetensors (BF16) | Modelo base sin cuantizar, sin censura |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | No disponible | Apache-2.0 | safetensors | Version original con capa de seguridad |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | No disponible | No disponible | No disponible | Drafter especulativo para el modelo base |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: hereda el comportamiento de Qwen4-35B-A3B-Unbound y sigue instrucciones que el modelo stock rechaza, sin capa de seguridad anadida. No debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- La cuantizacion a 5.05 bpw introduce un error relativo de Frobenius del 0,645% de media (hasta 1,73% en la capa 22), lo que puede degradar tareas de precision alta.
- Idiomas soportados no documentados; la model card solo menciona pruebas de higiene en 18 idiomas CJK.
- Requiere el runtime Basalt v0.7.1 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- El contexto de 1M depende de cache KV int8 y de dejar aproximadamente 10 GiB de VRAM libres; contextos menores reducen ese requisito.
- La tabla PLE necesita 20,3 GiB de RAM de host o streaming desde NVMe, lo que anade requisitos de memoria del sistema.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de capa de seguridad traslada al desplegador la responsabilidad legal y etica del contenido generado.
- La ficha se basa en la model card del autor; no se han verificado de forma independiente los benchmarks ni las metricas de fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt
- Modelo base (Unbound v1.1): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Preset de SillyTavern: https://huggingface.co/ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt/blob/main/sillytavern_qwen4_unbound_v1_1.json

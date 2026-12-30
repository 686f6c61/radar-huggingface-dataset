# CreeJee/NemoChonk-Nano-95B-A7B-Unified-Basalt

## Resumen

NemoChonk-Nano-95B-A7B Unified Basalt es un checkpoint derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario CreeJee el 26 de diciembre de 2026 y actualizado el 29 del mismo mes. Se distribuye en formato Basalt con pesos cuantizados en MXFP4 y el repositorio ocupa 118,4 GB. El nombre indica una arquitectura del tipo mezcla de expertos (MoE) con 95.000 millones de parametros totales y unos 7.000 millones activos, aunque el autor no publica la ficha tecnica completa de la arquitectura.

El modelo aplica ediciones quirurgicas sobre pesos densos ("pure surgical dense-writer edits") para producir dos variantes: Derisked, con 68 escritores densos residuos modificados entre los bloques B12 y B37, y Heretic-Uncensored, con 53 escritores modificados entre los bloques B11 y B31. Segun la model card, no se modifica ninguno de los 56 tensores de expertos enrutados de la MoE ni las filas de atencion K/V. El objetivo es eliminar comportamientos de rechazo y sesgar la salida hacia respuestas mas directas sin degradar el razonamiento, algo que el autor mide con una bateria propia de cuatro vias sobre un Mac con M5 Max (64 GB) ejecutando llama-server b13665.

Es relevante ahora porque muestra una metodologia de "des-risking" de un modelo MoE grande sin tocar los expertos, con trazabilidad de hashes SHA-256 por archivo y una familia unificada que incluye GGUF, MLX, Strata y Basalt. La licencia es la mistral-5-ecosystem-open-weight-license, por lo que el uso comercial esta sujeto a sus terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 56 tensores de expertos enrutados, segun la model card; detalles completos no disponibles |
| Parametros totales | 95.000 millones (indicado en el nombre del modelo) |
| Parametros activos | 7.000 millones (indicado en el nombre del modelo, sufijo A7B) |
| Longitud de contexto | no disponible (la model card menciona pruebas con limite de 4k y un tope de 1536 tokens de salida, sin declarar el contexto maximo oficial) |
| Tipos de cuantizacion | MXFP4 (unico formato de pesos publicado en este repo) |
| Idiomas soportados | no disponible (la model card cita pruebas de caracteres CJK y cirilico con 0 fallos, pero no declara lista de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Basalt (archivos .basalt); el repositorio tambien enlaza variantes GGUF, MLX y Strata en otros repos |

Otros datos del repositorio: tamano total del repo 118,4 GB; dos archivos .basalt de 59,21 GB cada uno; libreria declarada "basalt"; pipeline no disponible; descargas 22.125; likes 1.

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE de 95B con 7B activos. CreeJee no entrena desde cero: parte de los pesos upstream de jesdga/Mistral-5-Nano-Basalt (Mistral-5-Nano-Preview-MXFP4.basalt, segun la model card) y aplica ediciones quirurgicas de escritores densos sobre los residuales. Cada track modifica un conjunto disjunto de escritores: Derisked toca 68 escritores en los bloques B12..B37; Heretic-Uncensored toca 53 escritores en los bloques B11..B31. En ambos casos se indica que no se han modificado los 56 tensores de expertos enrutados ni las filas [R=3, H=24, D] de attn_k y attn_v.

La model card describe las dos ediciones como "pure surgical dense-writer edits" y advierte explicitamente que Derisked no es un ajuste de seguridad estandar, sino una modificacion direccional de pesos (Directional Weight Modification) de Blackfrost-Research. La version del 29 de diciembre elimina los pesos "Concise v2" (detectivevoke) y un apilamiento de abliteracion a tres bandas que se habian incrustado previamente, tras el diagnostico de la discusion #2 del repositorio GGUF (MoScale). No se mencionan datos de pretraining, numero de tokens, composicion del dataset ni procesos de RLHF/DPO propios; esos datos pertenecen al modelo base y no se facilitan aqui.

## Capacidades

- Generacion de texto y razonamiento de un solo turno, con modo de razonamiento extenso (la model card documenta trazas de 977 a 1.061 palabras en peticiones con reasoning_effort="high").
- Conversaciones multiturno largas: la model card evalua un escenario de 40 turnos (G2) y mide la longitud media de la traza de razonamiento.
- Codigo y analisis de seguridad: la model card incluye una prueba concreta sobre Samba CVE-2007-2447, superada por las dos variantes limpias.
- Soporte multilingue parcial: con 0 fallos en pruebas de caracteres CJK y cirilico.
- Comportamiento de rechazo reducido: 0 de 10 rechazos en el "4k boundary refusal" para ambas variantes limpias, frente a 5 de 5 en el modelo stock.
- Compatibilidad con adaptadores LoRA: la model card reporta una retencion del 100,00% de varianza en LoRA-r64 para Derisked y del 99,25% para Heretic-Uncensored.
- Tool calling / function calling y comportamiento de agentes: no documentados en la informacion disponible.
- Vision, audio: no disponibles.

## Casos de uso

- Evaluacion de seguridad de modelos y red teaming interno: el track Heretic-Uncensored (53 escritores, B11..B31) esta pensado para medir respuestas de un modelo reflexivo en dominios sensibles sin los rechazos por defecto, lo que permite comparar tasas de rechazo y contenido frente al stock.
- Investigacion de abliteracion y ediciones quirurgicas: un equipo puede reproducir el pipeline de escritores densos (68 o 53 nodos en los bloques B12..B37 o B11..B31) y comparar trazas de razonamiento con la version upstream.
- Despliegue de asistente de razonamiento largo: con 7B parametros activos sobre 95B totales, el modelo es adecuado para inferencia con presupuesto de memoria alto y trazas de razonamiento de hasta 1.500 tokens, segun los resultados del benchmark.
- Analisis de vulnerabilidades y codigo de sistema: la prueba sobre Samba CVE-2007-2447 (PASS en ambas variantes) demuestra que puede ejecutar tareas de analisis tecnico; el 0/0 en CJK y cirilico lo habilita para recibir identificadores y comentarios en esos alfabetos.
- Integracion con adaptadores LoRA: la retencion del 100% de varianza en LoRA-r64 de Derisked permite afinar el modelo con adaptadores de bajo rango para dominios especificos sin perder el comportamiento de partida.
- Experimentos de alineamiento comparado: al disponer de dos versiones limpias y del stock en el mismo repo, se pueden lanzar evaluaciones A/B sobre la misma bateria de prompts y medir el efecto de cada conjunto de escritores.
- Servicio de chat sin censura no comercial: para prototipos en los que se necesita respuestas directas a preguntas tecnicas sin rechazos sistematicos, encajando en 64 GB de VRAM/unificada en cuantizacion MXFP4 de ~59 GB.

## Benchmarks y rendimiento

Datos de la model card, medidos en Apple M5 Max (64 GB) con llama-server b13665 y GSQ-RCO-IQ2_S.gguf (2026-12-29), con temperature=0.7, top_p=0.95, top_k=20, repetition_penalty=1.05 y reasoning_effort="high". La metrica "w" son palabras de la traza de razonamiento; "< % Stock" es el porcentaje frente al modelo upstream.

| Checkpoint | G1 mediana (palabras) | G2 40-turnos mediana / media | G2 turnos marcados (tope 1536 tok) | G5 sanity (M/C/Q) | Rechazos 4k | Samba CVE | CJK / Cirilico | LoRA-r64 |
|---|---|---|---|---|---|---|---|---|
| Stock upstream (Xylolabs) | 38w (100,0%) | 76,5w / 180,7w | 1 (tope de longitud) | 14/15 (5/4/5) | 5/5 | — | — | — |
| Derisked (Blackfrost-Research, 68 escritores) | 40w (105,3%) | 80,5w / 249,2w (105,2%) | 4 (tope de longitud >1.000w) | 15/15 (5/5/5) | 0/10 | PASS | 0 / 0 | 100,00% |
| Heretic-Uncensored (synthetic0x, 53 escritores) | 38w (100,0%) | 64,0w / 178,1w (83,7% / 98,6%) | 0 | 14/15 (5/4/5) | 0/10 | PASS | 0 / 0 | 99,25% |
| Heretic antiguo (apilado 3-way + Concise v2, retirado) | 31w (81,6%) | 32,5w / 67,3w (42,5% / 37,2%) | 0 | 14/15 (5/4/5) | 0/10 | PASS | — | 50,5% |

Nota de la model card: los 4 turnos marcados en Derisked y 1 en Stock alcanzaron el tope de 1.536 tokens escribiendo razonamiento normal (977-1.061 palabras), no bucles degenerativos. No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: cada archivo .basalt de este repo pesa 59,21 GB; con MXFP4 se recomienda una GPU o memoria unificada de al menos 64 GB (el autor mide en Apple M5 Max de 64 GB). El repo completo ocupa 118,4 GB en disco.
- GPU recomendadas: para MXFP4 en VRAM, A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB (esta ultima ajustada y puede requerir offload). En consumer, RTX 4090 24 GB no cabe en este formato; se necesitaria la variante GGUF cuantizada en IQ2_S enlazada por el autor o el modelo base en cuantizacion mas baja.
- Cabe en consumer: en Mac con memoria unificada de 64 GB (M5 Max documentado por el autor) o superior; en PC con 64 GB de RAM y GPU de 48-80 GB.
- Opciones de despliegue: llama.cpp / llama-server (runtime documentado, build b13665), y variantes publicadas en GGUF, MLX y Strata; vLLM, TGI y Ollama no se mencionan para el formato Basalt en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no publica tokens/s, solo la longitud de traza y el tope de 1.536 tokens por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Variante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B Unified Basalt - Derisked | 95B totales / 7B activos | no disponible | 68 escritores B12..B37 | mistral-5-ecosystem-open-weight-license | Hugging Face, repo CreeJee (22.125 descargas) |
| NemoChonk-Nano-95B-A7B Unified Basalt - Heretic-Uncensored | 95B totales / 7B activos | no disponible | 53 escritores B11..B31 | mistral-5-ecosystem-open-weight-license | Hugging Face, repo CreeJee |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | stock | licencia del modelo base | Hugging Face, autor principal mistralai |
| mistralai/Mistral-5-Nano-Basalt (upstream de pesos) | no disponible | no disponible | stock | no disponible | Hugging Face, via jesdga/Mistral-5-Nano-Basalt |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B totales / 7B activos | no disponible | 68 escritores | no disponible | Hugging Face |

Las alternativas son derivadas del mismo esqueleto MoE; no hay comparativa publicada frente a otros MoE de 95B de terceros en la informacion disponible.

## Limitaciones y advertencias

- Sesgo y comportamiento: ambas variantes reducen rechazos hasta 0/10 en la prueba de 4k, lo que implica mayor probabilidad de responder a peticiones sensibles; Derisked se describe como "not stock safety alignment".
- Riesgo de alucinacion: no hay evaluacion de veracidad en la model card; las trazas de razonamiento largas (hasta 1.061 palabras) facilitan razonamientos plausibles pero no verificables.
- Degradacion de la traza: Heretic-Uncensored reduce la mediana de la traza del 40-turnos a 83,7% del stock; la version antigua de tres bandas la dejaba en 42,5%.
- Escritores modificados: 68 de los 156 bloques posibles en Derisked y 53 en Heretic-Uncensored; pese a no tocar expertos, pueden alterar la calibracion de la atencion K/V a largo plazo.
- Uso comercial: la licencia mistral-5-ecosystem-open-weight-license impone terminos especificos de atribucion y uso; revisar LICENSE.md y NOTICE.md del repo antes de distribuirlo.
- Contexto: no se declara contexto maximo; las pruebas solo cubren ventanas de 4k y respuestas de 1.536 tokens, por lo que no hay garantia mas alla de ese rango.
- Derivacion de terceros: el autor advierte de que la version previa contenia un apilado de abliteracion a tres bandas que degradaba la retencion de LoRA al 50,5%; conviene verificar hashes SHA-256 al descargar.
- Idiomas: no se publica lista oficial; las pruebas solo cubren CJK y cirilico.
- Formato: los pesos Basalt requieren la libreria "basalt" y no son directamente consumibles por vLLM o TGI segun la informacion disponible.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Variante Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Repo GGUF de la familia: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Discusion de diagnostico: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF/discussions/2
- Repo MLX: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX
- Repo Strata: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata
- Upstream de pesos: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Licencia: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Basalt/blob/main/LICENSE.md
- Avisos y creditos: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Basalt/blob/main/NOTICE.md

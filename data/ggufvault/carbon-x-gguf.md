# ggufvault/Carbon-X-GGUF

## Resumen

Carbon-X es un modelo de lenguaje de 14.820 millones de parametros afinado para tareas de biologia computacional y genomica, en concreto prediccion de efectos de variantes (variant effect prediction), comprension de secuencias de ADN y clasificacion de elementos regulatorios. Lo desarrolla HuggingFaceBio y deriva de la arquitectura Qwen3-14B (Qwen3ForCausalLM), con una ventana de contexto maxima de 40.960 tokens.

La ficha que nos ocupa corresponde a la version cuantizada en GGUF de ggufvault (repositorio `ggufvault/Carbon-X-GGUF`), pensada para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Se ofrecen cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) calibradas con un corpus mixto de chat, herramientas, codigo y razonamiento matematico; las variantes con cuantizacion ponderada iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) se publican en un repositorio separado.

Es relevante ahora porque traslada a hardware de consumo un modelo especializado en genomica que compite, segun las cifras publicadas por el autor base, con modelos propietarios de frontera en tareas de efectos de variantes y comprension de ADN: obtiene 74,9 en BioReason Coding y 39,4 en NextBase, con una media de 66,7 frente a 67,5 del mejor sistema comparado. La licencia Apache 2.0 facilita su uso comercial e investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, linaje Qwen3-14B) |
| Parametros totales | 14.820 millones (14,82 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Estaticas K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M. Variantes iMatrix ponderadas (IQ4_NL, IQ4_XS, IQ3_M) en repositorio aparte |
| Idiomas soportados | Ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla de chat Jinja2 embebida en `tokenizer.chat_template` |
| Modelo base | HuggingFaceBio/Carbon-X |
| Tamano del repositorio | 20,8 GB |
| Plantilla de chat | ChatML estilo Qwen, lista para modo razonamiento y `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Parametros de muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |

## Arquitectura y entrenamiento

Carbon-X emplea la arquitectura `Qwen3ForCausalLM`, un transformer decoder-only denso de 14,82 B de parametros heredado de Qwen3-14B. La plantilla de chat incrustada en el GGUF es la variante de entrenamiento de la plantilla de Qwen3: elimina el condicional sobre el indice de la ultima consulta para incluir siempre el bloque de razonamiento y anade marcadores de generacion para aplicar mascara de perdida solo sobre los turnos del asistente durante el ajuste supervisado. La cabecera de la plantilla menciona el bloque de etiquetas think, por lo que el modelo puede operar en modo razonamiento explicito.

Sobre el entrenamiento del modelo base no se detalla en la informacion disponible la composicion del dataset, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO; el repositorio de cuantizacion solo indica la linea genetica (Qwen3-14B) y los datos de evaluacion del modelo base, procedentes de instituciones como Zhongguancun Academy, el Telethon Institute of Genetics and Medicine y la Universidad de Napoles Federico II. La informacion proporcionada si documenta el proceso de cuantizacion: conversion estatica K-Quant con llama.cpp, calibrada con el corpus `bartowski_v6` (mezcla de `calibration_datav5.txt` de Bartowski, OpenHermes-2.5, GSM8K y `python_code_instructions_18k_alpaca`), orientada a preservar calidad en chat multi-turno, llamada a herramientas, matematicas con razonamiento y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y soporte de modo razonamiento (bloque de etiquetas think, segun la cabecera de la plantilla).
- Razonamiento especializado en biologia: prediccion de efectos de variantes codificantes y no SNV, comprension de secuencias de ADN y prediccion de bases.
- Clasificacion de elementos genomicos: enhancers frente a promotores, sitios de splice, grupos de organismos (clasificacion eucariota), marcas de histonas, sitios de union de factores de transcripcion y motivos.
- Soporte de tool calling / function calling: la plantilla incluye la seccion `# Tools` con JSON y el bloque `<tool_call>`, y el tag `endpoints_compatible` aparece en los metadatos del Hub.
- Capacidad de agente y razonamiento multi-paso mediante la plantilla lista para herramientas.
- Capacidades de codigo y matematicas heredadas de Qwen3-14B y reforzadas por la calibracion de la cuantizacion; no se publican cifras concretas para estas tareas.
- Multilingue: solo ingles (el modelo no declara otros idiomas).
- No se declara soporte de vision ni de audio.

## Casos de uso

- Prediccion de efectos de variantes en investigacion genomica: dado un contexto de secuencia, el modelo estima el impacto funcional de variantes codificantes (BioReason Coding, 74,9) y no SNV (85,1), usandose como filtro previo a validacion experimental.
- Priorizacion de variantes en diagnostico genetico asistido: la puntuacion FrontierVEP (70,4) permite ordenar variantes candidatas en paneles clinicos y reducir el numero de pruebas a validar por un genetista.
- Clasificacion de elementos regulatorios: uso de las capacidades de clasificacion de enhancers, promotores, sitios de union de factores de transcripcion y motivos (90,0 en motivos) para anotar regiones no codificantes en pipelines de secuenciacion.
- Analisis de splicing: identificacion de sitios de splice (29,8, la tarea con peor rendimiento) como tamiz inicial que exige revision manual, integrado en un pipeline de anotacion.
- Asistente conversacional para bioinformaticos: despliegue local en Ollama o LM Studio con 40.960 tokens de contexto para consultar documentacion, interpretar resultados y mantener debates multi-turno sobre un estudio sin enviar datos a la nube.
- Agente de consulta a bases de datos biologicas: combinando el tool calling de la plantilla ChatML, el modelo puede invocar herramientas externas (bases de variantes, anotadores) y encadenar varias llamadas para resolver una consulta.
- Clasificacion taxonomica de secuencias: la tarea de grupo de organismo eucariota alcanza 93,2, util como clasificador rapido en cribados metagenomicos.
- Prototipado en entornos sin GPU de datacenter: con las cuantizaciones Q4_K_M o Q5_K_M se puede ejecutar en un portatil o estacion con GPU de consumo para pruebas de concepto de modelado biologico.

## Benchmarks y rendimiento

Cifras del modelo base antes de la cuantizacion, copiadas por el autor de la model card de HuggingFaceBio/Carbon-X. Carbon-X se evaluo sin razonamiento; los modelos comparados, en su configuracion indicada.

| Tarea | Benchmark | Carbon-X (sin razonamiento) | GPT-6.1 Sol (Max) | Opus 5.5 (Max) | Gemini 4 Argon (Low) | GLM-5.3 (Low) | Kimi K3 (Low) | DeepSeek V4.1 Flash (Low) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Efectos de variantes codificantes | BioReason Coding | **74,9** | 71,0 | 70,3 | 6,5 | 52,1 | 53,9 | 51,4 |
| Efectos de variantes complejas | BioReason Non-SNV | 85,1 | 91,7 | **94,8** | 90,3 | 60,1 | 65,3 | 55,9 |
| Comprension de ADN | GenomeQA | 63,6 | **67,2** | 62,2 | 63,1 | 44,6 | 52,0 | 49,7 |
| Prediccion de ADN | NextBase | **39,4** | 32,9 | 1,1 | 31,2 | 9,7 | 30,6 | 27,2 |
| Efectos de variantes de base unica | FrontierVEP | 70,4 | 74,9 | **76,2** | 58,0 | 32,7 | 50,1 | 51,3 |
| Media | | 66,7 | **67,5** | 60,9 | 49,8 | 39,8 | 50,4 | 47,1 |

Precision por tarea de clasificacion en el modelo base:

| Tarea | Precision |
|---|---:|
| Enhancer frente a promotor | 70,0 |
| Sitios de splice | 29,8 |
| Grupo de organismo (eucariota) | 93,2 |
| Marcas de histonas | 34,6 |
| Sitios de union de factores de transcripcion | 64,0 |
| Motivos | 90,0 |

No se han publicado resultados de benchmarks para la version cuantizada GGUF en la informacion disponible; las cifras anteriores corresponden a los pesos sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia, segun cuantizacion: Q4_K_M en torno a 9-10 GB, Q5_K_M en torno a 10-11 GB, Q6_K en torno a 12-13 GB y Q8_0 en torno a 15-16 GB (los pesos completos en fp16 serian cercanos a 30 GB). Cifras orientativas calculadas a partir de los 14,82 B de parametros; no publicadas por el autor.
- Con Q4_K_M o Q5_K_M cabe en GPU de consumo con 12-16 GB de VRAM, como RTX 4070 Ti, RTX 4080 o RTX 4090; tambien en GPU de 24 GB (RTX 3090/4090) con margen para el contexto de 40.960 tokens.
- Para Q6_K y Q8_0 se recomienda una GPU de 24 GB o superior; para el contexto maximo completo conviene GPU de datacenter (A40, A100, H100) o dividir capas entre GPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, todos mencionados por el autor; al ser GGUF tambien es utilizable desde pipelines basados en llama.cpp. No se menciona TGI ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.
- Para Ollama y LM Studio se puede usar la plantilla Jinja embebida con `--jinja`; los parametros de muestreo recomendados son temperature=0.6, top_p=0.95 y top_k=20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento genomico (media de los cinco benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon-X (HuggingFaceBio/Carbon-X) | 14,82 B | 40.960 tokens | 66,7 (sin razonamiento) | Apache 2.0 | Pesos y GGUF en Hugging Face |
| Opus 5.5 (Max) | No disponible | No disponible | 60,9 | Propietaria | No disponible en abierto |
| GPT-6.1 Sol (Max) | No disponible | No disponible | 67,5 | Propietaria | No disponible en abierto |
| Gemini 4 Argon (Low) | No disponible | No disponible | 49,8 | Propietaria | No disponible en abierto |
| Qwen3-14B (modelo del que deriva) | 14,82 B | No disponible en la informacion proporcionada | Sin datos genomicos publicados | Apache 2.0 | Abierto |

La ventaja de Carbon-X radica en ofrecer rendimiento cercano a modelos propietarios de frontera en genomica con pesos abiertos y desplegables en local; en contrapartida, su ventana de contexto y parametros son conocidos mientras que los de los comparadores propietarios no se publican.

## Limitaciones y advertencias

- El rendimiento en sitios de splice (29,8) y marcas de histonas (34,6) es bajo; estas tareas no deberian usarse de forma autonoma en produccion clinica sin revision.
- El modelo solo soporta ingles (`en`); no se garantiza calidad en otros idiomas.
- Los datos publicados corresponden al modelo sin cuantizar. La cuantizacion Q4_K_M y Q5_K_M introduce perdida de precision, y no se aportan evaluaciones de la version GGUF.
- El uso en contextos clinicos o diagnostico genetico requiere validacion independiente y supervision humana; el modelo puede ofrecer predicciones plausibles pero incorrectas o infravalorar variantes.
- No se documentan sesgos especificos ni datos de entrenamiento detallados: la composicion del dataset base, el numero de tokens y si hubo RLHF/DPO figuran como no disponibles, lo que dificulta auditar sesgos de representacion de organismos o poblaciones.
- El repositorio GGUF registra 0 descargas y 0 likes y se creo el mismo dia de la consulta; es un artefacto nueva sin validacion comunitaria.
- Las cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) estan en un repositorio separado (`ggufvault/Carbon-X-i1-GGUF`) y no se incluyen aqui.
- La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, pero no se detallan pruebas de integracion con herramientas concretas.
- No se publican cifras de latencia, throughput ni consumo de memoria oficiales; las estimaciones de VRAM son orientativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Carbon-X-GGUF
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- Linaje (Qwen3-14B): https://huggingface.co/Qwen/Qwen3-14B
- Variante iMatrix: https://huggingface.co/ggufvault/Carbon-X-i1-GGUF
- Perfil del autor GGUF: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks del modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X/resolve/main/figures/carbon-x-banner.png
- Figura de puntuacion frente a coste: https://huggingface.co/HuggingFaceBio/Carbon-X/resolve/main/figures/score-vs-cost.png
- Logos de instituciones colaboradoras: https://huggingface.co/HuggingFaceBio/Carbon-X/resolve/main/figures/partner-logos.png

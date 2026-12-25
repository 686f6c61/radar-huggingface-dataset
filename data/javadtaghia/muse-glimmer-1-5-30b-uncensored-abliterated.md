# javadtaghia/Muse-Glimmer-1.5-30B-Uncensored-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Abliterated es una cuantizacion GGUF de Muse-Glimmer-1.5-30B de Meta, modificada por javadtaghia (y, segun el contenido de la model card, distribuida originalmente bajo la cuenta aimlapi) para eliminar la direccion de rechazo (*refusal-direction edit*) directamente en los pesos. El resultado es un modelo multimodal de tipo imagen-texto-a-texto con aproximadamente 27,85 mil millones de parametros, orientado a ejecucion local con llama.cpp y con la censura conductual del modelo base atenuada o suprimida.

La publicacion es experimental: se trata de la primera compilacion del autor, con 18 cuantizaciones GGUF que van de 7,46 GB (IQ2_XXS_RXS) a 29,61 GB (Q8_0), mas un proyector de vision de 3,85 GB y una LoRA de 8,62 MB que aplica la edicion sobre un GGUF estandar. La relevancia practica reside en que permite desplegar en hardware de consumo o en una unica GPU de 80 GB un modelo de casi 28B con vision y sin los filtros de rechazo del entrenamiento original, algo que no ofrecen las versiones oficiales.

La informacion disponible sobre el modelo base es escasa: la model card no documenta arquitectura interna, longitud de contexto, composicion del dataset ni resultados de benchmarks. Todos los datos de rendimiento publicados son metricas de fidelidad de la cuantizacion frente al BF16 original (acuerdo top-1 y divergencia KL), no evaluaciones de calidad de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer multimodal con proyector de vision; inferida de la tarea image-text-to-text) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; variantes RCO y GSQ-RCO (IQ3_S_RCO, IQ2_XXS_RL, IQ2_XXS_RM, IQ2_XXS_S, IQ2_XXS_RXS) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA GGUF de 8,62 MB; proyector de vision mmproj en BF16 y F16 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones, numero de cabezas ni detalles del codificador de vision). La unica evidencia estructural es el pipeline declarado `image-text-to-text` y la existencia de un proyector multimodal (`mmproj`) de 3,85 GB, que confirma un diseno de modelo de lenguaje con adaptador de vision acoplado, ejecutable en llama.cpp con soporte de imagenes.

El entrenamiento del modelo base no esta documentado en la informacion proporcionada: se desconocen el numero de tokens, la composicion del corpus, la presencia de RLHF o DPO y cualquier innovacion tecnica declarada. Lo que si documenta la model card es el post-procesado: una edicion de la direccion de rechazo (*abliteration*) aplicada sobre los pesos del modelo base de Meta, empaquetada tanto en los GGUF completos como en una LoRA independiente de 8,62 MB. Las cuantizaciones RCO y GSQ-RCO incorporan la LoRA 1.1 integrada y se acompanan de mediciones en A100 en un fichero `gsq-results.json`. Los pesos de vision tambien reciben la edicion, segun la model card.

## Capacidades

- Generacion de texto conversacional multirrunda, declarada en los tags del repositorio como `conversational`.
- Comprension de imagenes y texto combinados: entrada de tipo image-text y salida de texto, mediante el proyector `mmproj` en BF16 o F16.
- Ejecucion local con llama.cpp, incluyendo variantes con desactivacion de offload del proyector en CPU (`--no-mmproj-offload` con F16).
- Conducta de rechazo suprimida o reducida mediante edicion de la direccion de rechazo, orientada a usos sin filtros de moderacion del modelo base.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) para servir el modelo mediante APIs compatibles.
- Capacidades especiales adicionales (razonamiento explicito, tool calling, agentes, matematicas formales, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Redaccion y analisis de documentos legales o periodisticos sin filtros de moderacion: el modelo base de casi 28B parametros permite trabajar con textos sensibles (violencia, contenido para adultos, temas controvertidos) que las versiones alineadas rechazan sistematicamente. Apropiado porque la edicion de rechazo se aplica sobre los pesos y no depende de un prompt especial.
- Analisis de imagenes en entornos locales y sin conexion: con el proyector `mmproj` en BF16 sobre CUDA y una cuantizacion Q4_K_M (16,94 GB), el modelo se ejecuta en una GPU de 24 GB y permite describir, clasificar o transcribir imagenes sin enviar datos a un servicio externo.
- Investigacion sobre seguridad y alineacion de modelos: la disponibilidad de una LoRA de 8,62 MB que aplica o revierte la edicion de rechazo permite comparar sistematicamente la conducta del modelo con y sin modificacion en experimentos controlados sobre taxas de rechazo.
- Procesamiento por lotes en una unica H100 80 GB: segun los datos publicados por el autor, `llama-bench` sobre una H100 arroja entre 73,6 tok/s (Q8_0, 29,61 GB) y 110,1 tok/s (IQ4_XS, 15,22 GB), lo que permite servir cargas de generacion masiva con una sola GPU.
- Despliegue en portatil o equipo de escritorio con 8-16 GB de VRAM: las cuantizaciones IQ2 y IQ3 (de 7,46 GB a 12,52 GB) permiten ejecutar un modelo de 28B con vision en GPUs de consumo, a costa de una fidelidad top-1 frente al BF16 del 76-91 %.
- Generacion de codigo asistida con contexto visual: la combinacion de vision y modelo de lenguaje de casi 28B permite pasar capturas de pantalla de interfaces o diagramas de arquitectura y obtener codigo o anotaciones, con la cuantizacion Q6_K (22,87 GB, 95,7 % de acuerdo top-1) como opcion de maxima fidelidad en una GPU de 24-32 GB.
- Fine-tuning ligero sobre el modelo base: la LoRA proporcionada muestra que es viable aplicar adaptadores pequenos (8,62 MB) sobre los pesos GGUF, lo que sirve como referencia para desarrollar adaptaciones propias sobre el modelo abliterado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible. Los unicos datos de rendimiento son mediciones de fidelidad de la cuantizacion frente al modelo original en BF16, sobre 16 fragmentos de 2.048 tokens (top-1 agreement), y de velocidad con `llama-bench` en una H100 80 GB. El autor advierte de que estas cifras acompanaron la compilacion y no se han vuelto a ejecutar.

| Cuantizacion | Tamano | Acuerdo top-1 | tok/s (H100) |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7 % | 73,6 |
| Q6_K | 22,87 GB | 95,7 % | 78,2 |
| Q5_K_M | 19,81 GB | 95,2 % | 80,6 |
| Q4_K_M | 16,94 GB | 94,0 % | 91,9 |
| IQ4_XS | 15,22 GB | 93,9 % | 110,1 |
| Q3_K_M | 13,68 GB | 90,3 % | 98,9 |
| IQ3_S | 12,52 GB | 91,6 % | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1 % | 88,8 |
| Q2_K | 10,69 GB | 86,0 % | 119,8 |
| RCO IQ3_S_RCO | 10,65 GB | 90,0 % | 90,8 |
| IQ2_M | 9,85 GB | 85,6 % | 89,6 |
| RCO IQ2_XXS_RL | 9,80 GB | 88,5 % | 90,3 |
| IQ2_S | 9,13 GB | 82,6 % | 91,3 |
| IQ2_XS | 8,71 GB | 80,6 % | 94,4 |
| RCO IQ2_XXS_RM | 8,70 GB | 84,8 % | 94,1 |
| IQ2_XXS | 7,96 GB | 75,6 % | 102,4 |
| GSQ-RCO IQ2_XXS_S | 7,95 GB | 80,7 % | 96,2 |
| RCO IQ2_XXS_RXS | 7,46 GB | 76,9 % | 98,6 |

Mediciones de las variantes RCO y GSQ-RCO con LoRA 1.1 integrada en A100 (texto y codigo):

| Cuantizacion | Tamano | Texto top-1 | Texto KL | Codigo top-1 | Codigo KL |
|---|---:|---:|---:|---:|---:|
| RCO IQ2_XXS_RXS | 7,46 GB | 76,882 % | 0,463859 | 79,399 % | 0,433517 |
| GSQ-RCO IQ2_XXS_S | 7,95 GB | 80,663 % | 0,330077 | 81,953 % | 0,326984 |
| RCO IQ2_XXS_RM | 8,70 GB | 84,806 % | 0,197388 | 85,264 % | 0,220786 |

## Requisitos de hardware

- VRAM para inferencia: entre 7,46 GB (IQ2_XXS_RXS) y 29,61 GB (Q8_0) solo para los pesos de texto; hay que sumar 3,85 GB del proyector de vision si se procesan imagenes.
- Recomendacion del autor: empezar por Q4_K_M (16,94 GB), que cabe con margen en una GPU de 24 GB (RTX 3090, RTX 4090) y ofrece un 94,0 % de acuerdo top-1. Para maxima fidelidad, Q6_K (22,87 GB) o Q8_0 (29,61 GB) en GPUs de 32-48 GB.
- Consumer GPU: si cabe en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; las variantes IQ2 e IQ3 (7,46-12,52 GB) caben en GPUs de 12-16 GB (RTX 4070 Ti, RTX 5080) e incluso en tarjetas de 8-10 GB con contexto reducido.
- GPU de centro de datos: los datos de velocidad publicados corresponden a una H100 80 GB; las mediciones de fidelidad de las variantes RCO y GSQ-RCO se realizaron en A100.
- Despliegue: llama.cpp como backend principal (el repositorio es `library_name: gguf` con tags `llama.cpp`); compatible con endpoints. Soporte de vLLM, Ollama o TGI no disponible en la informacion proporcionada.
- Proyector de vision: BF16 en CUDA; F16 con `--no-mmproj-offload` cuando se ejecuta en CPU.
- Throughput: 73,6 tok/s (Q8_0) a 119,8 tok/s (Q2_K) en una H100 80 GB segun `llama-bench`. La latencia no se publica.

## Comparativa con modelos similares

La informacion disponible no identifica modelos comparables de la misma familia ni de longitud de contexto, licencia y disponibilidad equiparables; los unicos puntos de referencia que proporciona la model card son el propio modelo base oficial (`meta-models/Muse-Glimmer-1.5-30B`) y las cuantizaciones de la misma serie.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (oficial, BF16) | ~27,85B | No disponible | Referencia de las mediciones top-1 y KL | Apache-2.0 (segun repositorio) | Hugging Face, cuenta meta-models |
| Muse-Glimmer-1.5-30B-Uncensored-Abliterated Q6_K | ~27,85B | No disponible | 95,7 % de acuerdo top-1 con el BF16; 78,2 tok/s en H100 | Apache-2.0 | Hugging Face, cuenta javadtaghia/aimlapi |
| Muse-Glimmer-1.5-30B-Uncensored-Abliterated IQ4_XS | ~27,85B | No disponible | 93,9 % de acuerdo top-1; 110,1 tok/s en H100 | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-Abliterated IQ2_XXS | ~27,85B | No disponible | 75,6 % de acuerdo top-1; 102,4 tok/s en H100 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Publicacion experimental: el autor la califica como “first experimental build”, con 0 descargas y 0 likes en el momento de la ficha, sin revision por parte de terceros.
- La model card mezcla rutas de la cuenta `aimlapi` (enlaces a ficheros, sumas SHA-256 y JSON de mediciones) con la cuenta `javadtaghia`; conviene verificar los enlaces antes de descargar y comprobar las sumas SHA-256.
- Las metricas de acuerdo top-1 y KL no miden calidad de tarea: no hay evidencia publicada de que el modelo mantenga el rendimiento del base en razonamiento, codigo o matematicas tras la cuantizacion y la edicion.
- La edicion de la direccion de rechazo y las cuantizaciones agresivas pueden degradar la coherencia y aumentar la generacion de contenido danino; el modelo no incorpora moderacion de salida.
- No hay informacion sobre idiomas soportados, sesgos conocidos, longitud de contexto efectiva ni riesgo de alucinacion medido.
- El autor reconoce que las cifras de velocidad y fidelidad “acompanaron la compilacion y no se han vuelto a ejecutar”, por lo que deben tratarse como no reproducidas independientemente.
- Licencia Apache-2.0 declarada, pero el uso comercial de una version abliterada puede entrar en conflicto con las condiciones de uso del modelo base de Meta; no se detalla en la informacion disponible si el modelo base impone restricciones adicionales.
- Repositorio de 240,4 GB: descargar solo el fichero GGUF y el `mmproj` necesarios, no el repositorio completo.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/javadtaghia/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checksums SHA-256 (ruta citada en la model card): https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/SHA256SUMS
- Mediciones GSQ-RCO en A100 (ruta citada en la model card): https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/gsq-results.json
- LoRA GGUF (8,62 MB): https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf
- Proyector de vision BF16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf
- Proyector de vision F16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-F16.gguf
- API citada en la model card: https://aimlapi.com/uncensored-ai

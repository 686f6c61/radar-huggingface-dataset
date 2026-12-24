# ccrok/StrataQ-Qwen4-35B-A3B

## Resumen

StrataQ-Qwen4-35B-A3B es un adaptador de memoria a largo plazo de tipo puro tensor (sin base de datos RAG externa) desarrollado por el usuario ccrok para los modelos congelados Qwen/Qwen4-35B-A3B y Qwen/Qwen4-35B-A3B-FP8. El adaptador, denominado QSA (Stratified QSA Evolving Tensor Memory), pesa 38,77 MiB (20,3 M de parámetros) y se aplica sobre 10 capas seleccionadas del backbone, sin modificar ningún parámetro de este. Su implementación es limpia (clean-room) bajo licencia MIT, basada en la especificación matemática de MemT-1.0.

El problema que resuelve es el de mantener memoria persistente y causal sobre documentos de hasta 22,89 millones de tokens en un único documento, con un estado GPU L1 activo de como máximo 320 MiB (54.784 tokens en el núcleo Asym-INT4 y fondo KIVI INT2) y páginas numéricas en RAM del host (L2). Esto permite superar la ventana de contexto nativa del backbone sin almacenar texto bruto en las páginas de memoria, mediante consolidación evolutiva con delta merge y adelgazamiento de anclas.

Es relevante porque reporta resultados SOTA en BEAM-10M (70,0 % sobre 11,43 M de tokens brutos) y 93,25 % en StrataQ-NovelBench-20M, con una regresión cero (11/11 suites bit-exact) sobre las capacidades originales del backbone. Está etiquetado con los idiomas inglés y chino, y declara explícitamente haber sido desarrollado casi en su totalidad por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QSA (Stratified QSA Evolving Tensor Memory) sobre backbone Qwen4-35B-A3B congelado; memoria jerárquica L1 (GPU, estado tensor) y L2 (RAM del host, páginas numéricas) |
| Parametros totales | 20.321.460 parámetros en el adaptador (38,77 MiB en BF16); parámetros del backbone: no disponible en la información proporcionada |
| Parametros activos | No disponible en la información proporcionada (el backbone se etiqueta como A3B, pero no se detalla el conteo activo) |
| Longitud de contexto | Ventana reciente configurable entre 131K (`compact`) y 2,1M (`max_1m`) en L2; estado GPU L1 por defecto de 54.784 tokens; documentos evaluados de hasta 22,89M tokens |
| Tipos de cuantizacion | Backbone en FP8 (variante FP8) o BF16; adaptador en BF16; estado L1 en Asym-INT4 (núcleo) + KIVI INT2 (fondo) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (`best_strataq_adapter.safetensors`) + `best_adapter_config.json`; librería `strataq` |

## Arquitectura y entrenamiento

StrataQ es un adaptador de calibración QSA que se acopla a 10 capas del backbone Qwen4-35B-A3B (capas {3, 7, 11, 15, 19, 23, 27, 31, 35, 39}) sin modificar los pesos del modelo base. La memoria se organiza en dos niveles: L1 en GPU, con un estado tensor activo por defecto de 54.784 tokens y 313,59 MiB comprimidos, y L2 en RAM del host, compuesto exclusivamente por páginas numéricas puras (sin `.text` ni `token_ids`). La consolidación es de horizonte deslizante e incluye un `HEAD`, una etapa A de adelgazamiento de anclas en menos de 2 ms y una etapa B de fusión de deltas en reposo mediante un `Changelog`. El perfilado se desacopla en dos ejes: RAM del host hacia L2 y VRAM/ventana de contexto hacia L1, con un modo canónico `canonical_320mib` para ventanas de 64K a 1M.

El adaptador se entrenó en precisión BF16 y es compatible hacia atrás con los formatos de cableado `memt_qwen4`, `memt-qwen4` y `memt-*`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; indica únicamente que el flujo de arquitectura, implementación, entrenamiento y evaluación fue construido de forma autónoma por IA (Gemini 4 / Antigravity) y que se basa en la especificación pública de MemT-1.0 (`arXiv:2610.26825v3`). No se han publicado detalles sobre decodificación especulativa, atención lineal u otras innovaciones fuera del mecanismo de memoria descrito.

## Capacidades

- Memoria a largo plazo sobre documentos extensos: mantiene recuperación verbatim y evolutiva sobre corpus de hasta 22,89M de tokens en un único documento, con estado GPU L1 acotado a 320 MiB.
- Recuperación causal en dos etapas: Stage-1 de recall y Stage-2 causal, con un 97,30 % de cumplimiento de restricciones físicas irreversibles en StrataQ-NovelBench-20M.
- Memoria evolutiva sin texto bruto: consolidación de deltas y adelgazamiento de anclas, sin base de datos RAG externa y sin almacenar texto en las páginas.
- Capacidades heredadas del backbone Qwen4-35B-A3B: generación de texto, razonamiento, código y matemáticas (según las capacidades del modelo base, no detalladas en la ficha).
- Soporte multilingüe en inglés y chino, con evaluación específica en chino (holdout de 5 libros de web-fiction con 14,26M de tokens).
- Compatibilidad con interfaces públicas Apache-2.0 de Qwen4, transformers y SGLang, y con los formatos `memt_*`.
- Regresión cero declarada: 11/11 suites bit-exact con 0,0 % de delta en las suites de capacidad de Artificial Analysis.
- Modos verbatim y evolving, seleccionables según el caso de uso y el presupuesto de memoria.

## Casos de uso

- Análisis de novelas y corpus literarios extensos: el modelo puede responder preguntas causales sobre documentos de hasta 22,89M de tokens en un único fichero, con memoria L1 acotada a 320 MiB, lo que evita truncar el contexto o reconstruir un índice RAG externo.
- Asistentes con memoria de usuario a largo plazo: PersonaMem-v2 (72,0 % con ~34K tokens) y LoCoMo (94,0 % con ~25K tokens) indican que el adaptador mantiene perfiles y hechos de usuario sin almacenar texto bruto en las páginas.
- Auditoría y trazabilidad documental: HaluMem con ~195K tokens alcanza 94,0 %, y el estado L2 almacena solo páginas numéricas, lo que reduce la exposición de texto sensible en memoria.
- Razonamiento sobre hilos de conversación de gran extensión: LongMemEval-S (~115K tokens) con 90,0 % en BF16 y 2 % de alucinación permite gestionar sesiones largas multi-turno con deltas consolidados.
- Procesamiento de transcripciones y registros operativos de hasta 11,43M de tokens: BEAM-10M con 70,0 % y TTFT de 247,56 ms en FP8 permite consultas interactivas sobre volúmenes que no caben en la ventana nativa del backbone.
- Integración en pipelines SGLang/transformers: el adaptador se carga sobre Qwen4-35B-A3B-FP8 sin mutar el backbone, por lo que puede añadirse a un despliegue existente y retirarse sin afectar al modelo base.
- Investigación en memoria paramétrica: el código MIT y el adaptador de 38,77 MiB permiten reproducir y extender los experimentos de QSA y MemT-1.0 sobre un backbone público.

## Benchmarks y rendimiento

Resultados declarados por el autor en NVIDIA RTX PRO 6000 Blackwell 96GB, con `DeepSeekJudge` y `memory_read=False` (0,0 %):

| Benchmark | Escala de contexto | Verbatim FP8 | Evolving FP8 | Verbatim BF16 | Referencias externas publicadas |
|---|---:|---:|---:|---:|---|
| LoCoMo | ~25K tok | 94,0 % | 87,5 % | 94,0 % | Hindsight 92,0 % · Honcho 89,9 % · MemOS 88,83 % · OpenViking 82,86 % |
| PersonaMem-v2 | ~34K tok | 72,0 % | 70,0 % | 68,0 % | MemOS 40,58 % |
| HaluMem | ~195K tok | 94,0 % | 87,5 % | 90,0 % | MemOS 80,91 % |
| LongMemEval-S | ~115K tok | 84,0 % | 87,5 % | 90,0 % (2 % alucinación) | Hindsight-20B 83,6 % · Hindsight-120B 89,0 % · MemOS 89,2 % |
| BEAM (100K/500K) | 100K–500K tok | 60,0 % | 60,0 % | 66,0 % (100K: 75,0 %) | MemOS 56,75 % · Hindsight-500K 71,1 % · Hindsight-100K 75,0 % |
| BEAM-1M | 1,02M tok | 46,0 % | no disponible | 60,0 % | MemOS 56,75 % · Hindsight-1M 73,9 % |
| BEAM-10M | 11,43M tok | 70,0 % (TTFT 247,56 ms) | 70,0 % (pro 524K) | 70,0 % (TTFT 349,03 ms) | Hindsight 64,1 % · MemOS 56,75 % |

Resultados adicionales de StrataQ-NovelBench-20M (FP8 evolving):

| Suite | Tokens del corpus (máx. doc único) | Casos (S1/S2) | Global | Stage-1 | Stage-2 causal | Restricción irreversible | Alucinación | TTFT medio | L1 GPU máx. | `memory_read=False` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| StrataQ-NovelBench-20M (14 libros ZH/EN) | 45,57M (22,89M) | 415 (257/158) | 93,25 % | 93,77 % | 92,41 % | 97,30 % | 4,34 % | 236,4 ms | 313,59 MiB | 60,0 % (prior clásico) |
| Holdout sin prior de 5 libros web-fiction en chino | 14,26M (4,14M) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card declara 11/11 suites bit-exact con 0,0 % de delta en las suites de capacidad de Artificial Analysis. No se incluyen resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks genéricos del backbone. El autor advierte que el desarrollo se realizó casi por completo mediante IA y que no garantiza que cada cifra esté libre de errores.

## Requisitos de hardware

- El adaptador ocupa 38,77 MiB en BF16; requiere el backbone Qwen4-35B-A3B (FP8 o BF16) cargado como modelo base.
- Estado GPU L1 activo por defecto: 54.784 tokens, 313,59 MiB en el modo `canonical_320mib`; el perfilado permite ajustar la ventana L1 según la VRAM disponible.
- La RAM del host aloja el banco de páginas L2 con una ventana reciente configurable entre 131K y 2,1M tokens (`compact` a `max_1m`); el consumo exacto de RAM no está disponible en la información proporcionada.
- Evaluado en NVIDIA RTX PRO 6000 Blackwell 96GB; no se publican requisitos de VRAM para otros modelos de GPU.
- El tamaño del backbone no está detallado en la ficha; no es posible confirmar si cabe en GPU de consumo (por ejemplo, RTX 4090) con FP8 o cuantización GGUF.
- Despliegue: el autor cita compatibilidad con interfaces públicas de Qwen4, transformers y SGLang; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: TTFT de 247,56 ms (FP8, BEAM-10M) y 349,03 ms (BF16, BEAM-10M), con un TTFT medio de 236,4 ms en StrataQ-NovelBench-20M. El throughput en tokens por segundo no está disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Adaptador/parámetros | Contexto o escala | Resultados destacados | Licencia |
|---|---|---|---|---:|---|
| StrataQ-Qwen4-35B-A3B | Adaptador de memoria QSA sobre Qwen4-35B-A3B congelado | 38,77 MiB, 20,3M parámetros (sobre backbone) | Hasta 22,89M tokens; L1 320 MiB | LoCoMo 94,0 %; BEAM-10M 70,0 %; NovelBench 93,25 % | MIT |
| MemOS | Sistema de memoria externo | No disponible en la información proporcionada | No disponible | LoCoMo 88,83 %; HaluMem 80,91 %; BEAM 56,75 % | No disponible en la información proporcionada |
| Hindsight | Sistema de memoria (variantes 20B y 120B) | No disponible en la información proporcionada | Hasta 1M en BEAM | LoCoMo 92,0 %; LongMemEval 83,6 % (20B) y 89,0 % (120B); BEAM-1M 73,9 % | No disponible en la información proporcionada |
| MemT-1.0 | Especificación matemática de memoria paramétrica sobre la que se basa StrataQ | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Licencia PolyForm según se cita en la ficha (StrataQ no copia código) |

La comparativa se limita a los datos incluidos en la model card; no se dispone de cifras de otros modelos de memoria sobre Qwen4 ni de tamaños de backbone para completar la tabla.

## Limitaciones y advertencias

- Proyecto declarado como construido casi por completo por IA (Gemini 4 / Antigravity); el autor no garantiza que las cifras ni la lógica estén libres de errores y solicita auditorías y PRs.
- El rendimiento depende del backbone Qwen4-35B-A3B y de la aplicación de los pesos del adaptador en las 10 capas QSA; sin esos componentes no funciona.
- Idiomas declarados únicamente inglés y chino; no se garantiza comportamiento multilingüe en otras lenguas.
- LongMemEval-S reporta un 2 % de alucinación en BF16 y NovelBench-20M un 4,34 %; el riesgo de alucinación no es nulo en consultas sobre documentos extensos.
- El modo evolving pierde precisión frente a verbatim en LoCoMo (87,5 % frente a 94,0 %) y HaluMem (87,5 % frente a 94,0 %); la elección del modo implica un compromiso.
- En BEAM-10M, el modo evolving «pro» utiliza una ventana de 524K tokens, lo que puede implicar mayor uso de RAM del host; el consumo exacto no está disponible.
- Los resultados de BEAM-1M en verbatim FP8 (46,0 %) quedan por debajo de las referencias externas citadas (MemOS 56,75 %, Hindsight 73,9 %), por lo que el rendimiento no es uniformemente superior.
- La licencia MIT cubre la implementación y el adaptador, pero no se indica explícitamente la licencia del backbone Qwen4 subyacente, que debe comprobarse antes de uso comercial.
- El repositorio de Hugging Face muestra 0 GB de tamaño y 0 descargas en el momento de la consulta, aunque la model card declara un archivo de 38,77 MiB; puede tratarse de metadatos no actualizados.
- No se ha publicado el pipeline de inferencia ni requisitos de VRAM para GPU de consumo, lo que limita la evaluación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ccrok/StrataQ-Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/CHEN-CR-JS/StrataQ
- Issues y PRs del repositorio: https://github.com/CHEN-CR-JS/StrataQ/issues
- Licencia del repositorio: https://github.com/CHEN-CR-JS/StrataQ/blob/main/LICENSE
- Paper de referencia MemT-1.0: https://arxiv.org/abs/2610.26825 (versión v3)
- Repositorio MemT-1.0: https://github.com/MemTensor/MemT-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8

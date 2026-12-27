# kingjones777/Wald-4B-SuperRoc-GGUF

## Resumen

Wald-4B-SuperRoc-GGUF es una cuantización de precisión mixta (4 y 6 bits, 4,61 bits por peso de media) del modelo org2ai/Wald-4B, publicada por el usuario kingjones777. Emplea el formato ROCmFP4, un esquema de 4 bits disenado específicamente para GPU AMD (4,25 bits por peso con una escala cada 32 pesos), y está empaquetada en un único archivo GGUF de 2,51 GB. El repositorio apunta a despliegues locales sobre hardware AMD, en particular Strix Halo (Ryzen AI Max+ 395, gfx1151), mediante el motor de inferencia Super Roc.

El modelo base tiene 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) y una ventana de contexto declarada de 131.072 tokens en la configuración de ejemplo del autor. La ficha se centra en el artefacto cuantizado: no documenta la arquitectura interna, el dataset de entrenamiento ni los idiomas soportados del modelo original, por lo que esos datos figuran como no disponibles. La licencia es Apache 2.0, lo que permite uso comercial y modificación.

Su relevancia radica en que demuestra que un modelo de 4B puede ejecutarse con cuantización de 4 bits nativa para ROCm manteniendo una perplejidad prácticamente idéntica a la de un Q4_K_M estándar (9,55 frente a 9,49 sobre un documento técnico en inglés de 11K tokens con contexto de 4096), con velocidades de generación de 81 a 140 tokens por segundo en un chip de consumo con memoria unificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es org2ai/Wald-4B; el autor menciona capas feed-forward, atención y capas recurrentes, lo que sugiere un diseño híbrido con estado recurrente, sin detalle confirmado) |
| Parámetros totales | 4.326.350.848 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuración de ejemplo del autor); perplejidad medida con contexto 4096 |
| Tipos de cuantización | ROCmFP4 (4,25 bits/peso), Q6_K, Q8_0, FP32; media de 4,61 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único: Wald-4B-Q4_0-ROCmFP4-FAST-imatrix.gguf, 2,51 GB) |

Distribución de precisión del archivo GGUF:

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---:|---:|
| Capas feed-forward, atención, capas recurrentes y cabecera draft integrada | ROCmFP4 | 4,25 | 1,95 GB |
| Embedding de entrada | Q6_K | 6,56 | 0,52 GB |
| Cabecera draft integrada y capas recurrentes | Q8_0 | 8,5 | 18 MB |
| Capas recurrentes, normas y escalas | FP32 | 32 | 4 MB |

## Arquitectura y entrenamiento

La información disponible corresponde al artefacto cuantizado, no al entrenamiento del modelo base. El autor indica que el archivo se generó a partir de org2ai/Wald-4B mediante cuantización mixta con el formato ROCmFP4, derivado de los formatos ROCm-FP4 desarrollados por el equipo y los contribuidores de ROCmFPX, junto con trabajo de llama.cpp/ggml (MIT). El archivo se generó con una matriz de importancia (imatrix), según el nombre del fichero.

La descripción de precisión del autor menciona explícitamente capas feed-forward, atención, capas recurrentes y una cabecera draft (drafter) integrada en el modelo. La presencia de capas recurrentes apunta a una arquitectura híbrida con estado recurrente, y la cabecera draft sugiere soporte para decodificación especulativa interna, aunque el autor indica que el drafter estaba desactivado en las mediciones publicadas. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset, proceso de alineamiento (RLHF/DPO) ni innovaciones de entrenamiento del modelo base.

## Capacidades

- Generación de texto y código: el autor publica mediciones específicas de generación de código (139,6 tok/s de media en dos prompts de código).
- Razonamiento con modo "thinking": el modelo admite activación por petición mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Tool calling / function calling: medido por el autor con 7 aciertos de 8 en modo requerido y 7 de 8 en modo automático.
- Conversación multi-turno con caché de prompt: en la segunda vuelta se reutilizaron 6.955 de 6.979 tokens de prompt.
- Contexto largo: carga declarada de 131.072 tokens en el motor Super Roc.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible (el repositorio solo declara la etiqueta conversational).

## Casos de uso

- Asistente local de programación en estaciones de trabajo AMD: el modelo puede servir un endpoint compatible con la API de OpenAI (el repositorio lleva la etiqueta endpoints_compatible) y generar código a 139,6 tok/s en Strix Halo, suficiente para autocompletado y chat de código interactivo sin salida a la nube.
- Agentes de múltiples pasos con tool calling: con 7/8 llamadas correctas en las pruebas del autor, es viable para flujos de agente con funciones externas simples (búsqueda en documentos, ejecución de comandos locales, consultas a APIs), siempre que se validen las argumentaciones generadas.
- Procesamiento de documentos largos en local: la ventana de 131.072 tokens permite resumir, extraer y responder preguntas sobre contratos, informes técnicos o repositorios completos en un equipo de escritorio con memoria unificada.
- Análisis técnico de documentación en inglés: la perplejidad de 9,55 sobre un documento técnico de 11K tokens indica que el modelo mantiene calidad razonable en ese dominio, aunque el autor solo reporta esa medición.
- Asistente conversacional privado con caché de prompt: la reutilización de 6.955 de 6.979 tokens en la segunda vuelta reduce el coste de las conversaciones multi-turno, útil para sesiones largas con contexto establecido (manuales, historiales).
- Sustitución de un Q4_K_M estándar en pipelines existentes de llama.cpp: al ofrecer un rendimiento de perplejidad casi idéntico (9,55 frente a 9,49), puede emplearse como artefacto de sustitución directa en despliegues sobre GPU AMD sin revalidar la calidad de forma extensiva.
- Inferencia offline en portátiles o mini-PC con GPU AMD RDNA 3/3.5/4: la build de vista previa para otras GPU AMD permite experimentar en hardware distinto de Strix Halo, dejando en memoria del sistema las capas que no caben en VRAM.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y perplejidad propias, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la información disponible.

| Métrica | Valor | Entorno |
|---|---|---|
| Perplejidad (documento técnico inglés, 11K tokens, contexto 4096) | 9,55 | Strix Halo |
| Perplejidad del Q4_K_M estándar del mismo modelo | 9,49 | Referencia del autor |
| Tiempo de carga | 2 s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 |
| Prompt processing (p1k) | 3212,1 tok/s | Medición 2026-11-23 |
| Prompt processing (p8k) | 3297,6 tok/s | Medición 2026-11-23 |
| Generación (p1k) | 81,17 tok/s | Una petición a la vez |
| Generación (p8k) | 137,03 tok/s | Una petición a la vez |
| Generación de código | 139,6 tok/s | Media de 2 prompts de código |
| Tool calls (required / auto) | 7/8 / 7/8 | Medición del autor |
| Caché de prompt, turno 2 | 6955 / 6979 tokens | Medición del autor |
| Contexto cargado | 131.072 tokens | Configuración de ejemplo |
| Drafter | desactivado | Configuración de ejemplo |

## Requisitos de hardware

- VRAM estimada: el archivo pesa 2,51 GB, por lo que la inferencia requiere del orden de 3 GB de memoria de modelo más la caché KV para el contexto elegido; con 131.072 tokens la caché KV domina el consumo total.
- Hardware objetivo: Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada; el autor reporta 81 a 140 tok/s de generación y más de 3200 tok/s de prompt.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); no hay velocidades publicadas para esas variantes. Las GPU con menos memoria que el modelo pueden mantener capas en memoria del sistema a menor velocidad.
- GPU NVIDIA: no se menciona soporte; el formato ROCmFP4 está orientado a GPU AMD y Hugging Face no reconoce esos tipos de tensor, por lo que la etiqueta del Hub puede mostrar un valor distinto.
- Despliegue: motor Super Roc (`superroc serve`), compatible con un endpoint de API OpenAI y con la herramienta Lemonade mediante `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`. El autor indica que Super Roc se construye sobre llama.cpp/ggml.
- Latencia y throughput: los únicos datos son los de la tabla anterior (medidos en Strix Halo, una petición simultánea, drafter desactivado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wald-4B-SuperRoc-GGUF (este) | 4,33B (4,61 bits/peso, 2,51 GB) | 131.072 (configuración de ejemplo) | Perplejidad 9,55 (11K tokens, ctx 4096); 81-140 tok/s en Strix Halo | Apache 2.0 | Hugging Face, 457 descargas, 0 me gusta |
| Wald-4B Q4_K_M (referencia del autor) | 4,33B | no disponible | Perplejidad 9,49 | no disponible | no disponible |
| org2ai/Wald-4B (modelo base) | 4,33B | no disponible | no disponible | no disponible | Hugging Face (referenciado por el autor) |

No se dispone de datos de otros modelos comparables de 4B en la información proporcionada.

## Limitaciones y advertencias

- Calidad del modelo base no documentada: esta ficha no dispone de evaluaciones de MMLU, HumanEval, GSM8K ni de humanidad de respuestas; la única señal de calidad es la perplejidad reportada por el autor sobre un documento técnico en inglés.
- Idiomas: no consta la cobertura multilingüe; la perplejidad medida es solo en inglés y no hay datos en castellano.
- Riesgo de alucinación: no evaluado en la información disponible; la capacidad de tool calling (7/8) implica un 12,5 % de fallos en las pruebas del autor, por lo que conviene validar argumentos antes de ejecutarlos.
- Dependencia de hardware específico: las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151) con Super Roc 0.20.0; en otras GPU AMD solo existe una build de vista previa sin métricas, y no se menciona soporte para NVIDIA ni CPU.
- Compatibilidad de lectura de pesos: Hugging Face no reconoce los tipos de tensor ROCmFP4, por lo que la etiqueta oficial del repositorio puede mostrar un tamaño o tipo incorrecto; el propio autor remite a la tabla leída de las cabeceras del archivo.
- Tooling limitado: requiere Super Roc o una build con soporte ROCmFP4; un llama.cpp estándar puede no cargar los tensores ROCmFP4.
- Contexto largo: aunque se cargan 131.072 tokens, la única medición de perplejidad se hizo con contexto 4096; no hay evidencia de degradación o retención en contextos extremos.
- Memoria: en GPU con menos memoria que el modelo, la caída de capas a memoria del sistema reduce el rendimiento de forma no cuantificada.
- Licencia Apache 2.0 en el artefacto; el repositorio base (org2ai/Wald-4B) no expone su licencia en la información disponible, por lo que conviene verificarla antes de uso comercial.
- Datos del Hub consistentes con un uso marginal: 457 descargas y 0 me gusta; no hay comunidad que haya validado el artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Wald-4B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/org2ai/Wald-4B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Incidencia para reportar resultados en GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX

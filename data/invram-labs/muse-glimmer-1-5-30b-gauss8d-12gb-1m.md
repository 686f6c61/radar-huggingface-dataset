# InVRAM-Labs/Muse-Glimmer-1.5-30B-Gauss8D-12GB-1M

## Resumen

Muse-Glimmer-1.5-30B-Gauss8D-12GB-1M es una distribución cuantizada y empaquetada por InVRAM Labs del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta (con su variante assistant como base secundaria). El objetivo del pack es ejecutar el modelo completo —29,78 mil millones de parámetros densos— junto con una ventana de contexto de 1.048.576 tokens sobre una única GPU consumer de 12 GB de VRAM, sin descargar capas del transformer a CPU o SSD. El repo ocupa 14,7 GB e incluye pesos en formato propietario `.g8d` (etiqueta Gauss8D), un drafter paralelo de decodificación especulativa DFlash-2 de 5 capas (0,81 GiB) y un sidecar de visión opcional de 1,80 GiB.

La propuesta técnica se apoya en dos piezas: la compresión Gauss8D, que reduce los pesos del backbone de texto de 55,46 GiB en BF16 a unos 8,35 GiB (~6,6×), y la decodificación especulativa DFlash-2, que permite verificar bloques de borrador de 16 tokens en paralelo con una sola lectura de pesos. Según la model card, el pack necesita 9,17 GiB de pesos residentes y alcanza 11,30 GiB de asignación con el contexto completo de 1M tokens, dejando margen dentro de los 11,63 GiB utilizables de una RTX 3060 de 12 GB con límite de potencia de 115 W.

Es relevante ahora porque demuestra que un modelo denso multimodal de 30B con contexto de un millón de tokens puede desplegarse en hardware de gama media-baja (RTX 3060, 4070, 5070) mediante un runtime propio (`invram-run`) y una licencia binaria específica, en lugar de depender de MoE dispersos o de GPUs de 80 GB. La contrapartida declarada por el autor es una pérdida de unos 9,5 puntos en MMLU-200 (75,0 % frente a 84,5 % en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y vídeo) con decodificación especulativa DFlash-2 de 5 capas y codificador de visión de 50 capas con adaptador; según la model card, el backbone es "29.78B dense" |
| Parametros totales | 29,78 B (dense en el backbone de texto; drafter DFlash-2 de 5 capas incluido en el mismo contenedor) |
| Parametros activos | no disponible (no es MoE; todos los parámetros densos se leen por token) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Gauss8D (`.g8d`, etiqueta `g8d`); no se detallan bits por peso ni esquemas adicionales |
| Idiomas soportados | no disponible (la model card solo menciona inglés en la evaluación "Text English Chat") |
| Licencia | `invram-binary-license` (licencia `other` en el campo license de Hugging Face) |
| Formato de pesos | `.g8d` (contenedor propietario de InVRAM); sidecar de visión `Muse-Glimmer-1.5-30B-vision.g8d` (1,80 GiB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B y meta-models/Muse-Glimmer-1.5-30B-assistant |
| Pipeline (Hugging Face) | image-text-to-text |
| Tamaño del repo | 14,7 GB |
| Runtime requerido | `invram-run==0.2.21` (se anuncia un pack nativo `v0.3.x`) |
| Tamaño de pesos en ejecución | 9,17 GiB residentes; 11,30 GiB asignados con contexto de 1M; 11,63 GiB utilizables en la tarjeta medida |
| Estado | Patent Pending (según InVRAM Labs) |
| Fecha de creación / actualización | 19 de diciembre de 2026 / 27 de diciembre de 2026 |
| Descargas / likes | 33 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 29,78 B de parámetros con capacidad multimodal: texto, imagen y vídeo, más un codificador de visión de 50 capas con adaptador. Sobre esa base, InVRAM Labs aplica su esquema de compresión Gauss8D, que según la model card reduce el backbone de texto de 55,46 GiB en BF16 a unos 8,35 GiB de pesos objetivo (~6,6× de reducción) y empaqueta el conjunto de pesos del modelo más el drafter en alrededor de 9,17 GiB. La decodificación especulativa usa el drafter paralelo DFlash-2 de 5 capas que Meta suministra oficialmente, incluido dentro del contenedor `.g8d`: el modelo objetivo lee sus pesos una sola vez para verificar en paralelo un bloque de 16 tokens borrador en Tensor Cores, con distribución de salida matemáticamente idéntica a la del modelo objetivo según el autor.

Para visión, el sidecar `Muse-Glimmer-1.5-30B-vision.g8d` (1,80 GiB en disco) carga el codificador de 50 capas capa a capa durante la codificación del prompt (~0,7-0,9 s en RTX 3060) y libera la memoria al terminar, quedando en 0,0 MiB de VRAM en reposo antes de comenzar la decodificación. Por encima de 768K tokens de contexto en tarjetas de 12 GB, el runtime aparca el drafter (0,81 GiB) en RAM del host para que la caché KV de 1.048.576 tokens quepa en 11,30 GiB. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo RLHF o DPO; la model card solo indica que los pesos derivan de los modelos base de Meta.

## Capacidades

- Generación de texto multimodal con el backbone denso de 30 B y ventana de contexto de 1.048.576 tokens.
- Entrada de imagen: preguntas y respuestas sobre imágenes (image-text-to-text) mediante el sidecar de visión opcional.
- Entrada de vídeo: comprensión de clips de varios fotogramas (video-text-to-text), con 10 fotogramas evaluados en la model card.
- Decodificación especulativa DFlash-2 con bloques de 16 tokens y 4,4-6,4 tokens aceptados por paso en código, matemáticas y OCR visual.
- Tool calling / function calling en JSON estricto: 20/20 en ToolCall-20, incluido bucle libre (loop-free) 20/20.
- Razonamiento y matemáticas: GSM8K-50 con 49/50 (98,0 %) según el autor.
- Generación de código: HumanEval-40 con 36/40 (90,0 %).
- Recuperación en contexto largo: NIAH 4/4 en 16K, 32K, 64K y 128K.
- Compatibilidad con clientes OpenAI (incluidos bloques `image_url` y `video`) y Anthropic (por ejemplo Claude Code) a través del servidor de `invram-run`.
- Integración documentada con agentes de código (Claude Code, Cursor, Codex, Antigravity, Cline) vía `AGENTS.md`.
- Multilingüismo: no disponible; la model card solo documenta evaluación de chat en inglés.

## Casos de uso

- Asistente de programación local en una RTX 3060 de 12 GB: el modelo soporta 90 % en HumanEval-40 y tool calling en JSON estricto, y puede servirse en `http://127.0.0.1:8088/v1` como backend OpenAI-compatible para clientes como Cursor o Cline; comprimido a 9,17 GiB de pesos deja margen para la caché KV.
- Razonamiento matemático en entornos sin conexión: con 98 % en GSM8K-50 y 45,63 tok/s en matemáticas medidas en RTX 3060 a 115 W, es viable como módulo de resolución de problemas en entornos air-gapped.
- Análisis de documentos extensos y recuperación de información: la ventana de 1.048.576 tokens y el 4/4 en NIAH permiten indexar libros técnicos, expedientes o repositorios completos en una sola petición sin troceado externo.
- Preguntas y respuestas sobre imágenes: el sidecar de visión añade Q&A de imagen a 44,37-49,88 tok/s en RTX 3060 con codificación en 0,69-0,75 s y un pico de 9,95 GiB, adecuado para revisión de capturas o inspección de documentos escaneados.
- Análisis de clips de vídeo: con 10 fotogramas, 23,11 tok/s, 0,88 s de codificación y un pico de 10,13 GiB, sirve para resumir vídeos cortos o detectar eventos en clips de vigilancia o demostraciones.
- Automatización con agentes y tool calling: el 20/20 en ToolCall-20 con bucle libre permite pipelines de varios pasos que llaman a APIs o ejecutan comandos desde el cliente Anthropic/OpenAI-compatible.
- Servidores de desarrollo con GPU modesta en clústeres o estaciones de trabajo: al no requerir descarga de capas a CPU/SSD y caber en 12 GB, permite estandarizar un mismo runtime en tarjetas consumer antes de escalar a GPUs de 24-48 GB.

## Benchmarks y rendimiento

Resultados publicados en la model card (mediciones del autor en una RTX 3060 12 GB con límite de potencia de 115 W y estado P2; no son resultados de terceros):

| Benchmark | Resultado | Referencia disponible |
|---|---|---|
| MMLU-200 | 75,0 % | 84,5 % en BF16 del modelo base según el autor |
| GSM8K-50 | 49/50 (98,0 %) | no disponible |
| HumanEval-40 | 36/40 (90,0 %) | no disponible |
| ToolCall-20 (JSON estricto) | 20/20 (100 %, 20/20 loop-free) | no disponible |
| NIAH (16K / 32K / 64K / 128K) | 4/4 (100 %) | no disponible |
| WT2-8K Perplexity | 10,18 | 8,30 en BF16 según el autor |
| Paridad de embeddings de visión vs BF16 (50L + adaptador) | 0,973 (imagen) / 0,977 (vídeo) | 1,000 (BF16) |

Rendimiento medido en la misma configuración:

| Escenario | Tokens/s | Pico VRAM | Codificación |
|---|---|---|---|
| Q&A de imagen (RTX 3060, 115 W) | 44,37-49,88 | 9,95 GiB | 0,69-0,75 s |
| Q&A de vídeo (10 fotogramas) | 23,11 | 10,13 GiB (0,0 MiB en reposo) | 0,88 s |
| Matemáticas / código (texto) | 45,63 / 33,97-39,04 | no especificado por escenario | no aplica |
| Chat en inglés (texto) | 25,80-33,47 | 9,78 GiB | no aplica |

El propio autor advierte que los números dependen de la previsibilidad del prompt: DFlash-2 acepta 4,4-6,4 tokens por paso en código estructurado, matemáticas y OCR visual, frente a unos 3,3-4,5 tokens por paso en prosa abierta. La model card no incluye resultados de benchmarks independientes ni comparativas con otros modelos del mismo tamaño.

## Requisitos de hardware

- VRAM mínima: 12 GB para el pack completo con contexto de 1M (9,17 GiB de pesos + drafter de 0,81 GiB + caché KV hasta 11,30 GiB asignados con 11,63 GiB utilizables en la tarjeta medida).
- Wiking de visión: añade 1,80 GiB en disco y un pico de ~10,0-10,1 GiB durante la codificación, con 0,0 MiB en reposo; es opcional y puede omitirse para un montaje solo texto de 11,86 GiB.
- GPU objetivo declaradas: RTX 3060 12 GB (medida a 115 W en estado P2), RTX 4070 y RTX 5070. No cabe en tarjetas de 8 GB ni en GPUs con menos de 12 GB de VRAM.
- GPUs de más memoria (24-48 GB): la model card menciona packs comerciales Crusher Pro de InVRAM con presupuestos de precisión más anchos (3×-3,4× de compresión) para igualar o superar BF16; el pack 12GB-1M está optimizado para el límite de 12 GB.
- Requiere el runtime `invram-run==0.2.21` (con `pillow`); no se mencionan otras opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, y los pesos están en formato `.g8d` propietario, no en safetensors ni GGUF.
- Interfaz de servidor: `invram-run serve --model ./Muse-Glimmer-1.5-30B-12GB-1M --host 127.0.0.1 --port 8088`, con endpoints OpenAI-compatible en `/v1` y compatibilidad Anthropic en el puerto 8088.
- Rendimiento declarado: 39-49,9 tok/s en código, matemáticas y Q&A visual sobre RTX 3060 a 115 W (4,4-6,4 tokens aceptados por paso); en ancho de banda superior (4070, 4090, 5090) el autor indica que el rendimiento escala.
- Comportamiento en contexto muy largo: por encima de 768K tokens en tarjetas de 12 GB el runtime mueve el drafter (0,81 GiB) a RAM del host.
- Latencia de codificación visual: 0,69-0,75 s por imagen y 0,88 s por clip de 10 fotogramas en RTX 3060.
- Verificación de integridad tras la descarga: `sha256sum -c SHA256SUMS`.
- No hay cifras de throughput publicadas para GPUs de 24 GB o superiores.

## Comparativa con modelos similares

| Modelo / variante | Parámetros | Contexto | Licencia | Precisión / tamaño en ejecución | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| InVRAM Muse-Glimmer-1.5-30B-Gauss8D-12GB-1M | 29,78 B dense | 1.048.576 | invram-binary-license | 9,17 GiB de pesos; 11,30 GiB con 1M de contexto | MMLU-200 75,0 %; HumanEval-40 90,0 %; GSM8K-50 98,0 %; 20/20 ToolCall; 25,8-49,9 tok/s en RTX 3060 | Hugging Face, 14,7 GB, 33 descargas |
| Meta Muse-Glimmer-1.5-30B (BF16) | 29,78 B dense | 1M según el pack derivado | licencia de Meta (no detallada) | 59,04 GiB con visión | MMLU-200 84,5 %; WT2-8K 8,30 | Requiere 1× GPU de 80 GB (H100/A100) |
| Meta Muse-Glimmer-1.5-30B (INT4 / NVFP4 oficial) | 29,78 B dense | 1M según el pack derivado | licencia de Meta (no detallada) | 14,9-16,2 GiB | no disponible | Requiere 1× GPU de 24 GB (3090/4090) |
| InVRAM Crusher Pro (packs comerciales) | no disponible | no disponible | comercial | 3×-3,4× de compresión | se afirma paridad o superioridad frente a BF16 en evaluaciones de empresa | Contacto comercial (enterprise@invram.ai) |
| Otros modelos densos de ~30 B con visión y contexto 1M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa de la model card es directa contra las variantes oficiales de Meta: el pack 12GB-1M baja el requisito de 80 GB o 24 GB a 12 GB, a cambio de una caída de MMLU-200 de 84,5 % a 75,0 % y de un aumento de perplejidad WT2-8K de 8,30 a 10,18. No se han localizado en la información proporcionada comparativas con modelos de otros fabricantes; el autor solo menciona su propio Qwen4-35B-A3B (MoE disperso, ~3B activos) como referencia de rendimiento previo.

## Limitaciones y advertencias

- Pérdida de calidad declarada: la compresión de ~6,6× cuesta unos 9,5 puntos en MMLU-200 (75,0 % frente a 84,5 % en BF16) y empeora la perplejidad WT2-8K (10,18 frente a 8,30). En tareas de recuerdo enciclopédico amplio, el modelo comprimido no iguala al BF16.
- La licencia `invram-binary-license` es distinta de la del modelo base de Meta. No se detallan en la información disponible las condiciones de uso comercial, redistribución ni derivados; hay que revisar el archivo `LICENSE` antes de producción.
- Dependencia exclusiva del runtime propietario `invram-run` (versión 0.2.21 en la información disponible, con un pack nativo `v0.3.x` anunciado). Los pesos `.g8d` no son cargables por vLLM, llama.cpp, Ollama ni TGI, lo que añade riesgo de dependencia de un único proveedor.
- El sidecar de visión es opcional: sin `Muse-Glimmer-1.5-30B-vision.g8d` no hay soporte de imagen ni de vídeo.
- El rendimiento de la decodificación especulativa depende de la previsibilidad del texto: en prosa abierta baja a unos 3,3-4,5 tokens aceptados por paso frente a 4,4-6,4 en código, matemáticas y OCR.
- En tarjetas de 12 GB, los contextos superiores a 768K tokens obligan a aparcar el drafter en RAM del host; la ventana completa de 1M no opera con el drafter residente.
- Las mediciones publicadas corresponden a una RTX 3060 con límite de 115 W y estado P2; no hay datos de tarjetas de 24-48 GB ni de throughput agregado con batching.
- No hay información sobre idiomas soportados más allá del inglés evaluado, sesgos conocidos ni tasas de alucinación. Al tratarse de un modelo comprimido para contexto largo, la verificación de hechos en documentos extensos es imprescindible.
- Repositorio de reciente creación (19 de diciembre de 2026) con 0 likes y 33 descargas; no se han publicado evaluaciones independientes de los resultados declarados por el autor.
- El proyecto está marcado como "Patent Pending" y el código de los pesos es formatos propietarios, lo que puede limitar la inspección o la auditoría independiente del proceso de compresión.
- No hay información disponible sobre la composición del dataset de entrenamiento ni sobre ajustes de seguridad o alineación (RLHF/DPO) del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/InVRAM-Labs/Muse-Glimmer-1.5-30B-Gauss8D-12GB-1M
- Sitio del proveedor: https://invram.ai
- Contacto comercial (empresa): enterprise@invram.ai
- Cliente OpenAI-compatible local (servicio de ejemplo): http://127.0.0.1:8088/v1
- Cliente Anthropic-compatible local (servicio de ejemplo, p. ej. Claude Code): http://127.0.0.1:8088
- Fichero de instrucciones para agentes de código: AGENTS.md (enlazado en la model card del repositorio)
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en las etiquetas de Hugging Face del repositorio)
- Modelo base variante assistant: meta-models/Muse-Glimmer-1.5-30B-assistant (referenciado en las etiquetas de Hugging Face del repositorio)
- Documentación del runtime: invram-run==0.2.21, instalación vía `pip install "invram-run==0.2.21" pillow` (enlace directo no disponible)

# jakeatx/Muse-Glimmer-1.5-30B-ATX-10GB-Compact-GGUF

## Resumen

Muse-Glimmer-1.5-30B-ATX-10GB-Compact-GGUF es una cuantización comunitaria en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario jakeatx. Su objetivo es reducir el peso en GPU del modelo original hasta unos 7,45 GiB de pesos activos en tarjeta, de modo que pueda ejecutarse en GPUs Ampere de 10 GB como la RTX 3080, manteniendo contextos muy largos (hasta 250K tokens con atención dispersa aprendida, LSA) y opciones de decodificación especulativa. El repositorio completo ocupa 10,2 GB e incluye el GGUF principal, un borrador especulativo cuantizado a 2,0 bpw (DFlash-2) y un mapa PCA-64 de atención dispersa.

El modelo base es multimodales (pipeline image-text-to-text), con arquitectura de mezcla de expertos (MoE) según las etiquetas del propio repositorio, aunque no se detallan su número de parámetros ni su ventana de contexto en la model card proporcionada. La cuantización emplea los formatos propietarios de Ampere de la herramienta llamAmpere v0.9.4+, con "late-layer healing" para preservar la calidad de las capas finales tras la compresión agresiva.

Es relevante ahora porque demuestra que un modelo de clase 30B multimodal puede caber con calidad competitiva (0,17 de KLD y 86,2% de Top-1 frente al modelo BF16 sin cuantizar) en hardware de consumo de gama media, y porque publica de forma abierta las evaluaciones de KLD, LiveCodeBench v6 (151/175, 86,3% a cap de 64K) y verbosidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según etiquetas del repositorio; detalles no disponibles |
| Parametros totales | No disponible (recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 tokens (250K) con atención dispersa LSA; 100K con dBflash-2 headless |
| Tipos de cuantizacion | Formato propietario Ampere de llamAmpere (ATX); borrador DFlash-2 a 2,0 bpw; embeddings Q8_0 en RAM; KV en 4-bit rotado o 8-bit rotado según la comparativa de calidad |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere llamAmpere v0.9.4+; no carga en llama.cpp estándar) |
| Peso en GPU | 7,45 GiB de pesos en tarjeta; 1,33 GiB de embeddings Q8_0 en RAM host |
| Tamaño de archivo principal | 8,80 GiB (9,45 GB) |
| Borrador especulativo | dflash-Muse-Glimmer-1.5-30B-ATX-2.0bpw.gguf, 746 MiB |
| Mapa LSA | lsa-muse-glimmer-1.5-pca64.gguf, 1,63 MiB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

La model card identifica el modelo base como Muse-Glimmer-1.5-30B, con etiqueta MoE y pipeline image-text-to-text, lo que confirma un modelo multimodal con mezcla de expertos. La cuantización emplea un formato propio de llamAmpere que combina cuantización de pesos "ATX" con una técnica de reparación de capas tardías ("late-layer healing") para mitigar la degradación de calidad típica en cuantizaciones muy bajas. Los embeddings se mantienen en Q8_0 y se cargan en memoria host, liberando VRAM dedicada.

Para la gestión de contextos largos, el repo incluye un mapa de atención dispersa aprendida (Learned Sparse Attention, LSA) obtenido mediante PCA de 64 componentes, que permite alcanzar 250K tokens de contexto dentro de 9.216 MiB de VRAM. El borrador DFlash-2, cuantizado a 2,0 bpw, habilita decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineamiento (RLHF, DPO u otro) del modelo base, dado que la model card proporcionada es exclusivamente la del repositorio de cuantización.

## Capacidades

- Generación y comprensión de texto e imagen (pipeline image-text-to-text).
- Razonamiento en modo extendido: los benchmarks de LiveCodeBench v6 se evalúan con razonamiento `xhigh`.
- Generación de código y tareas agentic (evaluación específica en LiveCodeBench v6 y tareas de held-out coding/agentic/RAG).
- Recuperación aumentada (RAG) con contextos largos: soporte de hasta 250K tokens mediante LSA.
- Contextos ultra-largos mantenidos con costes de memoria de atención reducidos (atención dispersa).
- Decodificación especulativa con borrador emparejado DFlash-2 para aumentar el throughput en modo headless.
- Gestión de KV en 4-bit u 8-bit rotado, seleccionable (`--kv-tier auto`).
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Análisis de documentos extensos en una sola pasada: con 250K tokens de contexto, el modelo puede procesar informes, libros técnicos o expedientes completos sin troceado, reduciendo pérdida de información entre fragmentos.
- Asistente de programación en local: la puntuación de 151/175 en LiveCodeBench v6 (86,3%) permite usar el modelo en tareas de generación y resolución de problemas de código en una RTX 3080, sin depender de APIs externas.
- Agentes con múltiples pasos y RAG: la evaluación en tareas held-out de coding/agentic/RAG (0,17 KLD, 86,2% Top-1) sugiere que la cuantización conserva la capacidad de encadenar herramientas y recuperar información con el contexto cargado.
- Atención a preguntas sobre imágenes en flujos de inspección o accesibilidad: al ser un modelo image-text-to-text, puede describir, resumir o responder preguntas sobre capturas técnicas, facturas escaneadas o diagramas.
- Generación aumentada con borrador especulativo en servidores sin interfaz: el modo headless con DFlash-2 reporta 62,7 tokens/s con contexto de 100K, adecuado para pipelines de batch offline con latencia menos crítica que el streaming interactivo.
- Prototipado en estaciones de trabajo con una sola RTX 3080: con 7,45 GiB en tarjeta, deja margen para ejecutar el modelo junto con otros procesos gráficos del escritorio (modo desktop con 9.216 MiB de VRAM).
- Evaluaciones reproducibles de cuantización: el repo publica CSVs de KLD, JSONL de LiveCodeBench y scripts de verificación en un dataset asociado, útiles como referencia para comparar técnicas de cuantización.

## Benchmarks y rendimiento

Datos publicados en la model card (comparados con el modelo BF16 sin cuantizar y con cuantizaciones ISTA de referencia):

| Benchmark o metrica | Resultado |
|---|---|
| KLD en coding/agentic/RAG held-out (vs BF16 teacher, KV 8-bit rotado) | 0,17 KLD, 86,2% Top-1 (frente a ISTA GSQ-RCO IQ2_S: 0,20 KLD / 85,2% Top-1) |
| KLD en calidad general de 7 dominios | 0,21 KLD, 81,6% Top-1 (frente a ISTA IQ2_XS: 0,23 KLD / 81,4% Top-1) |
| LiveCodeBench v6 (`xhigh` reasoning, cap de 64K) | 151/175 (86,3%) (frente a ISTA IQ2_XS: 85,9%) |
| LiveCodeBench v6 (`xhigh` reasoning, cap de 128K) | 152/175 (86,9%) |
| Verbosidad (24 prompts emparejados vs referencia 5-bit) | -0,5% tokens totales, 24/24 paradas naturales |

Velocidades medidas en una RTX 3080 real de 10 GB (llamAmpere v0.9.4, KV 4-bit rotado + LSA):

| Modo y presupuesto de VRAM | Profundidad de contexto | Velocidad de prefill | Velocidad de decode |
|---|---:|---:|---:|
| Desktop (≤ 9.216 MiB, sin borrador) | 50K | 1.360 tok/s | 45,4 tok/s |
| Desktop (≤ 9.216 MiB, sin borrador) | 100K | 1.209 tok/s | 41,5 tok/s |
| Desktop (≤ 9.216 MiB, sin borrador) | 250K | 848 tok/s | 38,6 tok/s |
| Headless (≤ 9.740 MiB, con DFlash-2) | 100K | 961 tok/s | 62,7 tok/s |

## Requisitos de hardware

- VRAM estimada: 7,45 GiB de pesos en tarjeta, más 1,33 GiB de embeddings Q8_0 en RAM host; presupuesto total de proceso entre 9.216 MiB (desktop) y 9.740 MiB (headless con borrador).
- GPU recomendada: RTX 3080 de 10 GB Ampere (configuración validada); cualquier Ampere con al menos 10 GB de VRAM debería ser compatible con el formato, aunque no se reportan pruebas en otras tarjetas.
- Caber en GPU de consumo: sí, en RTX 3080 de 10 GB; el tamaño del archivo (8,80 GiB) también permitiría cargarlo en tarjetas de 12 GB o más, en particular RTX 3090 o superiores.
- Requisito de software: llamAmpere v0.9.4+ (Linux y Windows con CUDA 12.4). No carga en llama.cpp estándar.
- Opciones de despliegue: llama-server de llamAmpere, con flags `--kv-tier auto`, `--attn-sparse lsa --attn-sparse-map ...` y, en modo headless, `-md`. Otras opciones como vLLM, Ollama o TGI no están soportadas, dado que el formato es propietario de llamAmpere.
- Latencia y throughput: 45,4 tok/s en decode a 50K de contexto y 38,6 tok/s a 250K en desktop; 62,7 tok/s con borrador DFlash-2 en headless a 100K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ATX-10GB-Compact-GGUF | Base MoE de 30B (detalle no disponible) | 250K (LSA) | KLD 0,17; LiveCodeBench v6 151/175 | Apache 2.0 | HF (jakeatx) |
| Muse-Glimmer-1.5-30B-ATX-10GB-Quality-GGUF | Base MoE de 30B (detalle no disponible) | Hasta 250K | Máxima calidad sin borrador (8,18 GiB de pesos en GPU); cifras de KLD no detalladas | Apache 2.0 | HF (jakeatx) |
| ISTA GSQ-RCO IQ2_S (cuantización de referencia de 2 bits) | 30B | No disponible | KLD 0,20; LiveCodeBench 85,9% | Según el repositorio original (no disponible) | No disponible |
| ISTA IQ2_XS (cuantización de referencia de 2 bits) | 30B | No disponible | KLD 0,23; LiveCodeBench 85,9% | Según el repositorio original (no disponible) | No disponible |

## Limitaciones y advertencias

- El formato de pesos es propietario de llamAmpere: sin llamAmpere v0.9.4+ (o superior) el modelo no carga; no funciona con llama.cpp estándar.
- Dependencia de CUDA 12.4 y de arquitectura Ampere; no se documenta compatibilidad con GPUs anteriores a Ampere (como Turing o Volta) ni con ROCm, Metal u otras plataformas.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni de VRAM a partir de él.
- El propio autor advierte que es una cuantización agresiva; los KLD de 0,17–0,21 y Top-1 de 81,6–86,2% implican una pérdida de calidad moderada frente al modelo BF16 original, apreciable en tareas sensibles a precisión.
- El mapa LSA de atención dispersa es una aproximación: no se documentan efectos de degradación selectivos en contextos extremos ni en tareas que dependan de recuperar detalles en posiciones aleatorias.
- La evaluación se ha realizado en un conjunto de problemas de LiveCodeBench y en dominios seleccionados; no cubre de forma exhaustiva todas las lenguas ni tareas del modelo base.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) por si establece condiciones adicionales.
- No se detallan idiomas soportados, sesgos conocidos ni riesgos de alucinación medidos en la información disponible.
- El modo headless invoca un borrador DFlash-2 junto con el modelo principal y exige un presupuesto de VRAM algo mayor (9.740 MiB).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jakeatx/Muse-Glimmer-1.5-30B-ATX-10GB-Compact-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante de máxima calidad: https://huggingface.co/jakeatx/Muse-Glimmer-1.5-30B-ATX-10GB-Quality-GGUF
- Colección completo Muse Glimmer 1.5 30B: https://huggingface.co/collections/jakeatx/muse-glimmer-15-30b-6b312ff351964d9b3ccd346e
- Dataset de evaluaciones (KLD, LiveCodeBench v6, verbosidad): https://huggingface.co/datasets/jakeatx/Muse-Glimmer-1.5-30B-10GB-KLD-and-Calibration-Skew-Eval
- llamAmpere v0.9.4 (release): https://github.com/JakeATX/llamAmpere/releases/tag/v0.9.4

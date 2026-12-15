# ericlewis/herb-r-150m

## Resumen

Herb-R 150M (`herb_r_150m_v1`) es un modelo de decisión y clasificación desarrollado por el usuario de Hugging Face `ericlewis`, construido sobre la arquitectura `UltraBERT` (encoder de 24 capas) con una cabeza recurrente de refinamiento de evidencia condicionada por candidatos (`T=2`). Se inicializa a partir de `vllm-sr/vela3.1-pico-150m` y se destila con modelos maestros como `vela3.1-pico-380m`, `vela3.1-fast` y `GLiDE-9B`. Su propósito no es la generación de texto, sino la toma de decisiones de un solo pase de encoder sin generación de tokens (`Generated Tokens: 0`), orientada a tareas de enrutamiento, clasificación y selección de opciones.

El modelo se certifica sobre el conjunto `apolinario/decision-index --edition 0.3` (140.178 filas canónicas), donde obtiene una puntuación oficial de 49,17 (raw 62,21, breadth 46,13) con cobertura 1.000 y cero errores. Con 157,55 millones de parámetros (por debajo del límite de 160M declarado), destaca por su latencia muy baja: `p50 = 2,45 ms` y `p95 = 2,462 ms` con `seq_len=254`, batch 1 y `bfloat16` en una RTX 5090 con CUDA Graph (frente a 20,462 ms en modo eager). Es relevante ahora porque propone un enfoque alternativo a los LLM generativos para tareas de decisión estructurada, con calibración explícita (`ECE = 0,0482`, `Brier = 0,2093`) y un coste computacional muy reducido.

El modelo soporta inglés y árabe, se publica bajo licencia Apache 2.0 y está pensado para escenarios donde se requiere clasificar, enrutar o seleccionar entre candidatos sin generar texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UltraBERT (encoder de 24 capas) + cabeza recurrente `T=2` de refinamiento de evidencia condicionada por candidatos, con `HerbRotaryEmbedding` (corrección de fase FP32/autocast-off) |
| Parametros totales | 157.551.377 (157,55M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con `seq_len=254`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Herb-R emplea un encoder `UltraBERT` de 24 capas que procesa la entrada en un único pase y produce una representación que alimenta una cabeza recurrente de refinamiento de evidencia condicionada por candidatos con `T=2` iteraciones. La innovación técnica principal es que el modelo no genera tokens (`Generated Tokens: 0`): opera como un clasificador/decisor de un solo pase, lo que explica su latencia de milisegundos. Incluye un `HerbRotaryEmbedding` con corrección de fase en FP32 y autocast desactivado para evitar inestabilidades numéricas.

El entrenamiento parte de los pesos de `vllm-sr/vela3.1-pico-150m` (47,17 en el índice oficial de 140k) y se destila con `vela3.1-pico-380m` (50,51), `vela3.1-fast` (51,12), `GLiDE-9B` (51,10) y entropía cruzada sobre datos "pure-gold". El checkpoint final `soup_18_final_3way` es un promedio ponderado: `0,40 * stage18/arm18_c2_glide_gold/step_400 + 0,35 * stage17/arm17_c2_pico380_warm (49,10) + 0,25 * stage16/arm16_50plus/step_1200 (48,97)`. Se realizó una auditoría de contaminación (`toxic_after == 0`, exclusión global de `v41_causal_cladder` y `stage13_cladder_prob`, sin colisiones post-auditoría). Como referencia, la ablación "Pure-Herb" sin inicialización ni maestros Vela obtiene 42,99 (H0, Herb-150M v2 Stage-8) y 43,66 con `Herb-R T=2` (Arm A).

## Capacidades

- Clasificación y enrutamiento de opciones sin generación de texto (decisiones de un solo pase).
- Enrutamiento de herramientas y automatización: resultados destacados en BFCL (86,13 raw), API-Bank (70,50 raw) y ToolRet (50,08 raw).
- Clasificación de intención: BANKING77 (90,66 raw) y CLINC150+OOS (94,37 raw).
- Verificación de afirmaciones y detección de alucinaciones: HoVer (65,50 raw) y RAGTruth (45,45 raw).
- Comprensión de lenguaje natural y NLI: ANLI (28,10 raw), WinoGrande (35,76 raw), HellaSwag (51,13 raw).
- Razonamiento lógico y matemático limitado: CLadder (64,84 raw), BBH con opciones fijas (60,73 raw); GSM8K muy bajo (4,27 raw) y MMLU bajo (18,92 raw).
- Decisión de cuándo invocar una herramienta: When2Call MCQ (77,99 raw).
- Capacidades multilingües limitadas a inglés y árabe.
- Calibración de confianza explícita (`ECE = 0,0482`, `Brier = 0,2093` con `fixed-3k` y `zero_bias=True`).
- No dispone de generación de texto, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo clasifica la intención del usuario entre categorías predefinidas (tipo BANKING77/CLINC150) en milisegundos, permitiendo derivar la petición al flujo o agente adecuado sin coste de generación.
- Selección de herramientas en agentes: dado un conjunto de herramientas candidatas y una consulta, Herb-R decide qué herramienta invocar (BFCL 86,13 raw, API-Bank 70,50 raw), integrándose como router previo a un LLM generativo.
- Moderación y clasificación de contenido: con resultados sólidos en BPoMP (80,27 raw) y PhishNChips (74,10 raw), puede filtrar phishing o contenido dañino en pipelines de alta throughput.
- Verificación de respuestas en sistemas RAG: HoVer (65,50 raw) y RAGTruth (45,45 raw) permiten comprobar si una afirmación generada está respaldada por el contexto recuperado antes de mostrarla al usuario.
- Control de acceso y políticas RBAC: en el conjunto sellado `OOD-NewDomains-v1` obtiene 90,40% en `sealed_access_control_rbac`, adecuado para decidir permisos en sistemas de autorización.
- Enrutamiento de cadena de suministro: 82,00% en `sealed_supply_chain_routing` del conjunto OOD, útil para decidir rutas logísticas entre alternativas.
- Clasificación de entidades financieras: FinEntity (69,69 raw) y Amazon ESCI (34,38 raw) permiten etiquetar entidades y relevancia de productos en catálogos.
- Decisión de precedencia de cláusulas contractuales: 50,80% en `sealed_contract_clause_precedence` del conjunto OOD, aplicable a revisión documental automatizada.

## Benchmarks y rendimiento

| Benchmark | Raw | Coverage | En indice |
|---|---:|---:|---|
| BFCL | 86,13 | 1.000 | True |
| CLINC150+OOS | 94,37 | 1.000 | True |
| BANKING77 | 90,66 | 1.000 | True |
| Home appliance simulator | 85,23 | 1.000 | True |
| POP909-CL | 82,24 | 1.000 | True |
| BPoMP | 80,27 | 1.000 | True |
| When2Call MCQ | 77,99 | 1.000 | True |
| PhishNChips | 74,10 | 1.000 | True |
| API-Bank | 70,50 | 1.000 | True |
| FinEntity | 69,69 | 1.000 | True |
| ContractNLI | 66,80 | 1.000 | True |
| HoVer | 65,50 | 1.000 | True |
| CLadder | 64,84 | 1.000 | True |
| VAST | 62,58 | 1.000 | True |
| BBH (opciones fijas) | 60,73 | 1.000 | True |
| ARC-Easy | 56,83 | 1.000 | False |
| HellaSwag | 51,13 | 1.000 | True |
| ToolRet | 50,08 | 1.000 | True |
| RouterBench | 45,70 | 1.000 | False |
| RAGTruth | 45,45 | 1.000 | True |
| ACOS | 44,95 | 1.000 | True |
| New Yorker caption matching | 44,60 | 1.000 | True |
| NLI4CT | 38,95 | 1.000 | True |
| WinoGrande | 35,76 | 1.000 | True |
| Amazon ESCI | 34,38 | 1.000 | True |
| ARC-Challenge | 34,22 | 1.000 | False |
| Habermas Machine | 32,72 | 1.000 | True |
| MuSR | 31,72 | 1.000 | True |
| ANLI | 28,10 | 1.000 | True |
| Humicroedit | 26,41 | 1.000 | True |
| iSarcasmEval | 21,73 | 1.000 | True |
| BRIGHT | 20,30 | 1.000 | True |
| MMLU | 18,92 | 1.000 | False |
| SATA-Bench | 18,14 | 1.000 | True |
| MMLU-Pro | 15,44 | 1.000 | True |
| ChessBench | 12,28 | 1.000 | True |
| GPQA Diamond | 10,20 | 1.000 | True |
| cfcolor | 7,49 | 1.000 | True |
| GSM8K | 4,27 | 1.000 | True |
| SimpleBench | 4,00 | 1.000 | False |
| HLE | 1,62 | 1.000 | True |
| SGD/SGD-X | 0,00 | 1.000 | False |
| CRUXEval | 0,00 | 1.000 | True |

Puntuación oficial DI 0.3: 49,17 (raw 62,21, breadth 46,13) sobre 140.178 filas, con cobertura 1.000 y 0 errores. Desglose por área: Knowledge & Reasoning 23,31; Language Understanding 47,36; Retrieval & Classification 63,69; Tools & Automation 74,31; Arts & Human Taste 45,62.

Conjunto sellado `OOD-NewDomains-v1` (2.000 filas): 64,4% global (`ECE = 0,2581`). Desglose: `sealed_access_control_rbac` 90,40%, `sealed_clinical_triage_protocol` 34,40%, `sealed_contract_clause_precedence` 50,80%, `sealed_supply_chain_routing` 82,00%.

Latencia declarada: `p50 = 2,45 ms`, `p95 = 2,462 ms` (`seq_len=254`, `bs=1`, `bfloat16`, RTX 5090 CUDA Graph); en modo eager `p50 = 20,462 ms`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 157,55M parámetros en `bfloat16` (≈315 MB de pesos) y overhead de activaciones, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 5090 (medición oficial de latencia), y por tamaño cualquier GPU con ≥2 GB de VRAM efectiva.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, 4060, 4090, etc.).
- Opciones de despliegue: no disponible explícitamente; la model card incluye un `Quickstart` de inferencia standalone con `huggingface_hub.snapshot_download` y sin dependencias de repos externos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: `p50 = 2,45 ms` y `p95 = 2,462 ms` con CUDA Graph en RTX 5090 (`seq_len=254`, batch 1, `bfloat16`); `p50 = 20,462 ms` en modo eager. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | DI 0.3 oficial | Licencia | Notas |
|---|---:|---:|---|---|
| `herb_r_150m_v1` | 157,55M | 49,17 | Apache 2.0 | Este modelo; `T=2` recurrente, 0 tokens generados |
| `vllm-sr/vela3.1-pico-150m` | no disponible | 47,17 | Apache 2.0 | Modelo base de inicialización |
| `ericlewis/herb-150m v1.1.4` | no disponible | 42,94 | no disponible | Versión previa del mismo autor |
| `Herb-R T=2` Pure-Herb (Arm A) | no disponible | 43,66 | no disponible | Ablación sin inicialización ni maestros Vela |
| `Herb-150M v2` Stage-8 (H0) | no disponible | 42,99 | no disponible | Ablación Pure-Herb sin `T=2` |

Mejoras declaradas: +2,00 sobre `vela3.1-pico-150m` y +6,23 sobre `herb-150m v1.1.4` en el índice oficial DI 0.3. No se dispone de comparativas con modelos de otras familias (por ejemplo, clasificadores BERT o LLM generativos) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre (`Generated Tokens: 0`), por lo que no sirve para tareas de generación, resumen o diálogo abierto.
- Rendimiento muy bajo en conocimiento general y razonamiento: MMLU 18,92 raw, MMLU-Pro 15,44 raw, GSM8K 4,27 raw, GPQA Diamond 10,20 raw, HLE 1,62 raw.
- Fallos totales en algunas tareas: SGD/SGD-X 0,00 raw y CRUXEval 0,00 raw.
- Capacidad multilingüe limitada a inglés y árabe; no se declaran otros idiomas.
- Longitud de contexto no especificada; las evaluaciones usan `seq_len=254`, por lo que no hay evidencia de rendimiento con contextos largos.
- Calibración degradada fuera de dominio: `ECE = 0,2581` en `OOD-NewDomains-v1` frente a `0,0482` en el conjunto calibrado (`fixed-3k`), lo que implica menor fiabilidad de las probabilidades en dominios nuevos.
- Rendimiento desigual en dominios OOD: `sealed_clinical_triage_protocol` solo 34,40%.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base `vllm-sr/vela3.1-pico-150m` (también Apache 2.0 según los metadatos).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- La model card está truncada en la sección `Quickstart`, por lo que no se dispone del código completo de inferencia.
- No se han publicado detalles sobre sesgos, datos de entrenamiento (composición del dataset) ni evaluación de seguridad más allá de la auditoría de contaminación.

## Enlaces

- Hugging Face: https://huggingface.co/ericlewis/herb-r-150m
- Modelo base: https://huggingface.co/vllm-sr/vela3.1-pico-150m
- Índice de evaluación citado: `apolinario/decision-index --edition 0.3` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces relevantes (papers, blogs, repos o demos) en la búsqueda web proporcionada; los resultados de búsqueda devueltos no guardan relación con el modelo.

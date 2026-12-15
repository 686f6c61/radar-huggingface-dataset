# ericlewis/kestrel-150m

## Resumen

Kestrel 150M es un modelo de decisión de tipo "System-1" desarrollado por el usuario ericlewis, diseñado para emitir decisiones clasificatorias en un único pase de encoder sin generar tokens. Está construido sobre el encoder UltraBERT de `vllm-sr/vela3.1-pico-150m` (Apache-2.0) y añade cabezas especializadas para clasificación y enrutamiento, con 157,85 millones de parámetros totales y una ventana de contexto de 32K tokens.

El modelo resuelve el problema de la clasificación y el enrutamiento de alta velocidad en pipelines de agentes: en lugar de un LLM generativo que decodifica texto, Kestrel evalúa una pregunta y un conjunto de candidatos (opciones, herramientas, etiquetas) y devuelve una decisión directamente. Su relevancia actual radica en la latencia: con `seq_len=254`, batch 1 y `bfloat16` en una RTX 5090 con CUDA Graphs, reporta una latencia p50 de 2,65 ms y p95 de 2,671 ms, con cero tokens generados.

El modelo se entrenó con anclaje KL a un modelo congelado, congelación de las 16 capas inferiores y especialización de las 8 superiores más las cabezas recurrentes, junto con entrenamiento contrafactual y de contradicción de caso completo. Soporta inglés y árabe, y se distribuye en formato PyTorch con pesos `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder UltraBERT con cabeza de refinamiento recurrente condicionada por candidatos (`T=2`) y cabeza residual gated `StateCosineResidualHead` |
| Parametros totales | 157.846.675 (157,85 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (contexto UltraBERT) |
| Tipos de cuantizacion | No disponible (el model card solo reporta inferencia en `bfloat16`) |
| Idiomas soportados | Inglés (en), árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch / `safetensors` (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

Kestrel 150M parte del encoder UltraBERT de `vllm-sr/vela3.1-pico-150m` y le añade tres componentes sobre el encoder: una lectura dual "Question-First" (`cosine/tau + cls_mlp`) sobre el contexto de 32K, un refinamiento recurrente de evidencia condicionado por candidatos con `T=2` pasos que hace cross-attention sobre la evidencia codificada y self-attention sobre el conjunto de candidatos, y una cabeza residual gated `StateCosineResidualHead` con inicialización a cero que alinea `(q + opt)` con el estado pooled. El modelo usa RoPE en FP32 y un fichero `calib.json` con `zero_bias=True` para calibración.

El entrenamiento se realizó con anclaje KL a un modelo congelado (peso 0,75), congelando las 16 capas inferiores y especializando las 8 superiores junto con las cabezas recurrentes y de coseno de estado. Se emplearon tripletes contrafactuales procedurales de 10 gramáticas ejecutables, penalizaciones de contradicción de caso completo y replay sin toxicidad (`toxic_after == 0`). El modelo no genera tokens: es un clasificador/enrutador de un solo pase de encoder.

## Capacidades

- Clasificación de intenciones y enrutamiento de consultas (BANKING77, CLINC150+OOS, RouterBench).
- Decisión de llamada a herramientas y selección de funciones (BFCL, ToolRet, API-Bank, When2Call).
- Verificación de afirmaciones y detección de contradicciones (ContractNLI, ANLI, HoVer, NLI4CT).
- Detección de alucinaciones a nivel de respuesta (RAGTruth).
- Clasificación de entidades y contenido financiero (FinEntity, ACOS, Amazon ESCI).
- Razonamiento de opción fija y tareas de sentido común (BBH, HellaSwag, WinoGrande, MuSR).
- Evaluación de phishing y decisiones de seguridad (PhishNChips).
- Soporte multilingüe limitado a inglés y árabe.
- Sin modo de razonamiento generativo ni etiquetas think: la decisión es directa en un pase.
- Sin capacidades de visión ni audio.

## Casos de uso

- Enrutamiento de consultas en un asistente conversacional: el modelo recibe la pregunta del usuario y un conjunto de intenciones candidatas y devuelve la etiqueta en milisegundos, lo que permite decidir si se escala a un LLM generativo o se responde con una plantilla.
- Selección de herramientas en agentes: con soporte para BFCL, ToolRet y API-Bank, Kestrel puede elegir qué función invocar y con qué argumentos antes de ejecutar el paso siguiente del agente, reduciendo el coste frente a un LLM completo.
- Filtrado de alucinaciones en pipelines RAG: la tarea RAGTruth (45,49 raw, 73,71 de cobertura) permite marcar respuestas sospechosas antes de mostrarlas al usuario final.
- Verificación de contratos y documentos legales: ContractNLI (66,91 raw, 77,12 de cobertura) y NLI4CT (39,28 raw, 68,79 de cobertura) lo hacen adecuado para comprobar si una cláusula contradice una premisa.
- Moderación y detección de phishing: PhishNChips (72,80 raw, 86,40 de cobertura) permite clasificar URLs o mensajes sospechosos en un paso de encoder.
- Clasificación de tickets de soporte: BANKING77 (90,63 raw) y CLINC150+OOS (94,30 raw) lo hacen viable para triaje de incidencias en atención al cliente con latencias de milisegundos.
- Enrutamiento de modelos en RouterBench: con 43,14 raw y 75,75 de cobertura, puede decidir qué modelo de una flota atenderá cada petición.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Official DI 0.3 (140.178 filas) | 49,20 (raw 62,25, breadth 46,08) |
| Peticiones / cobertura / errores | 140.178 completadas (140.603 ok, 17 no soportadas) / 1,000 / 0 errores |
| Tokens generados | 0 (un solo pase de encoder) |
| Latencia (`seq_len=254`, `bs=1`, `bfloat16`, RTX 5090 CUDA Graph) | p50 = 2,65 ms, p95 = 2,671 ms (eager p50 = 16,31 ms) |
| `fixed-1k` y calibración (`zero_bias=True`) | `macro_case_acc` = 55,49, `micro_field_acc` = 91,47, ECE = 0,0285, Brier = 0,1151 |
| Holdout contrafactual sellado de 4 familias | `whole_case` = 74,26 %, `irrelevant_top1_inv` = 96,67 %, contradicciones = 83/540 (15,37 %) |

Desglose por área del DI 0.3 oficial:

| Area | Skill | Raw | Cobertura | Benchmarks |
|---|---:|---:|---:|---:|
| Knowledge & Reasoning (`knowledge`) | 22,95 | 40,52 | 1,000 | 11 |
| Language Understanding (`language`) | 47,78 | 63,92 | 1,000 | 9 |
| Retrieval & Classification (`retrieval`) | 63,25 | 71,72 | 1,000 | 6 |
| Tools & Automation (`tools`) | 74,75 | 77,84 | 1,000 | 5 |
| Arts & Human Taste (`arts`) | 45,85 | 66,61 | 1,000 | 6 |

Selección de benchmarks individuales relevantes (raw / cobertura):

| Dataset | Raw | Cobertura |
|---|---:|---:|
| BFCL | 87,33 | 90,61 |
| CLINC150+OOS | 94,30 | 94,33 |
| BANKING77 | 90,63 | 90,75 |
| API-Bank | 71,10 | 71,65 |
| ToolRet | 49,93 | 56,64 |
| RouterBench | 43,14 | 75,75 |
| ContractNLI | 66,91 | 77,12 |
| ANLI | 28,76 | 52,44 |
| RAGTruth | 45,49 | 73,71 |
| HoVer | 64,86 | 82,43 |
| When2Call MCQ | 78,35 | 83,76 |
| PhishNChips | 72,80 | 86,40 |
| HellaSwag | 50,93 | 63,20 |
| MMLU | 18,43 | 38,82 |
| GSM8K | 3,75 | 20,43 |
| HLE | 0,91 | 17,17 |
| CRUXEval | 0,00 | 31,23 |
| SGD/SGD-X | 0,00 | 29,51 |

## Requisitos de hardware

- El modelo pesa 157,85 M de parámetros; en `bfloat16` ocupa aproximadamente 316 MB de pesos, y el repositorio completo ocupa 0,6 GB.
- Cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.).
- El autor reporta latencias medidas en una RTX 5090 con CUDA Graphs: p50 de 2,65 ms y p95 de 2,671 ms para `seq_len=254` y batch 1; en modo eager, p50 de 16,31 ms.
- Para contexto completo de 32K tokens, la VRAM necesaria crece de forma proporcional al tamaño de la secuencia; no se han publicado cifras concretas para ese caso.
- Opciones de despliegue: el model card solo documenta inferencia standalone con PyTorch (`modeling_kestrel.py` y `load_herb_bundle_auto`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El modelo base declarado es `vllm-sr/vela3.1-pico-150m` (Apache-2.0), sobre el que Kestrel añade las cabezas de decisión; no se dispone de datos de rendimiento de ese modelo base en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de decisión de un solo pase, no un generador de texto: no puede producir respuestas abiertas ni razonamiento en cadena.
- Rendimiento muy bajo en tareas de conocimiento y razonamiento matemático: MMLU 18,43 raw, GSM8K 3,75 raw, HLE 0,91 raw, CRUXEval 0,00 raw.
- Rendimiento nulo en SGD/SGD-X (0,00 raw) y bajo en ARC-Challenge (34,90 raw) y WinoGrande (34,64 raw).
- Cobertura limitada a inglés y árabe; no se declaran otros idiomas.
- El modelo se entrenó con anclaje KL a un modelo congelado y congelación de capas inferiores, lo que puede limitar la adaptación a dominios muy alejados de los datos de entrenamiento.
- La calibración depende de `calib.json` con `zero_bias=True` y de temperaturas específicas por tarea (`choice` T=1,0; `noul` T=2,8); usar el modelo sin esa calibración puede degradar la fiabilidad de las probabilidades.
- La licencia Apache-2.0 permite uso comercial, pero no se han publicado garantías de robustez fuera de los benchmarks evaluados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan sesgos específicos ni riesgos de alucinación más allá de los medidos en RAGTruth.

## Enlaces

- Hugging Face: https://huggingface.co/ericlewis/kestrel-150m
- Modelo base: https://huggingface.co/vllm-sr/vela3.1-pico-150m

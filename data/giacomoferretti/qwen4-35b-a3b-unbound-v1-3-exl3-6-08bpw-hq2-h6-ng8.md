# giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-6.08bpw-hq2-h6-ng8

## Resumen

`giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-6.08bpw-hq2-h6-ng8` es una cuantización de alta precisión en formato EXL3 (ExLlamaV3 v1.7.2, 6,08 bits por peso efectivos) del modelo `nokeepai/Qwen4-35B-A3B-Unbound` v1.3, un ajuste fino sin censura y "language-pure" de `Qwen/Qwen4-35B-A3B`. El modelo base es un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidades de visión, contexto nativo de 1 millón de tokens y un drafter MTP incluido de 1207 tokens.

La relevancia de esta cuantización reside en que aproxima la fidelidad de BF16 con menos de la mitad de la VRAM: el autor reporta una divergencia KL media de 0,01849 frente al suelo de ruido de redondeo de BF16 (0,01241), y una perplejidad en WikiText-2 de 7,6779 frente a 7,6768 de BF16. El objetivo declarado son configuraciones con 32 GB o más de VRAM (una RTX 5090, GPUs de workstation de 48 GB o dos GPUs de 24 GB).

El repositorio ocupa 49,4 GB, con 14.259.271.296 parámetros en los pesos publicados en el Hub, y está licenciado bajo Apache 2.0. El modelo no incorpora capa de seguridad alguna: sigue instrucciones que el Qwen4 original rechaza, por lo que no debe exponerse a usuarios finales sin moderación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con capas GatedDeltaNet, self-attention con QSA Indexer, shared expert y drafter MTP incluido; cuantización EXL3 |
| Parametros totales | 35B en el modelo base (14.259.271.296 parámetros en los pesos cuantizados del Hub) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativos (contexto nativo del modelo base) |
| Tipos de cuantizacion | EXL3 6,08 bpw efectivos (HQ2: expertos enrutados a 6,00 bpw, capas siempre activas promovidas a 8,00 bpw, `lm_head` a 6,0 bpw, `-ngb 8`), codebook `mul1`, `out_scales: auto` |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, que combina capas GatedDeltaNet con self-attention provista de QSA Indexer, un shared expert siempre activo y 256 expertos enrutados en 40 capas MoE. Incluye capacidades de visión, contexto nativo de 1M tokens y un drafter MTP (multi-token prediction) de 1207 tokens para decodificación especulativa. El modelo es un finetune sin censura ("uncensored", "unbound") realizado por nokeep-labs sobre el Qwen4 original, sin capa de seguridad añadida.

La cuantización se construyó con ExLlamaV3 v1.7.2 sobre 4× RTX 5090 usando la heurística `-hq 2` para MoE dispersos: los expertos enrutados se cuantizan a 6,00 bpw (`-b 6`), mientras que las capas siempre activas (GatedDeltaNet, self-attention + QSA Indexer y shared expert) se promueven a 8,00 bpw (`-hq 2`), dado que dominan la KLD del MoE. El `lm_head` queda a 6,0 bpw y se usa `-ngb 8` para el streaming desde disco. El resultado es una media efectiva de 6,08 bpw en el decodificador y `lm_head`, con 24,41 GiB de VRAM de pesos. El autor reporta una SQNR media de 59,57 dB en las 40 capas MoE, unos +12 dB por encima de la variante de 3,65 bpw.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento con etiquetas think.
- Generación de código y matemáticas: la suite de codificación del autor obtiene 36/37 (7/8) en modo non-think.
- Tool calling y function calling: el modelo base está entrenado para trazas de razonamiento y llamadas a herramientas.
- Capacidades de agente y razonamiento multi-paso con contexto largo.
- Visión: el modelo base `Qwen4-35B-A3B` incluye capacidades multimodales de imagen.
- Multilingüe: inglés, chino y otros idiomas (el autor prueba italiano con resultado 0 de errores CJK).
- Contexto largo: 1M tokens nativos; el autor valida 11/11 en prueba de aguja en 69K tokens.
- Decodificación especulativa mediante drafter MTP incluido (1207 tokens).
- Comportamiento sin censura: sigue instrucciones que el Qwen4 original rechaza (0/10 rechazos en la suite del autor).

## Casos de uso

- Asistente de programación en local: con 36/37 en la suite de codificación non-think y soporte de tool calling, puede integrarse en pipelines de CI/CD o en un IDE para autocompletado, generación de tests y revisión de código, ejecutándose en una única RTX 5090.
- Atención al cliente automatizada con contexto largo: los 1M tokens de ventana permiten gestionar conversaciones multi-turno con historial extenso y documentación de producto adjunta, siempre que se añada una capa de moderación propia por el comportamiento sin censura.
- Análisis de documentos extensos y aguja en pajar: la validación 11/11 en 69K tokens respalda tareas de extracción de información en contratos, informes o bases de conocimiento de decenas de miles de tokens.
- Agente autónomo con herramientas: el entrenamiento en trazas de razonamiento y tool calls permite construir agentes que encadenan búsquedas, ejecución de código y llamadas a API en varios pasos.
- Generación de código y razonamiento en modo think: útil para depuración compleja, diseño de algoritmos y explicación de código, aprovechando el modo de razonamiento del modelo base.
- Procesamiento multimodal de imágenes: al heredar la visión del Qwen4 base, puede describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas en flujos de trabajo internos.
- Investigación sobre alineación y seguridad: al ser un finetune sin censura con licencia Apache 2.0, sirve como objeto de estudio para medir tasas de cumplimiento de instrucciones peligrosas y calibrar filtros de moderación.
- Despliegue en estaciones de trabajo de 48 GB o en dos GPUs de 24 GB: el peso de 24,41 GiB del decodificador permite servir el modelo con ExLlamaV3 y TabbyAPI en entornos de investigación con presupuesto de VRAM moderado.

## Benchmarks y rendimiento

Evaluado con `eval/qbench.py` de ExLlamaV3 sobre una traza autogenerada de 62.174 tokens (razonamiento + tool calls) frente a logits de referencia BF16 y el suelo de ruido de BF16, más WikiText-2 (32 × 2048) y la suite de TabbyAPI del autor:

| Modelo (Unbound v1.3) | VRAM de pesos | PPL in-domain | KLD media in-domain | KLD p90 | KLD alta confianza [0,95, 1,00) | PPL WikiText-2 | Coding non-think | Aguja 69K | Italiano CJK | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 63,67 GiB | 1,2286 | 0,00000 | 0,00000 | 0,00000 | 7,6768 | — | — | — | — |
| Suelo de ruido BF16 | 63,67 GiB | 1,2295 | 0,01241 | 0,02507 | 0,00109 | 7,6771 | — | — | — | — |
| 6,08 bpw HQ2 (este repo) | 24,41 GiB | 1,2200 | 0,01849 | 0,03929 | 0,00150 | 7,6779 | 36/37 (7/8) | 11/11 | 0 | 0/10 |
| 3,65 bpw V3 self-cal-6bpw | 14,87 GiB | 1,2792 | 0,05531 | 0,12111 | 0,00765 | 7,7382 | 29/37 (5/8) | 11/11 | 0 | 0/10 |
| 3,65 bpw V2 self-cal-3.65 | 14,87 GiB | 1,2782 | 0,05555 | 0,12168 | 0,00765 | 7,7248 | 31/37 (5/8) | 11/11 | 0 | 0/10 |
| 3,65 bpw V1 default-cal | 14,87 GiB | 1,2915 | 0,06592 | 0,15447 | 0,01007 | 7,6950 | 30/37 (5/8) | 11/11 | 0 | 0/10 |

La SQNR media por capa en las 40 capas MoE es de 59,57 dB para el build de 6,08 bpw. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,41 GiB de pesos del decodificador más `lm_head` (shards de 28,54 GB); el autor indica un objetivo de 32 GB o más de VRAM total, excluyendo embeddings y visión descargados a RAM y el streaming `NG8` desde disco.
- GPUs recomendadas: RTX 5090 (32 GB), GPUs de workstation de 48 GB o dos GPUs de 24 GB. La cuantización se construyó sobre 4× RTX 5090.
- Cabe en GPU consumer: sí, en una RTX 5090 de 32 GB; en GPUs de 24 GB solo en configuración de dos unidades o con offload.
- Opciones de despliegue: ExLlamaV3 (v1.7.2 o superior), TabbyAPI (usado por el autor para la suite de pruebas), y en general cualquier runtime con soporte EXL3. No es compatible con llama.cpp ni Ollama, que no cargan pesos EXL3.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo incluye un drafter MTP de 1207 tokens para decodificación especulativa, que reduce la latencia frente a decodificación autoregresiva estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | VRAM de pesos | KLD media in-domain |
|---|---|---|---:|---|---:|---:|
| Este repo (6,08 bpw HQ2) | 35B totales / 3B activos | 1M | Apache 2.0 | EXL3 | 24,41 GiB | 0,01849 |
| Qwen4-35B-A3B-Unbound 3,65 bpw V3 | 35B totales / 3B activos | 1M | Apache 2.0 | EXL3 | 14,87 GiB | 0,05531 |
| Qwen4-35B-A3B-Unbound BF16 | 35B totales / 3B activos | 1M | Apache 2.0 | safetensors BF16 | 63,67 GiB | 0,00000 |

La alternativa más directa es la cuantización compañera de 3,65 bpw del mismo autor, pensada para 24 GB de VRAM: reduce el peso a 14,87 GiB a cambio de una KLD media 3× mayor (0,05531 frente a 0,01849) y un rendimiento de codificación inferior (29/37 frente a 36/37). El BF16 de referencia ofrece fidelidad exacta pero exige 63,67 GiB. No se dispone de datos comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE de 30-40B con contexto largo) en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones que el Qwen4 original rechaza y no incorpora capa de seguridad. El propio autor advierte de no exponerlo directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: inherente a los modelos de lenguaje; los datos de KLD y PPL miden fidelidad respecto a BF16, no veracidad factual.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un finetune sin censura, es esperable una menor resistencia a contenido sensible.
- Idiomas: la model card declara en, zh y multilingual; el autor valida italiano sin errores CJK, pero no hay evaluación sistemática de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin censura traslada al desplegador la responsabilidad legal y ética del contenido generado.
- Compatibilidad de runtime: el formato EXL3 requiere ExLlamaV3 o TabbyAPI; no funciona en llama.cpp, Ollama ni TGI sin reconversión.
- Requisito de VRAM: con 24,41 GiB de pesos, no cabe en GPUs de 16 GB ni en una única GPU de 24 GB sin offload, lo que degrada la latencia.
- Madurez: el repositorio tiene 117 descargas y 0 likes en el momento de la consulta; no hay evidencia de despliegue en producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-6.08bpw-hq2-h6-ng8
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantización compañera de 3,65 bpw: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-3.65bpw-hq2-h6-ng8
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B

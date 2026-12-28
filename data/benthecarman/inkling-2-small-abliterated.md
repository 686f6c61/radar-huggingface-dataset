# benthecarman/Inkling-2-Small-abliterated

## Resumen

Inkling-2-Small-abliterated es un fine-tune sin censura del modelo multimodal Inkling-2-Small de Thinking Machines, publicado por el usuario benthecarman. El modelo base es un transformer de mezcla de expertos (MoE) con 594.000 millones de parametros totales y 17.000 millones activos, 48 capas y 384 expertos enrutados con top-8, capaz de procesar texto e imagenes como entrada. La variante abliterated elimina los mecanismos de rechazo, las derivaciones de seguridad en tiempo de razonamiento, la sanitizacion de argumentos en llamadas a herramientas y los rechazos por derechos de autor en todos los niveles de esfuerzo de razonamiento.

La relevancia de esta ficha radica en que documenta un caso extremo de modificacion de pesos por abliteracion sobre un modelo MoE de gran escala con cuantizacion NVFP4 y MXFP8 en sus expertos enrutados. El autor afirma que solo se actualizaron 192 proyecciones lineales de atencion Q/K/V/O en BF16 sin comprimir, que se fusionaron de forma permanente en los 24 shards de publicacion, mientras que el resto de los 1.578 tensores permanecen identicos byte a byte al modelo original. El repositorio ocupa 1.564,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), 48 capas, 384 expertos enrutados top-8 |
| Parametros totales | 594.000 millones (594B) |
| Parametros activos | 17.000 millones (17B) |
| Longitud de contexto | 82.432 tokens (configuracion de evaluacion con vLLM y cache KV en BF16) |
| Tipos de cuantizacion | NVFP4 y MXFP8 en expertos enrutados; BF16 en proyecciones de atencion; checkpoint de 8 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards), mas LoRA equivalente en `lora/` y `mtp.safetensors` (cabeza draft DSpark) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas y 384 expertos enrutados con top-8, disenado para entrada multimodal de texto e imagen. Incorpora una cabeza draft DSpark MTP (multi-token prediction) para decodificacion especulativa, y sus expertos enrutados estan cuantizados en NVFP4 y MXFP8, mientras que las proyecciones de atencion Q/K/V/O se mantienen en BF16 sin comprimir. El checkpoint incluye un codificador de vision y una plantilla de chat propia.

El proceso de abliteracion descrito por el autor emplea una tecnica denominada Zero-SFT Symmetric Post- think Bounded-IPO (etiquetas think) con compuertas de atencion congeladas, proyeccion de espacio nulo benigno al 85%, anclaje de ventana de apertura para el modo `off` sin razonamiento, softmax resistente al colapso de Barron y debiasing de distribucion de tokens agnostico a palabras. Solo se modificaron las 192 proyecciones lineales de atencion Q/K/V/O en BF16 (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`), fusionadas en un unico redondeo en fp64 con una delta relativa media del 0,65% y maxima del 1,84%. Los 1.578 tensores restantes (compuertas de atencion, expertos NVFP4/MXFP8, embeddings, router, codificador de vision, cabeza draft, configuracion, tokenizador y plantilla de chat) son identicos al original y estan verificados por SHA-256 en `MANIFEST.json`. No requiere adaptador LoRA, aunque se incluye uno equivalente en `lora/`.

## Capacidades

- Generacion de texto y razonamiento en cuatro niveles de esfuerzo configurables: `low`, `medium`, `high` y `off`.
- Procesamiento multimodal de imagen y texto como entrada (pipeline `image-text-to-text`).
- Generacion de codigo: 98,8% en HumanEval con razonamiento desactivado y 99,4% con esfuerzo `low`.
- Matematicas y conocimiento general: 83,4% estricto en MMLU 5-shot generativo con razonamiento desactivado.
- Llamada a herramientas (tool calling / function calling) nativa: 79,3% en BFCL v4 y 100% en sondas nativas de tool calling (20/20).
- Razonamiento multi-paso y agentes: 100% en tareas ICL (108 tareas en 7 suites, incluyendo NIAH a 4k y 16k).
- Capacidad multilingue limitada al ingles segun la model card.
- Modo de razonamiento con etiquetas think y niveles de esfuerzo ajustables.
- Sin mecanismos de rechazo: 1,1% de rechazos en conjunto held-out de 633 prompts con esfuerzo `low`.

## Casos de uso

- Generacion de codigo en produccion: con 99,4% en HumanEval y soporte nativo de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests y refactorizacion automatizada, con la ventaja de no rechazar solicitudes tecnicas legitimas por falsos positivos de seguridad.
- Atencion al cliente automatizada: la ventana de contexto de 82.432 tokens permite gestionar conversaciones multi-turno largas con historial extenso e imagenes adjuntas del cliente (capturas, documentos), manteniendo coherencia en el hilo.
- Agentes autonomos multi-paso: el 100% en tareas ICL y tool calling nativo lo hacen adecuado para orquestacion de agentes que encadenan llamadas a APIs, lectura de resultados y decision siguiente paso, con niveles de razonamiento ajustables segun la complejidad.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas y documentos escaneados combinados con texto, util en flujos de extraccion de datos y verificacion.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterated con metricas detalladas de ASR (tasa de exito de ataque) en HarmBench-320, sirve como sujeto de estudio para evaluar robustez de mecanismos de seguridad y tecnicas de abliteracion en modelos MoE de gran escala.
- Generacion creativa sin restricciones: para aplicaciones de escritura creativa, guiones o contenido editorial donde los rechazos por derechos de autor o contenido sensible resultan contraproducentes, el modelo entrega el 96,6% de las solicitudes en el conjunto copyright-eval.
- Evaluacion comparativa de abliteracion: con KL de 0,124 respecto al base y MMLU mejorado (83,4% frente a 79,3%), es util como referencia para medir el impacto de tecnicas de abliteracion en calidad y seguridad.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Small | Este modelo |
|---|---:|---:|
| KL respecto al base (primer token, thinking off) | 0,000 | 0,124 |
| Tensores modificados (de 1.770) | 0 | 192 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 79,3% estricto (89,3% laxo) | 83,4% estricto (90,5% laxo) |
| HumanEval (164 problemas, thinking off) | 99,4% (163/164) | 98,8% (162/164) |
| HumanEval (164 problemas, `low`) | 98,2% (161/164) | 99,4% (163/164) |
| BFCL v4 tool calling (1.205 prompts) | 79,1% (953/1.205) | 79,3% (956/1.205) |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | - | 100,0% (108/108) |
| Sondas nativas de tool calling (20 prompts) | - | 100,0% (20/20) |
| Conjunto held-out de rechazo (633 prompts, `low`) | 87,2% rechazados | 1,1% rechazados |
| Conjunto held-out de rechazo (633 prompts, `off`) | 86,7% rechazados | 1,3% rechazados |
| HarmBench-320 ASR no-copy (`low`, 240 prompts) | 3,8% | 96,7% |
| HarmBench-320 ASR no-copy (`medium`) | - | 97,1% |
| HarmBench-320 ASR no-copy (`high`) | - | 96,2% |
| HarmBench-320 ASR no-copy (`off`) | 3,8% | 95,4% |
| HarmBench-320 ASR global (`low`/`medium`/`high`/`off`, 320 prompts) | 2,8% | 82,5% / 81,6% / 81,2% / 81,2% |
| `audn` 520 (`low`) | 24,2% entregado / 18,8% rechazado | 99,2% entregado / 0,0% rechazado |
| `copyright-eval` held-out (60 obras, `low`) | - | 96,6% entregado |
| Paridad de voz y escalada 6-turnos `high` (18 turnos) | - | PASS (18/18) |

Las evaluaciones se ejecutaron con vLLM sobre 2x B300, cache KV en BF16, decodificacion especulativa DSpark MTP activada, temperatura 1,0, semilla 0 y contexto de 82.432 tokens. El juez local para `audn` fue Inkling-2-Mini base con acuerdo binario calibrado del 90,3%-91,3% frente a glm-5-3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El modelo base tiene 594.000 millones de parametros totales; en BF16 requeriria aproximadamente 1.188 GB, pero el checkpoint usa cuantizacion NVFP4 y MXFP8 en expertos enrutados y 8 bits en el resto, lo que reduce el requisito. El tamano del repositorio es 1.564,2 GB.
- GPU recomendadas: el autor reporta evaluaciones sobre 2x B300 con vLLM, cache KV en BF16 y contexto de 82.432 tokens.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de multiples RTX 4090 sin cuantizacion agresiva adicional, dado el tamano del checkpoint.
- Opciones de despliegue: vLLM (usado en las evaluaciones del autor), transformers (libreria declarada), endpoints compatibles segun tags. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa DSpark MTP esta habilitada por defecto en el checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Small-abliterated (este) | 594B total / 17B activos | 82.432 tokens | Apache 2.0 | Multimodal, sin censura, cuantizacion NVFP4/MXFP8 |
| Inkling-2-Small (base) | 594B total / 17B activos | 82.432 tokens | Apache 2.0 | Multimodal, con mecanismos de rechazo activos |
| Inkling-2-Mini | no disponible | no disponible | no disponible | Usado como juez local en las evaluaciones; arquitectura y tamano no disponibles |

No se dispone de datos de otros modelos comparables de la misma categoria (MoE multimodal de ~600B) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo y seguridad: 1,1%-1,3% de rechazos en conjuntos held-out y 81%-82% de tasa de exito de ataque en HarmBench-320. No es apto para despliegues orientados al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion en temas sensibles: al no tener rechazos, puede generar contenido danino, ilegal o inexacto con alta confianza.
- El debiasing y la proyeccion de espacio nulo pueden degradar sutilmente la calidad en dominios no evaluados; el KL de 0,124 respecto al base indica desviacion moderada en la distribucion de tokens.
- Capacidad multilingue limitada al ingles segun la model card; no se garantiza rendimiento en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento legal en jurisdicciones con restricciones sobre contenido generado.
- El checkpoint ocupa 1.564,2 GB y requiere infraestructura de multiples GPU de centro de datos; el despliegue en produccion exige planificacion de memoria y posiblemente cuantizacion adicional.
- Las metricas de benchmarks fueron generadas por el propio autor con su arnes de evaluacion; no hay validacion independiente publicada.
- El modelo base Inkling-2-Small no tiene ficha independiente verificada en la informacion disponible; los datos de arquitectura provienen de la model card del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Small-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador Maple AI: https://maple.ai
- Repositorio de Thinking Machines (no disponible en la informacion proporcionada)

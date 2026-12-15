# InVRAM-Labs/DeepSeek-V4.1-Flash-1214-MaxCrush-96GB

## Resumen

DeepSeek-V4.1-Flash-1214-MaxCrush-96GB es una cuantización extrema del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por InVRAM-Labs. El modelo original es un MoE de frontera de 748B parámetros que, en su distribución FP4/FP8, ocupa unos 510 GB y requiere típicamente 8 GPU H100 o B200. Esta versión aplica una compresión adicional de 5,6× para encajar la totalidad del backbone MoE (552B parámetros, 40 capas, 15.360 expertos enrutados) en una única GPU de 96 GB, sin offloading a CPU ni a SSD.

La tabla Engram opcional de 196,6B parámetros (7,8× comprimida a 24,32 GiB) se ejecuta desde RAM del host, con 0 MiB de VRAM. Según la model card, el modelo decodifica a 51-76 tok/s y reporta 85,98% en HumanEval, 73,0% en MMLU-Pro, 87,0% en GSM8K y 100% de recall literal a 32K. Está orientada a agentes de código, contexto largo y despliegue en una sola GPU de estación de trabajo.

La relevancia actual es que permite probar un modelo de frontera de 748B en hardware de un solo acelerador, algo inusual en modelos de esta escala. La licencia es propietaria (`deepseek-mit-invram-binary`) y el runtime requerido (`invram-run`) es también de InVRAM-Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), con 3 capas MTP nativas |
| Parametros totales | 748B (552B backbone + 196,6B tabla Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K verificados (recall literal 100%); headroom MLA KV hasta 64K-256K+ en una tarjeta |
| Tipos de cuantizacion | 1-bit (Max Crush), FP4 en expertos enrutados, FP8 en Engram |
| Idiomas soportados | no disponible |
| Licencia | deepseek-mit-invram-binary (propietaria) |
| Formato de pesos | no disponible (runtime `invram-run`, repo de 126,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 15.360 expertos enrutados y 3 capas MTP (multi-token prediction) nativas, más una tabla Engram de 196,6B parámetros para memoria de conocimiento. La cuantización Max Crush reduce el backbone a 1-bit manteniendo el 100% de los expertos residentes en VRAM (90,7-93,2 GiB), con FP4 en los expertos enrutados y FP8 en la tabla Engram.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación destacable de esta ficha es la compresión a 1-bit con decodificación en una sola GPU, el runtime `invram-run` con verificación SHA256SUMS y firma, y la decodificación acelerada con MTP (3× MTP con CUDAGraph en la versión v0.2.4 anunciada).

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (según benchmarks reportados).
- Soporte de tool calling y function calling (orientado a agentes de código).
- Soporte de agentes y razonamiento multi-paso (coding-agent).
- Capacidades multilingües: no disponible.
- Contexto largo con MLA KV headroom (32K verificados, hasta 256K-1M en la versión v0.2.4 anunciada).
- Modo MTP (multi-token prediction) para acelerar la decodificación.
- Tabla Engram opcional para conocimiento factual (64,0% en TriviaQA-100 en modo RAM).
- Compatible con clientes Anthropic `/v1/messages` (Claude Code) y OpenAI `/v1/chat/completions`.

## Casos de uso

- Agentes de código en local: el modelo soporta tool calling y está orientado a coding-agent; puede integrarse con Claude Code, Cline o Cursor mediante la API compatible con Anthropic/OpenAI en `http://127.0.0.1:8088`, ejecutando un modelo de 748B en una sola GPU de 96 GB.
- Generación de código en producción: con 85,98% en HumanEval y soporte de tool calling, es adecuado para pipelines de CI/CD que generan parches, tests o migraciones de código.
- Asistencia de razonamiento matemático: con 87,0% en GSM8K, puede usarse en herramientas de resolución de problemas paso a paso con verificación.
- Análisis de repositorios y documentos largos: el contexto de 32K verificado con 100% de recall literal permite procesar ficheros y conversaciones extensas sin perder detalles.
- Atención al cliente automatizada multi-turno: la ventana de contexto y el soporte de tool calling permiten gestionar conversaciones con historial largo e integración con sistemas externos.
- Evaluación de modelos de frontera en hardware de estación de trabajo: útil para investigadores que quieren medir el comportamiento de un 748B sin acceso a clústeres de 8 GPU.
- Despliegue en entornos aislados (air-gapped): la licencia y el runtime de InVRAM incluyen atestación de purga firmada para entornos sin conexión, según la model card.

## Benchmarks y rendimiento

Resultados reportados en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| HumanEval | 85,98% |
| MMLU-Pro | 73,0% |
| GSM8K | 87,0% |
| TriviaQA-100 (modo RAM) | 64,0% |
| Recall literal 32K | 100% |
| Velocidad de decodificación | 51-76 tok/s (1× RTX PRO 6000 96 GB) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 90,7-93,2 GiB para el backbone MoE completo; 0 MiB adicionales para la tabla Engram si se ejecuta en RAM del host.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell de 96 GB (única tarjeta validada en la model card).
- RAM del host: ≥ 48 GB para el modo Engram en RAM (24,32 GiB); < 4 GB si se usa el fallback NVMe.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en A100/H100 de 80 GB.
- Opciones de despliegue: runtime `invram-run` v0.2.3 (pip install -U invram-run), con servidor local en el puerto 8088 compatible con Anthropic y OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51-76 tok/s en decodificación; la versión v0.2.4 anuncia hasta ~2× de throughput con 3× MTP CUDAGraph.
- Requiere verificación SHA256SUMS y firma durante el setup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 748B | no disponible | no disponible | 8× H100/B200 (~510 GB) |
| DeepSeek-V4.1-Flash-1214-MaxCrush-96GB | 748B (552B backbone + 196,6B Engram) | 32K verificados, hasta 256K+ | deepseek-mit-invram-binary | 1× 96 GB GPU |
| Crusher Pro (versión enterprise) | 748B | no disponible | comercial | 2× GPU (~160-220 GiB) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1-bit puede degradar la calidad respecto al modelo base; no se ofrecen comparativas frente al original en la model card.
- Riesgo de alucinación no cuantificado; los benchmarks reportados son del autor y no están verificados de forma independiente.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingüe.
- Licencia propietaria (`deepseek-mit-invram-binary`): restricciones de uso comercial no detalladas; el uso enterprise requiere licencia Crusher Pro.
- Dependencia del runtime propietario `invram-run` (patent pending); no es compatible con ecosistemas estándar como vLLM o llama.cpp.
- El modo Engram en RAM requiere ≥ 48 GB de RAM del host; con menos RAM se recurre a NVMe, con posible impacto en latencia.
- El contexto verificado es de 32K; el headroom hasta 256K-1M depende de la versión v0.2.4 anunciada, no disponible todavía.
- El modelo base no incluye información sobre sesgos conocidos en la documentación disponible.
- Repo de 126,8 GB; la descarga y el setup requieren espacio en disco y verificación de integridad.

## Enlaces

- Hugging Face: https://huggingface.co/InVRAM-Labs/DeepSeek-V4.1-Flash-1214-MaxCrush-96GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Web de InVRAM Labs: https://invram.ai
- Repositorio del runtime: https://github.com/invram-labs/invram-run
- Benchmark agent-smoke-50: https://github.com/invram-labs/agent-smoke-50
- Contacto enterprise: enterprise@invram.ai

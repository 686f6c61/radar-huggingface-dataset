# atom-llm/atom-Qwen3-4B-Thinking-2507-dms

## Resumen

atom-Qwen3-4B-Thinking-2507-dms es un ajuste fino del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, desarrollado por el equipo atom-llm (Farid Adilazuarda, Piotr Nawrot y Edoardo M. Ponti). El modelo aplica RLVR (reinforcement learning with verifiable rewards) sobre prompts de hasta 160.000 tokens con un mecanismo de memoria KV denominado DMS (one-shot eviction): cada entrada de la cache KV se conserva o se descarta una sola vez, sin refrescos posteriores. El objetivo es mantener capacidad de razonamiento en contextos largos con una memoria comprimida, reduciendo el coste de inferencia frente a una cache KV completa.

El modelo conserva la arquitectura transformer densa de Qwen3-4B (4.023.297.536 parametros) y anade codigo personalizado (`custom_code`) que implementa la gestion de la memoria comprimida. Su relevancia actual reside en que demuestra que es posible entrenar con contexto largo real (hasta 160K tokens) manteniendo una precision cercana a la de la cache completa: 54,3 % de media en tareas de contexto largo frente a 56,8 % con memoria completa, con solo 0,3 % de respuestas truncadas por limite de tokens.

La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face; no se dispone de informacion adicional sobre composicion del dataset de entrenamiento, idiomas o detalles del proceso de RLVR mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con memoria KV comprimida DMS y codigo personalizado |
| Parametros totales | 4.023.297.536 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | entrenado con prompts de hasta 160K tokens (ventana nativa de Qwen3-4B-Thinking-2507 no especificada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 8,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Thinking-2507, un transformer denso de 4.023 millones de parametros con modo de razonamiento (thinking). Sobre esa base, atom-llm aplica RLVR sobre prompts de hasta 160K tokens e introduce el mecanismo DMS (one-shot eviction) en la gestion de la cache KV: cada entrada de memoria se evalua una unica vez y se conserva o se elimina de forma definitiva, en lugar de refrescarse periodicamente como en esquemas tipo RefMem. Esto reduce el coste de memoria y de computo en inferencia de contexto largo sin reentrenar la arquitectura base.

El entrenamiento se documenta en el paper "Training at Long Context via an Adaptive-Size Refreshable Memory" (arXiv:2612.10052) de Adilazuarda, Nawrot y Ponti. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases adicionales de RLHF o DPO; esos datos no estan disponibles. La innovacion tecnica destacable es la combinacion de RLVR con contexto largo y una politica de eviccion de memoria de una sola pasada, que el autor compara contra memoria completa y contra RefMem.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo thinking, heredado de Qwen3-4B-Thinking-2507.
- Razonamiento sobre contextos largos: entrenado con prompts de hasta 160K tokens y evaluado en tareas de recuperacion y comprension de documentos extensos.
- Procesamiento de documentos largos: las evaluaciones incluyen MRCR, LongBench v2, CorpusQA, DocMath, FRAMES y LongBench v1 QA.
- Aritmetica y calculo basico (la model card incluye un ejemplo de multiplicacion: 17 * 23).
- Conversacion multi-turno mediante `apply_chat_template` y formato conversacional.
- Servido compatible con la API de OpenAI a traves de SGLang v0.5.23 con el paquete `atom`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Cobertura multilingue: no disponible.

## Casos de uso

- Analisis de contratos y documentacion legal extensa: el modelo puede ingerir prompts de hasta 160K tokens, lo que permite resumir o extraer clausulas de expedientes completos sin trocear el documento, manteniendo la coherencia entre secciones.
- Revision de codigo en repositorios grandes: con contexto largo puede recibir varios ficheros y el historial de cambios en una sola peticion para detectar inconsistencias entre modulos, aprovechando el modo thinking para razonar sobre dependencias.
- Preguntas sobre corpus tecnicos o cientificos (estilo CorpusQA): util para asistentes internos que responden citando pasajes de manuales, normativas o papers de decenas de miles de tokens.
- Razonamiento matematico sobre enunciados largos (estilo DocMath): resolucion de problemas con datos dispersos en tablas y texto dentro de un mismo prompt.
- Agentes de investigacion documental: el modelo puede mantener el hilo sobre un conjunto grande de fuentes en una sola ventana, reduciendo la perdida de informacion que sufren los pipelines de troceado y recuperacion.
- Despliegue con memoria comprimida en servidores con VRAM limitada: al reducir la cache KV, permite atender contextos largos en GPUs donde una cache completa no cabria, usando el servidor SGLang incluido en el repositorio atom.
- Prototipado e investigacion en tecnicas de memoria: sirve como referencia reproducible para comparar DMS frente a memoria completa y RefMem en tareas de contexto largo.

## Benchmarks y rendimiento

Resultados de la model card: precision (%) en tareas de contexto largo, media de tres semillas. "Capped" es la proporcion de respuestas que alcanzaron el limite de tokens.

| Memoria | MRCR | LongBench v2 | CorpusQA | DocMath | FRAMES | LongBench v1 QA | Media | Capped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full | 49,3 | 44,7 | 57,0 | 62,6 | 65,6 | 61,4 | 56,8 | 0,3 |
| RefMem | 45,6 | 45,9 | 56,6 | 62,7 | 64,0 | 61,3 | 56,0 | 0,6 |
| **DMS** | **43,2** | **42,5** | **55,1** | **62,4** | **62,5** | **60,2** | **54,3** | **0,3** |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (4.023 millones de parametros, unos 8 GB) se necesitan aproximadamente 8-10 GB solo para pesos, mas la cache KV comprimida y activaciones; el repo ocupa 8,1 GB en safetensors.
- GPU recomendadas: A100 o H100 para contextos cercanos a 160K tokens; RTX 4090 (24 GB) puede alojar los pesos en bf16 y contextos moderados, pero los contextos maximos requieren GPUs de mayor memoria.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB (RTX 4090, RTX 4080, A6000) para contextos cortos o medios; no se dispone de datos de cuantizacion publicados para reducir mas el footprint.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el paquete `atom` (instalado desde GitHub); SGLang v0.5.23 mediante `sglang_atom.serve` con la opcion `--arm sw`, que expone una API compatible con OpenAI. No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atom-Qwen3-4B-Thinking-2507-dms | 4.023 M | hasta 160K en entrenamiento | RLVR + memoria KV comprimida (DMS) | Apache 2.0 | Hugging Face, requiere paquete `atom` |
| Qwen3-4B-Thinking-2507 (base) | 4.023 M | no disponible en la informacion | Transformer denso con thinking | Apache 2.0 | Hugging Face |
| Variante con memoria completa (Full) | 4.023 M | hasta 160K | Cache KV completa | Apache 2.0 (misma familia) | Referencia interna del paper |
| Variante RefMem | 4.023 M | hasta 160K | Memoria refrescable | Apache 2.0 (misma familia) | Referencia interna del paper |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada; las unicas alternativas documentadas son las variantes de memoria del propio paper.

## Limitaciones y advertencias

- Perdida de precision frente a memoria completa: la media cae de 56,8 % (Full) a 54,3 % (DMS), con descensos notables en MRCR (49,3 a 43,2) y LongBench v2 (44,7 a 42,5).
- La eviccion de una sola pasada es irreversible: si una entrada KV se descarta, no se recupera, lo que puede penalizar tareas que requieren revisitar informacion descartada.
- Requiere codigo personalizado: `trust_remote_code=True` y el paquete `atom` desde GitHub; no funciona con el stack estandar de transformers sin esa dependencia, lo que complica el despliegue en produccion.
- Soporte de servido limitado a SGLang v0.5.23 con `sglang_atom`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion; al ser un modelo de 4B con modo thinking, el riesgo persiste y debe mitigarse con verificacion externa.
- Sesgos: no se documentan analisis de sesgo en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el codigo personalizado y el paquete `atom` deben revisarse por separado antes de integrarlos en produccion.
- Modelo de nicho (210 descargas, 1 like en el momento de la consulta): ecosistema pequeno y poca validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/atom-llm/atom-Qwen3-4B-Thinking-2507-dms
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper (PDF): https://github.com/atom-llm/atom/blob/main/paper.pdf
- arXiv del paper: https://arxiv.org/abs/2612.10052
- Codigo: https://github.com/atom-llm/atom
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388

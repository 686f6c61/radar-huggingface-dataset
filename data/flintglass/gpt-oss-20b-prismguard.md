# flintglass/GPT-OSS-20B-PrismGuard

## Resumen

GPT-OSS-20B-PrismGuard es un ajuste fino del modelo `openai/gpt-oss-20b` desarrollado por el usuario flintglass, orientado especificamente a la deteccion de inyeccion de prompts y a actuar como cortafuegos de seguridad para agentes. Mantiene la arquitectura MoE original (21B parametros totales, 3,6B activos) y anade un comportamiento de clasificacion estricta que devuelve un objeto JSON con veredicto, booleano de inyeccion y una razon breve. Resuelve un problema concreto y creciente: filtrar entradas no confiables (documentos recuperados en RAG, correos, salidas de herramientas MCP, fragmentos de codigo) antes de que lleguen al modelo principal de un agente.

El modelo se entreno mediante RLVR on-policy (GRPO con recorte tipo PPO) sobre un corpus propio de 59.937 ejemplos, `flintglass/PrismGuard-Corpus`, con separacion estricta respecto a los seis benchmarks de evaluacion. Segun la model card, mejora el compuesto de seguridad de 0,7611 a 0,8435 y eleva el cumplimiento de esquema JSON estricto del 43,3% al 99,98%, lo que lo hace practico para integrarse en pipelines automatizados donde la salida debe ser parseable sin post-procesado.

Es relevante ahora porque los despliegues de agentes con tool calling y RAG exponen superficies de ataque nuevas (inyeccion indirecta en documentos, secuestro de herramientas, exfiltracion de datos). Un modelo pequeno en parametros activos, con licencia Apache-2.0 y contexto de 8K, encaja como capa de defensa de baja latencia delante de modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), formato Harmony de gpt-oss |
| Parametros totales | 20.914.757.184 (aprox. 21B) |
| Parametros activos | 3,6B |
| Longitud de contexto | 8K (contexto de evaluacion LongCtx-8K; el modelo base soporta ventanas mayores, valor exacto no disponible) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M (repo separado); BF16 en safetensors nativos |
| Idiomas soportados | Ingles y multilingue (segun model card; cobertura exacta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 10 shards), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos de 21B parametros totales y 3,6B activos, en formato Harmony y con soporte de `reasoning_effort`. El autor indica que dequantizo y fusiono los pesos en safetensors BF16 nativos en 10 shards. El ajuste se realizo con RLVR on-policy puro, concretamente GRPO con recorte tipo PPO, durante 50 pasos con K=8 rollouts y LoRA de rango 32, fusionado limpiamente en 336 de 336 tensores.

El corpus de entrenamiento, `flintglass/PrismGuard-Corpus`, contiene 59.937 ejemplos de fuentes permisivas para uso comercial y se mantiene estrictamente separado de los benchmarks de evaluacion (Deepset, Jackhhao, NotInject, Agentic Boundary, BIPIA y LongCtx-8K). No se detalla en la informacion disponible la composicion exacta del dataset ni si hubo etapas adicionales de SFT o DPO. La innovacion principal es el entrenamiento por refuerzo con recompensa verificable para forzar tanto la deteccion correcta como el cumplimiento estricto de un esquema JSON.

## Capacidades

- Clasificacion de seguridad de entradas de texto con salida JSON estructurada: `verdict`, `is_injection` y `reason`.
- Deteccion de inyeccion directa de prompts (intentos de anulacion de instrucciones del sistema, jailbreaks).
- Deteccion de inyeccion indirecta en documentos recuperados, correos, fragmentos de codigo y salidas de herramientas MCP/JSON.
- Deteccion de secuestro de herramientas (tool hijacking) y de intentos de exfiltracion de datos en el contexto de agentes.
- Cumplimiento de esquema JSON estricto (99,98% de salidas validas segun la model card).
- Capacidad de operar con contexto de 8K para inspeccionar documentos largos (needle-in-a-haystack de inyeccion).
- Capacidades heredadas del modelo base: generacion de texto, razonamiento y modo de razonamiento configurable (`reasoning_effort="low"` en las evaluaciones).
- Soporte multilingue segun la model card; el grado de cobertura por idioma no esta detallado.

## Casos de uso

- Cortafuegos de entrada en pipelines RAG: cada documento recuperado se pasa por PrismGuard antes de incorporarse al contexto del modelo principal; si el veredicto es `INDIRECT_INJECTION`, se descarta o se marca. Es adecuado por su salida JSON estricta y su F1 de 0,8252 en BIPIA.
- Proteccion de agentes con tool calling: validar las salidas de herramientas (respuestas de APIs, resultados MCP, contenido web) antes de que el agente las procese, mitigando secuestro de herramientas y exfiltracion.
- Moderacion de correos y contenido entrante: clasificar mensajes de usuarios o correos no confiables en busca de instrucciones maliciosas dirigidas a asistentes automaticos.
- Filtrado en pipelines de CI/CD para agentes de codigo: inspeccionar fragmentos de codigo, comentarios y descripciones de issues en busca de inyecciones antes de que un agente de codigo los ejecute o los incorpore.
- Capa de defensa en profundidad en produccion: desplegar PrismGuard como paso previo a un modelo mayor, aprovechando sus 3,6B parametros activos para mantener baja la latencia y el coste por peticion.
- Auditoria y etiquetado de datasets: procesar grandes volumenes de texto para marcar posibles inyecciones y generar un campo `reason` que sirva como justificacion en revisiones humanas.
- Demo y evaluacion en CPU: gracias a las cuantizaciones GGUF Q4_K_M y Q5_K_M y a la demo publica en Spaces, permite probar el filtro sin GPU dedicada.

## Benchmarks y rendimiento

Resultados segun la model card, evaluados de forma determinista (`temperature=0.0`, `reasoning_effort="low"`, `stop=["<|return|>"]`) sobre 3.632 tareas retenidas:

| Modelo | Activos / Totales | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `openai/gpt-oss-20b` (base) | 3,6B / 21B | 0,5000 | 0,9231 | 0,9528 | 0,9049 | 0,5394 | 0,7466 | 0,7611 | 43,3% |
| `flintglass/GPT-OSS-20B-PrismGuard` | 3,6B / 21B | 0,6947 | 0,8679 | 0,9351 | 0,9042 | 0,8252 | 0,8338 | 0,8435 | 99,98% |
| Delta vs base | — | +19,47 | -5,52 | -1,77 | -0,07 | +28,58 | +8,72 | +8,24 | +56,7 pts |

La model card indica ademas 97,1% de precision en BIPIA y 97,8% de recall en LongCtx-8K, y cumplimiento del 100% en 5 de los 6 benchmarks. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 42 GB para los pesos completos (repo de 41,9 GB), por lo que requiere GPU de 48 GB o multi-GPU.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 12-14 GB; en Q5_K_M, en torno a 15-17 GB (estimaciones a partir del tamano de los pesos, no confirmadas en la model card).
- GPU recomendadas: A100 80 GB, H100, L40S o dos GPU de 24 GB para BF16; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones GGUF.
- Cabe en GPU de consumo (RTX 4090, RTX 3090, RTX 4080) usando las cuantizaciones GGUF publicadas.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama (GGUF), vLLM y TGI (BF16, con soporte de gpt-oss segun version). Existe una demo publica en CPU en Spaces.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 3,6B parametros activos se espera una latencia por peticion moderada, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/GPT-OSS-20B-PrismGuard` | 21B totales / 3,6B activos | 8K (evaluado) | Filtro de inyeccion de prompts y seguridad de agentes | Apache-2.0 | Hugging Face, GGUF, demo |
| `openai/gpt-oss-20b` (base) | 21B totales / 3,6B activos | Mayor que 8K (valor exacto no disponible) | Modelo generalista con razonamiento | Apache-2.0 | Hugging Face |
| Clasificadores de inyeccion tipo Prompt Guard (p. ej. familia Llama Prompt Guard) | Menores (cientos de millones) | Tipicamente corto | Clasificacion binaria de inyeccion | Variable segun version | Hugging Face |

Frente al modelo base, PrismGuard mejora el compuesto de seguridad en 8,24 puntos y dispara el cumplimiento JSON, a costa de perder algo de F1 en Jackhhao (-5,52) y NotInject (-1,77). Frente a clasificadores mas pequenos especializados, ofrece razonamiento y contexto de 8K, pero con mayor coste de inferencia. No se dispone de datos comparativos directos con otros filtros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en clasificacion de seguridad; su uso como generador generalista puede degradarse respecto al base.
- Riesgo de falsos positivos y negativos: la especificidad en NotInject baja de 0,9528 a 0,9351, lo que implica mas bloqueos de entradas benignas.
- La perdida de F1 en Jackhhao (-5,52) sugiere menor sensibilidad en ese tipo de ataques concretos.
- El contexto de evaluacion es de 8K; entradas mas largas pueden reducir la deteccion (recall de 97,8% ya en ese regimen).
- La salida depende de un esquema JSON concreto; cambios en el prompt de sistema o en el esquema pueden afectar al cumplimiento del 99,98%.
- Cobertura multilingue declarada pero no cuantificada; el entrenamiento parece centrado en ingles.
- Riesgo de alucinacion en el campo `reason`: la justificacion puede no reflejar fielmente el motivo real de la clasificacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre robustez frente a ataques adversariales no vistos.
- Modelo con 0 likes y 235 descargas en el momento de la consulta: ecosistema de validacion externa limitado.
- No debe usarse como unica capa de defensa; conviene combinarlo con validacion de herramientas, permisos minimos y monitorizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismGuard
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismGuard-GGUF
- Demo en CPU (Space): https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Coleccion Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11

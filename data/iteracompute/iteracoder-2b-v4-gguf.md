# IteraCompute/IteraCoder-2B-v4-GGUF

## Resumen

IteraCoder-2B-v4-GGUF es la distribucion cuantizada en formato GGUF del modelo IteraCoder-2B-v4, un modelo de lenguajes de 2B parametros orientado a generacion de codigo y uso de herramientas (tool calling), desarrollado por IteraCompute. El modelo base parte de Qwen/Qwen3.5-2B y ha sido ajustado mediante un pipeline de tres etapas (SFT + ORPO + KL-RLVR) para construir un agente de codigo compacto que quepa en GPU de 2-4 GB o en un portatil.

La relevancia de esta release radica en que ofrece tres cuantizaciones listas para usar con llama.cpp, Ollama y LM Studio (Q4_K_M, Q6_K y Q8_0), con la version Q4_K_M ocupando solo 1,23 GiB en disco. El autor declara un 56,70% de Pass@1 en generacion de codigo y un 84,60% en tareas de tool-use, con una velocidad 1,48x superior a la variante anterior.

Esta ficha cubre la version GGUF del modelo; los datos de arquitectura, entrenamiento y benchmarks provienen de la model card del autor y de los metadatos publicados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; la model card no detalla variantes adicionales) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

IteraCoder-2B-v4 parte del modelo base Qwen/Qwen3.5-2B y ha sido afinado por IteraCompute. Segun la model card, el ajuste sigue un pipeline de tres etapas: SFT (supervised fine-tuning), ORPO (preferencia optimizada mediante odds ratio) y KL-RLVR (aprendizaje por refuerzo con verificacion, regularizado con divergencia KL). Este esquema se orienta a mejorar la generacion de codigo y el uso de herramientas de forma controlada, sin dejar de ser un modelo compacto de aproximadamente 1,94B parametros.

No se publican en la informacion disponible los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el contexto maximo soportado. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal. La documentacion del autor menciona un objetivo de "agente de codigo adaptativo compacto" y una reduccion del esfuerzo de razonamiento respecto a variantes anteriores, pero no detalla el mecanismo interno.

## Capacidades

- Generacion de codigo en lenguajes de programacion habituales, orientada a tareas de finalizacion y generacion de programas (Pass@1 declarado del 56,70% en el benchmark del autor).
- Soporte de tool calling / function calling, con un 84,60% de exito declarado en tareas de uso de herramientas.
- Razonamiento multi-paso orientado a agentes de codigo, con un modo de pensamiento mencionado en la familia ("etiquetas think"), aunque la model card de esta version no detalla su configuracion.
- Capacidades conversacionales multi-turno (pipeline text-generation, tag conversational).
- Soporte multilingual limitado a ingles y chino segun los metadatos del Hub.
- Integracion directa con ecosistemas GGUF: Ollama, LM Studio y llama.cpp.

## Casos de uso

- Asistente de autocompletado de codigo en el IDE: el modelo puede ejecutarse en local en un portatil o en una GPU de 4 GB usando la cuantizacion Q4_K_M (1,23 GiB), ofreciendo latencia baja sin depender de un servicio en la nube.
- Agente de codigo en pipelines de CI/CD: el soporte de tool calling permite conectar el modelo a scripts de ejecucion de tests, linters o comandos de build para tareas de correccion y generacion automatizada.
- Generacion de codigo en produccion con restricciones de hardware: al caber en GPU consumer de 2-4 GB, es adecuado para despliegues edge o entornos con varios modelos pequenos coexistiendo.
- Prototipado de asistentes de desarrollo en Ollama o LM Studio: la disponibilidad de cuantizaciones Q4_K_M, Q6_K y Q8_0 permite elegir el equilibrio entre calidad y memoria segun el equipo.
- Formateo y extraccion de datos estructurados: el soporte de function calling resulta util para convertir respuestas de texto libre en llamadas JSON a APIs internas.
- Educacion y experimentacion: por su tamano reducido y licencia Apache 2.0, sirve como base para estudiar ajuste fino y tecnicas de cuantizacion sobre modelos de codigo compactos.

## Benchmarks y rendimiento

Los resultados publicados en la model card del autor son los siguientes:

| Benchmark | Resultado |
|---|---|
| Pass@1 (generacion de codigo) | 56,70% |
| Tool-Use | 84,60% |
| Mejora de velocidad frente a version anterior | 1,48x |

No se han publicado resultados detallados en el Hub para MMLU, HumanEval, GSM8K, BFCL, LiveCodeBench ni otros benchmarks estandar en la informacion disponible. La model card menciona que el harness de evaluacion de la familia incluye EvalPlus, BFCL y LiveCodeBench, pero no se adjuntan cifras concretas para esta version. No se inventan resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia (Q4_K_M): aproximadamente 1,23 GiB de pesos; con overhead de contexto y KV cache, se recomienda al menos 2-4 GB de VRAM.
- Q6_K: 1,50 GiB de pesos; se recomienda GPU de 4 GB o superior.
- Q8_0: 1,93 GiB de pesos; se recomienda GPU de 4 GB o superior.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RX 6500 XT, RTX 3050, RTX 4060, RTX 4090 siempre que haya suficiente); tambien funciona en GPUs de datacenter (A100, H100) si se desea escalar la concurrencia, aunque el modelo esta disenado para hardware muy accesible.
- Cabe en: portatiles modernos con GPU integrada de 4 GB o en Mac con memoria unificada de 8 GB; en CPU mediante llama.cpp tambien es viable.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-2B-v4-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio, y cualquier servidor compatible con GGUF (llama-cpp-python, text-generation-webui). El autor indica compatibilidad con endpoints compatibles estilo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo declara una mejora de 1,48x frente a la version anterior sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 declarado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v4-GGUF | ~1,94B | No disponible | 56,70% | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0), Hub y Ollama |
| IteraCoder-2B-v3 | ~2B (segun autor) | No disponible | No disponible | Apache 2.0 | GGUF, 1,23 GiB Q4_K_M; modelo anterior |
| IteraCoder-4B-v4 | ~4B (segun autor) | No disponible | No disponible; tool-use 100% declarado | Apache 2.0 | GGUF, 2,62 GiB Q4_K_M; version superior de la familia |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | No disponible | No disponible | No disponible en la fuente | Pesos originales en el Hub |

La comparativa con modelos externos de tamano similar (por ejemplo, otras variantes de codigo de 2-3B en GGUF) no se puede detallar porque la informacion proporcionada no incluye sus cifras; en la ficha se limita a los modelos de la misma familia IteraCoder y al modelo base citado por el autor.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles y chino en sus metadatos; el rendimiento en castellano no esta garantizado y debe evaluarse antes de usarse en aplicaciones en espanol.
- La informacion sobre longitud de contexto, composicion del dataset y regimen de entrenamiento no esta disponible; esto dificulta predecir su comportamiento en prompts muy largos o tareas fuera de dominio.
- Los benchmarks publicados (56,70% Pass@1 y 84,60% Tool-Use) provienen del autor y no se acompanan de la metodologia detallada ni de comparaciones independientes; deben tratarse con cautela.
- Riesgo de alucinacion en tareas de generacion de codigo complejo o con APIs no vistas en entrenamiento, comportamiento habitual en modelos de 2B parametros.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen/Qwen3.5-2B) por si imponen requisitos adicionales.
- El modelo es una release muy reciente (creada y actualizada el 30 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de campo sobre su estabilidad en produccion.
- Las cuantizaciones GGUF introducen perdida de calidad frente a los pesos completos; para tareas criticas se recomienda Q8_0 o probar el modelo base en BF16.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v4-GGUF
- Modelo base completo: https://huggingface.co/IteraCompute/IteraCoder-2B-v4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion de cuantizaciones NVFP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919cdc775
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
- Plataforma API de IteraCompute: https://iteracompute.com/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repositorio del pipeline de ajuste: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de agent skills/MCP: https://github.com/IteraCompute/agent-skills-mcp
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Catalogo de modelos: https://iteracompute.com/models/

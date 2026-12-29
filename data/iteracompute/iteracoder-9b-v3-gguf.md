# IteraCompute/IteraCoder-9B-v3-GGUF

## Resumen

IteraCoder-9B-v3-GGUF es la distribucion en formato GGUF del modelo IteraCoder-9B-v3 de IteraCompute, un modelo de 9.197.093.888 parametros especializado en generacion de codigo y uso de herramientas (tool-use), orientado a ejecutarse en hardware de consumo. La model card lo describe como un modelo destilado de un teacher, con una etapa de ORPO ligero y un ciclo de 96 tareas de KL-RLVR para comportarse como agente de codigo, y declara objetivos de rendimiento de 72.22 % Pass@1, 100.00 % de tool-use y una velocidad 1,26x superior.

La relevancia de esta release frente al modelo base (IteraCompute/IteraCoder-9B-v3, que a su vez deriva de Qwen/Qwen3.5-9B) es que ofrece pesos cuantizados listos para llama.cpp, Ollama y LM Studio con el objetivo declarado de ejecutarse en una unica GPU de 8 GB (RTX 4060) o en un Mac de 16 GB, mientras conserva la licencia Apache 2.0. La model card menciona tags de thinking mode, vision y MTP en modelos hermanos de la familia; para esta variante concreta de 9B no se especifican detalles de arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible; el modelo procede de Qwen/Qwen3.5-9B segun el campo base_model del Hub. La model card describe el proceso de entrenamiento del modelo base como una destilacion desde un teacher seguida de un ajuste ORPO ligero y un ciclo de 96 tareas de KL-RLVR orientado a comportamiento de agente de codigo. El repositorio GGUF incluye tres archivos cuantizados: Q4_K_M (5561.8 MiB), Q6_K (7208.7 MiB) y Q8_0 (9332.7 MiB).

## Capacidades

- Generacion de codigo, con metrica declarada de 72.22 % Pass@1.
- Uso de herramientas y function calling (100.00 % de tool-use declarado en la model card).
- Comportamiento de agente de codigo entrenado con un ciclo de 96 tareas KL-RLVR.
- Conversacional multi-turno (tag conversational en el Hub).
- Multilingue limitado a ingles y chino.
- Thinking mode: la model card menciona etiquetas think en los modelos de la familia; no se especifican detalles para esta variante de 9B.
- Compatible con endpoints (tag endpoints_compatible).
- No se declaran capacidades de vision ni audio para esta variante.

## Casos de uso

- Asistente de codigo local en portatil o sobremesa: al estar cuantizado en Q4_K_M (5,43 GiB) puede ejecutarse en una GPU de 8 GB o en un Mac de 16 GB gracias al soporte de Ollama y llama.cpp.
- Integracion en pipelines de automatizacion de desarrollo: el soporte de tool-use permite invocarlo desde scripts de CI para generacion de tests, resumen de diffs o sugerencias de refactorizacion sin depender de un servicio externo.
- Agentes multi-paso dentro de IDEs: la formacion especifica en tool-use y su comportamiento de agente de codigo lo hacen adecuado para tareas encadenadas (leer archivos, editar, ejecutar).
- Entornos sin acceso a red o con requisitos de privacidad: el peso se distribuye en GGUF, por lo que puede correr completamente offline con llama-server o LM Studio.
- Prototipado rapido con Ollama: la ejecucion `ollama run hf.co/IteraCompute/IteraCoder-9B-v3-GGUF:Q4_K_M` permite levantar un servicio de generacion de codigo en un solo comando.
- Chat bilingue ingles-chino para asistente tecnico: los idiomas declarados cubren conversaciones y documentacion en ambos idiomas.
- Estandarizacion de evaluaciones de agentes de codigo: la model card publica metricas de Pass@1 y tool-use, lo que facilita comparaciones internas.

## Benchmarks y rendimiento

Los datos proporcionados en la model card son escasos y no incluyen una tabla de benchmarks por suite, pero se declaran las siguientes metricas del modelo base:

| Metrica | Valor declarado |
|---|---|
| Pass@1 | 72.22 % |
| Tool-Use | 100.00 % |
| Velocidad relativa | 1.26x |

No se especifican las tareas concretas sobre las que se miden estas cifras ni hay resultados publicados de MMLU, HumanEval, GSM8K o suites equivalentes para esta variante GGUF.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q4_K_M 5,43 GiB; Q6_K 7,04 GiB; Q8_0 9,11 GiB.
- Target declarado por el autor: 1x GPU de 8 GB (RTX 4060) o un Mac de 16 GB con la variante Q4_K_M.
- Q8_0 (9,11 GiB) no cabe en una GPU de 8 GB; requiere al menos 10-12 GB de VRAM o ejecucion parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y endpoints compatibles.
- Latencia y throughput estimados: solo se declara una mejora relativa de 1,26x frente al modelo de referencia; no se publican tokens por segundo absolutos.
- Tamano total del repositorio: 23,2 GB (suma de las tres cuantizaciones).

## Comparativa con modelos similares

No se dispone de resultados detallados de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| IteraCoder-9B-v3-GGUF | 9,197B | no disponible | Apache 2.0 | GGUF (Ollama, llama.cpp, LM Studio) | 72.22 % Pass@1, 100 % Tool-Use |
| IteraCoder-2B-v3-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | 86,1 % closure, 1,33x mas rapido (segun tarjeta) |
| IteraCoder-4B-v4-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | 100 % tool-use, 1,22x mas rapido |
| IteraCoder-27B-v4-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | no disponible en terminos absolutos |

Las variantes de 2B, 4B y 27B son de la misma familia y autor y comparten el esquema de entrenamiento SFT + ORPO + KL-RLVR; no se han aportado resultados cruzados detallados que permitan comparar directamente.

## Limitaciones y advertencias

- Solo se declaran ingles y chino como idiomas soportados; el castellano no aparece en la lista oficial.
- No se especifica la longitud de contexto soportada, lo que impide garantizar ventanas largas ni comportamiento en documentos extensos.
- La model card no detalla la arquitectura ni los datos de entrenamiento (tamano del corpus, composicion, uso de RLHF/DPO); el origen concreto de las metricas declaradas no puede verificarse.
- La metrica del 100 % de tool-use y del 72.22 % de Pass@1 no viene acompanada de la descripcion de la suite ni del procedimiento de evaluacion.
- Riesgo de alucinacion inherente a modelos de 9B en tareas de codigo y razonamiento; recomendable validacion en pipelines de produccion.
- Aunque la licencia es Apache 2.0, la model card incluye referencias a productos y servicios propietarios de IteraCompute (API, IteraBot) que no afectan a la licencia del modelo, pero deben revisarse antes de integrar.
- Las cuantizaciones Q6_K y Q8_0 pueden exceder la VRAM de GPUs de 8 GB; verificar el hardware de destino antes del despliegue.
- El modelo se clasifica como conversational pero tambien como oriented-to coding; en tareas generales fuera de codigo no hay evidencia publicada de rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IteraCompute/IteraCoder-9B-v3-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Modelo origen Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma API de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Releases de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline de agentes (4B adaptive): https://github.com/IteraCompute/iteracoder-4b-adaptive
- Agent Skills MCP: https://github.com/IteraCompute/agent-skills-mcp

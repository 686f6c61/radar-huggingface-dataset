# flybreeze/Ornith-1.5-9B

## Resumen

Ornith-1.5-9B es un modelo de lenguaje denso de 9.653 millones de parametros desarrollado por flybreeze (proyecto Ornith), distribuido en Hugging Face bajo licencia MIT. Se trata del miembro mas ligero de la familia Ornith-1.5, disenado para despliegue en una sola GPU y, segun la model card, con una variante cuantizada (Ornith-1.5-9B-Mobile) orientada a dispositivos moviles. El modelo se construye sobre Qwen3.5 y Gemma4, a los que anade preentrenamiento continuado, mid-training y post-training.

Su propuesta tecnica diferencial es un bucle de auto-mejora end-to-end: en lugar de depender de un conjunto fijo de tareas curadas por humanos y de arneses disenados a mano, Ornith-1.5 genera continuamente nuevas tareas de entrenamiento, descubre estrategias para resolverlas y mejora la politica mediante aprendizaje por refuerzo. Esta orientacion se refleja en sus resultados en tareas de agentes de codigo (Terminal-Bench, SWE-bench), donde supera a Qwen3.5-9B en todos los benchmarks publicados.

El modelo se publica en formato transformers/safetensors con pipeline text-generation y etiqueta de arquitectura qwen3_5, ademas de la capacidad image-text-to-text declarada en los tags del Hub. El repositorio ocupa 19,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag de arquitectura: qwen3_5) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se menciona una variante cuantizada Ornith-1.5-9B-Mobile) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Ornith-1.5-9B es un modelo denso de aproximadamente 9,65 mil millones de parametros, con arquitectura de tipo transformer identificada en el Hub mediante el tag qwen3_5. Parte de Ornith-1.0, que a su vez se desarrollo sobre Qwen3.5 y Gemma4 con preentrenamiento continuado adicional, mid-training y post-training.

La innovacion principal descrita en la model card es la extension del bucle de auto-mejora de Ornith-1.0: mientras que la version anterior optimizaba el andamiaje (scaffold) y los rollouts, Ornith-1.5 optimiza conjuntamente la generacion de tareas, la construccion del andamiaje y los rollouts de solucion. El modelo genera nuevas tareas de entrenamiento de forma continua, descubre estrategias efectivas para resolverlas y actualiza su politica mediante reinforcement learning. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad image-text-to-text declarada en los tags del Hub (procesamiento de imagen y texto).
- Razonamiento orientado a tareas de codigo y agentes: los benchmarks publicados se centran en Terminal-Bench y SWE-bench.
- Resolucion de tareas de ingenieria de software en repositorios reales (SWE-bench Verified, SWE-bench Pro, SWE-bench Multilingual).
- Operacion como agente en entornos de terminal, evaluado con los arneses Terminus-2 y Claude Code.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Agente de codigo en terminal: el modelo obtiene 46,2 en Terminal-Bench 2.1 con Terminus-2 y 47 con Claude Code, por lo que es adecuado para automatizar tareas de shell, gestion de ficheros y ejecucion de comandos en entornos controlados.
- Resolucion automatica de issues en repositorios: con 70,6 en SWE-bench Verified, puede integrarse en pipelines que reciben un issue y generan un parche candidato para revision humana.
- Refactorizacion y mantenimiento de codigo en produccion: su rendimiento en SWE-bench Pro (47,5) lo hace util para tareas de mayor complejidad que el simple arreglo de bugs, con validacion mediante tests en CI/CD.
- Agentes multi-paso con tool calling: el modelo esta disenado para operar dentro de arneses de agente (scaffolds) y puede encadenar llamadas a herramientas en flujos de varios pasos.
- Despliegue en una sola GPU: al ser un modelo denso de 9B, cabe en GPUs de consumo alto y en GPUs de datacenter, lo que permite servir asistentes de codigo internos sin infraestructura multi-GPU.
- Despliegue en movil o edge: la model card menciona la variante cuantizada Ornith-1.5-9B-Mobile para dispositivos moviles, orientada a asistentes locales con requisitos de privacidad.
- Procesamiento de imagen y texto: los tags indican capacidad image-text-to-text, util para tareas que combinan capturas de pantalla o diagramas con instrucciones textuales.

## Benchmarks y rendimiento

Resultados publicados en la model card (valores tal como aparecen):

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B | Qwen3.6-35B-A3B | Gemma-4-31B |
|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 | 52,5 | 42,1 |
| Terminal-Bench 2.1 (Claude Code) | 47 | 40,6 | 18,9 | 49,2 | - |
| SWE-bench Verified | 70,6 | 69,4 | 53,2 | 73,4 | 52 |
| SWE-bench Pro | 47,5 | 42,9 | 31,3 | 49,5 | 35,7 |
| SWE-bench Multilingual | No disponible (dato truncado en la informacion) | - | - | - | - |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 19-20 GB solo para pesos, mas memoria para KV cache y activaciones; el repositorio ocupa 19,3 GB.
- En cuantizacion de 8 bits: del orden de 10-11 GB de VRAM; en 4 bits: del orden de 6-7 GB (estimaciones basadas en el tamano de parametros, no confirmadas en la informacion).
- GPU recomendadas: A100, H100 o L40S para fp16; una RTX 4090 (24 GB) es suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 para fp16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible, aunque el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Terminal-Bench 2.1 (Terminus-2) | Licencia |
|---|---|---|---|---|---|
| Ornith-1.5-9B | 9,65B denso | No disponible | 70,6 | 46,2 | MIT |
| Ornith-1.0-9B | 9B denso | No disponible | 69,4 | 43,1 | No disponible |
| Qwen3.5-9B | 9B denso | No disponible | 53,2 | 21,3 | No disponible |
| Qwen3.6-35B-A3B | 35B MoE (3B activos) | No disponible | 73,4 | 52,5 | No disponible |
| Gemma-4-31B | 31B | No disponible | 52 | 42,1 | No disponible |

Ornith-1.5-9B supera a Qwen3.5-9B y Gemma-4-31B en los benchmarks de codigo publicados, y se acerca a Qwen3.6-35B-A3B pese a tener una fraccion de sus parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; como modelo de codigo y agentes, conviene validar los parches generados con tests antes de aplicarlos.
- Idiomas soportados: no disponibles; no hay garantia documentada de rendimiento multilingue fuera de lo que indique SWE-bench Multilingual (dato truncado).
- Longitud de contexto: no disponible, lo que impide planificar tareas de contexto largo sin verificacion previa.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; el enlace de licencia de la model card apunta a un repositorio distinto (ornith-ai/Ornith-1.5-9B), lo que conviene verificar.
- El modelo es muy reciente y con pocas descargas y likes en el Hub (0 descargas, 1 like en el momento de la consulta), por lo que la validacion comunitaria es limitada.
- Los benchmarks publicados son los del autor y se centran en tareas de codigo y agentes; no hay evaluaciones independientes de conocimiento general ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/flybreeze/Ornith-1.5-9B
- Blog del proyecto: https://ornith.ai/ornith_1_5.html
- Licencia (enlace de la model card): https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE

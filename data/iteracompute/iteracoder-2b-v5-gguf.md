# IteraCompute/IteraCoder-2B-v5-GGUF

## Resumen

IteraCoder-2B-v5-GGUF es la distribucion cuantizada en formato GGUF del modelo IteraCoder-2B-v5, un modelo de lenguaje de 1.942.653.248 parametros orientado a generacion de codigo y uso de herramientas (tool use), publicado por IteraCompute bajo licencia Apache 2.0. Esta version GGUF esta pensada para ejecucion local mediante Ollama, LM Studio o llama.cpp, e incluye tres niveles de cuantizacion (Q4_K_M, Q6_K y Q8_0) que permiten desplegar el modelo en equipos con GPU de 2 a 4 GB de VRAM o incluso en un portatil.

El modelo se presenta como un agente de codigo adaptativo y compacto, con un objetivo declarado de ejecutarse en una unica GPU de 2-4 GB. Segun la model card, alcanza un 50,60 % de Pass@1 y un 83,87 % en tareas de tool use, con una mejora de velocidad de 1,85x respecto a variantes anteriores. El modelo base es Qwen/Qwen3.5-2B y la version completa sin cuantizar es IteraCompute/IteraCoder-2B-v5.

Es relevante ahora porque combina un tamano muy reducido (menos de 2.000 millones de parametros) con capacidades de agente y uso de herramientas, lo que lo hace adecuado para entornos de desarrollo locales, automatizacion en el borde (edge) y pipelines donde no es viable ejecutar modelos de decenas de miles de millones de parametros. El soporte de cuantizaciones GGUF en tres niveles y la compatibilidad con ecosistemas habituales (Ollama, llama.cpp, LM Studio) facilita su adopcion inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); detalles internos exactos no disponibles |
| Parametros totales | 1.942.653.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (1261,7 MiB / 1,23 GiB), Q6_K (1531,9 MiB / 1,50 GiB), Q8_0 (1980,5 MiB / 1,93 GiB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 5,0 GB); modelo base original en formato no disponible |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen/Qwen3.5-2B, con 1.942.653.248 parametros totales. La model card no detalla la composicion interna de capas, atencion ni dimensiones ocultas, por lo que estos datos se consideran no disponibles. El modelo esta especializado en codigo y en uso de herramientas, segun indican las etiquetas (coding, tool-use).

El entrenamiento se describe en el ecosistema del autor como un pipeline de tres etapas: SFT (supervised fine-tuning), ORPO (optimizacion de preferencias) y KL-RLVR (refuerzo con verificacion de recompensa mediante divergencia KL). La model card menciona ademas optimizaciones de razonamiento con reduccion del uso de etiquetas think (por ejemplo, -55,6 % en la version 2B-v3 y -61,4 % en la 27B-v4), lo que se traduce en respuestas mas rapidas. Para esta variante 2B-v5 no se especifican el numero de tokens de entrenamiento, la composicion del corpus ni los detalles de la fase de preferencias; esos datos son no disponibles. El autor menciona un arnes de evaluacion determinista de 36 tareas y el uso de pruebas EvalPlus, BFCL y LiveCodeBench en su ecosistema general, aunque los resultados concretos de esta variante no se detallan.

## Capacidades

- Generacion de codigo en lenguajes habituales, orientada a tareas programaticas concretas.
- Uso de herramientas (tool use / function calling), con un 83,87 % declarado en la metrica de tool-use de la model card.
- Modo de razonamiento adaptativo con etiquetas think optimizadas para reducir la verbosidad y mejorar la latencia.
- Soporte de conversacion (pipeline text-generation, formato conversational).
- Capacidades multilingues limitadas a ingles y chino.
- Integracion en flujos de agentes y razonamiento multi-paso, segun las etiquetas de tool-use y las referencias del ecosistema del autor.
- Generacion de texto general en contexto de chat y asistencia tecnica.
- No se documentan capacidades de vision, audio ni multimodalidad para esta variante.

## Casos de uso

- Asistente de codigo local en portatil: el modelo puede ejecutarse mediante Ollama o llama.cpp con la cuantizacion Q4_K_M (1,23 GiB) en equipos sin GPU dedicada o con 2-4 GB de VRAM, permitiendo autocompletado, explicacion de codigo y generacion de fragmentos sin enviar codigo a servicios externos.
- Agente de automatizacion de herramientas en entornos locales: gracias a la metrica del 83,87 % en tool use, puede invocar funciones, ejecutar consultas a APIs internas y encadenar pasos en un pipeline de automatizacion de oficina o de desarrollo.
- Integracion en extensiones de editores de codigo (VS Code y similares): su tamano reducido permite mantenerlo cargado en memoria mientras el usuario trabaja, gestionando peticiones de refactorizacion, explicacion de funciones o generacion de pruebas unitarias.
- Pipeline de CI/CD para revision automatizada: el modelo puede analizar diffs y generar sugerencias o mensajes de commit en un paso previo a la integracion, siempre que las tareas se limiten a ventanas de contexto cortas, ya que la longitud de contexto no esta publicada.
- Chatbot de soporte tecnico para desarrolladores en ingles o chino: con el soporte de conversacion y una ventana de contexto no especificada, puede atender consultas frecuentes sobre APIs, comandos y fragmentos de codigo en un entorno controlado.
- Prototipado rapido de agentes en investigacion: un modelo de 2B con tool calling es util como banco de pruebas de bajo coste para evaluar estrategias de planificacion, antes de escalar a modelos mayores como IteraCoder-9B-v3 o IteraCoder-27B-v4.
- Despliegue en el borde (edge): en dispositivos con recursos limitados, la cuantizacion Q4_K_M de 1,23 GiB permite incorporar un asistente de codigo y automatizacion dentro de aplicaciones de escritorio o contenedores sin GPU.

## Benchmarks y rendimiento

Los datos publicados en la model card para esta variante son los siguientes:

| Metrica | Resultado | Contexto |
|---|---|---|
| Pass@1 | 50,60 % | Evaluacion de generacion de codigo (arnes no detallado en la model card de esta variante) |
| Tool-Use | 83,87 % | Evaluacion de uso de herramientas |
| Mejora de velocidad | 1,85x | Respecto a una variante anterior no especificada |

No se han publicado resultados detallados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor menciona el uso de arneses EvalPlus, BFCL y LiveCodeBench en el ecosistema general, pero no se aportan cifras concretas para IteraCoder-2B-v5.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: aproximadamente 1,23 GiB de pesos mas overhead de contexto y KV cache; en la practica, entre 2 y 3 GB de VRAM.
- VRAM estimada para Q6_K: 1,50 GiB de pesos; entre 2,5 y 3,5 GB de VRAM en total.
- VRAM estimada para Q8_0: 1,93 GiB de pesos; entre 3 y 4 GB de VRAM en total.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). El modelo cabe holgadamente en GPU de gama alta (A100, H100, L40S) pero no las aprovecha especialmente por su tamano.
- Cabe en GPU consumer: si, en GPU de 2-4 GB de VRAM y en portatiles; tambien en Mac con Apple Silicon de 8 GB o 16 GB de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-2B-v5-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf IteraCompute/IteraCoder-2B-v5-GGUF:Q4_K_M -cnv`), LM Studio y cualquier servidor compatible con GGUF.
- Latencia y throughput: no disponibles. La model card menciona una mejora de velocidad de 1,85x respecto a una variante anterior, pero sin cifras absolutas de tokens por segundo.
- Repositorio: 5,0 GB en total, incluyendo los tres ficheros GGUF y los activos del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v5-GGUF | 1,94 B | No disponible | 50,60 % Pass@1; 83,87 % tool use | Apache 2.0 | Hugging Face, Ollama, LM Studio, llama.cpp |
| IteraCoder-4B-v4 (eco. IteraCompute) | No disponible (4B nominal) | No disponible | 100 % tool-use en presupuesto ajustado; -40,2 % think | No disponible en la informacion | Hugging Face (GGUF 2,62 GiB) |
| IteraCoder-2B-v3 (eco. IteraCompute) | No disponible (2B nominal) | No disponible | 86,1 % closure; -55,6 % think | No disponible en la informacion | Hugging Face (GGUF 1,23 GiB) |
| Qwen/Qwen3.5-2B (modelo base) | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |

La comparativa con modelos externos al ecosistema IteraCompute (por ejemplo, Qwen2.5-Coder-1.5B, Llama-3.2-1B o Gemma-2-2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino de forma declarada; el rendimiento en otros idiomas, incluido el espanol, no esta documentado y probablemente sea limitado.
- No se ha publicado la longitud de contexto; esto supone un riesgo para tareas de agente con historiales largos o repositorios extensos, donde puede perder informacion previa.
- Es un modelo de 2B parametros, por lo que su capacidad de razonamiento complejo, matematica avanzada y generacion de codigo en dominios muy especializados es inferior a la de modelos de mayor tamano.
- Riesgo de alucinacion en APIs, librerias y funciones inexistentes; es recomendable validar el codigo generado y las llamadas a herramientas antes de ejecutarlas en produccion.
- Los datos de entrenamiento y la composicion del corpus no se detallan, por lo que no se pueden evaluar sesgos especificos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener condiciones propias; se recomienda revisar la licencia del modelo base antes de distribuirlo en productos comerciales.
- Las cifras de Pass@1 y tool use provienen de evaluaciones del autor y no se especifica el arnes completo para esta variante concreta.
- El repositorio se creo el 30 de diciembre de 2026 y tiene 0 descargas y 1 like en el momento de la ficha, lo que indica que es una publicacion muy reciente y sin validacion independiente.
- Las cuantizaciones Q4_K_M pueden introducir perdidas de precision en tareas de tool calling, donde la exactitud de los parametros generados es critica.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v5-GGUF
- Modelo base sin cuantizar: https://huggingface.co/IteraCompute/IteraCoder-2B-v5
- Modelo Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma y API de IteraCompute: https://iteracompute.com/
- Documentacion de la API: https://iteracompute.com/docs.html
- Catalogo de modelos: https://iteracompute.com/models/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Coleccion IteraCoder Adaptive Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion de cuantizaciones FP4 y FP8: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Repositorio del pipeline IteraCoder 4B adaptive: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de agent skills MCP: https://github.com/IteraCompute/agent-skills-mcp
- Repositorio del cuantizador qwen4-35b-a3b-quant: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases

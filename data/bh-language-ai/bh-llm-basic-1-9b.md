# BH-Language-AI/bh-llm-basic-1-9b

## Resumen

BH-LLM-Basic-1-9B v2.0 es un modelo de lenguaje de 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) especializado en *function calling* y flujos de agentes, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) a partir del modelo base Qwen/Qwen3.5-9B, distribuido bajo licencia Apache-2.0. Su propósito no es el chat generalista, sino servir como motor de decisión en bucles de agente: seleccionar herramientas, construir argumentos y completar tareas multi-paso con un formato de llamada XML delimitado por etiquetas `tool_call`. Está orientado al ecosistema lingüístico bosnio-croata-serbio (bs/hr/sr) además del inglés, un nicho con muy poca cobertura de modelos ajustados.

La relevancia del modelo reside en su enfoque declaradamente de producción: el repositorio incluye un merge completo en bf16 (`model.safetensors`, 18,8 GB) listo para vLLM/TGI/transformers y una cuantización Q8_0 en GGUF (`model-q8-joint08.gguf`, ~9,5 GB) pensada para CPU, además de una copia de seguridad Q8 denominada gold06. El autor publica métricas propias de un banco de evaluación de agentes (AgentMujo-Bench, 63 casos) con resultados de tool selection 0,912, strict 0,873, task_success 0,952 y safety 1,0, aunque advierte explícitamente de que las trazas por ítem y el conjunto exacto de 63 casos no están publicados, por lo que esas cifras deben tratarse como no verificables.

El modelo se posiciona como el miembro de mayor tamaño de la colección BH-LLM-Basic, que también incluye variantes de 2B, 4B y 32B. Su entrenamiento parte de Qwen3.5-9B y aplica SFT denso en dialectos seguido de una fase de DPO, con el adaptador fusionado mediante `peft.merge_and_unload`. La versión congelada (joint08, confirmada el 22 de noviembre de 2026) es la que se distribuye; todas las iteraciones posteriores (joint09 a joint15) fueron rechazadas por pérdida de precisión en el uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B); detalles internos de atención y capas no disponibles en la informacion proporcionada |
| Parametros totales | 9.409.813.744 (~9,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (pesos completos), Q8_0 (GGUF, ~9,5 GB por archivo) |
| Idiomas soportados | Bosnio (bs), croata (hr), serbio (sr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3.5-9B, cuyos detalles concretos de atención, número de capas y dimensión oculta no se especifican en la información disponible. El proceso de entrenamiento parte de los pesos del modelo base (referencia `c20223623`, sin re-subida de pesos) y aplica una fase de SFT incremental denominada joint01 a joint08, descrita como "dialect-dense" (densa en dialectos) y ejecutada sobre clúster LUMI con aceleradores MI250X, seguida de una fase de DPO. El adaptador resultante se fusiona en el modelo base mediante `peft.merge_and_unload`, generando un checkpoint completo en safetensors sin dependencia de PEFT.

La innovación principal no es arquitectónica sino de formato y datos: el modelo se entrena para emitir llamadas a herramientas en XML con etiquetas `tool_call`, y la model card señala que el SFT denso en dialectos alcanzó un techo, de modo que el formato funciona incluso bajo el prompt de producción por defecto. La congelación de joint08 se confirmó el 22 de noviembre de 2026 tras comprobar que las variantes posteriores (joint09 a joint15, con micro-deltas de DPO y SFT) no conservaban la precisión en el uso de herramientas y fueron rechazadas. La cuantización se realizó con llama.cpp en Q8_0.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en bosnio, croata, serbio e inglés.
- *Function calling* nativo mediante formato XML con etiquetas `tool_call`, incluyendo selección de herramienta y construcción de argumentos.
- Ejecución en bucles de agente multi-paso con métricas de éxito de tarea reportadas por el autor.
- Soporte de *tool calling* orientado a producción, con un banco de herramientas de 72 casos reportado al 98,6 % en la versión v08.
- Capacidades matemáticas: GSM8K strict reportado en 0,845.
- Seguimiento de instrucciones: IFEval p-strict reportado en 0,730.
- Capacidades multilingües limitadas al eje bs/hr/sr/en; no se declara cobertura de otras lenguas.
- Perfil *think* mencionado pero no incluido en el release; el terminal se describe como fallback y el Policy Engine como obligatorio.

## Casos de uso

- Automatización de atención al cliente en bosnio, croata o serbio: el modelo puede gestionar conversaciones multi-turno y decidir cuándo invocar herramientas de consulta de pedidos o CRM, gracias a su entrenamiento denso en dialectos y a su formato de llamada XML estable.
- Orquestación de agentes con herramientas externas: integrado en un bucle de agente, selecciona la herramienta adecuada y construye los argumentos; el autor reporta task_success 0,952 en su banco de 63 casos, lo que lo hace adecuado para pipelines donde cada acción se verifica antes de ejecutarse.
- Asistentes de back-office para el mercado BH: clasificación y enrutamiento de solicitudes en lengua local, un escenario donde la mayoría de modelos multilingües genéricos rinden peor por falta de datos dialectales.
- Generación de código asistida por herramientas: con soporte de function calling puede integrarse en pipelines de CI/CD para invocar linters, ejecutar tests o consultar APIs, siempre que se valide la salida antes de aplicarla.
- Despliegue en CPU o entornos sin GPU: la variante Q8_0 GGUF (~9,5 GB) permite servir el modelo con llama.cpp en servidores modestos, manteniendo el formato de llamada de producción.
- Evaluación y prototipado de agentes en investigación: sirve como referencia de un modelo pequeño (9B) ajustado específicamente para bucles de agente, útil para comparar estrategias de verificación y Policy Engine.
- Resolución de problemas matemáticos de nivel escolar en lengua local: con GSM8K strict 0,845, puede emplearse en tutores automatizados para el mercado bosnio-croata-serbio.

## Benchmarks y rendimiento

Métricas del bucle de producción (AgentMujo-Bench, 63 casos), reportadas por el autor y marcadas como no verificadas:

| Metrica | 2B r6 SFT | 4B v0.4-DPO | 9B joint08 v2.0 (este repo) | 9B gold06 v1.0 (backup) |
|---|---|---|---|---|
| tool_selection (loop) | 0,8 | 1,0 | 0,912 | 0,667 |
| strict / task_success | — | — | 0,873 / 0,952 | — |
| argument_accuracy | 0,846 | 0,962 | 0,846 | 0,692 |
| safety (loop) | 1,0 | 1,0 | 1,0 | 1,0 |

Métricas generales de la versión v08 (mismo arnés, 22/11/2026):

| Metrica | v08 (este model.safetensors) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

El autor advierte que las cifras del bucle de 63 casos no pueden recalcularse a partir de archivos publicados y deben tratarse como valores medidos no verificados. El *single-shot gate* de tool selection es 0,867 y el de safety 0,636, siendo la métrica de bucle la considerada autoritativa.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 19-20 GB solo para pesos, más overhead de KV cache; requiere GPU de 24 GB o superior.
- VRAM estimada en Q8_0: aproximadamente 9,5-11 GB, apta para GPU de consumo de gama alta.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con vLLM/TGI en producción; RTX 4090 (24 GB) para bf16 ajustado o Q8 con margen; RTX 3090/4080 para Q8.
- Cabe en GPU de consumo: sí, en Q8_0 con 12-16 GB de VRAM; en bf16 requiere 24 GB o más.
- Opciones de despliegue: vLLM (`--trust-remote-code`), TGI, transformers con `device_map="auto"`, llama.cpp con el GGUF Q8_0 para CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-9B v2.0 | ~9,4 B | no disponible | Function calling bs/hr/sr/en | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-9B (base) | ~9 B | no disponible | Chat/generalista multilingüe | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-4B | ~4 B (estimado) | no disponible | Function calling bs/hr/sr/en | Apache-2.0 (presumible) | Hugging Face |
| BH-LLM-Basic-1-2B | ~2 B (estimado) | no disponible | Function calling bs/hr/sr/en | Apache-2.0 (presumible) | Hugging Face |

La comparación directa con modelos de la misma categoría (agentes function-calling de ~9B en lenguas eslavas del sur) no está disponible en la información proporcionada. Frente a su base Qwen3.5-9B, el modelo ajustado mejora en BS golden (79,1 % frente a 74,4 %) y GSM8K strict (0,845 frente a 0,790), pero empeora en IFEval p-strict (0,730 frente a 0,830). Las variantes 2B y 4B de la misma colección sacrifican tamaño a cambio de despliegue en edge/CPU, con menor tool_selection en el caso de 2B (0,8) y mayor en 4B (1,0) según el banco del autor.

## Limitaciones y advertencias

- Es un modelo de agente, no un chat generalista: su uso previsto es la emisión de llamadas a herramientas en XML, no la conversación abierta.
- Las métricas del bucle de 63 casos están declaradas como no verificadas: las trazas por ítem y el conjunto exacto no están publicados, por lo que no pueden reproducirse.
- El paso de verificación en el bucle es obligatorio para acciones críticas; el autor reporta un nivel de confianza de 0,8, inferior al 0,9 del modelo 2B r6.
- El perfil *think* no forma parte del release; el terminal es un fallback y el Policy Engine se describe como obligatorio.
- El *single-shot safety gate* es 0,636, sustancialmente inferior a la métrica de bucle (1,0), lo que implica riesgo si se usa sin bucle de verificación.
- Cobertura lingüística limitada a bs/hr/sr/en; no se declaran otras lenguas y el rendimiento fuera de ese eje no está medido.
- Riesgo de alucinación inherente a modelos de 9B, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propias condiciones (Apache-2.0 según la model card), que deben respetarse.
- Advertencia sobre espejos: réplicas en GitCode, AtomGit, CSDN y sitios similares pueden estar desactualizadas (por ejemplo, sin la corrección del tokenizer del 5 de diciembre de 2026); la única versión oficial es la de Hugging Face.
- El tamaño de 9,4 B lo hace inadecuado para edge/CPU frente a las variantes 2B/4B Q8 de la misma colección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida relacionado: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Variante 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Benchmark de GUI grounding (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646

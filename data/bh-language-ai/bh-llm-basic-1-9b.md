# BH-Language-AI/bh-llm-basic-1-9b

## Resumen

BH-LLM-Basic-1-9B v2.0 es un modelo de lenguaje de 9.409.813.744 parámetros desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) como un ajuste fino del modelo base Qwen/Qwen3.5-9B, distribuido bajo licencia Apache-2.0. No es un modelo de chat generalista: está diseñado específicamente como modelo de agentes y function calling para bosnio, croata, serbio e inglés, con un formato de llamada a herramientas basado en XML con etiquetas tool_call.

El modelo se publica como una fusión completa en bf16 (model.safetensors, 18,8 GB) del adaptador joint08 sobre el modelo base, junto con una cuantización Q8_0 en formato GGUF (model-q8-joint08.gguf, ~9,5 GB por fichero) que constituye el valor por defecto de producción para CPU, más una copia de seguridad Q8 gold06. El repositorio ocupa 37,9 GB en total.

Su relevancia radica en que cubre un nicho poco atendido: la ejecución fiable de agentes con tool calling en lenguas eslavas del sur (bosnio, croata, serbio), un terreno donde los modelos multilingües generalistas rinden de forma irregular. El autor reporta métricas de bucle de agente (tool_selection 0,912, task_success 0,952, safety 1,0) sobre un conjunto de 63 casos, así como resultados en benchmarks generales (BS golden 79,1 %, EN golden 96,7 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-9B; tag qwen3_5) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (safetensors completo), Q8_0 (GGUF, ~9,5 GB por fichero) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revisión c20223623, Apache-2.0), un transformer decoder-only de 9,4 mil millones de parámetros cuyos pesos no se re-suben al repositorio, sino que se referencian como base_model. Sobre él se aplicó un ajuste supervisado (SFT) en secuencia joint01→08 con datos densos en dialectos, ejecutado en clúster LUMI con GPUs MI250X, seguido de una fase de DPO. El adaptador resultante se fusionó en el modelo base mediante peft.merge_and_unload, generando el safetensors completo sin PEFT.

La innovación principal no es arquitectónica sino de formato y de proceso: el modelo emite llamadas a herramientas en XML con etiquetas tool_call, y el autor documenta que el SFT denso en dialecto alcanzó un techo, de modo que el formato funciona incluso con el prompt de producción por defecto. La congelación del adaptador joint08 se confirmó el 22 de noviembre de 2026; todos los entrenamientos posteriores (joint09 a joint15, con micro-deltas de DPO y SFT) fueron rechazados por no mantener la precisión en tool calling. La cuantización se realizó con llama.cpp en Q8_0.

## Capacidades

- Generación de texto y conversación multi-turno en bosnio, croata, serbio e inglés.
- Function calling y tool calling con formato XML de etiquetas tool_call, orientado a producción.
- Ejecución de agentes con razonamiento multi-paso dentro de un bucle de agente (loop), con verificación de acciones.
- Selección de herramientas y generación de argumentos (argument_accuracy reportada de 0,846 en el bucle de 63 casos).
- Métricas de seguridad reportadas de 1,0 en el bucle de agente.
- Razonamiento matemático básico (GSM8K strict 0,845) y seguimiento de instrucciones (IFEval p-strict 0,730).
- No incluye perfil de razonamiento extendido (el autor indica que el perfil think no forma parte del release).
- No se documentan capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Automatización de atención al cliente en bosnio, croata y serbio: el modelo gestiona conversaciones multi-turno y puede invocar herramientas internas (consulta de pedidos, estado de cuenta) mediante llamadas XML estructuradas, con el bucle de verificación como paso obligatorio antes de acciones críticas.
- Orquestación de agentes empresariales en la región BH: integración en pipelines donde el modelo selecciona la herramienta adecuada entre un catálogo y genera los argumentos, aprovechando la métrica de tool_selection reportada de 0,912.
- Asistentes de back-office con acceso a APIs: el soporte de function calling permite conectar el modelo a sistemas de ERP o CRM y ejecutar operaciones de lectura y escritura con validación intermedia.
- Despliegue en CPU con presupuesto de memoria ajustado: la versión Q8_0 GGUF (~9,5 GB) permite servir el modelo en servidores sin GPU, usando llama.cpp u Ollama, con el adaptador congelado como configuración de producción.
- Servicio de inferencia con vLLM o TGI: la versión bf16 completa (18,8 GB) se puede desplegar con --trust-remote-code en vLLM para obtener mayor throughput en GPU, adecuada para cargas concurrentes de agentes.
- Evaluación y sustitución de modelos multilingües generalistas: para equipos que ya usan Qwen3.5-9B, este ajuste ofrece un comportamiento más fiable en tool calling para las lenguas eslavas del sur sin cambiar de arquitectura ni de licencia.
- Prototipado de agentes con computer-use: el ecosistema del autor publica un benchmark de GUI-grounding (ScreenSpot-Pro, 85,71 %) que puede servir de referencia para líneas de agentes que interactúan con interfaces.

## Benchmarks y rendimiento

Métricas del bucle de agente de producción (63 casos), reportadas por el autor:

| Métrica | 2B r6 SFT | 4B v0.4-DPO | 9B joint08 v2.0 (este repo) | 9B gold06 v1.0 (respaldo) |
|---|---|---|---|---|
| tool_selection (loop) | 0,8 | 1,0 | 0,912 | 0,667 |
| strict / task_success | — | — | 0,873 / 0,952 | — |
| argument_accuracy | 0,846 | 0,962 | 0,846 | 0,692 |
| safety (loop) | 1,0 | 1,0 | 1,0 | 1,0 |

Métricas generales de la versión completa v08 (mismo arnés, 22/11/2026):

| Métrica | v08 (este model.safetensors) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

Datos adicionales reportados: puerta single-shot tool 0,867; safety single-shot 0,636 (el autor considera autoritativa la métrica de bucle). Benchmark de GUI-grounding del ecosistema del autor: ScreenSpot-Pro 1.355/1.581 = 85,71 %.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 18,8 GB solo para pesos, más overhead de KV cache; se recomienda GPU con 24 GB o más.
- VRAM para inferencia en Q8_0: aproximadamente 9,5 GB de pesos; cabe en GPUs consumer de 12-16 GB y puede ejecutarse en CPU.
- GPUs recomendadas: A100 40/80 GB o H100 para bf16 con concurrencia; RTX 4090 (24 GB) para bf16 en una sola tarjeta; RTX 3090/4080 o inferiores para Q8_0.
- Despliegue en GPU: vLLM (--model BH-Language-AI/bh-llm-basic-1-9b --trust-remote-code) y TGI para el safetensors bf16.
- Despliegue en CPU: llama.cpp con model-q8-joint08.gguf; también compatible con Ollama si se empaqueta el GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-9B v2.0 | 9,41 B | no disponible | Agentes y tool calling bs/hr/sr/en | Apache-2.0 | Hugging Face (bf16 + GGUF Q8) |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Modelo generalista multilingüe | Apache-2.0 | Hugging Face |
| bh-llm-basic-1-4b | no disponible | no disponible | Agentes, variante menor de la colección | Apache-2.0 (según colección) | Hugging Face |
| bh-llm-basic-1-2b | no disponible | no disponible | Agentes para edge/CPU | Apache-2.0 (según colección) | Hugging Face |

En tool_selection de bucle, el 4B v0.4-DPO reporta 1,0 frente al 0,912 del 9B joint08, aunque este último mantiene mejor task_success y safety en el conjunto de 63 casos. El modelo base Qwen3.5-9B obtiene 97,2 % en tool bench (72) frente al 98,6 % del ajuste, y 74,4 % en BS golden frente al 79,1 %.

## Limitaciones y advertencias

- Es un modelo de agentes con formato XML de etiquetas tool_call, no un modelo de chat general; su uso fuera de ese patrón puede degradar la calidad.
- El autor indica confianza (conf) de 0,8, inferior a la del 2B r6 (0,9); el paso de verificación en el bucle es obligatorio para acciones críticas.
- El perfil de razonamiento extendido (perfil think) no forma parte del release; el terminal es un fallback y el Policy Engine se declara obligatorio.
- La seguridad single-shot reportada es 0,636; solo la métrica de bucle alcanza 1,0, lo que exige diseñar la integración en torno al bucle y no a llamadas aisladas.
- IFEval p-strict (0,730) es inferior al modelo base (0,830) y a v06 (0,795), lo que sugiere cierta pérdida en seguimiento estricto de instrucciones.
- GSM8K strict (0,845) es inferior a v06 (0,925), aunque superior al base (0,790).
- Cobertura lingüística limitada a bs/hr/sr/en; no se documentan otros idiomas.
- Es el modelo más grande de la colección; para edge o CPU el autor recomienda las variantes 2B/4B en Q8.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B impone sus propios términos que deben respetarse.
- No se dispone de datos sobre longitud de contexto, sesgos específicos ni tasas de alucinación medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de entrenamiento y resultados: https://github.com/BH-Language-AI/agentmujo-training
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Variante 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Modelo de partida citado: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Benchmark GUI-grounding (ScreenSpot-Pro): DOI 10.5281/zenodo.24732632, repositorio https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): DOI 10.5281/zenodo.24732646
- Contacto del autor: xnetba@gmail.com

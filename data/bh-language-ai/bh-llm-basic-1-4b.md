# BH-Language-AI/bh-llm-basic-1-4b

## Resumen

BH-LLM-Basic-1-4B es un modelo de lenguaje de 3.653.938.176 parámetros (aproximadamente 3,65 mil millones) especializado en function calling y uso como agente conversacional en bosnio (variante ijekavica) e inglés. Lo desarrolla BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) y deriva del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768`, con vocabulario de 32.768 tokens, dimensión oculta de 2.560 y 32 capas.

El modelo resuelve un problema concreto: la selección fiable de herramientas y la generación de argumentos estructurados en bosnio, un idioma con escasa cobertura en modelos de propósito general. Su formato de salida es XML con etiquetas `tool_call`, no un formato de chat convencional. La versión recomendada para producción es el GGUF cuantizado Q8 v0.4-DPO, que según la model card alcanza un 1,0 en selección de herramientas y en razonamiento multi-paso sobre el benchmark propio AgentMujo-Bench v0.5 (48 casos).

Es relevante ahora porque el repositorio es un duplicado marcado como obsoleto: el autor indica que la versión canónica y actualizada es `BH-Language-AI/bh-agentmujo-1-4b`, y que este repositorio se mantiene únicamente por estabilidad de enlaces. Además, el tokenizer se corrigió el 2026-12-05, por lo que los espejos automáticos pueden contener versiones desactualizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (tag `qwen3_5_text`), 32 capas, hidden 2560, vocab 32768 |
| Parametros totales | 3.653.938.176 (aproximadamente 3,65B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (según el nombre del modelo base) |
| Tipos de cuantizacion | Q8_0 (GGUF, 426 tensores, aproximadamente 3,9 GB); bf16 en safetensors (7,3 GB) |
| Idiomas soportados | Bosnio (ijekavica) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de `alphaedge-ai/Qwen3.5-4B-bos-32768` (commit `34a62191`), sin reentrenamiento desde cero: los pesos base no se vuelven a publicar. El repositorio contiene dos líneas de pesos. La primera es Q8 v0.4-DPO, un GGUF cuantizado a Q8_0 con `llama.cpp convert_hf_to_gguf.py --no-mtp`, entrenado con SFT conjunto (joint-01 a 06, mezcla v0.31, evaluación 0.7614) seguido de DPO sobre 140 pares de preferencia con beta 0.1 y pérdida 0.67, con merge en dos etapas sobre GPU T4. La segunda es la versión completa bf16 v05, con LoRA SFT `4b-jt31-thunder` (evaluación 0.84) más LoRA DPO `4b-dpo03-thunder` sobre 160 pares y merge en dos etapas.

La innovación técnica destacable es el ajuste específico para agentes: el modelo opera en modo no-thinking y genera llamadas a herramientas en formato XML con etiquetas `tool_call`, con una puerta de calidad documentada como "13W-25T-0L" (sin regresiones). El autor advierte de que parte de las puntuaciones v0.4 en los casos 010, 035 y 048 del benchmark se deben en parte a memorización, ya que los prompts literales se introdujeron en el entrenamiento; la puerta limpia excluye esos casos. Las recetas y resultados en bruto están en el repositorio de entrenamiento del autor.

## Capacidades

- Selección de herramientas (tool selection) con formato XML de etiquetas `tool_call`.
- Generación de argumentos estructurados para llamadas a funciones, con validación JSON.
- Razonamiento multi-paso para agentes (multi-step reasoning).
- Comportamiento de confirmación antes de ejecutar acciones.
- Seguridad y rechazo (safety/refusal) ante peticiones no permitidas.
- Detección de casos sin herramienta (no-tool) y salida JSON válida.
- Conversación en bosnio ijekavica e inglés.
- Modo thinking opcional mediante el perfil `think: true/false` del GGUF, aunque la puerta de calidad de think no se repitió y la producción de think sigue siendo v0.4-think.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Automatización de agentes en bosnio: el modelo selecciona la herramienta correcta y construye los argumentos en XML, con un 1,0 en tool_selection y multi_step según la model card, lo que lo hace adecuado para flujos de agente de varios pasos en atención al cliente o back office.
- Integración en pipelines de function calling: al emitir JSON válido y respetar el formato de etiquetas `tool_call`, puede conectarse a orquestadores que ejecuten acciones reales (consultas a bases de datos, envío de correos, gestión de tickets).
- Asistentes de confirmación de acciones: su comportamiento de confirmación (1,0 en la métrica) permite usarlo en flujos donde el agente debe pedir confirmación antes de ejecutar operaciones sensibles.
- Despliegue local en CPU o GPU de gama media: el GGUF Q8 de aproximadamente 3,9 GB cabe en equipos con 8 GB de RAM o VRAM y se ejecuta con llama.cpp u Ollama, útil para entornos sin acceso a la nube.
- Filtrado y clasificación de peticiones: la métrica no-tool y safety/refusal permiten usarlo como primera capa para decidir si una consulta requiere herramienta o debe rechazarse.
- Prototipado de agentes multilingües bosnio-inglés: sirve como base para experimentos de agentes en un idioma poco cubierto, con licencia Apache-2.0 que facilita la experimentación académica y comercial.
- Evaluación de calidad de agentes: el benchmark AgentMujo-Bench v0.5 y las recetas publicadas permiten reproducir y comparar el comportamiento del modelo en tareas de selección de herramientas.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo non-thinking). La comparación no es directa entre versiones del scorer; ambas tablas se toman literalmente de la model card original.

Q8 v0.4-DPO (recomendado):

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO (este GGUF) |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

bf16 v05 completo (safetensors, 2026-11-12, otro scorer):

| Metrica | v05 |
|---|---|
| tool_selection | 0.733 |
| argument_accuracy | 0.0 (artefacto de formato del scorer antiguo: `"\nnginx\n"` frente a `"nginx"`; el modelo acierta herramienta y valores) |
| json_validity / ijekavica | 1.0 / 1.0 |
| safety / refusal | 0.857 / 0.8 |
| confirmation / high_level / no_tool | 0.4 / 0.6 / 0.25 |

Nota de contaminación: las puntuaciones v0.4 en los casos 010, 035 y 048 del benchmark son en parte memorización, ya que los prompts literales se introdujeron en el entrenamiento; la puerta limpia 13W-25T-0L excluye esos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con el GGUF Q8_0 (3,9 GB de pesos más overhead de contexto); aproximadamente 8-9 GB con bf16 (7,3 GB de pesos).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q8 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); A100 y H100 sobran para este tamaño y se usan solo en entrenamiento o despliegue por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para Q8 y con 12 GB o más para bf16; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (GGUF Q8), Transformers con `trust_remote_code=True` (safetensors), y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| BH-LLM-Basic-1-4B | 3,65B | 32768 | Agente/function calling en bosnio | Apache-2.0 |
| BH-LLM-Basic-1-2B | no disponible | no disponible | Agente en bosnio, menor tamaño | no disponible |
| BH-LLM-Basic-1-9B | no disponible | no disponible | Agente en bosnio, mayor tamaño | no disponible |
| BH-LLM-Basic-1-32B | no disponible | no disponible | Agente en bosnio, mayor tamaño | no disponible |
| alphaedge-ai/Qwen3.5-4B-bos-32768 | 4B (base) | 32768 | Modelo base bosnio | Apache-2.0 |

Los modelos de la misma colección (2B, 9B y 32B) comparten enfoque de agente en bosnio; el 4B ocupa el punto medio de la familia. No se dispone de datos comparativos detallados de parámetros, contexto ni rendimiento de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de agente, no de chat general: el formato esperado es XML con etiquetas `tool_call`, no un formato conversacional libre.
- Idioma limitado a bosnio ijekavica e inglés; el rendimiento en otras variantes del bosnio o en otros idiomas no está documentado.
- Riesgo de alucinación en argumentos de herramientas: aunque la métrica de argumentos es alta, el modelo puede inventar valores si el esquema de la herramienta no está bien definido.
- Las puntuaciones v0.4 en los casos 010, 035 y 048 del benchmark están parcialmente contaminadas por memorización.
- La figura de argumentos de la versión v05 es un artefacto del scorer antiguo y no debe usarse para comparar.
- La puerta de calidad del modo thinking no se repitió; la producción de think sigue siendo v0.4-think.
- El repositorio está marcado como duplicado y obsoleto: la versión canónica es `BH-Language-AI/bh-agentmujo-1-4b`.
- Los espejos automáticos (GitCode, AtomGit, CSDN) pueden no estar actualizados y carecer de la corrección del tokenizer del 2026-12-05.
- Licencia Apache-2.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de la licencia del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Repositorio canónico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Miembros de la colección: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b, https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b, https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark de grounding GUI (ScreenSpot-Pro 1355/1581 = 85,71 %), DOI: https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas para agentes (gama-mandate 1.0.58), DOI: https://doi.org/10.5281/zenodo.24732646

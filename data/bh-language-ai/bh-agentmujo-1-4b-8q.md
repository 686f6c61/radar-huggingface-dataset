# BH-Language-AI/bh-agentmujo-1-4b-8q

## Resumen

BH-AgentMujo-1-4B-8Q es la distribucion cuantizada en Q8 (GGUF) del modelo de agentes bosnio BH-AgentMujo-1-4B, publicado por BH-Language-AI (equipo GAMA / Kolektiv d.o.o.). Parte del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768` (Apache-2.0, hidden 2560, 32 capas, vocabulario de 32768) y se afina en dos etapas: SFT conjunto (joint-01 a joint-06) seguido de DPO-01. Su proposito es emitir llamadas a herramientas legibles por maquina en bosnio (`bs`) para ejecutarse a traves del AgentMujo Policy Engine, que decide entre `allow`, `confirmation_required` y `deny`.

El modelo esta pensado para despliegue sin pila Python, directamente sobre Ollama o llama.cpp, con ficheros GGUF Q8_0 de unos 3,9 GB cada uno. El repositorio incluye varias builds (v0.1 a v0.5), siendo `model-q8-4b-dpo01.gguf` la version v0.4 en produccion segun la model card. Es relevante porque cubre un nicho poco atendido (agentes en bosnio) y porque la tarjeta documenta explicitamente un fallo metodologico previo (contaminacion de prompts de benchmark en el entrenamiento) y su retirada, algo poco frecuente en fichas de modelos.

El repositorio tiene 5469 descargas y 0 likes, con un tamano total de 23,3 GB (suma de todas las builds GGUF archivadas). La model card advierte de que este repo es un repack de cuantizacion y que la version canonica es `BH-Language-AI/bh-agentmujo-1-4b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-bos-32768; hidden 2560, 32 capas, 426 tensores) |
| Parametros totales | 4B (clase 4B segun la model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base incluye "32768" en su nombre, pero la model card no lo confirma como contexto operativo) |
| Tipos de cuantizacion | GGUF Q8_0 (unos 3,9 GB por fichero) |
| Idiomas soportados | Bosnio (`bs`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py --no-mtp`) |

## Arquitectura y entrenamiento

Arquitectura transformer densa heredada de `alphaedge-ai/Qwen3.5-4B-bos-32768` en el commit `34a62191`, con dimension oculta de 2560, 32 capas (`qwen35.block_count=32`) y vocabulario de 32768 tokens. No se trata de un modelo MoE ni hibrido: la model card no menciona atencion lineal, decodificacion especulativa ni mecanismos SSM.

El entrenamiento se divide en dos fases. Primero, SFT conjunto (joint-01 a joint-06) con mezcla v0.31 y evaluacion de 0,7614. Despues, DPO-01 con perdida de entrenamiento de 0,67 en 9 pasos sobre una GPU T4, seguido de una fusion en dos etapas. La cuantizacion se realiza con llama.cpp en Q8_0 sin MTP. El framework de entrenamiento es `agentmujo-training`, publicado en GitHub. La model card indica que una version anterior (S41) introdujo literalmente los prompts del benchmark en los datos de entrenamiento, por lo que los resultados obtenidos sobre esos prompts eran memorizacion y no generalizacion; esa afirmacion se retira explicitamente en la ficha actual.

## Capacidades

- Generacion de texto conversacional en bosnio (`bs`), con plantilla de chat aplicable mediante `apply_chat_template`.
- Seleccion de herramientas (tool selection) y generacion de argumentos en formato JSON legible por maquina.
- Comportamiento de confirmacion: el modelo puede solicitar confirmacion antes de proponer acciones sensibles.
- Razonamiento multi-paso dentro de un flujo de agente (metrica `multi_step` de 1.0 en el gate de evaluacion).
- Capacidades de seguridad y rechazo (`safety / refusal / json / notool` con 1.0 en el gate).
- Integracion con el AgentMujo Policy Engine como unica via de ejecucion de herramientas propuestas.
- No se documentan capacidades de vision, audio, modo thinking activo ni function calling fuera del esquema del Policy Engine.

## Casos de uso

- Automatizacion de operaciones en Linux en bosnio: el modelo recibe una peticion en lenguaje natural (por ejemplo, comprobar el estado de un servicio nginx) y devuelve una llamada a herramienta estructurada que el Policy Engine valida antes de ejecutar en el sistema.
- Gestion de inventario y consultas de stock: la tarjeta muestra el ejemplo de consultar la disponibilidad y el precio de un articulo (`XHD211`), un caso tipico de integracion con bases de datos mediante tool calling.
- Asistentes de atencion al cliente en bosnio: el modelo mantiene conversaciones conversacionales con salida JSON controlada, adecuado porque su licencia Apache-2.0 permite uso comercial sin restricciones.
- Flujos de agente con confirmacion humana: la metrica `confirmation_behavior` de 1.0 lo hace util en escenarios donde ciertas acciones requieren aprobacion explicita antes de ejecutarse.
- Despliegue embebido en entornos sin Python: al distribuirse como GGUF Q8_0 de unos 3,9 GB, puede cargarse con Ollama o llama.cpp en maquinas modestas, lo que permite prototipar agentes locales en bosnio sin infraestructura de servidor.
- Evaluacion de politicas de seguridad en agentes: el esquema `allow / confirmation_required / deny` y la metrica de rechazo permiten usar el modelo como banco de pruebas para disenar reglas de politica antes de pasar a modelos mayores de la familia (2B, 9B).

## Benchmarks y rendimiento

Los datos provienen del gate limpio de la model card (sin los casos contaminados 010 y 035). El resultado global de la version 4B v0.4-DPO frente a 2B v0.5 es 13W-25T-0L (cero regresiones); frente a 4B v0.3 limpio, 0W-45T-0L.

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | no disponible | 1.0 | 1.0 |

La unica fallo restante es `bench-045`, atribuido en la model card a rigurosidad del evaluador y no al modelo. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,9 GB por fichero GGUF Q8_0, mas overhead de contexto; con 8 GB de VRAM es suficiente para ventanas moderadas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090); en servidor, A100 o H100 funcionan pero sobran para este tamano.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores.
- Opciones de despliegue: Ollama (`ollama create` con Modelfile), llama.cpp (`llama serve -hf`), y Transformers con `device_map="auto"` si se usa la version no cuantizada del repo hermano.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: el entrenamiento DPO se realizo en una T4, lo que indica que el modelo se desarrollo en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (gate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-4B-8Q (este) | 4B | no disponible | tool_selection 1.0, multi_step 1.0 | Apache-2.0 | GGUF Q8 en Hugging Face |
| bh-agentmujo-1-2b | 2B | no disponible | tool_selection 0.800, multi_step 0.833 | Apache-2.0 | Hugging Face |
| bh-agentmujo-1-4b (bf16) | 4B | no disponible | mismo gate que la version Q8 (argument_accuracy 0.962 medido en Q8) | Apache-2.0 | Hugging Face |
| bh-agentmujo-1-9b | 9B | no disponible | no disponible (clase "strongest", PRODUCTION gold06) | Apache-2.0 | Hugging Face |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | 9B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a la propia familia BH-AgentMujo y al modelo base bosnio de 9B, ya que no se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q8 introduce una ligera perdida en precision de argumentos respecto a la version completa (1.0 a 0.8 en el caso de 2B; en 4B DPO se mide 0.962 en el gate).
- El modelo solo propone la herramienta; no la ejecuta. La ejecucion pasa obligatoriamente por el Policy Engine, y la terminal es solo un mecanismo de respaldo.
- El modelo esta entrenado exclusivamente en bosnio (`bs`); no se garantiza rendimiento en otros idiomas.
- La model card retira la afirmacion previa de que el DPO corrigio el caso 035, porque los prompts del benchmark se filtraron en los datos de entrenamiento; cualquier evaluacion que use esos prompts debe considerarse contaminada.
- El repositorio es un repack de cuantizacion; la version canonica y actualizada es `BH-Language-AI/bh-agentmujo-1-4b`. Las copias en espejos (GitCode, CSDN) pueden no incluir correcciones posteriores, como el tokenizer del 2026-12-05.
- El recuento de parametros no esta verificado por Hugging Face y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende funcionalmente del AgentMujo Policy Engine para ejecutar herramientas, lo que condiciona su integracion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Repo canonico (bf16): https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Otros modelos de la familia:
  - https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
  - https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
  - https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
  - https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Modelo relacionado: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Codigo fuente y entrenamiento: https://github.com/gamai-io/bh-language-ai
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Organizacion: https://huggingface.co/BH-Language-AI
- Notas de evidencia y verificacion: https://gamai.io
- Licencia: https://www.apache.org/licenses/LICENSE-2.0

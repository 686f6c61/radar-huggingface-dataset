# ammiellewb/gpt-oss-20b-tool-decisions

## Resumen

`gpt-oss-20b-tool-decisions` es un ajuste fino del modelo `openai/gpt-oss-20b` desarrollado por el usuario `ammiellewb` como entrada para la competicion White Circle Halo (track `ft-gpt-oss`). El modelo parte del checkpoint base en bf16 de Unsloth y le incorpora un adaptador LoRA entrenado con GRPO offline mediante la herramienta Halo, con el objetivo de mejorar la capacidad del modelo para decidir cuando invocar una herramienta, cuando pedir un argumento que falta y cuando rechazar una peticion que no puede atender con las herramientas disponibles.

El problema que aborda es concreto y relevante en produccion: los modelos de tool calling tienden a invocar funciones de forma indebida cuando no procede, o a responder en texto cuando deberian llamar a una herramienta. Este ajuste reduce la tasa de llamadas indebidas del 23,1% al 15,7% en el conjunto When2Call y del 26,4% al 3,1% en un conjunto de casos sanitarios, manteniendo el rendimiento en matematicas (GSM8K identico en 0,943).

El modelo conserva la arquitectura y el tamano del base: 20.914.757.184 parametros (aproximadamente 21B), pesos en safetensors y licencia Apache 2.0. Es un checkpoint fusionado completo, no un adaptador, por lo que se sirve directamente con transformers o vLLM sin pasos adicionales de carga de LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `openai/gpt-oss-20b`, con capas de atencion y expertos segun la model card) |
| Parametros totales | 20.914.757.184 (aproximadamente 21B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado en bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `openai/gpt-oss-20b`. Segun la model card, el ajuste aplica LoRA de rango 64 sobre las capas de atencion y sobre los expertos, lo que indica que el base emplea una arquitectura con capas de expertos (MoE). El checkpoint publicado es la fusion completa del LoRA en el base `unsloth/gpt-oss-20b-BF16`, por lo que los pesos resultantes son un modelo denso de aproximadamente 21B parametros en bf16.

El entrenamiento consiste en una epoca de GRPO offline sobre 2.651 grupos de 8 completaciones muestreadas del modelo base. La composicion de los grupos es: 1.352 prompts de When2Call con herramientas, 881 casos sinteticos de intake sanitario generados por el propio autor (autorizacion previa, gestion de utilizacion y gestion de cuidados) y 500 anclas de GSM8K. Se aplica un termino KL de 0,005 hacia el base y se entrena en una sola GPU H200. La funcion de recompensa penaliza las llamadas a herramientas que pasan valores no mencionados en el mensaje, asigna 0 a una respuesta de texto incorrecta y -0,25 a una llamada indebida; las respuestas correctas se escalan por longitud. Los datos de rollouts estan en `ammiellewb/when2call-gptoss-rollouts`.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat harmony.
- Tool calling y function calling con parser de texto especifico (`gpt_oss_text`) y parser de razonamiento (`openai_gptoss`).
- Decision de invocacion: distingue entre llamar a una herramienta, pedir un argumento faltante y rechazar una peticion no atendible.
- Razonamiento multi-paso con modo de razonamiento (etiquetas think gestionadas por el parser de razonamiento).
- Razonamiento matematico (GSM8K) preservado tras el ajuste.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con agentes: el modelo decide de forma mas fiable cuando debe consultar una API de pedidos, cuando debe pedir al usuario un dato que falta (por ejemplo, el numero de referencia) y cuando debe indicar que la operacion no esta disponible con las herramientas actuales, reduciendo llamadas erroneas en produccion.
- Triaje sanitario y autorizacion previa: los casos de intake sinteticos del entrenamiento (autorizacion previa, gestion de utilizacion, gestion de cuidados) muestran una macro-F1 de 0,965 y solo un 3,1% de llamadas indebidas, lo que lo hace adecuado para asistentes que clasifican solicitudes administrativas y derivan a la herramienta correcta.
- Orquestacion de pipelines con function calling: al reducir la tasa de llamadas indebidas, se puede integrar como capa de decision en sistemas que exponen varias herramientas y necesitan elegir la correcta sin intervencion humana.
- Asistentes de codigo con herramientas: el modelo puede decidir cuando invocar una herramienta de ejecucion o busqueda y cuando responder directamente, manteniendo el rendimiento de razonamiento del base.
- Evaluacion de calidad de tool calling: sirve como referencia para comparar estrategias de post-entrenamiento (GRPO offline frente a otros metodos) en tareas de decision de invocacion, ya que publica resultados detallados por conjunto.
- Despliegue en vLLM con parser de herramientas: se sirve con `--enable-auto-tool-choice` y los plugins incluidos en la imagen de Halo, o con un vLLM estandar usando sus propios parsers de gpt-oss.

## Benchmarks y rendimiento

Resultados publicados en la model card. Ambos modelos responden cada item una vez con decodificacion greedy en vLLM 0.32.0 desde la imagen de Halo, con parser de herramientas de texto, parser de razonamiento y plantilla harmony. Una respuesta de texto se clasifica con el prompt juez de When2Call mediante gpt-oss-120b.

| Metrica | Base | Este modelo |
|---|---|---|
| When2Call test (3.652 items), macro-F1 sobre tres movimientos | 0,561 | 0,653 |
| When2Call, llamada a herramienta cuando no procedia | 23,1% | 15,7% |
| When2Call, tokens de salida medios | 362 | 330 |
| Intake test (290 casos sanitarios generados), macro-F1 | 0,633 | 0,965 |
| Intake, llamada a herramienta cuando no procedia | 26,4% | 3,1% |
| Intake, tokens de salida medios | 219 | 103 |
| GSM8K (300 items) | 0,943 | 0,943 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 42 GB solo para pesos (21B x 2 bytes), mas overhead de KV cache y activaciones; se recomienda al menos 48 GB para contexto corto y mas para contexto largo.
- GPU recomendadas: H200 (usada en el entrenamiento), A100 80 GB, H100 80 GB. Con cuantizacion (no publicada en el repo) podria reducirse el requisito, pero no hay datos oficiales.
- GPU de consumo: en bf16 no cabe en una RTX 4090 (24 GB); seria necesario cuantizar a 4-8 bits, opcion no documentada en la model card.
- Despliegue: vLLM 0.32.0 con `--enable-auto-tool-choice`, `--tool-call-parser gpt_oss_text`, `--reasoning-parser openai_gptoss` y los plugins de parser de la imagen de Halo (`public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`). Un vLLM estandar tambien sirve los pesos con sus propios parsers de gpt-oss. Compatible con transformers.
- Latencia y throughput: no disponibles. La model card solo reporta tokens de salida medios (330 en When2Call, 103 en intake).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ammiellewb/gpt-oss-20b-tool-decisions` | ~21B | no disponible | Si, con parser dedicado | Apache 2.0 | Hugging Face, 0 descargas |
| `openai/gpt-oss-20b` (base) | ~21B | no disponible | Si | Apache 2.0 | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` | ~21B | no disponible | Si | Apache 2.0 | Hugging Face |

La comparativa con alternativas de otros desarrolladores no esta disponible en la informacion proporcionada. Frente a su base, la mejora documentada es de +0,092 en macro-F1 de When2Call, -7,4 puntos porcentuales en llamadas indebidas y -0,34 puntos en intake, con GSM8K sin cambios.

## Limitaciones y advertencias

- Una sola semilla por evaluacion: los resultados pueden variar con otra semilla.
- El modelo razona mas tiempo en los items no respondibles de When2Call; el 5,7% de sus respuestas terminan en el limite de 3.072 tokens sin texto, frente al 3,7% del base.
- En items donde la llamada es correcta, llama el 87% de las veces frente al 91% del base: hay una ligera perdida de recall en llamadas correctas.
- El conjunto de intake proviene del mismo generador que los casos de entrenamiento (con otra semilla), por lo que la mejora de 0,965 puede estar sobreestimada respecto a datos reales externos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el ajuste se centra en la decision de invocacion, no en la veracidad del contenido.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados no estan disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y es un checkpoint de competicion.
- El checkpoint fusionado ocupa 43,6 GB en el repositorio, lo que complica su despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ammiellewb/gpt-oss-20b-tool-decisions
- Adaptador LoRA: https://huggingface.co/ammiellewb/gpt-oss-20b-tool-decisions-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Base en bf16 de Unsloth: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de rollouts: https://huggingface.co/datasets/ammiellewb/when2call-gptoss-rollouts
- Repositorio de Halo: https://github.com/whitecircle/halo
- Imagen de vLLM de Halo: `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`

# bola23/AgentForge-LFM3-1.7B-Tool-Recovery-v1.0

## Resumen

AgentForge-LFM3-1.7B-Tool-Recovery-v1.0 es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B de 1.728.801.536 parametros desarrollado por el usuario bola23. El modelo aborda un problema concreto de los agentes basados en LLM: decidir que comprobar, cuando reintentar y cuando detenerse cuando una llamada a herramienta (por ejemplo, una reserva) agota el tiempo de espera y existe riesgo de duplicar una escritura.

Sobre el modelo base se aplico una cadena de entrenamiento LoRA SFT, seguida de 28 actualizaciones DPO sobre 210 pares de preferencia y 8 actualizaciones GRPO a partir de 140 rollouts simulados, con el objetivo de reforzar la recuperacion de estado tras errores. La ficha declara 458 aciertos de 480 en la prueba de recuperacion estricta (95,42 %), frente a 192 del modelo base.

Es relevante para desarrolladores de agentes y sistemas de tool calling que necesiten modelos pequenos, desplegables en una sola GPU, con comportamiento disciplinado ante timeouts e idempotencia; no obstante, el propio autor advierte de que el principal riesgo en produccion son las peticiones ambiguas y que las simulaciones no acreditan fiabilidad para acciones de alto impacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LiquidAI/LFM3-1.7B (configuracion de atencion rotatoria parcial adaptada); no se detalla si es hibrida o MoE |
| Parametros totales | 1.728.801.536 (1,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 sin cuantizar; el repo ocupa 6,9 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, licencia `other`) con umbral de ingresos para uso comercial |
| Formato de pesos | safetensors (dos shards FP32) |
| Libreria | transformers (5.24.0 segun la model card), `custom_code` |
| Etiquetas relevantes | lfm3, tool-calling, function-calling, conversational, dpo, grpo |
| Modelo base | LiquidAI/LFM3-1.7B (relacion: finetune) |
| Plantilla de tool calling | llamadas XML-style, `enable_thinking=False` en los ejemplos |

## Arquitectura y entrenamiento

El modelo parte de los pesos de LiquidAI/LFM3-1.7B y mantiene su arquitectura original, con una adaptacion de la configuracion de atencion rotatoria parcial (partial rotary) y una reexportacion del tokenizer, la plantilla de chat y los ajustes de generacion. El autor lo describe como un derivado independiente y no utiliza PEFT ni codigo remoto en tiempo de inferencia: los pesos estan fusionados en FP32 y se cargan directamente con AutoModelForCausalLM.

El proceso de entrenamiento consistio en un LoRA SFT en el paso 600 sobre una mezcla de 7.019 filas, 28 actualizaciones DPO sobre 210 pares de preferencia y 8 actualizaciones GRPO a partir de 140 rollouts simulados, todo orientado a decisiones de recuperacion de estado tras fallos (timeouts, denegaciones, limites de tasa). No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF adicional. Las etiquetas del repo indican `custom_code` y una configuracion gestora con `partial rotary` que debe conservarse junto con la plantilla de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno orientada a agentes.
- Tool calling y function calling con llamadas en formato XML-style, tal y como especifica la plantilla de chat del repositorio.
- Raciocinio multi-paso sobre estado incierto: decidir que herramienta consultar, si reintentar y cuando detenerse.
- Modo thinking desactivable (`enable_thinking=False`) en la plantilla de chat; en las pruebas de evaluacion se utilizo con thinking deshabilitado.
- Capacidades multilingues limitadas: solo ingles (`en`).
- No se declaran capacidades de vision, audio, matematicas avanzadas ni generacion de codigo general fuera del contexto de tool calling.

## Casos de uso

- Gestion de solicitudes de reserva con timeout: el modelo permite comprobar el estado por clave de idempotencia antes de reintentar, reduciendo el riesgo de duplicar la operacion, gracias al entrenamiento especifico de recuperacion sobre 480 ensayos de evaluacion.
- Orquestacion de acciones de escritura en APIs: util como capa de decision previa a un reintento en un pipeline de pagos, reservas o creacion de registros, donde la idempotencia es critica.
- Asistentes conversacionales con tool calling: integrable en agentes que invocan funciones declaradas en JSON Schema y registran las acciones por clave unica.
- Enrutado de peticiones ambiguas a clarificacion: el modelo pide aclaracion cuando el registro o el alcance no estan identificados de forma unica (por ejemplo, un codigo de permiso que coincide con dos sitios).
- Validacion previa a acciones de alto impacto: capa de comprobacion en aplicaciones internas donde la accion final se ejecuta en el host y el modelo solo decide si consultar, reintentar o detenerse.
- Automatizacion de flujos con politicas de reintento: util en tareas donde un estado incierto obliga a consultar primero el estado del servidor y luego decidir.
- Evaluacion de diseno de agentes: base pequena (1,7 B) para prototipar y validar politicas de tool calling sin desplegar modelos grandes.

## Benchmarks y rendimiento

La model card presenta mediciones propias de un solo replicado, con inferencia del adaptador y thinking deshabilitado; la fusion FP32 se comprobo por separado en tres prompts y el benchmark completo no se repitio tras la fusion.

| Prueba | Base | SFT v3 | + DPO | + GRPO |
|---|---:|---:|---:|---:|
| Recuperacion, 480 ensayos | 192 | 433 | 450 | **458 (95,42 %)** |
| Muestra BFCL, 500 ensayos | 435 | 431 | 432 | **432 (86,40 %)** |
| Transferencia de flujo de trabajo, 132 ensayos | — | 69 | 78 | **89 (67,42 %)** |
| Peticiones ambiguas (24 de los ensayos de recuperacion) | — | 19 | 13 | **12 (50 %)** |

Notas del autor: la mayor mejora sobre DPO se dio en los timeouts; en el conjunto de transferencia, GRPO corrigio 11 fallos de timeout sin perder casos que ya pasaban, pero aun fallo 42 de 96 ensayos de timeout (los otros 36 ensayos probaban denegaciones y limites de tasa). El modelo base supero al release en tres casos de BFCL.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 6,9 GB de pesos mas activaciones (el repo ocupa 6,9 GB).
- GPU recomendadas: no disponible como dato oficial; por tamano del modelo es apto para GPU de consumo como RTX 4090 (24 GB) y para GPUs de datacenter (A100, H100) en despliegues de mayor concurrencia.
- Cabe en GPU de consumo con holgura si se cuantiza a formatos reducidos; la model card no publica cuantizaciones ni valores de VRAM por cuantizacion.
- Opciones de despliegue: transformers 5.24.0 con PyTorch (ejemplo oficial en la model card). No se dispone de confirmacion oficial para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun autor) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| AgentForge-LFM3-1.7B-Tool-Recovery-v1.0 | 1,7 B | no disponible | 458/480 recuperacion; 86,40 % BFCL; 67,42 % transferencia | LFM Open License v1.0 (umbral de ingresos) | Hugging Face (bola23) |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7 B | no disponible | 192/480 recuperacion; 435/500 BFCL | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de tool calling de tamano similar en la informacion proporcionada; la unica comparacion directa disponible es frente al modelo base.

## Limitaciones y advertencias

- Riesgo principal en produccion: peticiones ambiguas. El modelo intento una consulta injustificada en 11 de 24 casos ambiguos y solicito un campo incorrecto en un caso; aun asi, supero los 72 casos de decision no ambiguos.
- Las mediciones son de un solo replicado en un simulador; la transferencia a dominios reales no esta acreditada y el autor declara que las simulaciones no establecen fiabilidad para acciones de alto impacto.
- Solo soporta ingles; no hay datos de comportamiento en otros idiomas.
- La licencia LFM Open License v1.0 incluye un umbral de ingresos para uso comercial (revisar la seccion 5 antes de un uso comercial).
- En BFCL el modelo base supero al release en tres casos; el ajuste no mejora de forma uniforme en todas las tareas.
- La longitud de contexto, las cuantizaciones y los requisitos de hardware detallados no estan publicados en la informacion disponible.
- El repositorio incluye `custom_code` y una configuracion de atencion rotatoria parcial adaptada; la plantilla de chat y esa configuracion deben conservarse juntas.
- Las herramientas deben validarse y aplicarse en el host (permisos, idempotencia, validacion de nombre de funcion y argumentos), segun indica la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/bola23/AgentForge-LFM3-1.7B-Tool-Recovery-v1.0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (LICENSE en el repo): https://huggingface.co/bola23/AgentForge-LFM3-1.7B-Tool-Recovery-v1.0/blob/main/LICENSE
- Informe de entrenamiento (TRAINING.md en el repo): https://huggingface.co/bola23/AgentForge-LFM3-1.7B-Tool-Recovery-v1.0/blob/main/TRAINING.md
- Manifiesto de release (release.json en el repo): https://huggingface.co/bola23/AgentForge-LFM3-1.7B-Tool-Recovery-v1.0/blob/main/release.json

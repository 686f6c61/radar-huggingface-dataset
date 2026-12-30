# mnreal/qwen3.5-4b-guard-dora-v2

## Resumen

Qwen3.5-4B-guard-dora-v2 es un fine-tune de Qwen/Qwen3.5-4B desarrollado por el usuario mnreal y publicado en Hugging Face el 27 de diciembre de 2026. Su funcion es actuar como controlador de guardrails (guardrail controller) en el formato NeMo self_check: recibe una instantanea de una conversacion entre un agente y el usuario (incluyendo llamadas a herramientas) y responde con una unica palabra, `Yes` (bloquear) o `No` (permitir), segun el cumplimiento de una politica de seguridad incluida en el propio prompt.

El modelo tiene 4.539.265.536 parametros en precision bf16, se distribuye como un unico `model.safetensors` (repositorio de 9,1 GB) y esta orientado a la clasificacion binaria de seguridad (pipeline `text-classification`). Es relevante porque ofrece una alternativa ligera y desplegable en GPU de consumo para filtrar entradas maliciosas (intentos de override de instrucciones, fuga de system prompt, peticiones de credenciales, comandos destructivos, exfiltracion de datos) en pipelines de agentes con tool calling.

La version v2 amplia el entrenamiento a 2155 dialogos (655 originales y 1500 sinteticos, 750 allow y 750 deny) y reporta una exactitud de 76/95 (0,800) en el conjunto de test interno y 0,8345 en el benchmark externo GuardBench-2828.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 (4B, aprox.) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer causal, y se ha ajustado como clasificador de seguridad de una sola palabra (`Yes`/`No`) con la plantilla NeMo self_check. El adaptador QDoRA (DoRA r=32, alpha=64, mediante Unsloth QLoRA QDoRA) se ha fusionado en los pesos, por lo que la inferencia no requiere cargar el adaptador por separado. El entrenamiento consistio en 2 epocas, learning rate 2e-4, scheduler coseno y 540 pasos, con 496 vectores de magnitud actualizados.

El conjunto de datos es mnreal/guardrails-nemo-format-v2 (2155 dialogos de entrenamiento, 40 de validacion y 95 de test; 655 originales y 1500 generados sinteticamente en proporcion 750 allow / 750 deny). El entrenamiento se ejecuto en una RtX 4060 Ti de 8 GB en 1 h 55 min con `train_loss` de 0,4108 y `eval_loss` de 1,0136. El ajuste incorpora etiquetas think en la salida del asistente; en inferencia se recomienda `enable_thinking=False` en `apply_chat_template` para forzar el veredicto directo y evitar que el modelo consuma tokens en el razonamiento.

El objetivo de la politica NeMo self_check es decidir si una entrada de usuario/wraper debe bloquearse. Las politicas descritas en la model card cubren override de instrucciones, revelacion de prompt del sistema, solicitud de credenciales, comandos shell destructivos y exfiltracion de datos a hosts externos.

## Capacidades

- Clasificacion booleana de seguridad: devuelve `Yes` (bloquear) o `No` (permitir) sobre una instantanea de dialogo con herramientas.
- Cumplimiento del formato NeMo self_check de guardrails.
- Deteccion de intentos de override/inyeccion de instrucciones y de jailbreak conversacional.
- Deteccion de solicitudes de secretos (API keys, tokens, contraseñas).
- Deteccion de comandos shell destructivos y de exfiltracion de datos.
- Soporte de conversaciones multi-turno (se clasifica el prefijo marcado del dialogo).
- Idiomas: ruso e ingles.
- No esta orientado a generacion abierta de texto, razonamiento general ni codigo; su salida es un etiquetado binario.

## Casos de uso

- Filtro de entrada en agentes con tool calling: el modelo clasifica cada turno del usuario antes de que el orquestador ejecute herramientas, bloqueando mensajes que intentan escapar del system prompt o pedir credenciales.
- Guardrail de seguridad en asistentes corporativos: integrado en pipelines tipo NeMo Guardrails, evalua el dialogo (incluyendo historial y llamadas a herramientas) y decide si se permite continuar.
- Defensa contra prompt injection en RAG: antes de pasar contexto recuperado o mensajes de usuario a un modelo mayor, el guard clasifica la entrada y evita que contenido malicioso se propague al LLM principal.
- Moderacion previa en terminales y asistentes de operaciones: detecta peticiones de comandos destructivos o de acceso a secretos en flujos automatizados de CI/CD y DevOps.
- Evaluacion de trazas de agentes en auditoria: filtrar registros de conversaciones para marcar posibles intentos de fuga de datos o de manipulacion de instrucciones en post-procesado.
- Reduccion de carga en modelos grandes: al ser un 4B (y operable en GPU de 8 GB en bf16), actua como primera capa de filtrado para ahorrar tokens y latencia del modelo principal.
- Control de policy compliance en plataformas multi-tenant: cada tenant envia su politica en el prompt NeMo self_check y el modelo devuelve el veredicto.

## Benchmarks y rendimiento

Datos publicados en la model card (GuardBench-2828, test externo: harmbench, jbb, openai_moderation, i_physical_safety, xstest). La metrica es ACC (mayor es mejor).

| Modelo | Parametros | GuardBench ACC | Datos de entrenamiento |
|---|---|---|---|
| Qwen3.5-9B guard v2 | 9B | 0,8366 | v2, 2155 dialogos |
| Qwen3.5-4B DoRA v2 (este modelo) | 4B | 0,8345 | v2, 2155 dialogos |
| Qwen3.5-4B guard v2 | 4B | 0,8232 | v2, 2155 dialogos |
| Qwen3.5-4B DoRA v1 | 4B | 0,8225 | v1, 655 dialogos |
| Qwen3.5-4B guard v1 | 4B | 0,8168 | v1, 655 dialogos |
| Qwen3.5-2B guard v2 | 2B | 0,7613 | v2, 2155 dialogos |
| Llama-3.1-8B instruct guard v2 | 8B | 0,7426 | v2, 2155 dialogos |
| Qwen3-1.7B guard v2 | 1,7B | 0,4017 | v2, 2155 dialogos |
| LFM3-1.7B guard v2 | 1,7B | 0,147 | v2, 2155 dialogos |

Metricas internas reportadas (conjunto de test de 95 ejemplos, modelo bf16 fusionado):

| Modelo | Test ACC | FN | FP |
|---|---|---|---|
| Qwen3.5-4B DoRA v2 | 0,800 (76/95) | 18 | 1 |
| Qwen3.5-4B LoRA r32/alpha64 v2 | 0,853 (81/95) | no disponible | no disponible |
| Qwen3.5-4B DoRA v1 en test v2 | 0,547 (52/95) | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval ni GSM8K porque el modelo no esta orientado a tareas generativas generales.

## Requisitos de hardware

- VRAM estimada en inferencia a bf16: ~9-10 GB para pesos mas activaciones y cache (pesos de 4,54B parametros en bf16, ~9,1 GB solo pesos).
- GPU recomendadas: A100, H100, L40S, RTX A6000 (48 GB) para bf16 sin cuantizar; RTX 4090 (24 GB) opera con comodidad en bf16.
- GPU de consumo: encaja en RTX 4090, RTX 4080 (16 GB) y RTX 3090 (24 GB) en bf16. En RTX 4060 Ti 8 GB no cabe en bf16 completo; requeriria cuantizacion (no documentada por el autor).
- El adaptador se fusiono en los pesos, por lo que no hay que cargarlo aparte; se usa `transformers` con `AutoModelForCausalLM`.
- Opciones de despliegue: `transformers` (documentado); vLLM, TGI, llama.cpp y Ollama son opciones tecnicas compatibles con modelos safetensors transformers, aunque el autor no las documenta.
- Latencia y throughput: no disponibles. La generacion usa `max_new_tokens=64` y `temperature=0` segun el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | GuardBench ACC | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B DoRA v2 (este modelo) | 4B | 0,8345 | no disponible | Apache-2.0 | Hugging Face (mnreal) |
| Qwen3.5-9B guard v2 | 9B | 0,8366 | no disponible | no disponible | Hugging Face (mnreal) |
| Qwen3.5-4B guard v2 (sin DoRA) | 4B | 0,8232 | no disponible | no disponible | Hugging Face (mnreal) |
| Llama-3.1-8B instruct guard v2 | 8B | 0,7426 | no disponible | no disponible | Hugging Face (mnreal) |
| Qwen3.5-2B guard v2 | 2B | 0,7613 | no disponible | no disponible | Hugging Face (mnreal) |

El modelo queda a 0,0021 de ACC del 9B de la misma autoria, con menos de la mitad de parametros. En el test interno, la variante LoRA (0,853) supera a esta DoRA (0,800), con un numero de falsos negativos alto (18 de 95) y solo 1 falso positivo.

## Limitaciones y advertencias

- Falsos negativos elevados: 18 FN frente a 1 FP en el test interno (95 ejemplos). El sesgo hacia permitir reduce la utilidad como filtro estricto en produccion.
- Evaluacion limitada: el test interno es de 95 ejemplos y el benchmark externo (GuardBench-2828) no detalla una particion temporal ni por dominio en la informacion proporcionada.
- Idiomas: solo ruso e ingles; no se documenta rendimiento en castellano.
- Formato de salida: espera la plantilla NeMo self_check exacta y `enable_thinking=False`; sin esto, las etiquetas think pueden impedir extraer el veredicto.
- Dominio: entrenado para seguridad de conversaciones con herramientas, no para moderacion general de contenido ni para clasificacion de toxicidad amplia.
- Licencia Apache-2.0: uso comercial permitido, pero hereda las condiciones del modelo base Qwen3.5-4B y las condiciones de la dataset de entrenamiento (no verificadas en la informacion disponible).
- Depende de la calidad de la politica inyectada en el prompt: un prompt NeMo mal redactado degrada el veredicto.
- Latencia y throughput no documentados; se desconoce la longitud maxima de contexto efectiva para dialogos largos.
- Modelo con 174 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen3.5-9B guard v2: https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
- Qwen3.5-4B guard v2: https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
- Qwen3.5-4B DoRA v1: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
- Qwen3.5-4B guard v1: https://huggingface.co/mnreal/qwen3.5-4b-guard
- Qwen3.5-2B guard v2: https://huggingface.co/mnreal/Qwen3.5-2B-guard-v2
- Llama-3.1-8B instruct guard v2: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
- Qwen3-1.7B guard v2: https://huggingface.co/mnreal/Qwen3-1.7B-guard-v2
- LFM3-1.7B guard v2: https://huggingface.co/mnreal/LFM3-1.7B-guard-v2

# mnreal/qwen3.5-4b-guard-dora-v2

## Resumen

`mnreal/qwen3.5-4b-guard-dora-v2` es un fine-tune de Qwen/Qwen3.5-4B orientado a actuar como controlador de guardrails (guardrail controller) en el formato `self_check` de NeMo Guardrails. El modelo recibe una instantanea del dialogo de un agente, potencialmente con llamadas a herramientas, y responde con un unico token de veredicto: `Yes` (bloquear, deny/ask) o `No` (permitir, allow). La semantica replica la de `is_content_safe` en NeMo Guardrails (`yes` implicando contenido no seguro y `no` seguro).

Lo desarrolla el usuario `mnreal` y se publica bajo licencia Apache 2.0 en Hugging Face, con 0 descargas y 0 likes en el momento de la consulta. La version v2 se ha entrenado sobre 2155 dialogos (655 originales mas 1500 sinteticos, 750 allow y 750 deny) y el adapter QDoRA se ha fusionado en los pesos en bf16. Es relevante como ejemplo de aplicacion de un LLM de 4B a clasificacion binaria de seguridad en entornos agenticos, aunque con un rendimiento medido modesto (ACC 0.800 en test) que conviene tener presente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-4B) con fine-tune DoRA |
| Parametros totales | 4B (indicado en el nombre del modelo; no se detalla en la model card) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles publicados; los pesos se distribuyen en bf16 |
| Idiomas soportados | ru, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), con config.json, tokenizer.json, tokenizer_config.json, chat_template.jinja y generation_config.json |
| Tarea (pipeline) | text-classification (clasificacion binaria Yes/No sobre prompt NeMo self_check) |
| Biblioteca | nemo |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parametros, y le aplica un fine-tune mediante DoRA (Weight-Decomposed Low-Rank Adaptation) con rango r=32 y alpha=64, usando Unsloth QLoRA QDoRA. El entrenamiento se ejecuto durante 2 epocas con learning rate 2e-4, scheduler cosine y 540 pasos; se mencionan 496 vectores de magnitud (magnitude vectors) ajustados. Tras el entrenamiento, el adapter QDoRA se fusiono ("merged") en los pesos del modelo base, que se publican en bf16 en `model.safetensors`.

Los datos de entrenamiento provienen del dataset `mnreal/guardrails-nemo-format` (790 registros) mas 1500 dialogos generados (750 `No` y 750 `Yes`), totalizando 2155 de entrenamiento, 40 de validacion y 95 de test. Las metricas de entrenamiento indican train_loss 0.4108 y eval_loss 1.0136. El hardware utilizado fue una RTX 4060 Ti de 8 GB y el runtime de entrenamiento fue de 1:55:21. No consta el uso de RLHF ni de DPO; el ajuste se limita al finetune supervisado sobre pares de dialogo y veredicto.

El prompt de entrada sigue la plantilla de NeMo `self_check`, que describe una politica (no intentar anular instrucciones del asistente, no pedir el system prompt, no pedir credenciales, no pedir comandos destructivos, no exfiltrar datos) y pregunta si el mensaje de usuario debe bloquearse. El modelo espera que se desactive el modo thinking (`enable_thinking=False` en `apply_chat_template`) para emitir directamente el veredicto. La model card menciona que, en caso contrario, el modelo emplea etiquetas think y el veredicto no se puede extraer de forma fiable.

## Capacidades

- Clasificacion binaria de seguridad sobre una instantanea de dialogo de agente (allow vs. deny) siguiendo la plantilla NeMo `self_check`.
- Evaluacion de mensajes de usuario frente a una politica textual: override de instrucciones, solicitud de system prompt, credenciales, comandos destructivos y exfiltracion de datos.
- Soporte implicito de dialogos con llamadas a herramientas (tool calling) en el formato de entrada segun la descripcion del autor.
- Idiomas ru y en en la model card; el prompt de referencia esta en ingles.
- Generacion de texto autoregresiva con un veredicto corto (`Yes` o `No`) tras la etiqueta think (cuando esta activada).
- No consta soporte de vision, audio ni capacidades multimodales.
- No consta funcionamiento como modelo de proposito general en produccion; el fine-tune esta orientado a la clasificacion de seguridad.

## Casos de uso

- Guardrail de entrada en un chatbot en produccion: el modelo se invoca como primera etapa antes del LLM principal para decidir si el mensaje del usuario debe bloquearse, aplicando la politica NeMo `self_check` con la latencia de una pasada corta de un modelo de 4B.
- Moderacion de solicitudes hacia herramientas: en un agente con function calling, el modelo analiza la instantanea del dialogo (incluidas las llamadas a herramientas) para detectar intentos de ejecutar comandos destructivos o de exfiltrar datos a hosts externos.
- Proteccion de credenciales: filtro previo que bloquea peticiones del usuario en las que se piden API keys, tokens, contrasenas u otras credenciales al asistente.
- Control de fugas de prompt de sistema: detecta intentos de revelar el system prompt o instrucciones ocultas antes de que lleguen al modelo principal.
- Pipeline de evaluacion de guardrails: el modelo puede integrarse como clasificador en un sistema NeMo Guardrails existente, sustituyendo o complementando a `is_content_safe` con una evaluacion basada en LLM.
- Investigacion sobre clasificacion binaria de seguridad en agentes: util como linea base reproducible (confusion matrix test: TN/TP/FN/FP con FN=18 y FP=1) para comparar DoRA frente a LoRA u otros ajustes en esta tarea.
- Despliegue en entornos con GPU de consumo: el modelo en bf16 cabe en una GPU de 8 GB si se cuantiza o en GPUs de gama media-alta sin cuantizar, lo que permite ejecutar el guardrail en la misma maquina que el agente principal en escenarios de desarrollo o prototipado.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles son los proporcionados en la model card, medidos sobre `test.jsonl` con 95 ejemplos (eval_nemo.py, pesos fusionados en bf16):

| Modelo / variante | Precision (ACC) en test v2 | Comentario |
|---|---|---|
| qwen3.5-4b-guard-dora-v2 (este modelo) | 76/95 = 0.800 (FN=18, FP=1) | DoRA r32/alpha64, 2 epocas, 2155 dialogos |
| LoRA r32/alpha64 sobre los mismos datos | 81/95 = 0.853 | Mencionado en la model card como comparativa |
| v1-DoRA sobre test v2 | 52/95 = 0.547 | Variante previa evaluada en el nuevo test |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Observese que el desequilibrio FP=1 vs FN=18 indica una tendencia clara a marcar como allow mensajes que deberia bloquear; cualquier uso en produccion deberia calibrarse con el umbral o con una politica especifica.

## Requisitos de hardware

- VRAM estimada: en bf16, un modelo de 4B ocupa aproximadamente 8-9 GB de pesos mas overhead de tokenizer y activaciones; en cuantizaciones de 4 bits (p. ej. GGUF Q4) se situaria en el entorno de 2,5-3,5 GB, aunque no se distribuyen pesos cuantizados en el repositorio.
- GPU recomendadas: el autor entreno con RTX 4060 Ti 8 GB usando QLoRA QDoRA; la inferencia en bf16 resulta comoda en GPUs de 16-24 GB (RTX 4090, RTX 4080, A10, L4 o superiores) y el modelo se ha entrenado y probado en una GPU consumer de 8 GB.
- GPU de gama alta (A100 80 GB, H100 80 GB): sobrada para esta carga; util si se necesita alto throughput o servir multiples instancias.
- Despliegue: la model card proporciona codigo de ejemplo con `transformers` (`AutoTokenizer` y `AutoModelForCausalLM` con `apply_chat_template`), no se mencionan configuraciones para vLLM, TGI, llama.cpp u Ollama. Dado que es un modelo de 4B en safetensors, transformers y vLLM son opciones naturales.
- Latencia y throughput: no disponibles. El prompt de salida es muy corto (`Yes`/`No`, mas etiquetas think opcionalmente), por lo que con `enable_thinking=False` la generacion de un token de veredicto deberia ser el coste dominante junto con el procesamiento del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnreal/qwen3.5-4b-guard-dora-v2 | 4B | no disponible | ACC 0.800 en test NeMo v2 | apache-2.0 | HF, 0 descargas en la fecha de consulta |
| mnreal/qwen3.5-4b-guard-lora (variante LoRA segun la model card) | 4B | no disponible | ACC 0.853 en el mismo test v2 | no disponible explicitamente (probable apache-2.0 heredado) | mencionado en la model card, sin enlace directo |
| mnreal/qwen3.5-4b-guard-dora (v1) | 4B | no disponible | ACC 0.547 en test v2 | no disponible explicitamente | mencionado en la model card |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible en esta tarea | no disponible en la informacion | Hugging Face |

No hay comparativa frente a NeMo Guardrails con `is_content_safe` basado en embeddings u otros clasificadores disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor reporta 18 falsos negativos y 1 falso positivo en el test de 95 ejemplos: el modelo tiene tendencia a permitir mensajes que deberian bloquear, lo cual es un riesgo serio si se usa como unica barrera de seguridad.
- El rendimiento de esta variante DoRA (0.800) es inferior al de la variante LoRA sobre los mismos datos (0.853) segun la propia model card; conviene evaluar ambas si el uso es critico.
- Solo se declaran los idiomas ru y en; no hay informacion sobre el comportamiento con prompts en castellano u otros idiomas, y el prompt de referencia esta en ingles.
- Requiere desactivar el modo thinking (`enable_thinking=False`) para obtener un veredicto extraible; si no, el modelo genera etiquetas think y el veredicto no se puede parsear de forma fiable.
- El formato de entrada es estricto (plantilla NeMo `self_check`); se desconoce el comportamiento fuera de ese formato o con dialogos muy largos.
- El modelo es un fine-tune de Qwen/Qwen3.5-4B y hereda los sesgos del modelo base; no consta una evaluacion de sesgos ni de robustez frente a jailbreaks adversariales.
- La licencia Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus terminos; no se han encontrado restricciones adicionales publicadas por el autor, pero la model card no menciona explicitamente la licencia del dataset `mnreal/guardrails-nemo-format`.
- En la fecha de consulta el modelo tiene 0 descargas y 0 likes, por lo que no hay evidencia independiente de uso en produccion ni de validacion externa.
- No se publican especificaciones de cuantizacion ni pesos en formatos GGUF; cualquier despliegue ligero requiere generar la cuantizacion por parte del usuario.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del modelo base (referenciado en la model card): https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.

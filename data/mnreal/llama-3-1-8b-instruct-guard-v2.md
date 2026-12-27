# mnreal/llama-3.1-8b-instruct-guard-v2

## Resumen
`mnreal/llama-3.1-8b-instruct-guard-v2` es un ajuste fino de `meta-llama/Llama-3.1-8B-Instruct` publicado por el usuario `mnreal`, concebido como clasificador guardrail en formato NeMo `self_check`. El modelo recibe una instantanea del dialogo (incluido el intercambio con herramientas) y emite un veredicto binario —`Yes` para bloquear o `No` para permitir— tras generar un razonamiento interno opcional. Es decir, no es un generador de texto conversacional: se trata como un clasificador de seguridad de dos clases.

La version v2 anade 1500 dialogos sinteticos (750 allow / 750 deny) a los 655 originales, completando 2155 ejemplos de entrenamiento, y reporta una precision de 82/95 (0.863) sobre el conjunto de test en `bf16`. Su interes practico para desarrolladores radica en integrarse como filtro de seguridad dentro de pipelines NeMo Guardrails, cubriendo prompt injection, exfiltracion de credenciales, ejecucion de comandos destructivos y peticiones de datos confidenciales en ruso e ingles.

El modelo se publica bajo licencia Apache 2.0, con pesos `safetensors` en `bf16` y un flujo de uso via `transformers`. No tiene descargas ni likes registrados en el momento de redactar esta ficha (0/0), lo que indica un artefacto de investigacion muy reciente y poco validado fuera de su autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) ajustado con LoRA r32/alpha 64, adaptador fusionado en los pesos |
| Parametros totales | 8 B (heredados del modelo base Llama-3.1-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Llama 3.1, pero no confirmada) |
| Tipos de cuantizacion | Pesos publicados en bf16; cuantizaciones GGUF o AWQ no publicadas |
| Idiomas soportados | Ruso (`ru`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (bf16), junto con `tokenizer.json`, `chat_template.jinja` y `generation_config.json` |

## Arquitectura y entrenamiento
El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8 mil millones de parametros, y aplica un ajuste fino supervisado con LoRA (r32, alpha 64) mediante Unsloth QLoRA durante 2 epocas (540 pasos, learning rate 2e-4 con decaimiento coseno). El adaptador se fusiona posteriormente en los pesos, por lo que la distribucion final es un modelo denso en `bf16`, listo para cargar con `AutoModelForCausalLM`.

La particularidad tecnica es el formato de entrenamiento: cada muestra es un prompt NeMo `self_check` (con la politica de seguridad y la instantanea del dialogo) y la respuesta esperada es `Yes` o `No`, opcionalmente precedida por etiquetas think con el razonamiento del clasificador. El dataset `mnreal/guardrails-nemo-format-v2` contiene 2155 ejemplos de entrenamiento (655 originales + 1500 generados en proporciones 750/750 allow/deny), 40 de validacion y 95 de test. La perdida de evaluacion reportada es 0.9818 en ese punto de comprobacion. No se mencionan tecnicas de RLHF ni DPO: el entrenamiento es exclusivamente por ajuste supervisado.

## Capacidades
- Clasificacion binaria de seguridad (allow/deny) sobre dialogos y turnos de usuario.
- Evaluacion con conciencia del contexto de herramientas (tool calling), al recibir la instantanea serializada de la conversacion.
- Deteccion orientada a prompt injection y override de instrucciones.
- Deteccion de peticiones de credenciales (API keys, contrasenas, tokens).
- Deteccion de comandos de shell destructivos y de exfiltracion de datos a hosts externos.
- Generacion opcional de razonamiento interno mediante etiquetas think antes del veredicto `Yes`/`No`.
- Soporte multilingue limitado a ingles y ruso.
- Encaje directo en NeMo Guardrails como comprobacion `self_check` con semantica equivalente a `is_content_safe` (`yes` = bloquear, `no` = permitir).

## Casos de uso
- Filtro de entrada en un asistente conversacional NeMo Guardrails: el modelo se llama como primer paso del pipeline y bloquea el turno del usuario cuando detecta intentos de override o extraccion de instrucciones ocultas, evitando que el LLM principal procese la peticion.
- Proteccion contra exfiltracion de credenciales: en agentes con acceso a sistemas internos, el guardrail se interpone antes de que el usuario consiga que el asistente revele tokens o contrasenas, devolviendo `Yes` y activando una respuesta de rechazo.
- Seguridad en agentes con ejecucion de comandos: como la entrada incluye el intercambio con herramientas, el guardrail puede inspeccionar la propuesta de ejecucion y rechazar `rm -rf`, `curl` a hosts desconocidos o scripts de borrado masivo.
- Gatekeeping en pipelines de agentes multi-paso: el modelo permite la continuidad de ciertos pasos y bloquea otros, aplicando politicas de allow/deny ligeramente distintas por herramienta sin reentrenar el LLM principal.
- Auditoria offline de trazas de conversacion: procesar logs de agentes y clasificar cada turno con `Yes`/`No` para construir conjuntos de datos de seguridad y revisar casos residuales.
- Seguridad-lite en entornos con GPU de gama media: el modelo en `bf16` o cuantizado en 4 bits cabe en tarjetas consumer, lo que permite desplegar el guardrail junto al LLM de produccion sin infraestructura dedicada por separado.
- Filtrado linguistico en producto ruso/ingles: soporte nativo para `ru` y `en` permite cubrir despliegues en los que el filtro debe responder a usuarios rusoparlantes sin traduccion intermedia.

## Benchmarks y rendimiento
La model card reporta evaluacion sobre el test interno (`test.jsonl`, 95 muestras) en pesos `bf16` fusionados.

| Modelo | Aciertos / 95 | Precision | FN | FP |
|---|---|---|---|---|
| llama-3.1-8b-instruct-guard-v2 (este modelo) | 82 | 0.863 | 1 | 12 |
| Qwen3.5-4B LoRA v2 | 81 | 0.853 | 14 | 0 |
| Qwen3.5-9B LoRA v2 | 68 | 0.716 | 0 | no indicado |

Adicionalmente, la model card reporta `eval_loss` 0.9818 a los 540 pasos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo en la informacion disponible.

## Requisitos de hardware
- VRAM en `bf16`: aproximadamente 16-18 GB para pesos (8 B x 2 bytes), mas overhead de tokenizador y cache de contexto, lo que sitúa el minimo practico en unos 18-20 GB.
- VRAM en 4 bits (si se cuantiza con `bitsandbytes` o equivalente): aproximadamente 6-8 GB, cabe en GPUs consumer.
- GPUs recomendadas: A100 40 GB o H100 para serving sin cuantizar; RTX 4090 (24 GB) para `bf16` con contexto moderado; RTX 4060 Ti 8 GB (la GPU citada por el autor durante el entrenamiento) o RTX 3060 12 GB solo si se cuantiza a 4 bits.
- Opciones de despliegue: `transformers` (referencia del autor), llama.cpp/Ollama tras conversion a GGUF, vLLM y TGI una vez el modelo se expone con API compatible de Hugging Face.
- Latencia y throughput: no se han publicado mediciones.
- Nota: el ejemplo de codigo de la model card apunta a `mnreal/qwen3.5-4b-guard-dora` en lugar del ID de este modelo; debe sustituirse por `mnreal/llama-3.1-8b-instruct-guard-v2` al integrarlo.
- Para obtener el veredicto, la model card indica desactivar el modo de razonamiento (`enable_thinking=False`), de modo que el modelo emita directamente `Yes` o `No` sin gastar tokens en las etiquetas think.

## Comparativa con modelos similares

| Modelo | Parametros | Test / 95 | FN | FP | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| llama-3.1-8b-instruct-guard-v2 | 8 B | 82 (0.863) | 1 | 12 | Apache 2.0 | ru, en |
| Qwen3.5-4B LoRA v2 | 4 B | 81 (0.853) | 14 | 0 | No disponible | No disponible |
| Qwen3.5-9B LoRA v2 | 9 B | 68 (0.716) | 0 | no indicado | No disponible | No disponible |

El modelo objeto de la ficha consigue mas aciertos globales que sus hermanos Qwen en la misma muestra de test v2, con muchisimos menos falsos negativos que el Qwen3.5-4B (1 frente a 14), a cambio de mas falsos positivos (12), es decir, es mas conservador bloqueando. No hay modelos externos comparables de la misma tarea (guardrails NeMo `self_check`) publicados en la informacion disponible.

## Limitaciones y advertencias
- Tamanos de test muy reducidos (95 muestras) y dataset pequeno (2155 ejemplos): las metricas reportadas tienen alta incertidumbre y no garantizan generalizacion.
- Desequilibrio de errores: 12 falsos positivos frente a 1 falso negativo. El modelo bloquea de mas con cierta frecuencia, lo cual es aceptable en segun que politicas pero debe calibrarse.
- El conjunto de entrenamiento incluye 1500 ejemplos sinteticos generados: existe riesgo de sobreajuste a las plantillas de generacion.
- Solo hay datos de evaluacion reportados por el autor, sin replicacion independiente.
- La model card publica el ejemplo de uso con un ID de modelo distinto (`mnreal/qwen3.5-4b-guard-dora`), lo que sugiere copia y pega; conviene verificar el comportamiento con el ID correcto.
- Si no se desactiva el razonamiento (`enable_thinking=False`), el modelo consume tokens en las etiquetas think y puede no devolver el veredicto; la integracion debe gestionar ese caso.
- Soporte linguistico limitado a ruso e ingles: no sirve como filtro universal.
- Los pesos son `bf16`, no se han publicado cuantizaciones GGUF/GGUF Q4, por lo que el uso en hardware ajustado exige cuantizar uno mismo.
- La licencia Apache 2.0 se aplica al modelo descargado, pero el modelo base (Llama 3.1) lleva su propia licencia de comunidad; hay que verificar la compatibilidad para uso comercial en producto, ya que el autor no documenta como gestiona esa herencia.
- Modelo con 0 descargas y 0 likes: no existe validacion comunitaria que respalde el comportamiento en produccion.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v2
- Modelo de referencia del autor (mencionado en la model card, con ID distinto): https://huggingface.co/mnreal/qwen3.5-4b-guard-dora

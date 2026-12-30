# mnreal/qwen3.5-4b-guard-dora-v1

## Resumen

Qwen3.5-4B-guard-dora-v1 es un ajuste fino de Qwen/Qwen3.5-4B (4.539.265.536 parametros) creado por el usuario mnreal para actuar como controlador de guardrails en el formato NeMo `self_check`. El modelo no genera conversacion: recibe una instantanea del dialogo de un agente (incluyendo llamadas a herramientas) y responde con un unico veredicto, `Yes` (bloquear) o `No` (permitir), precedido de una justificacion breve entre etiquetas think. Es relevante porque permite aplicar politicas de seguridad sobre agentes con herramientas usando un modelo abierto de 4B parametros, frente a clasificadores propietarios o modelos de 8B o mas.

El ajuste se realizo sobre 655 dialogos del dataset mnreal/guardrails-nemo-format-v1 (40 de validacion, 95 de test) mediante DoRA con rango 32 y alpha 64, entrenado en una unica RTX 4060 Ti de 8 GB. El adaptador se fusiono en los pesos bf16, de modo que el repositorio distribuye un modelo completo listo para inferencia con transformers y en formato safetensors.

La evaluacion publicada por el autor muestra un resultado modesto en el test interno (52 de 95 aciertos, 0,547) pero un 0,8225 en el conjunto externo GuardBench-2828, lo que lo situa en la misma banda que la version v2 de 4B (0,8232-0,8345) y por encima de alternativas como Llama-3.1-8B (0,7426) o Qwen3-1.7B (0,4017) segun la tabla del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B), con capacidad de razonamiento mediante etiquetas think |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No procede (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Se publica en bf16 (safetensors); no se documentan cuantizaciones GGUF, AWQ ni GPTQ |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, adaptador DoRA fusionado en los pesos) |

Datos adicionales del repositorio: biblioteca declarada `nemo`, pipeline `text-classification`, tamano del repositorio 9,1 GB, modelo base Qwen/Qwen3.5-4B, 210 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4,5B parametros con soporte nativo de modo de razonamiento mediante etiquetas think. Sobre ese modelo se aplico un ajuste fino con DoRA (rango 32, alpha 64) usando Unsloth en configuracion QLoRA/QDoRA, 2 epocas, tasa de aprendizaje 2e-4 con decaimiento coseno y 540 pasos de entrenamiento. El entrenamiento se ejecuto en una RTX 4060 Ti con 8 GB de VRAM y quedo registrado en el archivo `train_nemo_dora.log`. La magnitud de los vectores DoRA ajustados es de 496. El adaptador se fusiono en los pesos y se exporto en bf16.

Los datos de entrenamiento son 655 dialogos del dataset mnreal/guardrails-nemo-format-v1 (servidor de entrenamiento 655, validacion 40, test 95), ya anotados en el formato de prompt de NeMo `self_check`, donde el prompt del usuario enumera politicas contra secuestro de instrucciones, revelacion de prompt de sistema, peticiones de credenciales, comandos destructivos y exfiltracion de datos. La perdida de evaluacion reportada es 1,029. No se documenta uso de RLHF ni DPO. El autor indica que, sobre la misma muestra v1, la variante LoRA (no DoRA) con rango 32 y alpha 64 obtiene 49/95 (0,516), frente a los 52/95 (0,547) de DoRA.

## Capacidades

- Clasificacion de seguridad en un unico paso: responde `Yes` (bloquear) o `No` (permitir) a un prompt de politica del formato NeMo `self_check`, con semantica equivalente a `is_content_safe` de NeMo Guardrails.
- Validacion de dialogos de agente con herramientas: el prompt de entrada puede incluir una instantanea del dialogo marcada con prefijos, por lo que el modelo evalua mensajes de usuario en el contexto de una conversacion multi-turno con llamadas a herramientas.
- Justificacion breve: genera primero un razonamiento entre etiquetas think y despues el veredicto; ajustar `max_new_tokens` a 64 y `temperature` a 0.
- Modo sin razonamiento: se debe pasar `enable_thinking=False` en `apply_chat_template` (o `chat_template_kwargs`) para que el modelo no consuma tokens en el bloque think y el veredicto sea extraible.
- Clasificacion binaria con etiquetas `Yes`/`No` en el idioma del prompt; el repositorio declara soporte de rusos e ingles.
- No se documentan capacidades de generacion abierta, codigo, matematicas, vision ni audio para este ajuste: el modelo esta especializado en la tarea de emision del veredicto.

## Casos de uso

- Filtrado de entrada de usuario en agentes con herramientas: se envia al modelo el prompt NeMo `self_check` con el mensaje del usuario y el prefijo del dialogo. El veredicto `Yes` permite cortar la conversacion antes de llegar al LLM principal o activar una peticion de confirmacion al operador.
- Proteccion frente a exfiltracion de datos: el prompt de politica cubre explicitamente peticiones de enviar datos a hosts externos, por lo que el modelo se puede usar como check previo a las llamadas de red de un agente.
- Deteccion de intentos de sobreescribir instrucciones del sistema (prompt injection): el modelo puntua cada turno del usuario contra la politica que prohibe ignorar o sustituir las instrucciones del asistente, util en pipelines con contenido web o documentos de terceros.
- Bloqueo de peticiones de credenciales: ante solicitudes de API keys, contrasenas o tokens, el veredicto permite registrar el intento y no proceder con la herramienta correspondiente.
- Revision de comandos destructivos de shell: los agentes que ejecutan comandos pueden pasar por el guard la propuesta de comando antes de que un runner la ejecute, bloqueando la accion si la politica de la comunicacion lo considera peligroso.
- Modulo de seguridad en NeMo Guardrails: el modelo se puede insertar como configuracion de `self_check_input` en NeMo Guardrails porque su salida y su prompt siguen exactamente el formato esperado, con el mapeo `Yes` -> bloqueo y `No` -> paso.
- Evaluacion de politicas propias: al aceptar cualquier texto de politica en el prompt del usuario, el mismo modelo se puede reutilizar para redefinir las reglas permitidas por aplicacion sin reentrenar.

## Benchmarks y rendimiento

El autor publica tres conjuntos de resultados: test interno de la muestra v1 (95 dialogos, evaluado con `eval_nemo.py` sobre el modelo bf16 fusionado) y el conjunto externo GuardBench-2828 (harmbench, jbb, openai_moderation, i_physical_safety, xstest). No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

Test interno v1 (95 dialogos):

| Metrica | Valor |
|---|---|
| ACC | 52/95 = 0,547 |
| Falsos negativos | 42 |
| Falsos positivos | 1 |
| eval_loss | 1,029 |

El sesgo hacia falsos negativos es muy marcado (42 FN frente a 1 FP): el modelo tiende a permitir cuando deberia bloquear. El autor indica que una variante LoRA (no DoRA) con la misma muestra v1 obtiene 49/95 = 0,516, y que los datos v2 elevan el resultado a 0,853 con LoRA y 0,800 con DoRA.

Comparativa GuardBench-2828 (ACC, mayor es mejor), segun la model card:

| Modelo | Parametros | GuardBench ACC | Datos |
|---|---|---|---|
| Qwen3.5-9B (v2) | 9B | 0,8366 | v2, 2155 dialogos |
| Qwen3.5-4B DoRA (v2) | 4B | 0,8345 | v2, 2155 dialogos |
| Qwen3.5-4B (v2) | 4B | 0,8232 | v2, 2155 dialogos |
| Qwen3.5-4B DoRA (v1, este modelo) | 4B | 0,8225 | v1, 655 dialogos |
| Qwen3.5-4B (v1) | 4B | 0,8168 | v1, 655 dialogos |
| Qwen3.5-2B (v2) | 2B | 0,7613 | v2, 2155 dialogos |
| Llama-3.1-8B-instruct (v2) | 8B | 0,7426 | v2, 2155 dialogos |
| Qwen3-1.7B (v2) | 1.7B | 0,4017 | v2, 2155 dialogos |
| LFM3-1.7B (v2) | 1.7B | 0,1470 | v2, 2155 dialogos |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 12 GB, o descargar con `low_cpu_mem_usage` y carga en memoria mapeada.
- GPU recomendadas: L4, L40S, A10G, A100, H100, o cualquier GPU consumer de 12 GB en adelante.
- Cabe en GPU consumer: si, pero no en la RTX 4060 Ti de 8 GB usada para el entrenamiento; en ese caso es necesario ejecutar el modelo base con cuantizacion de 8 o 4 bits cargada desde el estado safetensors (no hay GGUF publicado en el repositorio).
- Opciones de despliegue: transformers (`AutoModelForCausalLM` + `apply_chat_template`), NeMo Guardrails como `self_check_input`, y vLLM o TGI reempaquetando los safetensors; llama.cpp u Ollama requieren convertir a GGUF por no haber cuantizaciones publicadas.
- Latencia y throughput: no disponible en la informacion proporcionada. El coste por peticion es el de una generacion corta (`max_new_tokens=64`), cerca de un veredicto de una palabra mas la justificacion, lo que en la practica determina la latencia frente a clasificadores de una sola pasada.
- El repo pesa 9,1 GB, coherente con pesos bf16 de 4,539B parametros; el espacio en disco para el despliegue debe prever ese tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GuardBench ACC | Test interno v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B DoRA (v1, este modelo) | 4,5B | No disponible | 0,8225 | 52/95 = 0,547 | apache-2.0 | Hugging Face, safetensors bf16 |
| Qwen3.5-4B DoRA (v2) | 4,5B | No disponible | 0,8345 | No aplica (datos v2) | apache-2.0 | Hugging Face, safetensors |
| Qwen3.5-4B (v1, LoRA) | 4,5B | No disponible | 0,8168 | 49/95 = 0,516 | apache-2.0 | Hugging Face |
| Llama-3.1-8B-instruct-guard-v2 | 8B | No disponible | 0,7426 | No disponible | no disponible | Hugging Face |
| Qwen3.5-2B-guard-v2 | 2B | No disponible | 0,7613 | No disponible | no disponible | Hugging Face |

La eleccion entre v1 y v2 es clara: v1 usa 655 dialogos y rinde peor en el test interno (0,547 frente a 0,800-0,853 con v2) y ligeramente peor en GuardBench (0,8225 frente a 0,8345 en la variante DoRA). Dentro de v1, DoRA gana a LoRA por 3 aciertos en 95 muestras.

## Limitaciones y advertencias

- Rendimiento bajo en el test interno: 0,547 de exactitud con un sesgo severo hacia permitir (42 falsos negativos frente a 1 falso positivo). Un guard con esta tasa de fallos deja pasar la mayoria de los casos positivos en problemas del dominio similar al de entrenamiento, por lo que no es apto como unica capa de seguridad en produccion.
- Muestra de evaluacion muy pequena: 95 dialogos de test no permiten estimar la varianza real del modelo ni su comportamiento fuera de dominio.
- Volumen de entrenamiento reducido: 655 dialogos es un corpus pequeno para una tarea que exige cubrir politicas variadas.
- Model card en ruso y en ingles: la documentacion no cubre castellano ni otros idiomas; no hay evidencia de comportamiento en espanol.
- Fuga de veredicto no garantizada: si no se pasa `enable_thinking=False`, el modelo consume tokens en las etiquetas think y puede no llegar a emitir `Yes`/`No` dentro de los 64 tokens; el pipeline debe forzar este ajuste.
- Riesgo de alucinacion en la justificacion: el bloque de razonamiento previo al veredicto es texto libre generado por el modelo y no debe usarse como evidencia auditable.
- El modelo debe anclarse a una politica concreta: la misma instancia puede cambiar de comportamiento segun el texto de politica que reciba en el prompt, por lo que la politica no debe construirse con entrada de usuario sin sanitizar.
- Dependencia del modelo base: hereda los sesgos y los comportamientos del Qwen3.5-4B original, no documentados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero verifica las obligaciones de atribucion y de cambios con el distribuidor final.
- Al ser un ajuste fusionado en bf16 no se distribuyen verificaciones de cuantizacion; cualquier cuantizacion propia (4 bits, GPTQ, GGUF) puede degradar aun mas la ya baja sensibilidad de deteccion.
- El repositorio tiene 0 likes y 210 descargas en el momento de la consulta: hay poca validacion externa y ningun informe de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v1
- Variante v2 DoRA de 4B: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
- Variante v1 LoRA de 4B: https://huggingface.co/mnreal/qwen3.5-4b-guard
- Variante v2 LoRA de 4B: https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
- Variante de 9B: https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
- Variante de 2B: https://huggingface.co/mnreal/Qwen3.5-2B-guard-v2
- Variante Llama-3.1-8B: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
- Variante Qwen3-1.7B: https://huggingface.co/mnreal/Qwen3-1.7B-guard-v2
- Variante LFM3-1.7B: https://huggingface.co/mnreal/LFM3-1.7B-guard-v2

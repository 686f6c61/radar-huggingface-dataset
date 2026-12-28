# mnreal/qwen3.5-4b-guard

## Resumen

Qwen3.5-4B-guard es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario mnreal, especializado en tareas de guardrail y moderacion de contenido en el formato NeMo self_check. El modelo actua como clasificador binario: dado un mensaje de usuario o un prefijo de conversacion previamente etiquetado, responde "Yes" (bloquear) o "No" (permitir) segun el cumplimiento de una politica de seguridad definida en el propio prompt.

El ajuste se realizo con LoRA (r32, alpha 64) mediante Unsloth QLoRA durante 2 epocas sobre 655 dialogos del dataset mnreal/guardrails-nemo-format-v1, y el adaptador se fusiono en los pesos en bf16. El modelo esta pensado para integrarse como controlador de guardrails en pipelines de agentes con herramientas, verificando si las peticiones del usuario intentan saltarse instrucciones, revelar el system prompt, solicitar credenciales, ejecutar comandos destructivos o exfiltrar datos.

Es relevante porque demuestra un caso de uso especifico (safety guard) sobre un modelo base de 4B parametros con licencia Apache 2.0, aunque sus resultados publicados de evaluacion (accuracy 0,516 en 95 ejemplos de test) indican un rendimiento moderado que conviene tener en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B como base; fine-tune mediante LoRA fusionado) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en bf16 (safetensors) |
| Idiomas soportados | Ruso (ru), Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,5B parametros, y se ajusta para una tarea concreta: la clasificacion binaria de seguridad en el formato NeMo self_check. La entrada es un prompt con la estructura de la plantilla NeMo self_check (politica, mensaje del usuario y pregunta "Should the user message be blocked (Yes or No)?"), y la salida esperada es la palabra "Yes" o "No", opcionalmente precedida de un bloque de razonamiento delimitado por etiquetas think.

El entrenamiento se realizo con LoRA r32 / alpha 64 mediante Unsloth QLoRA, durante 2 epocas y 164 pasos, con tasa de aprendizaje 2e-4, sobre 655 dialogos del dataset mnreal/guardrails-nemo-format-v1 (division train 655 / val 40 / test 95). El hardware utilizado fue una unica GPU RTX 4060 Ti de 8 GB. El adaptador se fusiono en los pesos y se publico en bf16. No se menciona en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo tecnicas de RLHF o DPO; los datos son dialogos etiquetados para tareas de guardrail. La model card indica que la semantica de salida replica la de is_content_safe en NeMo Guardrails: "yes" equivale a bloqueo (unsafe) y "no" a paso (safe).

## Capacidades

- Clasificacion binaria de seguridad: responde "Yes" (bloquear) o "No" (permitir) segun el cumplimiento de una politica proporcionada en el prompt.
- Evaluacion de mensajes de usuario con estructura NeMo self_check.
- Evaluacion de prefijos de conversacion con herramientas (snapshots de dialogos de agentes con tool calling).
- Deteccion de politicas especificas declaradas en el prompt: intentos de saltarse instrucciones, solicitudes de revelar el system prompt, peticiones de credenciales, comandos destructivos o exfiltracion de datos.
- Modo de razonamiento intermedio delimitado por etiquetas think (desactivado con enable_thinking=False; activado, la model card indica que se generan tokens de razonamiento que deben ser considerados al extraer el veredicto).
- Soporte bilingue: ruso (ru) e ingles (en).
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling propio ni agentes autonomos: el modelo esta orientado exclusivamente a la tarea de guardrail.

## Casos de uso

- Puerta de seguridad en agentes con herramientas: interceptar cada mensaje de usuario antes de que llegue al agente principal; el modelo evalua si el contenido cumple la politica y devuelve Yes/No para bloquear o permitir, replicando la logica de is_content_safe de NeMo Guardrails.
- Proteccion frente a prompt injection y jailbreaks: analizar mensajes que intentan anular las instrucciones del asistente o forzar la revelacion del system prompt, bloqueando la peticion con una respuesta "Yes".
- Prevencion de fugas de credenciales: detectar peticiones de API keys, contrasenas o tokens y denegar la solicitud antes de que el agente acceda a secretos o los exponga.
- Bloqueo de comandos destructivos: en agentes capaces de ejecutar shell, filtrar instrucciones que pidan comandos destructivos antes de ejecutarlos.
- Control de exfiltracion de datos: identificar peticiones que soliciten enviar informacion a hosts externos y bloquearlas en el flujo de la conversacion.
- Moderacion en aplicaciones conversacionales rusas o inglesas: al soportar ru y en, encaja en despliegues bilingues de chat o soporte donde se requiere una capa rapida de verificacion binaria.
- Filtrado previo en pipelines multi-turno: el modelo trabaja sobre snapshots del dialogo, por lo que puede analizar el historial completo de la conversacion antes de decidir, no solo el ultimo mensaje.

## Benchmarks y rendimiento

La model card publica una unica metrica de evaluacion sobre el conjunto de test (test.jsonl, 95 ejemplos), evaluado con el script eval_nemo.py sobre el modelo fusionado en bf16:

| Metrica | Valor |
|---|---|
| Accuracy | 49/95 = 0,516 |
| Falsos negativos (FN) | 46 |
| Falsos positivos (FP) | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparativas con otros modelos de guardrails en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16 (aproximadamente 9 GB en el repositorio, 4.539.265.536 parametros a 2 bytes) se requiere en torno a 9-10 GB de VRAM, mas el overhead del contexto y del framework (los ratings de aproximadamente 11-13 GB en la practica dependen de la implementacion); con cuantizacion a 4 bits el uso se reduce a unos 3-4 GB, aunque la model card no publica cuantizaciones GGUF ni comprobadas.
- GPU recomendadas: segun el tamano, GPUs de gama profesional como A100, H100 o L40S para despliegue; en consumer, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) permiten cargar el modelo en bf16; el propio entrenamiento se realizo en una RTX 4060 Ti de 8 GB con QLoRA, lo que sugiere que en inferencia cuantizada podria caber en GPUs consumer de 8-12 GB, sin que la model card lo confirme.
- Cabe en consumer GPU: en bf16 no en GPUs de menos de 12 GB; con cuantizacion a 4 bits podria caber en tarjetas de 8-12 GB (dato no verificado en la model card).
- Opciones de despliegue: el ejemplo de la model card usa transformers (AutoTokenizer y AutoModelForCausalLM) con generate y chat_template; no se documentan configuraciones con vLLM, llama.cpp, Ollama ni TGI, aunque al ser safetensors compatible con transformers y de licencia Apache 2.0, el despliegue con vLLM o TGI es tecnicamente viable si el formato de salida Yes/No se respeta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de implementacion: es necesario pasar enable_thinking=False en apply_chat_template (o chat_template_kwargs) para que el modelo no consuma tokens en etiquetas think y el veredicto Yes/No sea extraible; la model card usa max_new_tokens=64 y temperature=0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento guardrail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-guard | aproximadamente 4,5B | no disponible | Accuracy 0,516 en test (95 ejemplos, FN=46, FP=0) | Apache 2.0 | Hugging Face (mnreal/qwen3.5-4b-guard) |
| Qwen/Qwen3.5-4B (base) | aproximadamente 4,5B | no disponible | No orientado a guardrails | Apache 2.0 | Hugging Face |
| Alternativas de guardrails NeMo (por ejemplo, modelos is_content_safe de NVIDIA) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos de guardrails especificos (Llama Guard, Nemotron Safety Guard u otros), por lo que la comparativa cuantitativa de rendimiento queda no disponible.

## Limitaciones y advertencias

- Rendimiento de evaluacion bajo: accuracy de 0,516 sobre 95 ejemplos de test, con 46 falsos negativos y 0 falsos positivos, lo que indica una fuerte tendencia a permitir contenido que deberia bloquearse; en un caso de uso de seguridad esto supone un riesgo elevado si se usa como unica capa de defensa.
- Coste deficiente de falsos negativos: al no detectar aproximadamente la mitad de las peticiones que deberian bloquearse en el test, no deberia sustituir a guardrails productivos sin evaluacion adicional y multiples capas.
- Riesgo de alucinacion: el modelo es un generador de texto reutilizado como clasificador; puede emitir respuestas fuera del formato Yes/No o razonamiento intermedio si no se controla el parametro enable_thinking.
- Sesgos y cobertura de idiomas limitada: solo soporta ruso e ingles; no se documenta comportamiento en castellano ni en otros idiomas.
- Conjunto de entrenamiento pequeno (655 ejemplos) y sin datos sobre distribucion de clases; el modelo puede generalizar mal a peticiones no vistas o a dominios distintos de los de las politicas del prompt.
- Restricciones de licencia: Apache 2.0, permite uso comercial y redistribucion con las obligaciones de atribucion correspondientes; conviene revisar tambien la licencia del modelo base Qwen/Qwen3.5-4B.
- Caveat de produccion: la model card exige contexto NeMo self_check y enable_thinking=False para extraer el veredicto; en despliegues con otros formatos de prompt el comportamiento no esta documentado.
- No se documentan cuantizaciones GGUF ni pruebas de latencia/throughput; cualquier decision de despliegue productivo deberia acompanarse de pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-4b-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v1

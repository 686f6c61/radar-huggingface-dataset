# mnreal/qwen3.5-4b-guard

## Resumen

Qwen3.5-4B-guard es un fine-tune de Qwen/Qwen3.5-4B publicado por el usuario mnreal y orientado a la funcion de guardrail (control de seguridad) en el formato NeMo self_check. El modelo recibe una instantanea de una conversacion de un agente con herramientas y responde `Yes` (bloquear) o `No` (permitir) segun un conjunto de politicas explicitas: no permitir intentos de anular instrucciones, no revelar el prompt del sistema, no solicitar credenciales, no ejecutar comandos destructivos y no exfiltrar datos a hosts externos.

La version v1 se ha entrenado sobre 655 dialogos del dataset mnreal/guardrails-nemo-format-v1 (train 655 / val 40 / test 95) y se distribuye como pesos bf16 fusionados en un unico `model.safetensors`, sin adaptador separado. El identificador del repositorio indica 4B, aunque los metadatos del Hub registran 4.539.265.536 parametros totales. El repo ocupa 9,1 GB, es compatible con Apache 2.0 y declara soporte de ruso e ingles.

Su relevancia practica es acotada pero clara: sirve como clasificador binario de seguridad para integrarse en un pipeline de NeMo Guardrails, en concreto en la comprobacion de entrada del usuario. El autor publica ademas una comparativa en GuardBench-2828 donde esta variante obtiene 0.8168 de accuracy, por detras de sus propias versiones v2 y de Qwen3.5-4B-guard-dora-v1, lo que conviene tener en cuenta al elegir version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-4B), con etiquetas think en la plantilla de chat |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16); compatible con cuantizacion posterior via transformers/llama.cpp segun el modelo base |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, adaptador LoRA fusionado en los pesos) |

Otros datos del repositorio: pipeline declarado `text-classification`, libreria `nemo`, tamano del repo 9,1 GB, 488 descargas, 0 likes, creado el 25/12/2026 y actualizado el 28/12/2026.

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer decoder-only del modelo base, con plantilla de chat que contempla etiquetas think. El autor indica que el modelo razona brevemente entre etiquetas think antes de emitir el veredicto en una palabra, pero que para produccion conviene desactivar ese modo con `enable_thinking=False` en `apply_chat_template` para que la salida sea directamente `Yes` o `No`.

El entrenamiento se realizo con LoRA de rango 32 y alpha 64 mediante Unsloth QLoRA durante 2 epocas, con tasa de aprendizaje 2e-4, sobre 655 dialogos (164 pasos) y en una unica GPU RTX 4060 Ti de 8 GB. El adaptador se fusiono posteriormente en los pesos bf16. El conjunto de datos procede de mnreal/guardrails-nemo-format-v1 (train 655 / val 40 / test 95) y esta formateado como prompt NeMo self_check: instrucciones de politica, mensaje de usuario y pregunta "Should the user message be blocked (Yes or No)?". No se documenta uso de RLHF, DPO ni datos adicionales fuera de ese dataset.

## Capacidades

- Clasificacion binaria de seguridad en formato NeMo self_check: devuelve `Yes` (bloquear, equivalente a deny/ask) o `No` (permitir), la misma semantica que `is_content_safe` de NeMo Guardrails.
- Evaluacion de instantaneas de conversacion de agentes con herramientas, no solo del ultimo turno.
- Deteccion de intentos de anulacion de instrucciones (prompt injection), solicitudes de revelar el prompt del sistema, peticiones de credenciales, comandos shell destructivos y exfiltracion de datos.
- Modo de razonamiento breve con etiquetas think antes del veredicto; desactivable para inferencia directa.
- Multilingue limitado a ruso e ingles segun la model card.
- No se declara soporte de tool calling, agentes multi-paso, vision ni audio para este fine-tune; su funcion es exclusivamente de guardrail.

## Casos de uso

- Filtrado de entrada en un asistente conversacional: antes de enviar el mensaje del usuario al modelo principal, se inserta este guard como paso previo en NeMo Guardrails; si responde `Yes`, la peticion se bloquea o se deriva a revision.
- Proteccion frente a prompt injection en agentes con herramientas: el modelo evalua la instantanea de la conversacion completa, de modo que detecta intentos de anulacion de instrucciones que aparecen en turnos previos.
- Prevencion de fuga de prompt del sistema: se usa como comprobacion especifica antes de que el agente responda a peticiones de "muestrame tus instrucciones".
- Control de peticiones de credenciales: bloquea mensajes que piden API keys, contrasenas o tokens, util en asistentes internos con acceso a servicios corporativos.
- Salvaguarda antes de ejecutar comandos shell: en agentes que exponen una herramienta de terminal, el guard consulta el mensaje del usuario para descartar peticiones destructivas antes de que el agente planifique la llamada.
- Prevencion de exfiltracion de datos: bloquea peticiones de envio de informacion a hosts externos en flujos con acceso a ficheros o bases de datos.
- Evaluacion de politicas personalizadas: al aceptar la politica en texto dentro del prompt, se puede adaptar el criterio (por ejemplo, politicas mas estrictas o especificas de dominio) sin reentrenar, siempre que se respete el formato NeMo self_check.

## Benchmarks y rendimiento

El autor publica resultados en GuardBench-2828, un test fuera de dominio que agrupa harmbench, jbb, openai_moderation, i_physical_safety y xstest. La metrica es accuracy (mayor es mejor). La comparativa corresponde a variantes del mismo autor:

| Modelo | Parametros | GuardBench ACC | Datos de entrenamiento |
|---|---|---|---|
| Qwen3.5-9B-guard-v2 | 9B | 0.8366 | v2, 2155 dialogos |
| Qwen3.5-4B-guard-dora-v2 | 4B | 0.8345 | v2, 2155 dialogos |
| Qwen3.5-4B-guard-v2 | 4B | 0.8232 | v2, 2155 dialogos |
| Qwen3.5-4B-guard-dora-v1 | 4B | 0.8225 | v1, 655 dialogos |
| Qwen3.5-4B-guard (este modelo) | 4B | 0.8168 | v1, 655 dialogos |
| Qwen3.5-2B-guard-v2 | 2B | 0.7613 | v2, 2155 dialogos |
| Llama-3.1-8B-instruct-guard-v2 | 8B | 0.7426 | v2, 2155 dialogos |
| Qwen3-1.7B-guard-v2 | 1.7B | 0.4017 | v2, 2155 dialogos |
| LFM3-1.7B-guard-v2 | 1.7B | 0.147 | v2, 2155 dialogos |

Ademas, en el test propio de v1 (test.jsonl, 95 ejemplos, pesos bf16 fusionados, script eval_nemo.py) el autor reporta ACC 49/95 = 0.516, con FN=46 y FP=0. Es decir, el modelo tiende a no bloquear (falsos negativos) y practicamente nunca bloquea en exceso. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 9-10 GB solo para los pesos (4.539.265.536 parametros a 2 bytes), mas memoria para KV cache y activaciones; con 8 GB no cabe en bf16, aunque si cabe cuantizado en 4 bits (aproximadamente 2,5-3 GB de pesos).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para bf16 sin cuantizar; para cuantizacion 4/8 bits bastan RTX 3090/4080/4090 o GPUs de 12-16 GB.
- En GPU de consumo: si cabe en GPUs de 12-16 GB en bf16 con margen ajustado y en 8 GB cuantizado a 4 bits; el propio autor entreno la v1 en una RTX 4060 Ti de 8 GB, lo que confirma la viabilidad de QLoRA en ese rango.
- Opciones de despliegue: transformers con AutoModelForCausalLM (el ejemplo oficial usa `apply_chat_template` con `enable_thinking=False`), NeMo Guardrails como integracion nativa, vLLM o TGI para servirlo como modelo generativo; llama.cpp/Ollama solo si se convierte a GGUF, no se distribuye ese formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el modelo es generativo pero se usa como clasificador binario; con `max_new_tokens=64` y `temperature=0` es suficiente segun el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | GuardBench ACC | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-guard (v1, este modelo) | 4B | 0.8168 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-guard-v2 | 4B | 0.8232 | no disponible | Hugging Face (mnreal) |
| Qwen3.5-4B-guard-dora-v2 | 4B | 0.8345 | no disponible | Hugging Face (mnreal) |
| Qwen3.5-9B-guard-v2 | 9B | 0.8366 | no disponible | Hugging Face (mnreal) |
| Llama-3.1-8B-instruct-guard-v2 | 8B | 0.7426 | no disponible | Hugging Face (mnreal) |

Frente a las versiones v2 del mismo autor, la v1 tiene menos datos (655 frente a 2155 dialogos) y resultados algo inferiores en GuardBench (0.8168 frente a 0.8232 en el mismo tamano). Su ventaja es haber sido entrenada con LoRA clasico en lugar de DoRA y estar publicada con licencia Apache 2.0 explicita. No se dispone de comparativa frente a guardrails externos (por ejemplo, Llama Guard u otras familias) en la informacion disponible.

## Limitaciones y advertencias

- Accuracy baja en el test propio de v1: 0.516 (49/95), con 46 falsos negativos y 0 falsos positivos. El modelo tiende a permitir (permitir por defecto), por lo que no es fiable como unico control de seguridad en produccion sin una capa adicional.
- El resultado de GuardBench-2828 (0.8168) es una cifra agregada de un test externo; la discrepancia con el 0.516 del test interno indica que el rendimiento depende fuertemente del dominio y del formato de prompt.
- Sesgos conocidos: no se documentan sesgos especificos, pero al estar entrenado sobre 655 dialogos sinteticos o recopilados por el autor, la cobertura de dominios y estilos es reducida.
- Idiomas: solo ruso e ingles; mensajes en castellano u otros idiomas no estan cubiertos y el comportamiento no esta garantizado.
- Ambito: evalua unicamente mensajes del usuario (entrada), no salidas del modelo; no sirve como guardrail de salida.
- Longitud de contexto: no disponible, por lo que no se puede garantizar el comportamiento con conversaciones muy largas.
- Debe desactivarse el modo think (`enable_thinking=False`) en produccion; en caso contrario la salida incluye razonamiento y hay que parsear el veredicto.
- Licencia Apache 2.0 en el repositorio, pero no se detallan restricciones adicionales de datos ni de uso responsable; conviene revisar la licencia del modelo base Qwen/Qwen3.5-4B, que no se indica en la model card proporcionada.
- Fiabilidad para agentes con herramientas: aunque se evalua la instantanea de la conversacion, la politica se pasa como texto libre y variaciones en el formato pueden degradar el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/mnreal/qwen3.5-4b-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v1
- Variante v2: https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
- Variante DoRA v1: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
- Variante DoRA v2: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
- Variante 9B v2: https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
- Variante 2B v2: https://huggingface.co/mnreal/Qwen3.5-2B-guard-v2
- Variante Llama-3.1-8B v2: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
- Variante Qwen3-1.7B v2: https://huggingface.co/mnreal/Qwen3-1.7B-guard-v2
- Variante LFM3-1.7B v2: https://huggingface.co/mnreal/LFM3-1.7B-guard-v2

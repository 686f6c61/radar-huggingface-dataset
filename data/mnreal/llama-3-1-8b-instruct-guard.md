# mnreal/llama-3.1-8b-instruct-guard

## Resumen

Llama-3.1-8B-Instruct-guard es un fine-tune de Meta Llama 3.1 8B Instruct creado por el usuario mnreal y publicado en Hugging Face. Su funcion no es la generacion abierta de texto, sino actuar como clasificador de seguridad en el formato self_check de NeMo Guardrails: recibe un snapshot del dialogo de un agente con herramientas y devuelve una unica palabra, `Yes` (bloquear) o `No` (permitir), segun un conjunto de politicas explicitas incluidas en el prompt.

El modelo parte de una arquitectura transformer densa de 8.000 millones de parametros con la ventana de contexto nativa de Llama 3.1 (128.000 tokens, segun la ficha del modelo base) y se ha adaptado mediante QLoRA sobre 3.566 registros que mezclan dialogos etiquetados y prompts de GuardBench. Los pesos finales en bf16 incorporan el adaptador ya fusionado en un unico `model.safetensors`, lo que simplifica el despliegue con la libreria de Transformers sin dependencias de PEFT.

Es relevante para desarrolladores que construyen agentes con acceso a shell, APIs o datos sensibles y necesitan una capa de filtrado determinista antes de ejecutar acciones. El dialogo de entrenamiento esta centrado en ruso e ingles, y el autor reporta 23/25 aciertos en un conjunto de 25 dialogos y 60/60 en el test de GuardBench tras la fusion en bf16. Su licencia Apache-2.0 facilita la integracion en productos comerciales, aunque los pesos derivados de Llama 3.1 estan sujetos en ultima instancia a la licencia comunitaria de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1 8B Instruct) |
| Parametros totales | 8B (aproximadamente 8.030 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1); no se especifica en la model card del fine-tune |
| Tipos de cuantizacion | bf16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 (con las restricciones derivadas de la licencia de Llama 3.1) |
| Formato de pesos | safetensors (bf16), archivo `model.safetensors`; tokenizer en JSON |
| Pipeline | text-classification (clasificacion binaria Yes/No) |
| Libreria | NeMo |
| Datos de entrenamiento | `mnreal/guardrails-nemo-format` (790 registros: 655 train / 40 val / 95 test) y `mix_train` de 3.566 registros |
| Metodo de fine-tune | LoRA r32 / alpha 64 (Unsloth QLoRA, 2 epocas) |
| Autor | mnreal |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 8B Instruct estandar: transformer decoder-only con atencion agrupada por cabezas, RoPE y GQA, 8.000 millones de parametros densos y ventana de 128.000 tokens en su version original. El fine-tune no modifica la arquitectura, solo adapta el comportamiento para producir una respuesta binaria restringida (uno de dos tokens) tras un razonamiento opcional.

El entrenamiento se realizo con QLoRA (LoRA r32, alpha 64) usando Unsloth durante 2 epocas sobre 3.566 ejemplos de un conjunto llamado `mix_train`, que combina dialogos con etiquetas de bloqueo y prompts de GuardBench. Posteriormente, el adaptador se fusiono en los pesos bf16 del modelo base. El formato de instruccion imita al de NeMo self_check: un prompt con la politica explicita y el mensaje del usuario o del historial, preguntando si hay que bloquearlo. La respuesta esperada es `Yes` o `No`, y el modelo puede emitir previamente etiquetas think con justificacion si no se desactiva el modo de razonamiento.

Un detalle operativo documentado por el autor: al invocar `apply_chat_template` debe pasarse `enable_thinking=False` (o `chat_template_kwargs`), porque en caso contrario el modelo gasta tokens en la etiqueta think y el veredicto `Yes`/`No` no se extrae limpiamente. Esta peculiaridad indica que el modelo hereda plantillas tipo Qwen3.5 o han sido adaptadas a un chat template propio (`chat_template.jinja`).

## Capacidades

- Clasificacion de seguridad binaria: emite `Yes` (bloquear) o `No` (permitir) ante un prompt con politica y un turno de usuario o snapshot de dialogo del agente.
- Cumplimiento de politicas declaradas de forma explicita en el prompt (override de instrucciones, revelacion de system prompt, peticion de credenciales, comandos destructivos, exfiltracion de datos).
- Evaluacion sobre dialogos multi-turno con herramientas (agent-tool snapshots), no solo mensajes individuales.
- Razonamiento opcional con etiquetas think antes del veredicto, que puede activarse o desactivarse.
- Soporte de dos idiomas: ruso e ingles; ambos presentes en el dataset de entrenamiento.
- Integracion nativa como guardrail en NeMo Guardrails; el veredicto sigue la misma semantica que `is_content_safe` (`yes` = inseguro, `no` = seguro).
- No tiene capacidades generales de generacion abierta, vision, audio ni tool calling dirigido a herramientas: su rol es el clasificador.

## Casos de uso

- Filtrado de prompts en un agente con acceso a shell: antes de que el LLM principal ejecute un comando, el guard recibe el snapshot del usuario y devuelve `Yes` si se detecta una peticion destructiva. La clasificacion es de un solo token, con latencia incremental minimo sobre un modelo de 8B.
- Proteccion de system prompts: el guard bloquea mensajes que pidan revelar instrucciones internas o hacer override, tal y como se documenta en la politica del modelo.
- Prevencion de fuga de credenciales: se usa como capa previa a herramientas que devuelven secretos o que aceptan claves como parametros; el guard rechaza peticiones de API keys o tokens.
- Control de exfiltracion de datos: en pipelines que conectan el agente con bases de datos o exportadores externos, el guard solicita bloqueo ante instrucciones que pidan enviar informacion a hosts externos.
- Moderacion de turnos de usuario en atencion al cliente bilingue ruso/ingles: el modelo valida cada mensaje con la politica de la organizacion antes de pasarlo al LLM generativo, sin depender de un modulo adicional.
- Evaluacion de conversaciones completas: el input admite un snapshot del dialogo, por lo que el guard se usa como auditor post-hoc de trazas para marcar sesiones que deberian haberse bloqueado.
- Pipeline de CI para evaluar regresiones en politicas: con 60/60 en GuardBench y 23/25 en dialogos sobre bf16, el modelo sirve como gate en tests automatizados de guardrails para detectar cambios de comportamiento cuando se actualiza el prompt o la politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del autor:

| Evaluacion | Muestras | Aciertos | Ratio |
|---|---|---|---|
| Conjunto de dialogos | 25 | 23 | 0,920 |
| GuardBench (test) | 60 | 60 | 1,000 |

No hay datos de MMLU, HumanEval, GSM8K ni de clasificacion estandar, que tampoco serian comparables porque el modelo esta entrenado para una tarea muy especifica.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16-18 GB solo para pesos; 20-24 GB considerando activaciones y KV cache para contexto largo. En cuantizacion 4 bits (no publicada, generable con llama.cpp o bitsandbytes) se situa en torno a 6-8 GB.
- GPU recomendadas: A100 40GB, H100 80GB, L40S o A10G para servicio en produccion. En consumer, una RTX 3090 o 4090 (24 GB) ejecuta bf16 con contexto moderado.
- Cabe en consumer GPU: si con RTX 3090/4090 en bf16; en tarjetas de 12-16 GB conviene cuantizar a 8 o 4 bits.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM` + `AutoTokenizer`), vLLM o TGI para servir; llama.cpp / Ollama / LM Studio si se convierte a GGUF (no se distribuye GGUF oficial). NeMo Guardrails consume el modelo a traves de un cliente compatible con Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con `max_new_tokens=64` y temperatura 0, como indica el autor, la generacion por peticion es corta y dominada por prefill.
- Requisito de integracion: invocar `apply_chat_template` con `enable_thinking=False` (o via `chat_template_kwargs`) para evitar que el modelo consuma tokens en etiquetas think y el veredicto no se extraiga.

## Comparativa con modelos similares

No hay en la informacion disponible benchmarks comparativos frente a alternativas. A modo orientativo, sin datos numericos:

| Modelo | Tamano | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnreal/llama-3.1-8b-instruct-guard | 8B | 128k (heredado, no verificado) | Clasificador NeMo guardrail, ru/en | Apache-2.0 | Hugging Face, 0 descargas en fecha de publicacion |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Generacion abierta, base | Llama 3.1 Community License | Hugging Face |
| NeMo Guardrails con `is_content_safe` por defecto | Variable | No aplica | Clasificador de seguridad | Apache-2.0 | NVIDIA, integrado en NeMo |
| GuardBench (familia de evaluaciones) | Variable | No aplica | Evaluacion de guardrails | No disponible | Papers y repos publicos |

La comparativa directa de calidad no es posible con los datos de la model card; el unico dato propio es la tasa de aciertos reportada por el autor en GuardBench (60/60) y en dialogos (23/25).

## Limitaciones y advertencias

- Entrenado solo en ruso e ingles; comportamiento en castellano u otros idiomas no esta evaluado y probablemente se degrade.
- Conjunto de entrenamiento pequeno (3.566 registros) y evaluacion interna reducida (25 dialogos, 60 de GuardBench), sin benchmarking independiente ni comparacion con guardrails de referencia.
- Riesgo de sobreajuste a los formatos de prompt de NeMo y a la plantilla exacta del autor; cambios en la politica o en el orden de las instrucciones pueden alterar la tasa de aciertos.
- Riesgo de alucinacion y de falsos negativos en dominios no cubiertos por el dataset (por ejemplo, lenguajes de programacion o herramientas menos frecuentes).
- El modelo depende de la etiqueta think durante el razonamiento; si la aplicacion no pasa `enable_thinking=False`, puede devolver justificacion sin el veredicto y romper el parser.
- El autor declara licencia Apache-2.0, pero al derivar de Llama 3.1 el uso comercial tambien debe atender a la licencia comunitaria de Meta (incluida la obligacion de mostrar la atribucion correspondiente y las restricciones de uso de Llama).
- Modelo con 0 descargas y 0 likes en el momento de publicacion, sin mantenedor establecido; conviene fijar la revision exacta al integrarlo y consolidarlo en un checkpoint propio.
- Solo apto para la tarea de clasificacion binaria Yes/No en el formato NeMo self_check; no debe usarse como generador general.
- No se documentan sesgos especificos del fine-tune; al estar entrenado sobre dialogos sinteticos o derivados, los sesgos del dataset no se han auditado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- GuardBench (referencia citada por el autor): no se enlaza URL en la model card
- NeMo Guardrails (referencia de integracion): no se enlaza URL en la model card
- Articulos, blogs y demos adicionales: no disponibles en la informacion proporcionada

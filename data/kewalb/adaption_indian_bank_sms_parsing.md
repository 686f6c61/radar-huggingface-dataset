# Kewalb/adaption_indian_bank_sms_parsing

## Resumen

`adaption_indian_bank_sms_parsing` es un adaptador LoRA (PEFT) publicado por el usuario Kewalb sobre el modelo base `Qwen/Qwen3.5-2B`. No es un modelo completo, sino un conjunto de pesos adicionales que se cargan y fusionan sobre el modelo base para especializarlo en el parseo de mensajes SMS bancarios indios, una tarea de extraccion estructurada de informacion dentro del dominio de finanzas personales.

El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con AutoScientist de Adaption Labs, sobre un conjunto de 6.596 filas de datos adaptados con distribucion 100% personal-finance. El entrenamiento utiliza LoRA con rango 32 y alpha 64, aplicado a los modulos de proyeccion de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), en precision BF16 mixta con pesos maestros FP32.

Su relevancia es limitada pero concreta: demuestra un flujo de adaptacion de bajo coste sobre un modelo de 2B para una tarea de dominio muy especifico, con un tamano de repositorio de 0,1 GB. No obstante, los resultados publicados son debiles (48% de win rate frente al modelo base en el dominio evaluado), por lo que debe considerarse un experimento o prototipo mas que un adaptador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA; modelo base de 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (adaptador guardado en FP32; el modelo base admite las cuantizaciones que soporte Qwen3.5-2B) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un modelo base de 2.000 millones de parametros de la familia Qwen3.5. La adaptacion se realiza con LoRA de rango 32 y alpha 64, con dropout 0,05, sobre los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento es SFT en formato chat (`data_format: chat`), con 4 epocas, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y `train_on_inputs: false`. Se realizaron 5 evaluaciones durante el entrenamiento.

Los pesos entrenables se mantienen como master weights en FP32 y el adaptador se guarda directamente en FP32 sin cuantizacion, mientras que el entrenamiento se ejecuta en precision mixta BF16. El conjunto de entrenamiento contiene 6.596 filas de datos adaptados, con distribucion 100% personal-finance, orientado al parseo de SMS bancarios indios. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO (el metodo indicado es unicamente SFT).

## Capacidades

- Generacion de texto y extraccion de informacion estructurada a partir de mensajes SMS bancarios.
- Parseo de transacciones y datos financieros dentro del dominio personal-finance.
- Conversacion en formato chat (el adaptador se entreno con `data_format: chat`).
- Capacidad multilingue limitada: el campo de idiomas declara unicamente `en`, aunque la tarea objetivo son SMS bancarios indios, que en la practica suelen estar en ingles o en transliteraciones.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Parseo de SMS bancarios para extraccion de transacciones: el adaptador puede recibir el texto de un SMS de un banco indio y devolver campos estructurados (importe, comercio, fecha, tipo de operacion), que es exactamente la tarea para la que se entreno.
- Clasificacion de notificaciones financieras en pipelines de ingestion: integrar el adaptador en un flujo que lea SMS entrantes y los etiquete antes de almacenarlos en una base de datos de finanzas personales.
- Alimentacion de agregadores de finanzas personales: usar el modelo para convertir mensajes no estructurados en registros normalizados que luego se consolidan en una vista unica de gastos.
- Deteccion de cargos y alertas en tiempo real: desplegar el adaptador en un servicio ligero que procese cada SMS al llegar y dispare notificaciones o alertas de gasto.
- Preprocesado para analitica de gasto: generar un dataset estructurado a partir de historicos de SMS para alimentar cuadros de mando o modelos de prediccion de gasto.
- Prototipado de asistentes financieros personales: usar el adaptador como componente de extraccion dentro de un asistente que responda preguntas sobre el historial de transacciones del usuario.
- Evaluacion de tecnicas de adaptacion LoRA: servir como ejemplo reproducible de un flujo AutoScientist sobre un modelo de 2B para tareas de dominio muy acotado.

## Benchmarks y rendimiento

El unico dato publicado es el win rate frente al modelo base en el dominio evaluado:

| Dominio | Win rate vs. modelo base |
|---|---|
| personal-finance | 48% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Un win rate del 48% indica que, en la evaluacion realizada, el adaptador no supera de forma consistente al modelo base, lo que sugiere que el ajuste no ha producido una mejora clara en la tarea objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 2B, el requisito viene determinado por Qwen3.5-2B y la cuantizacion elegida (el adaptador en si ocupa una fraccion pequena del repositorio de 0,1 GB).
- GPU recomendadas: no disponible en la informacion proporcionada. Un modelo de 2B es, en principio, desplegable en GPUs de consumo, pero no se documentan modelos concretos.
- Cabe en GPU consumer: no confirmado en la informacion disponible; depende del modelo base y de la cuantizacion.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` + `peft` + `accelerate`, con fusion de pesos mediante `merge_and_unload()` para inferencia mas rapida. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, este adaptador se compara con el propio modelo base `Qwen/Qwen3.5-2B` (sin adaptar), frente al cual obtiene un 48% de win rate en personal-finance. No se han identificado otros adaptadores LoRA comparables para parseo de SMS bancarios indios en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_indian_bank_sms_parsing | Adaptador LoRA sobre base 2B | no disponible | 48% win rate vs. base (personal-finance) | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | linea base de referencia | no disponible | Hugging Face |
| Alternativas de parseo de SMS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El win rate del 48% frente al modelo base indica que el adaptador no mejora de forma consistente al base en la evaluacion publicada; no es un artefacto listo para produccion.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha, lo que apunta a un experimento reciente sin validacion externa.
- La licencia es `other`, sin texto de licencia especificado en la informacion disponible; es necesario revisar los terminos antes de cualquier uso comercial.
- El campo de idiomas declara unicamente `en`, pese a que la tarea objetivo son SMS bancarios indios, que pueden incluir transliteraciones o texto en otros idiomas; el soporte real para esos casos no esta documentado.
- No se documenta la longitud de contexto efectiva ni el comportamiento del adaptador con entradas largas.
- Riesgo de alucinacion en la extraccion de campos: al ser un modelo de 2B ajustado con SFT y sin datos de evaluacion de precision por campo, no hay garantia de exactitud en importes, fechas o comercios.
- El adaptador se guarda en FP32, lo que incrementa ligeramente el espacio frente a un guardado en BF16, aunque el impacto es pequeno dado el tamano del repositorio.
- No hay informacion sobre sesgos, datos de entrenamiento mas alla de la distribucion de dominio, ni sobre el proceso de filtrado del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/Kewalb/adaption_indian_bank_sms_parsing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs (AutoScientist): https://adaptionlabs.ai

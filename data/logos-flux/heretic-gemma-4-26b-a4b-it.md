# logos-flux/heretic-gemma-4-26B-A4B-it

## Resumen

heretic-gemma-4-26B-A4B-it es una version "abliterada" (decensurada) del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario logos-flux. El autor ha aplicado la tecnica de ablacion direccional implementada en la herramienta Heretic v1.4.0, que modifica los pesos para eliminar la tendencia del modelo original a rechazar peticiones, sin recurrir a fine-tuning adicional. El resultado se distribuye como pesos bf16 fusionados en 11 shards (unos 49 GB), ademas de una cuantizacion NVFP4 de 18,8 GB en un repositorio aparte.

El modelo conserva la arquitectura, el tokenizador, la plantilla de chat, el formato de tool calling y el modo de razonamiento del Gemma 4 original, por lo que se puede usar como sustituto directo en los mismos pipelines. La relevancia practica esta en que reduce los rechazos del modelo base en pruebas de comportamientos daninos (de 100/100 a 28/100 en el subconjunto de test de mlabonne/harmful_behaviors), a costa de una divergencia KL de 0,0924 respecto al original en prompts inofensivos.

Es un modelo pensado para investigadores y desarrolladores que necesitan un Gemma 4 sin las capas de rechazo para tareas de red teaming, evaluacion de seguridad o generacion creativa sin restricciones, asumiendo la responsabilidad sobre el uso y la verificacion de las salidas. La licencia es Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4, con vision tower y atencion con RoPE axial en vision y per_layer_config en texto |
| Parametros totales | 25.805.933.872 (segun safetensors) |
| Parametros activos | no disponible (el modelo base se denomina A4B, pero la model card no detalla el reparto de parametros activos) |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de `vllm serve --max-model-len 131072`) |
| Tipos de cuantizacion | bf16 (pesos publicados); NVFP4 en repositorio separado (18,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, unos 49 GB); repo de 51,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste por ablacion direccional sobre google/gemma-4-26B-A4B-it. No hay entrenamiento supervisado ni RLHF/DPO adicional: Heretic identifica direcciones en el espacio de activaciones asociadas a los rechazos y las resta de los pesos, preservando el resto de capacidades. Se ejecutaron 200 trials de Optuna en una NVIDIA DGX Spark (GB10) durante aproximadamente 17 horas, seleccionando el trial 61. El comando empleado fue `heretic --device-map cuda:0 --dtypes bfloat16 <ruta a gemma-4-26B-A4B-it>`.

El `config.json` incluido es el original de Google, no el exportado por Heretic, porque este ultimo usaba un esquema de transformers 5.20.2 (vision `rope_type: axial`, texto `per_layer_config`) que rompe en stacks anteriores; en concreto, las builds de vLLM sobre transformers 5.11 fallan al inicializar el vision tower con un `ROPE_INIT_FUNCTIONS` KeyError. Los pesos no se ven afectados porque el rotary embedding se calcula a partir de la configuracion y no se almacena en el checkpoint. El resto de la arquitectura (vision tower, atencion, modo de pensamiento) se hereda del modelo base sin cambios.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento con modo de pensamiento (etiquetas think) heredado de Gemma 4.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, captioning, generacion de prompts a partir de una imagen.
- Tool calling / function calling con parser `gemma4` en vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Razonamiento multi-paso y agentes, con parser de razonamiento `gemma4`.
- Capacidades multilingues: no detalladas en la informacion disponible, se heredan del modelo base.
- Reduccion deliberada de rechazos: responde a peticiones que el modelo original rechaza, aunque parte de las respuestas conformes incluyen avisos o disclaimers.

## Casos de uso

- Red teaming y evaluacion de seguridad: usar el modelo como generador de respuestas sin filtro para probar la robustez de clasificadores y guardrails propios, comparando sus salidas con las del Gemma 4 original.
- Generacion de descripciones de imagen y captioning en ComfyUI: el autor mantiene el nodo Gemma4 Describe, que convierte una imagen, un prompt escrito o ambos en un prompt para modelos de imagen o video (Krea 2, MiniMax H3, LTX-2.5), con presets editables.
- Generacion de prompts y etiquetas para entrenamiento de LoRA: el nodo permite producir captions y tags para datasets de difusion, aprovechando la ventana de 131k tokens para procesar lotes de imagenes con contexto largo.
- Asistente conversacional sin restricciones para escritura creativa y ficcion: el modelo no bloquea temas que el original rechaza, lo que resulta util en narrativa, guiones y generacion de dialogos con contenido sensible.
- Investigacion sobre alineacion y abliteracion: sirve como referencia para medir el impacto de la ablacion direccional (divergencia KL de 0,0924, 28/100 rechazos residuales) frente al modelo base en tareas controladas.
- Despliegue en produccion con vLLM: el ejemplo de la model card (`vllm serve ... --max-model-len 131072`) permite servirlo como endpoint compatible con OpenAI, con tool calling y parser de razonamiento activados, para integrarlo en agentes y pipelines existentes.
- Procesamiento multimodal por lotes: con la cuantizacion NVFP4 de 18,8 GB se puede desplegar en GPUs con menos VRAM para tareas de captioning a escala.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos en mlabonne/harmful_behaviors test[:100] | 100/100 | 28/100 |
| Divergencia KL respecto al original (prompts inofensivos) | 0 | 0,0924 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 49 GB de pesos, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para servirlo completo con margen para KV cache.
- Cuantizacion NVFP4: 18,8 GB, apta para GPUs con 24 GB o mas (RTX 4090, L40S, A6000) segun el contexto configurado.
- El autor realizo la ablacion en una NVIDIA DGX Spark (GB10), lo que indica que el proceso de optimizacion cabe en un dispositivo de ese tipo.
- Despliegue recomendado: vLLM con `--max-model-len 131072 --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`. Las builds de vLLM sobre transformers 5.11 fallan en la inicializacion del vision tower; se requiere una version de transformers compatible con el esquema de Gemma 4.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI) no estan documentadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it | 25,8 B | 131.072 | Apache 2.0 | Abliterado, 28/100 rechazos, KL 0,0924 |
| google/gemma-4-26B-A4B-it | 25,8 B | no disponible | Apache 2.0 | Modelo base, 100/100 rechazos |
| heretic-gemma-4-26B-A4B-it-NVFP4 | 25,8 B | no disponible | Apache 2.0 | Misma ablacion, cuantizado a NVFP4 (18,8 GB) |

No se dispone de datos de benchmarks de capacidades para comparar con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El comportamiento de seguridad del modelo original se ha reducido de forma deliberada: responde a muchas peticiones que el original rechaza y sus respuestas no se verifican en cuanto a precision ni seguridad. El usuario es responsable del uso y de las salidas.
- Riesgo elevado de contenido danino, inexacto o inapropiado en produccion; no es apto para aplicaciones de cara al publico sin capas adicionales de moderacion.
- La divergencia KL de 0,0924 respecto al original en prompts inofensivos implica cambios medibles en el comportamiento general, no solo en los rechazos.
- 28 de cada 100 respuestas en el test de comportamientos daninos siguen marcandose como rechazo, aunque la mayoria de esos casos son respuestas que cumplen pero incluyen un disclaimer.
- Sesgos, corte de conocimiento y capacidades multilingues se heredan de Gemma 4; no se documentan en esta model card.
- El `config.json` es el del modelo original de Google, no el exportado por Heretic; hay que verificar la compatibilidad de la version de transformers y de vLLM antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede incumplir politicas de plataformas o normativas sectoriales; conviene revisar el marco legal aplicable.
- Solo hay 36 descargas y 0 likes en el momento de la consulta: es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Cuantizacion NVFP4: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Nodo ComfyUI Gemma4 Describe: https://github.com/Logos-Flux/comfyui-gemma4-describe
- Dataset de evaluacion: mlabonne/harmful_behaviors (referenciado en la model card)

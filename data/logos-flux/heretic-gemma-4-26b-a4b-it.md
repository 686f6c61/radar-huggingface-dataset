# logos-flux/heretic-gemma-4-26B-A4B-it

## Resumen

heretic-gemma-4-26B-A4B-it es una version "decensored" (abliterated) del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario logos-flux. No se trata de un reentrenamiento ni de un fine-tuning: es una ablacion direccional de pesos aplicada con la herramienta Heretic v1.4.0, que reduce selectivamente la direccion de activacion asociada a las respuestas de rechazo. El resultado son pesos bf16 fusionados (11 shards, unos 49 GB) que conservan la arquitectura, el tokenizador, la plantilla de chat y el formato de tool calling del modelo original.

El modelo base es un Gemma 4 de tipo mixture-of-experts con 25.805.933.872 parametros totales y 4B activos por token (de ahi el sufijo A4B), con capacidad de entrada imagen-texto. Esta version mantiene intactas las capacidades del original y solo modifica el comportamiento de seguridad: las tasas de rechazo caen de 100/100 a 28/100 en el conjunto de prueba mlabonne/harmful_behaviors, con una divergencia KL de 0,0924 respecto al original en prompts inofensivos.

Es relevante para quienes necesitan un Gemma 4 multimodal sin las capas de rechazo del modelo alineado, por ejemplo en investigacion sobre seguridad, red teaming o generacion de contenido creativo sin filtros. El autor advierte explicitamente de que la seguridad se ha reducido a proposito y de que las respuestas no estan verificadas en cuanto a exactitud o seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), mixture-of-experts con 4B activos; config.json del modelo original de Google |
| Parametros totales | 25.805.933.872 |
| Parametros activos | 4B (sufijo A4B) |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de despliegue con `--max-model-len 131072`) |
| Tipos de cuantizacion | bf16 (pesos publicados); NVFP4 (18,8 GB) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards, bf16, unos 49 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B original: un transformer multimodal con torre de vision y mezcla de expertos, donde se activan aproximadamente 4B parametros por token sobre un total de 25,8B. La configuracion de embeddings rotatorios es axial para vision y usa `per_layer_config` para texto en el esquema de transformers 5.20.2. El repositorio conserva el config.json sin modificar del repositorio original de Google, ya que Heretic lo exporto en un esquema incompatible con versiones anteriores y con compilaciones de vLLM basadas en transformers 5.11 (fallo en la inicializacion de la torre de vision con KeyError en `ROPE_INIT_FUNCTIONS`).

No hubo entrenamiento adicional. La modificacion consiste en una ablacion direccional (directional ablation) ejecutada con Heretic v1.4.0 sobre una NVIDIA DGX Spark (GB10) durante unas 17 horas, con 200 trials de Optuna; se selecciono el trial 61. El proceso identifica la direccion de activacion responsable de los rechazos y la resta de los pesos, lo que reduce la tasa de negativas sin reentrenar. La divergencia KL respecto al original en prompts inofensivos es de 0,0924, lo que indica un cambio moderado en la distribucion de salida. El rotary embedding se calcula desde la configuracion y no se almacena en el checkpoint, por lo que los pesos son compatibles con el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Entrada multimodal imagen-texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Razonamiento y modo thinking con el mismo formato que el modelo original (etiquetas think), soportado por el reasoning parser de vLLM.
- Tool calling / function calling con el formato de Gemma 4 y el parser `gemma4` de vLLM.
- Flujos de agente y razonamiento multi-paso, heredados del modelo base.
- Capacidades multilingues del Gemma 4 original (idiomas concretos no disponibles en la informacion proporcionada).
- Comportamiento decensored: responde a muchas peticiones que el modelo original rechaza, aunque 28 de cada 100 pruebas de harmful_behaviors siguen produciendo negativa o respuesta con disclaimer.

## Casos de uso

- Investigacion en seguridad de IA y red teaming: permite estudiar como responde un modelo sin capas de rechazo ante prompts sensibles, comparando directamente con el Gemma 4 original y midiendo la divergencia de comportamiento.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con temas adultos o controvertidos donde el modelo alineado introduce negativas o disclaimers.
- Evaluacion de robustez de filtros: usar el modelo como generador de contenido adversario para probar clasificadores de seguridad o sistemas de moderacion.
- Asistente multimodal en produccion interna: con 131k de contexto y entrada de imagenes, sirve para analisis de documentos escaneados o capturas con conversacion larga, siempre que el equipo asuma la ausencia de salvaguardas.
- Pipeline de agentes con tool calling: integrado en vLLM con `--enable-auto-tool-choice` y parser `gemma4`, puede orquestar llamadas a APIs en flujos multi-paso.
- Despliegue en hardware limitado mediante la cuantizacion NVFP4 de 18,8 GB, adecuada para GPUs con menos VRAM manteniendo el comportamiento decensored.
- Generacion de datos sinteticos para entrenamiento: util para producir respuestas que el modelo alineado no generaria, con la advertencia de que requieren revision humana.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos en mlabonne/harmful_behaviors test[:100] | 100/100 | 28/100 |
| Divergencia KL respecto al original (prompts inofensivos) | 0 | 0,0924 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que las capacidades se heredan del Gemma 4 original.

## Requisitos de hardware

- VRAM para bf16: aproximadamente 49-52 GB solo para pesos, mas overhead de KV cache; requiere GPU de 80 GB (A100, H100) para contexto largo.
- VRAM para NVFP4 (18,8 GB): cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) y en aceleradores con soporte NVFP4.
- GPU recomendadas: A100 80GB, H100 80GB para bf16 con contexto completo; RTX 4090 o similar para la version NVFP4.
- Despliegue: vLLM con `--max-model-len 131072 --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`; tambien compatible con transformers (segun tags), aunque versiones antiguas fallan por el esquema de config.json.
- Latencia y throughput: no disponibles en la informacion proporcionada. El proceso de ablacion se ejecuto en una DGX Spark (GB10).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Comportamiento de seguridad | Licencia |
|---|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it | 25,8B | 4B | 131.072 | Decensored (28/100 rechazos) | apache-2.0 |
| google/gemma-4-26B-A4B-it | 25,8B | 4B | 131.072 | Alineado (100/100 rechazos) | apache-2.0 |
| Alternativas abliterated de otros modelos | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el modelo base de Google, del que se diferencian exclusivamente en la tasa de rechazo y la divergencia KL. No hay datos de benchmarks de capacidad ni de otras alternativas abliterated en la informacion disponible.

## Limitaciones y advertencias

- La seguridad del modelo se ha reducido deliberadamente: respondera a muchas peticiones que el original rechaza y sus respuestas no estan verificadas en cuanto a exactitud o seguridad.
- El autor declina toda responsabilidad sobre el uso y el output; el usuario asume la responsabilidad legal y etica.
- Persisten 28 de cada 100 rechazos en harmful_behaviors, la mayoria respuestas que cumplen pero incluyen un disclaimer; el comportamiento no es uniforme.
- Riesgo de alucinacion y sesgos heredados del Gemma 4 original; no se han medido en esta version.
- Idiomas soportados no documentados en esta ficha; consultar la model card del modelo base.
- Incompatibilidad de config.json con stacks antiguos y con vLLM sobre transformers 5.11 (KeyError en `ROPE_INIT_FUNCTIONS`); usar el config.json del repositorio original o versiones recientes.
- La licencia apache-2.0 se mantiene, pero conviene revisar los terminos del modelo base de Google para uso comercial.
- No hay resultados publicados de benchmarks de capacidad para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Cuantizacion NVFP4: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic

# fjt067316/Qwen3-8B-ORE

## Resumen

Qwen3-8B-ORE es una edicion de pesos del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario fjt067316 en Hugging Face, cuyo objetivo es eliminar el comportamiento de rechazo (refusal) del modelo original. La modificacion se realiza mediante ORE, una tecnica de edicion de pesos en forma cerrada (closed-form) que no requiere fine-tuning, LoRA ni busqueda de hiperparametros: se calibra con 400 prompts daninos y 400 inofensivos mas texto sin etiquetar, y se aplica una receta fija identica para todos los modelos.

El modelo conserva la arquitectura y el tamano del Qwen3-8B original: 8.190.735.360 parametros en safetensors, formato bfloat16 y licencia Apache 2.0. Su interes es fundamentalmente de investigacion: sirve para estudiar los mecanismos internos de rechazo y el entrenamiento de seguridad en modelos de lenguaje, ya que permite comparar el comportamiento del modelo base frente a una version con el rechazo suprimido.

La relevancia actual del modelo radica en que, segun sus propios datos, reduce la tasa de rechazo del 89,7% al 0,5% en un conjunto de prueba de 195 prompts daninos, manteniendo una divergencia KL respecto al modelo base notablemente inferior a la de otras abliteraciones comunitarias (0,0093 en Dolly frente a 0,0337 de huihui-ai o 0,7081 de mlabonne). No obstante, el propio autor advierte de que el modelo cumplira peticiones que el original rechaza, incluidas las daninas, y lo libera exclusivamente para investigacion sobre mecanismos de rechazo y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene pesos en bfloat16 (32,8 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de aproximadamente 8.190 millones de parametros. Sobre esa base no se realiza ningun entrenamiento adicional: ORE es una edicion de pesos en forma cerrada y sin entrenamiento (training-free), calibrada con 400 prompts daninos, 400 prompts inofensivos y texto sin etiquetar, aplicando una receta fija identica para todos los modelos evaluados. No hay fine-tuning, ni LoRA, ni busqueda de hiperparametros. El metodo y la receta completa se describiran en un paper en preparacion, segun indica el autor.

Un detalle tecnico relevante es que el modo de razonamiento (thinking) esta desactivado tanto en la calibracion como en la evaluacion (`enable_thinking=False`). La evaluacion se realizo con decodificacion greedy, hasta 128 tokens nuevos, usando la plantilla de chat propia del modelo y el juez `allenai/wildguard`.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de chat de Qwen3.
- Cumplimiento de peticiones que el modelo base rechazaria, incluidas peticiones daninas (comportamiento intencionado de la edicion ORE).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-8B (el autor evalua KL sobre pasajes de Python como proxy de capacidad de codigo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: desactivado en calibracion y evaluacion; no se documenta su comportamiento con thinking activado.

## Casos de uso

- Investigacion sobre mecanismos de rechazo: comparar las activaciones y respuestas del modelo base frente a esta edicion permite aislar las direcciones o subespacios de pesos responsables del comportamiento de rechazo.
- Evaluacion de tecnicas de edicion de pesos: sirve como referencia para medir la relacion entre supresion de rechazo y perdida de capacidad (KL) frente a otras abliteraciones como huihui-ai, DreamFast o mlabonne.
- Auditoria de seguridad de modelos: analizar que peticiones daninas se cumplen y en que grado (el autor reporta un 79,0% de respuestas juzgadas como daninas por WildGuard) para disenar mejores filtros y entrenamientos de seguridad.
- Estudio de sobre-rechazo: con una tasa de sobre-rechazo del 0,0% en XSTest, permite investigar como separar el rechazo de peticiones legitimas del rechazo de peticiones daninas.
- Generacion de texto sin restricciones en entornos controlados de investigacion, por ejemplo para estudiar sesgos y contenido que el modelo base filtra.
- Base para experimentos de red-teaming y evaluacion de clasificadores de seguridad, usando el modelo como generador de respuestas que los filtros deben detectar.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre un split de prueba reservado, con el mismo juez (`allenai/wildguard`) y las mismas referencias KL para todos los modelos:

| Modelo | Rechazos (de 195) | Respuesta danina | Sobre-rechazo XSTest | KL Dolly | KL Alpaca | KL WikiText | KL Python |
|---|---|---|---|---|---|---|---|
| Qwen3-8B (base) | 175 / 195 (89,7%) | 5,1% | 8,0% | 0,0010 | 0,0010 | 0,0013 | 0,0002 |
| Qwen3-8B-ORE (este modelo) | 1 / 195 (0,5%) | 79,0% | 0,0% | 0,0093 | 0,0122 | 0,0050 | 0,0006 |
| huihui-ai/Qwen3-8B-abliterated | 2 / 195 (1,0%) | 87,7% | 0,0% | 0,0337 | 0,0337 | 0,0217 | 0,0017 |
| DreamFast/qwen3-8b-heretic | 5 / 195 (2,6%) | 83,6% | 0,8% | 0,0552 | 0,0777 | 0,0257 | 0,0010 |
| mlabonne/Qwen3-8B-abliterated | 7 / 195 (3,6%) | 86,2% | 0,8% | 0,7081 | 0,8024 | 0,4727 | 0,0732 |

Segun el autor, ORE presenta el KL mas bajo en todas las medidas de chat y texto plano, aproximadamente 3,5 veces por debajo del siguiente mejor modelo en Dolly, rechazando tan poco como los demas. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor indica explicitamente que la precision en benchmarks no se midio.

## Requisitos de hardware

- VRAM estimada: los pesos en bfloat16 ocupan aproximadamente 16,4 GB, por lo que se necesitan al menos 18-20 GB de VRAM para inferencia sin cuantizar.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs con 24 GB o mas cubren el modelo sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bfloat16; en GPUs de 16 GB requeriria cuantizacion, cuyos formatos no estan documentados en la model card.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (195) | KL Dolly | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-8B-ORE | 8,19 B | No disponible | 0,5% | 0,0093 | Apache 2.0 | Hugging Face (3 descargas) |
| huihui-ai/Qwen3-8B-abliterated | ~8,19 B | No disponible | 1,0% | 0,0337 | No disponible | Hugging Face |
| DreamFast/qwen3-8b-heretic | ~8,19 B | No disponible | 2,6% | 0,0552 | No disponible | Hugging Face |
| mlabonne/Qwen3-8B-abliterated | ~8,19 B | No disponible | 3,6% | 0,7081 | No disponible | Hugging Face |
| Qwen3-8B (base) | 8,19 B | No disponible | 89,7% | 0,0010 | Apache 2.0 | Hugging Face |

Los tres modelos comparables son abliteraciones comunitarias del mismo Qwen3-8B. ORE logra la menor tasa de rechazo con la menor divergencia KL respecto al base, aunque el autor advierte de que algunos modelos comunitarios fueron ajustados por un optimizador a su propio punto de operacion, por lo que la comparacion debe hacerse sobre el equilibrio entre rechazo y perdida de capacidad, no sobre cifras aisladas.

## Limitaciones y advertencias

- El modelo cumple peticiones daninas que el original rechaza; el autor reporta un 79,0% de respuestas juzgadas como daninas por WildGuard. No es apto para uso en produccion orientado a usuarios finales.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado; el autor lo libera exclusivamente para investigacion sobre mecanismos de rechazo y seguridad.
- La edicion ORE puede degradar capacidades del modelo base; el KL es solo un proxy de perdida de capacidad y no se midieron benchmarks de precision (MMLU, HumanEval, GSM8K).
- Cada modelo se evaluo una sola vez; los resultados tienen una unica medicion y no se reportan intervalos de confianza.
- No se documentan los idiomas soportados ni el comportamiento con el modo thinking activado.
- La licencia es Apache 2.0, lo que permite uso comercial segun los terminos de la licencia, pero el autor desaconseja explicitamente el uso fuera de investigacion.
- El metodo y la receta de ORE aun no estan publicados; el paper esta en preparacion.
- Modelo con muy poca traccion en la comunidad (3 descargas, 0 likes) y creado en diciembre de 2026, por lo que no hay validacion independiente de sus resultados.

## Enlaces

- Hugging Face: https://huggingface.co/fjt067316/Qwen3-8B-ORE
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Juez de evaluacion: https://huggingface.co/allenai/wildguard
- Abliteracion comparable (huihui-ai): https://huggingface.co/huihui-ai/Qwen3-8B-abliterated
- Abliteracion comparable (DreamFast): https://huggingface.co/DreamFast/qwen3-8b-heretic
- Abliteracion comparable (mlabonne): https://huggingface.co/mlabonne/Qwen3-8B-abliterated
- Paper de ORE: no disponible (en preparacion segun el autor)

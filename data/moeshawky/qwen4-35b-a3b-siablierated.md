# moeshawky/Qwen4-35B-A3B-Siablierated

## Resumen

Qwen4-35B-A3B-Siablierated es un modelo multimodal de tipo image-text-to-text publicado por el usuario moeshawky en Hugging Face. Se trata de una variante derivada de la familia Qwen4, concretamente de una arquitectura MoE (mixture of experts) con aproximadamente 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun indica el nombre del repositorio. El sufijo "Siablierated" y la etiqueta "refusal-ablation" apuntan a una modificacion orientada a reducir o eliminar los mecanismos de rechazo (refusals) del modelo original mediante ablacion de direcciones o componentes internos asociados al comportamiento de negativa.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors, con un tamano de repositorio de 113,7 GB y un total de 56.823.261.843 parametros almacenados en los tensores. Esta discrepancia entre los "35B" del nombre y los ~56,8B reales del checkpoint sugiere que el repositorio puede incluir pesos adicionales (por ejemplo, un modelo base completo o componentes multimodales extra), aunque no se dispone de informacion que lo confirme.

La relevancia de esta ficha es limitada: se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, acceso restringido (gated) y sin model card sustantiva ni resultados de evaluacion publicados. Para desarrolladores e investigadores, esto implica que cualquier evaluacion debe realizarse de forma empirica y con cautela, asumiendo el riesgo de que la ablacion de rechazos degrade la seguridad y la fiabilidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, familia Qwen4; tipo `qwen4_moe` segun tags |
| Parametros totales | 56.823.261.843 (safetensors); el nombre indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modalidad | image-text-to-text (entrada imagen + texto, salida texto) |
| Biblioteca | transformers; compatible con endpoints y sglang (segun tags) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 113,7 GB |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de un modelo de arquitectura MoE de la familia Qwen4, con capacidad multimodal de entrada (image-text-to-text). El tag `qwen4_moe` confirma la familia arquitectonica, y el nombre "A3B" indica activacion de aproximadamente 3.000 millones de parametros por token, un patron habitual en modelos dispersos de gran eficiencia computacional. No se dispone de datos sobre el numero de expertos, la estrategia de enrutamiento, la dimension oculta ni el numero de capas.

Respecto al entrenamiento, no hay informacion publicada sobre el volumen de tokens, la composicion del dataset, el uso de RLHF/DPO ni el proceso de alineacion del modelo original. La etiqueta `refusal-ablation` y el sufijo "Siablierated" indican que el autor ha aplicado alguna tecnica de ablacion de rechazos sobre el checkpoint base, presumiblemente modificando pesos o direcciones de activacion para reducir la probabilidad de respuestas de negativa. No se documenta la metodologia exacta, el alcance de la modificacion ni si se ha reentrenado algun componente. No se han identificado innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text): descripcion, respuesta a preguntas visuales y tareas multimodales.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multilingues: no disponibles; el modelo no declara idiomas en su ficha.
- Modo thinking o razonamiento extendido: no disponible.
- Reduccion de rechazos: la ablacion aplicada busca disminuir las negativas del modelo ante ciertas peticiones, lo que constituye una capacidad diferencial respecto al base, aunque sin documentacion tecnica que la respalde.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar empiricamente como afecta la ablacion de rechazos al comportamiento del modelo base, comparando tasas de negativa, calidad de respuesta y degradacion en tareas sensibles. Es adecuado por su naturaleza de variante experimental, no para produccion.
- Evaluacion de modelos MoE multimodales: sirve como caso de estudio para medir el equilibrio entre parametros totales (~56,8B) y activos (~3B) en terminos de latencia y coste, comparandolo con el Qwen4 original.
- Analisis de robustez multimodal: al aceptar imagen y texto, puede emplearse en pruebas de sesgo y robustez en tareas de vision-lenguaje dentro de un entorno controlado de investigacion.
- Pruebas de pipelines de inferencia: los tags indican compatibilidad con sglang y endpoints, por lo que puede integrarse en entornos de prueba para validar despliegues de modelos MoE multimodales con transformers.
- Auditoria de licencias y acceso: al ser Apache 2.0 pero con acceso gated, es util como ejemplo de gestion de permisos y cumplimiento en repositorios restringidos.
- Docencia y divulgacion: como ejemplo practico de las tecnicas de ablacion de rechazos y sus implicaciones eticas en modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 113 GB solo para pesos, mas memoria para KV cache y activaciones; requiere multiples GPU.
- VRAM estimada en cuantizacion de 8 bits: en torno a 57 GB; en 4 bits: en torno a 28-30 GB, aunque no se ofrecen pesos cuantizados en el repositorio.
- GPU recomendadas para precision completa: 8x A100 80GB o 4-8x H100 80GB, segun paralelismo y contexto.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) en precision completa ni en 8 bits; en 4 bits podria ser ajustado pero no hay GGUF disponible y el acceso es restringido.
- Opciones de despliegue: transformers (libreria declarada), sglang (tag) y endpoints compatibles; llama.cpp/Ollama no estan confirmados al no existir pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Siablierated | ~56,8B totales / 3B activos | no disponible | Apache 2.0 | Gated, 0 descargas |
| Qwen4 base (35B-A3B) | ~35B totales / 3B activos | no disponible | segun publicacion original | no disponible en la informacion |
| Alternativas MoE multimodales de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de alternativas verificables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La ablacion de rechazos puede degradar la seguridad del modelo: mayor probabilidad de generar contenido danino, sesgado o inapropiado, y menor fiabilidad en dominios sensibles.
- Riesgo elevado de alucinacion: no hay evaluaciones publicadas que cuantifiquen la calidad factual.
- Ausencia total de model card sustantiva: no se documentan datos de entrenamiento, idiomas, contexto ni metodologia de la modificacion.
- Discrepancia entre el nombre (35B) y los parametros reales (~56,8B): posible confusion sobre el contenido exacto del repositorio.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el uso automatizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la modificacion de rechazos puede incumplir politicas de uso aceptable en despliegues reales.
- Cero traccion en la comunidad (0 descargas, 0 likes): no hay validacion independiente de su funcionamiento.
- Sin pesos cuantizados ni soporte confirmado en llama.cpp/Ollama: el despliegue en hardware modesto no esta resuelto.

## Enlaces

- Hugging Face: https://huggingface.co/moeshawky/Qwen4-35B-A3B-Siablierated

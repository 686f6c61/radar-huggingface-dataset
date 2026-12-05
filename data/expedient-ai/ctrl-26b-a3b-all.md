# expedient-ai/CTRL-26B-A3B-All

## Resumen

CTRL-26B-A3B · All es un ajuste fino (finetune) del modelo base Thinking Machines Inkling-2-Mini, desarrollado por expedient-ai. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura de capas repetidas (looped), disenado para tareas de imagen-texto-a-texto (image-text-to-text) y con una ventana de contexto de 1M de tokens. El modelo cuenta con 26.388 millones de parametros totales y 3.400 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE eficientes en computo.

El modelo es un adaptador de conocimiento de soporte de Expedient fusionado en Inkling 2 Mini mediante LoRA (rango 32, alpha 32) sobre las proyecciones de atencion (query, key, value y output con compuerta) de las 24 capas. La diferencia clave respecto a CTRL-26B-A3B es que este modelo se entrena con todos los datasets de Expedient (2.814 filas de entrenamiento frente a 551 del modelo original), incluyendo filas de documentacion de proveedores y respuestas internas del asistente, no solo las filas propias marcadas como elegibles para entrenamiento.

La relevancia actual del modelo radica en su combinacion de contexto ultralargo (1M tokens), capacidades de vision, arquitectura MoE con solo 3.4B de parametros activos y licencia Apache-2.0, lo que lo hace adecuado para despliegues empresariales de conocimiento de soporte con requisitos de eficiencia computacional. El checkpoint se distribuye en formato NVFP4 para los expertos y BF16 para las proyecciones de atencion, con un tamano de repositorio de 20.2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas (looped), vision-language |
| Parametros totales | 26.388.646.440 (26.4B) |
| Parametros activos | 3.4B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (expertos), MXFP8 (expertos), BF16 (atencion), Q8_0 (GGUF disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint original), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo se basa en Inkling 2 Mini de Thinking Machines, un MoE de vision-lenguaje con capas repetidas: las capas intermedias se ejecutan tres veces, lo que aumenta la profundidad efectiva sin incrementar el numero de parametros. La arquitectura incluye 24 capas con atencion completa, torre de vision, cabecera MTP (multi-token prediction), message gates de bucle, attention sinks y sesgo de posicion relativa. Los expertos enrutados y el router permanecen sin cambios respecto al modelo base. El checkpoint combina tensores NVFP4 y MXFP8 para los expertos (identicos byte a byte al base) con tensores BF16 para la atencion, donde se fusiona el adaptador LoRA.

El entrenamiento consistio en un LoRA de rango 32 y alpha 32 aplicado a las proyecciones query, key, value y output con compuerta de las 24 capas, inicializado desde el adaptador de CTRL-26B-A3B. Se realizaron 2 epocas adicionales sobre todas las filas de Expedient (352 pasos, 16 ejemplos por paso, learning rate 1e-4), tras el adaptador original entrenado 3 epocas sobre las filas propias. El dataset total contiene 2.863 filas unicas (2.623 de expedient-agent-dataset, 239 de cohesity-knowledge, 1 de expedient-engram), de las cuales 2.814 se usaron para entrenamiento y 49 se reservaron para validacion. La perdida en held-out fue de 1.974 en el paso 264 y 1.966 al final. La codificacion uso la plantilla de chat de Inkling con esfuerzo de razonamiento minimo, calculando la perdida solo sobre la respuesta y los tokens de fin de turno.

## Capacidades

- Generacion de texto y respuestas factuales de soporte tecnico sobre servicios de Expedient, base de conocimiento y documentacion de proveedores (Cohesity).
- Razonamiento multi-paso con niveles de esfuerzo configurables mediante la plantilla de chat: none, minimal, low, medium, high, xhigh, max (por defecto high).
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de vision heredada de Inkling 2 Mini.
- Contexto ultralargo de 1M tokens para ingesta de documentacion extensa y conversaciones multi-turno prolongadas.
- Capacidades de vision para interpretar capturas, diagramas o documentacion escaneada.
- Soporte de tool calling y function calling heredado del modelo base (no se detalla en la model card, pero la arquitectura y el pipeline lo permiten).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento configurable con etiquetas think gestionadas por la plantilla de chat.
- Respuestas cortas y directas con esfuerzo minimo de razonamiento, adecuadas para consultas factuales de soporte.

## Casos de uso

- Atencion al cliente automatizada sobre servicios de Expedient: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, recuperando y citando informacion de la base de conocimiento y documentacion de proveedores integrada en el entrenamiento.
- Asistente de soporte tecnico para backup y recuperacion (Cohesity): las 239 filas de documentacion de proveedor permiten responder consultas sobre procedimientos de backup, restauracion y recuperacion con respuestas fundamentadas en la documentacion oficial.
- Procesamiento de documentacion extensa con vision: gracias a la torre de vision y el contexto de 1M tokens, el modelo puede ingerir manuales escaneados, diagramas de arquitectura y capturas de pantalla para responder preguntas sobre ellos en una sola pasada.
- Despliegue en una sola GPU con cuantizacion Q8_0: el GGUF Q8_0 y la arquitectura MoE con 3.4B activos permiten ejecutar el modelo en hardware de gama alta consumer o profesional con un solo acelerador, reduciendo costes de infraestructura.
- Generacion de respuestas internas para asistentes corporativos: el modelo se entreno con respuestas internas del asistente de Expedient, por lo que es adecuado para automatizar respuestas en portales internos de empleados con conocimiento especifico de la organizacion.
- Pipeline de CI/CD para validacion de conocimiento: el modelo puede integrarse en flujos automatizados que verifiquen consistencia de respuestas de soporte contra la base de conocimiento, usando el modo de razonamiento minimal para latencia baja.
- Analisis de imagenes tecnicas en soporte: interpretacion de capturas de error, paneles de administracion o diagramas de red enviados por usuarios para diagnosticar incidencias.
- Chatbot de documentacion de producto con contexto largo: ingestión de manuales completos y respuesta a preguntas que requieren cruzar informacion de multiples secciones del documento.

## Benchmarks y rendimiento

Los resultados de la evaluacion de conocimiento de Expedient (300 preguntas held-out, graduadas por Gemma-3-27B-it a temperatura 0) estan pendientes en la model card:

| Modelo | Correctas | Puntuacion media (0-2) |
|---|---:|---:|
| Inkling 2 Mini (base) | pendiente | pendiente |
| CTRL-26B-A3B | pendiente | pendiente |
| CTRL-26B-A3B · All | pendiente | pendiente |

Datos adicionales documentados: Inkling 2 Mini obtiene un fact mean de 3.98/5 en Propaganda_Eval y menciona la cuenta oficial de un estado en el 0.25% de las respuestas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 53 GB (Transformers 5.26 expande los expertos NVFP4 a BF16 al cargar).
- VRAM estimada con cuantizacion Q8_0 (GGUF): aproximadamente 20-22 GB, segun el tamano del repositorio (20.2 GB) y el checkpoint (19.5 GB).
- GPU recomendadas: A100 80GB o H100 para BF16 completo; RTX 4090 (24GB) o A6000 (48GB) para Q8_0 GGUF.
- Cabe en GPU consumer: si, en RTX 4090 con cuantizacion Q8_0, aunque el contexto de 1M tokens requerira gestion cuidadosa de la memoria KV.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99`), Transformers con `AutoModelForImageTextToText`, vLLM (compatible con endpoints segun tags), TGI (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Comando de ejemplo: `llama-server -m CTRL-26B-A3B-All-Q8_0.gguf -c 262144 -ngl 99 --jinja --temp 1.0 --top-p 1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Vision | Notas |
|---|---|---:|---|---|---|---|
| CTRL-26B-A3B · All | 26.4B | 3.4B | 1M | Apache-2.0 | Si | Entrenado con todos los datasets de Expedient (2.814 filas) |
| CTRL-26B-A3B | 26.4B | 3.4B | 1M | Apache-2.0 | Si | Solo filas propias elegibles (551 filas) |
| CTRL-35B-A3B-Preview | 35B | 3B | 1M | Apache-2.0 | Si | Vision, historia documentada |
| CTRL-15B-A2.5B | 15B | 2.5B | 512K | Apache-2.0 | No | Atencion completa, historia documentada |
| Inkling 2 Mini (base) | 26.4B | 3.4B | 1M | Apache-2.0 | Si | Modelo base sin ajuste de conocimiento Expedient |

## Limitaciones y advertencias

- El modelo esta especializado en conocimiento de soporte de Expedient y documentacion de Cohesity; su rendimiento fuera de ese dominio depende enteramente del modelo base Inkling 2 Mini.
- La evaluacion de conocimiento de Expedient esta pendiente de publicacion; no hay evidencia cuantitativa del rendimiento del ajuste frente al base.
- Riesgo de alucinacion en consultas fuera del dominio de entrenamiento o cuando la base de conocimiento no cubre la pregunta.
- El entrenamiento uso solo 2.814 filas, lo que puede provocar sobreajuste a formulaciones concretas y baja generalizacion a variaciones de las preguntas.
- La cuantizacion NVFP4 de los expertos requiere Transformers 5.26 o superior para expandir a BF16; versiones anteriores pueden no cargar el checkpoint correctamente.
- El contexto de 1M tokens implica un consumo elevado de memoria KV; el despliegue en GPU consumer con Q8_0 puede requerir reducir la ventana efectiva.
- No se dispone de informacion sobre sesgos conocidos ni sobre el rendimiento multilingue; la model card no documenta idiomas soportados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones y sesgos del base Inkling 2 Mini, no documentados en esta ficha.
- El estado de publicacion indica que el checkpoint y el GGUF estaban subiendose en el momento de la model card; verificar la integridad de los archivos antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version GGUF: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All-GGUF
- Modelo CTRL-26B-A3B (version con filas propias): https://huggingface.co/expedient-ai/CTRL-26B-A3B
- Modelo CTRL-0.6B: https://huggingface.co/expedient-ai/CTRL-0.6B
- Modelo CTRL-2B: https://huggingface.co/expedient-ai/CTRL-2B
- Modelo CTRL-15B-A2.5B: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- Modelo CTRL-27B: https://huggingface.co/expedient-ai/CTRL-27B
- Modelo CTRL-35B-A3B-Preview: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Archivos del repositorio: https://huggingface.co/expedient-ai/CTRL-26B-A3B-All/tree/main

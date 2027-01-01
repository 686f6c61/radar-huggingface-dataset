# nandivardhandev/tokito-qwen3.5-0.8b

## Resumen

Tokito Qwen3.5-0.8B es un ajuste fino (fine-tuning) del modelo base Qwen3.5-0.8B de Alibaba Qwen, publicado por el desarrollador nandivardhandev bajo licencia Apache 2.0. El modelo no se orienta a generación de texto general, sino a una tarea concreta de extracción de información: identificar la tarea, la hora y la categoría contenidas en un mensaje corto escrito en inglés, hindi o telugu, incluyendo hindi y telugu transcritos con caracteres latinos (romanizados). Este caso de uso es típico de asistentes móviles que interpretan mensajes de SMS o notificaciones para programar recordatorios o ejecutar acciones.

El modelo está empaquetado en formato LiteRT-LM (4 bits y 8 bits), la misma receta empleada por `litert-community/Qwen3.5-0.8B` (`mixed48_h1024`), lo que permite ejecución local sin conexión en dispositivos Android dentro de la aplicación Tokito. Requiere LiteRT-LM 0.20 o superior. El repositorio ocupa 2,0 GB y la arquitectura se hereda íntegramente del modelo base, con pesos fusionados tras aplicar LoRA.

Su relevancia reside en el rendimiento reportado sobre 172 mensajes de validación: frente a un 66 % de aciertos completos del modelo original en el mismo formato de 4 bits, este ajuste alcanza un 91 %, con mejoras notables en hindi (del 44 % al 100 %) y en telugu (del 44 % al 88 %). El entrenamiento se realizó en una única pasada sobre 8.558 ejemplos en una GPU T4 de Colab, lo que lo convierte en un ejemplo realista de ajuste fino ligero para despliegue en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador denso (heredada de Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 0,8 mil millones (según el nombre del modelo base; no se especifica en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits y 8 bits (formato LiteRT-LM, configuracion `mixed48_h1024`) |
| Idiomas soportados | Inglés (en), hindi (hi) y telugu (te), incluidos hindi y telugu romanizados |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), safetensors en el repositorio |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen3.5-0.8B, un transformador denso de aproximadamente 0,8 mil millones de parámetros. El autor no documenta detalles adicionales sobre la arquitectura interna (número de capas, dimensiones, tipo de atención) ni sobre la longitud de contexto efectiva, más allá de indicar que se hereda del modelo original. Los pesos se obtuvieron mediante ajuste LoRA y posterior fusión en el modelo base, y después se convirtieron a los formatos LiteRT-LM de 4 y 8 bits siguiendo la receta `mixed48_h1024` de `litert-community/Qwen3.5-0.8B`. El autor indica que la model card no especifica si se emplearon técnicas de RLHF o DPO adicionales durante el ajuste.

El entrenamiento consistió en una única pasada sobre 8.558 ejemplos ejecutada en una GPU T4 gratuita de Google Colab. La composición del conjunto de datos fue: mensajes sintéticos construidos a partir de frases; aproximadamente 900 mensajes reales cotidianos sin tarea asignada; 61 mensajes reales etiquetados manualmente; 450 preguntas de selección de herramienta; y 600 respuestas generadas por el propio modelo original para preservar sus capacidades previas. Las fuentes de datos reales incluyen UCI SMS Spam Collection (CC BY 4.0), un conjunto de smishing de Zenodo (CC BY 4.0) e India Spam SMS (MIT); las preguntas de selección de herramienta provienen de databricks-dolly-15k (CC BY-SA 3.0). El código de entrenamiento está disponible en la carpeta `ml/llm` del repositorio Tokito.

## Capacidades

- Extracción de tareas, horas y categorías a partir de mensajes cortos en inglés, hindi y telugu, incluidos textos romanizados.
- Selección de herramientas (tool picking): elige la herramienta adecuada para una pregunta dada (18 de 18 aciertos en la evaluación reportada).
- Generación de texto general y respuesta a preguntas, heredadas del modelo base Qwen3.5-0.8B, aunque el propio autor advierte que las respuestas generales son las propias de un modelo muy pequeño.
- Capacidad de razonamiento limitada; no se documenta un modo de pensamiento explícito (etiquetas think).
- Ejecución local sin conexión en Android mediante LiteRT-LM 0.20 o superior.
- Soporte multilingüe restringido a los tres idiomas indicados (inglés, hindi y telugu) y sus transcripciones en caracteres latinos.

## Casos de uso

- Asistente móvil de recordatorios en Android: el modelo parsea un SMS o una notificación y extrae la tarea, la hora y la categoría para crear automáticamente un recordatorio o un evento de calendario sin conexión. Es su aplicación principal y la diseñada por el autor.
- Detección de mensajes con tarea frente a mensajes informativos: gracias a la reducción de tareas inventadas (de 12 de 91 a 2 de 91), sirve para filtrar notificaciones y evitar que el asistente actúe sobre mensajes que no contienen ninguna acción.
- Atención en mercados de India: el soporte de hindi y telugu, tanto en escritura nativa como romanizada, permite interpretar mensajes reales de usuarios en esos idiomas, un escenario frecuente en SMS y aplicaciones de mensajería en el subcontinente.
- Enrutamiento de consultas hacia herramientas: la evaluación de selección de herramienta (18 de 18) lo hace adecuado para decidir qué acción ejecutar ante una pregunta corta del usuario en un asistente conversacional.
- Clasificación de mensajes SMS por categoría: puede etiquetar mensajes entrantes con una categoría extraída del texto para organizar bandejas de entrada o priorizar notificaciones.
- Despliegue en dispositivos de gama media sin conectividad: al estar empaquetado en LiteRT-LM de 4 y 8 bits, cabe en dispositivos Android con recursos limitados y funciona íntegramente offline, útil en zonas con conectividad intermitente.
- Evaluación y prototipado de extracción de información multilingüe: el repositorio incluye los conjuntos de entrenamiento y las métricas de evaluación del autor, lo que lo convierte en un punto de partida reproducible para tareas similares en otros idiomas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la evaluación del propio autor sobre 172 mensajes excluidos del entrenamiento, comparando los archivos `.litertlm` de este modelo con el modelo original en el mismo formato de 4 bits. "Totalmente correcto" significa que la tarea, su hora y nada inventado coinciden con la etiqueta.

| Metrica | Original (4 bits) | Tokito Qwen3.5-0.8B |
|---|---|---|
| Totalmente correcto, todos (172) | 66 % | 91 % |
| Inglés (35) | 86 % | 94 % |
| Hindi escrito en letras latinas (17) | 71 % | 94 % |
| Hindi (16) | 44 % | 100 % |
| Telugu escrito en letras latinas (13) | 38 % | 77 % |
| Telugu (16) | 44 % | 88 % |
| Mensajes reales (75) | 69 % | 89 % |
| Tareas detectadas | 43 de 81 | 74 de 81 |
| Tareas inventadas donde no había | 12 de 91 | 2 de 91 |
| Herramienta correcta para una pregunta | 13 de 18 | 18 de 18 |

El autor advierte de que 97 de los 172 mensajes fueron escritos por el mismo equipo que elaboró buena parte de los datos de entrenamiento, y que los 75 mensajes reales, casi todos en inglés, proceden de conjuntos públicos de SMS y constituyen la medida más justa. También señala que los conjuntos son pequeños, por lo que las diferencias de unos pocos mensajes deben interpretarse como ruido.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 0,8 mil millones de parámetros, las cuantizaciones de 4 y 8 bits del formato LiteRT-LM implican un consumo de memoria del orden de centenares de megabytes, compatible con dispositivos móviles Android; el repositorio completo ocupa 2,0 GB.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA T4. No se especifican GPU objetivo para inferencia en servidor.
- Cabe en GPU de consumo: sí, por su tamaño reducido, aunque el formato LiteRT-LM está pensado para ejecución en dispositivo (Android) más que para GPU de escritorio.
- Opciones de despliegue: LiteRT-LM 0.20 o superior (requisito explícito del autor) dentro de la aplicación Tokito. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tokito Qwen3.5-0.8B | 0,8 B (heredado del base) | No disponible | 91 % totalmente correcto en 172 mensajes (evaluación propia) | Apache 2.0 | Hugging Face (pipeline text-generation) |
| Qwen3.5-0.8B (base) | 0,8 B | No disponible | 66 % totalmente correcto en el mismo formato de 4 bits | Apache 2.0 | Hugging Face, LiteRT-LM |
| `litert-community/Qwen3.5-0.8B` (receta de conversión usada) | 0,8 B | No disponible | No comparable directamente (conversión de referencia de formato) | No disponible | Hugging Face |

El autor no publica comparativa con otros modelos ajustados para la misma tarea; no se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Puede omitir una tarea o leer mal una hora; el autor indica que la aplicación muestra los resultados al usuario para que los revise antes de actuar.
- Las respuestas de carácter general son las de un modelo de 0,8 mil millones de parámetros, con conocimiento y razonamiento limitados.
- El autor desaconseja explícitamente su uso para decisiones médicas, legales o financieras.
- Idiomas soportados restringidos a inglés, hindi y telugu (y sus transcripciones latinas); otros idiomas y los alfabetos de escritura india distintos del devanagari y el telugu están fuera del alcance documentado.
- Los conjuntos de evaluación son pequeños (172 mensajes, 75 de ellos reales) y parcialmente solapados en origen con los datos de entrenamiento (97 mensajes escritos por el mismo equipo), por lo que las métricas pueden sobreestimar el comportamiento en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-0.8B (Apache 2.0) y emplea databricks-dolly-15k (CC BY-SA 3.0) entre los datos de entrenamiento, lo que puede introducir obligaciones de atribución y de licencia sobre el conjunto de datos; el autor no detalla cómo se gestiona esa mezcla.
- Requiere LiteRT-LM 0.20 o superior; versiones anteriores no admiten el formato.
- No se documenta longitud de contexto ni ventanas máximas, por lo que no se garantiza el comportamiento con mensajes largos.

## Enlaces

- Hugging Face: https://huggingface.co/nandivardhandev/tokito-qwen3.5-0.8b
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio Tokito (aplicación Android y código de entrenamiento en `ml/llm`): https://github.com/NandiVardhan2007/Tokito
- Receta de conversión LiteRT-LM de referencia: `litert-community/Qwen3.5-0.8B` (referenciada en la model card; no se proporciona URL directa)

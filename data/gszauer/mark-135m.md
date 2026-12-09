# gszauer/Mark-135M

## Resumen

Mark-135M es un modelo de lenguaje especializado en la gestión de notas personales en formato Markdown, desarrollado por el usuario gszauer. Se trata de un ajuste fino completo (full fine-tune) de SmolLM2-135M, el modelo pequeño de HuggingFaceTB, con 134.515.008 parámetros reales almacenados en safetensors. Su función no es conversacional general: actúa como un asistente de un solo propósito que interpreta peticiones en lenguaje natural ("apunta la tintorería", "dentista el día 14 a las 2:30", "¿qué queda en mi lista?") y las traduce en llamadas a once herramientas pequeñas que operan sobre ficheros Markdown.

El modelo no emplea plantilla de chat ni llamadas a herramientas en formato JSON. En su lugar, define un formato de conversación propio en texto plano con cinco etiquetas especiales (harness, user, assistant, call, echo), cada una de un solo token, y requiere un programa externo (harness) que gestione los ficheros, ejecute las herramientas y devuelva los resultados al modelo. Cada turno del asistente consiste en un pensamiento breve seguido de exactamente una llamada a herramienta o una respuesta al usuario.

Es relevante por su tamaño extremadamente reducido (unos 270 MB de pesos) y su enfoque de diseño: demuestra que un modelo de 135 millones de parámetros puede ejecutar flujos de agentes multi-paso sobre un formato estructurado y determinista, apto para ejecución local en hardware muy modesto. El autor lo presenta explícitamente como la variante más pequeña y menos fiable de la familia Mark, recomendando Mark-1.6B cuando el hardware lo permita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 32.768 tokens en despliegue vLLM (--max-model-len 32768); el prompt de ejemplo usa hasta 4.096 tokens nuevos por turno |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors en precisión original) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El ajuste se orienta a una tarea concreta: aprender el formato de conversación propio de Mark y la emisión correcta de llamadas a herramientas.

La innovación principal no reside en la arquitectura sino en el protocolo: cinco etiquetas especiales de un solo token delimitan los turnos, y cada turno del asistente sigue una estructura rígida de pensamiento más una única acción (call o echo). El modelo no usa JSON ni plantilla de chat; la generación se realiza con temperatura 0 y parada en las etiquetas harness o user, con un máximo de 20 llamadas por mensaje. El harness debe sanear cualquier texto externo para que no contenga las cinco etiquetas literales.

## Capacidades

- Gestión de notas en Markdown: lectura, búsqueda, creación, anexado y modificación de ficheros mediante herramientas.
- Llamada a herramientas estructurada mediante un formato de texto propio con once herramientas (read, search, make, append, entre otras).
- Razonamiento multi-paso dentro de un mismo mensaje: encadena hasta 20 llamadas a herramientas antes de responder.
- Respuestas breves al usuario (una o dos frases) tras completar las operaciones.
- Interpretación de marcas temporales en los mensajes del usuario para contextualizar fechas y horas.
- Formato de salida determinista apto para generación con temperatura 0.
- No soporta conversación general ni temas ajenos a la gestión de notas.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Asistente personal de notas local: desplegado con vLLM o transformers en una máquina modesta, gestiona listas de la compra, registros de entrenamiento y notas diarias en ficheros Markdown, sin dependencia de servicios en la nube.
- Automatización de listas de tareas: el modelo interpreta "añade limas a la lista" y ejecuta search, read y append sobre el fichero adecuado, confirmando el resultado en una frase.
- Registro de actividad con marcas temporales: al recibir mensajes con fecha y hora, puede anotar entradas cronológicas en ficheros de seguimiento (por ejemplo, un diario de entrenamiento) usando append.
- Búsqueda semántica ligera sobre notas: la herramienta search recorre todos los ficheros ignorando mayúsculas y devuelve coincidencias con cinco líneas de contexto, útil para recuperar información enterrada en notas largas.
- Edición programática de ficheros Markdown: integrado en un harness propio, sirve como capa de interpretación de lenguaje natural sobre operaciones de ficheros en scripts de automatización personal.
- Prototipado de agentes de bajo coste: por su tamaño (270 MB) y licencia Apache 2.0, es adecuado para experimentar con arquitecturas de agentes basadas en etiquetas y herramientas en entornos con recursos limitados, como portátiles o dispositivos de borde.
- Base para evaluación de harnesses: al tener un formato de conversación cerrado y determinista, facilita la validación de implementaciones de harness y el testeo de flujos multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16 los pesos ocupan aproximadamente 270 MB; el consumo real depende del contexto (hasta 32.768 tokens) y del backend.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria libre para contextos moderados.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--max-model-len 32768`), transformers con generación controlada por etiquetas de parada, y cualquier servidor que complete texto (endpoints compatibles con text-generation-inference).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mark-135M | 134.515.008 | hasta 32.768 (vLLM) | Asistente de notas con herramientas, formato propio | Apache 2.0 | Hugging Face |
| Mark-1.6B | 1.600 millones (según el autor) | no disponible | Mismo formato y herramientas que Mark-135M, más fiable | no disponible | Hugging Face |
| SmolLM2-135M (base) | 135 millones | no disponible | Modelo de lenguaje general | no disponible | Hugging Face |

El autor recomienda Mark-1.6B sobre Mark-135M cuando el hardware lo permita, ya que la variante pequeña comete más errores al elegir ficheros, al detectar peticiones enterradas en conversación y en tareas de muchos pasos.

## Limitaciones y advertencias

- Modelo de un solo propósito: no mantiene conversación general ni responde sobre temas ajenos a la gestión de notas.
- Mayor tasa de errores que Mark-1.6B: puede elegir el fichero equivocado, pasar por alto peticiones inmersas en otro texto o fallar en tareas de muchos pasos.
- Depende de un harness externo que gestione ficheros, ejecute las herramientas y sanee el texto externo para evitar inyección de etiquetas.
- Solo inglés; no se documenta soporte de otros idiomas.
- Requiere generación con temperatura 0 y parada en etiquetas específicas; un uso fuera de ese protocolo degrada la salida.
- Riesgo de alucinación en la selección de ficheros o en la confirmación de operaciones; el harness debe validar los resultados de las herramientas.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Límite de 20 llamadas por mensaje; el harness debe forzar la respuesta al usuario al alcanzarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-135M
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Mark-1.6B: https://huggingface.co/gszauer/Mark-1.6B
- Documentación de vLLM: https://docs.vllm.ai

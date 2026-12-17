# gszauer/Mark-135M

## Resumen

Mark-135M es un modelo de lenguaje de 135 millones de parámetros desarrollado por el usuario gszauer, obtenido mediante un ajuste fino completo (full fine-tune) de SmolLM2-135M de HuggingFaceTB. Su propósito es muy específico: actuar como asistente de gestión de notas personales en archivos Markdown, interpretando peticiones en lenguaje natural ("apunta que recoja la tintorería", "¿qué me queda en la lista?") y traduciéndolas en llamadas a doce herramientas concretas (`read`, `search`, `find`, `append`, entre otras) para leer, buscar y modificar archivos.

A diferencia de un asistente conversacional general, Mark-135M no charla sobre otros temas ni emplea plantilla de chat o llamadas a herramientas en formato JSON. Utiliza su propio formato de conversación en texto plano con cinco etiquetas especiales (`<|harness|>`, `<|user|>`, `<|assistant|>`, `<|call|>`, `<|echo|>`), cada una de un solo token, y requiere un programa externo (harness) que gestione los archivos y ejecute las herramientas. Es la variante más pequeña de la familia Mark, que incluye también Mark-1.6B con el mismo formato y conjunto de herramientas.

Su relevancia radica en que demuestra que un modelo de 135M parámetros puede ejecutar tareas agénticas de múltiples pasos sobre archivos locales, con un archivo de pesos de unos 270 MB en safetensors y builds ONNX para ejecución en navegador mediante Transformers.js. Está publicado bajo licencia Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (en directorio `onnx/` para Transformers.js) |

## Arquitectura y entrenamiento

Mark-135M es un ajuste fino completo de SmolLM2-135M, un transformer decoder-only de 135 millones de parámetros. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones arquitectónicas propias: la arquitectura subyacente es la del modelo base.

La innovación principal es de diseño de interacción: el modelo emplea un formato de conversación en texto plano con cinco etiquetas de un solo token que marcan el turno de cada participante (harness, usuario, asistente, llamada a herramienta y respuesta final). Cada turno del asistente consiste en un pensamiento breve seguido de exactamente una llamada a herramienta o una respuesta al usuario. El modelo genera con temperatura 0, deteniéndose en las etiquetas de harness o usuario, y el harness externo ejecuta las herramientas y devuelve los resultados. Se permite un máximo de 20 llamadas por mensaje. La herramienta `find` requiere además un pequeño modelo de embeddings en el harness, aunque no se detallan sus características.

## Capacidades

- Generación de texto en inglés orientada a un dominio concreto: gestión de notas en Markdown.
- Llamada a herramientas (tool calling) mediante un formato propio en texto plano, con doce herramientas como `read`, `search`, `find` y `append`.
- Razonamiento multi-paso: cada turno incluye un pensamiento antes de la llamada, y el modelo encadena hasta 20 llamadas por mensaje.
- Lectura y escritura de archivos Markdown con numeración de líneas (hasta 200 líneas por lectura, rangos de líneas específicos con `read FILE 12-17`).
- Búsqueda de texto en todos los archivos, ignorando mayúsculas y mostrando hasta 20 coincidencias con contexto de 5 líneas antes y después.
- Interpretación de marcas temporales en los mensajes del usuario (formato `Tue 2026-11-24 9:12 AM`) para conocer fecha y hora.
- Ejecución en navegador mediante los builds ONNX y Transformers.js.
- No soporta conversación general sobre otros temas: es un modelo de propósito único.
- No utiliza plantilla de chat ni llamadas a herramientas en JSON.

## Casos de uso

- Gestión de listas de la compra: el usuario dicta "añade limas a la lista" y el modelo busca primero si ya existen, lee el archivo para ver el formato (casillas `- [ ]`) y añade la entrada con `append`, confirmando después al usuario. Es adecuado porque el modelo está entrenado específicamente para este flujo de búsqueda-lectura-escritura.
- Registro de citas y recordatorios: el usuario indica "dentista el día 14 a las 2:30" y el modelo extrae la fecha y hora de la marca temporal del mensaje para escribir la entrada en el archivo correspondiente.
- Consultas sobre notas existentes: preguntas como "¿qué me queda en la lista?" se resuelven con `search` o `read` sobre el archivo adecuado y una respuesta breve en una o dos frases.
- Ejecución en navegador sin backend: gracias a los builds ONNX en `onnx/`, puede integrarse en una aplicación web con Transformers.js para gestionar notas locales del usuario sin enviar datos a un servidor.
- Asistente de notas en dispositivos con recursos limitados: con 135M parámetros y unos 270 MB en safetensors, cabe en entornos donde Mark-1.6B no es viable, como portátiles modestos o entornos edge.
- Prototipado de agentes con herramientas: sirve como banco de pruebas para desarrollar harnesses y flujos agénticos con un modelo pequeño y de bajo coste antes de escalar a Mark-1.6B.
- Automatización de mantenimiento de archivos Markdown: tareas como añadir elementos a listas, buscar coincidencias o leer rangos de líneas concretos dentro de un flujo controlado por el harness.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en safetensors para pesos en precisión original; el consumo real depende de la cuantización y del runtime, pero por el tamaño del modelo es inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y también en CPU.
- Opciones de despliegue: vLLM (`vllm serve gszauer/Mark-135M --max-model-len 32768`), Transformers con `transformers`, Transformers.js en navegador mediante los builds ONNX, y cualquier servidor compatible con la API de completions de texto (endpoints compatibles según los tags del Hub).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de despliegue: la generación debe usar temperatura 0, `max_tokens` de hasta 4096 (un turno puede escribir un archivo completo) y parada en las etiquetas de harness y usuario, con `skip_special_tokens` desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mark-135M | 135M | 32.768 tokens | Asistente de notas con 12 herramientas, formato propio | Apache 2.0 | Hugging Face (gszauer/Mark-135M) |
| Mark-1.6B | 1.6B (según nombre) | no disponible | Mismo formato y herramientas que Mark-135M, menos errores | no disponible | Hugging Face (gszauer/Mark-1.6B) |
| SmolLM2-135M (base) | 135M | no disponible en esta ficha | Modelo de lenguaje general | no disponible en esta ficha | Hugging Face (HuggingFaceTB/SmolLM2-135M) |

Mark-135M se diferencia de su modelo base por estar especializado en un flujo agéntico concreto con herramientas y formato propio, a costa de no servir para conversación general. Frente a Mark-1.6B, el autor indica que la variante pequeña comete más errores (elige mal el archivo, pierde peticiones entre conversación irrelevante o falla en tareas de muchos pasos) y recomienda usar 1.6B cuando haya recursos y 135M cuando no.

## Limitaciones y advertencias

- Es un modelo de propósito único: no conversa sobre otros temas fuera de la gestión de notas.
- Mayor tasa de errores que Mark-1.6B: más probabilidad de elegir el archivo equivocado, pasar por alto peticiones mezcladas con otra conversación o fallar en tareas de muchos pasos.
- Solo soporta inglés.
- No usa plantilla de chat ni llamadas a herramientas en JSON; requiere un harness externo que gestione archivos, ejecute las herramientas y devuelva resultados.
- La herramienta `find` necesita un modelo de embeddings adicional en el harness.
- Riesgo de inyección de etiquetas: cualquier texto externo (mensajes, contenido de archivos) no debe contener las cinco etiquetas especiales; el autor recomienda romperlas (por ejemplo `<| call |>`) antes de insertarlas en la conversación.
- Límite de 20 llamadas por mensaje; en la vigésima se debe añadir la línea indicando que es la última llamada permitida y que responda al usuario.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo genera con temperatura 0 para reducir variabilidad.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del autor.
- Los datos de benchmarks y de entrenamiento no están disponibles, lo que dificulta evaluar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-135M
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Mark-1.6B: https://huggingface.co/gszauer/Mark-1.6B
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Documentación de vLLM: https://docs.vllm.ai

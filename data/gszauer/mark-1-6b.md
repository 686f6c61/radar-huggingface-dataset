# gszauer/Mark-1.6B

## Resumen
Mark 1.6B es un modelo especializado en la gestión de notas personales mediante tool calling sobre archivos Markdown. Lo desarrolla el usuario gszauer y parte de un ajuste completo (full fine-tune) del modelo base IBM Granite 4.0 1B base, con 1.631.750.144 pesos. Su propósito es muy concreto: recibir instrucciones en lenguaje natural del estilo de un asistente personal ("anota que recogí la ropa", "¿qué tengo pendiente?") y traducirlas en llamadas a doce herramientas sencillas como `read`, `search`, `find` o `append`, devolviendo después una respuesta breve.

A diferencia de los asistentes habituales, no emplea plantilla de chat ni tool calls en JSON, sino un formato conversacional en texto plano propio con cinco etiquetas especiales de turno, un modelo de razonamiento explícito (un "thought" antes de cada acción) y una arquitectura de *harness* que gestiona archivos, ejecuta las herramientas y devuelve los resultados al modelo. El modelo tiene un contexto configurable de hasta 32.768 tokens, está entrenado solo en inglés y se libera bajo licencia Apache 2.0.

Su interés práctico radica en que demuestra cómo un modelo pequeño (1,6 B parámetros) puede ser útil en producción para una tarea muy delimitada si se le dota de un protocolo de interacción claro y un entorno controlado, evitando la complejidad de prompts gigantes y plantillas de chat. La ficha está pensada para desarrolladores que quieran desplegar un asistente de notas local, auditable y de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (según metadatos del Hub); transformer derivado de Granite 4.0 1B base |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens (según ejemplo de servicio con vLLM) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo se presenta como un full fine-tune de IBM Granite 4.0 1B base, un modelo de 1,63 mil millones de pesos etiquetado en el Hub como `granitemoehybrid`. La arquitectura base de Granite 4.0 combina bloques tipo MoE híbridos con atención y capas recurrentes, lo que reduce el coste de inferencia para un tamaño dado. Los metadatos disponibles no detallan cuántos parámetros están activos por token ni la ratio de mezcla, por lo que ese dato queda como no disponible.

No se publican en la model card detalles sobre el corpus de entrenamiento (número de tokens, composición, proporción de inglés), ni si se aplicaron técnicas de RLHF, DPO o refuerzo posterior. Lo que sí se documenta es el protocolo de interacción aprendido: el modelo emite un turno de pensamiento seguido exactamente de una llamada a herramienta (`<|call|>`) o de una respuesta al usuario (`<|echo|>`), con etiquetas de un solo token para distinguir emisor (harness, usuario, asistente). El modelo está condicionado a la lista de archivos con su número de líneas y a metadatos de título y descripción, lo que le permite razonar sobre qué archivo leer o modificar antes de actuar. La herramienta `find` requiere en el entorno un pequeño modelo de embeddings proporcionado por el harness, aunque no se especifica cuál.

## Capacidades
- Gestión de notas en Markdown: lectura, búsqueda, creación y edición de listas y archivos de notas.
- Tool calling en texto plano mediante doce herramientas propias, entre ellas `read`, `search`, `find` y `append`.
- Razonamiento multi-paso: cada turno incluye un pensamiento explícito antes de llamar a una herramienta o responder, con hasta 20 llamadas por mensaje definidas por el harness.
- Manejo de fechas y horas a partir de la línea de timestamp que precede a cada mensaje del usuario.
- Respuestas conversacionales breves y centradas en el resultado de la acción ejecutada.
- Rechazo de peticiones ajenas a la gestión de notas (el modelo indica que no es su cometido).
- No soporta visión, audio ni generación de código general, al ser un modelo de propósito único.
- No emplea plantilla de chat estándar ni tool calls en JSON; no está pensado para diálogo abierto.

## Casos de uso
- Asistente personal de notas local: el usuario dicta tareas o recordatorios en lenguaje natural y el modelo decide qué archivo leer, buscar o modificar mediante las herramientas; el contexto de hasta 32.768 tokens permite mantener sesiones prolongadas con el listado de archivos y los resultados de las herramientas.
- Gestión de listas de la compra o de tareas: el modelo puede inspeccionar el formato existente (por ejemplo, elementos con casillas `- [ ]`) y añadir nuevas entradas con `append`, respetando la estructura del archivo.
- Registro de actividad diaria (diarios, entrenamientos, hábitos): un archivo con encabezado `# Title` y descripción permite que el modelo lo identifique en la lista inicial y añada entradas con marca de tiempo tomada del mensaje del usuario.
- Búsqueda y recuperación en un directorio de notas: la herramienta `search` localiza coincidencias ignorando mayúsculas y devuelve contexto, lo que permite al modelo contestar preguntas del tipo "¿cuándo fue mi última revisión?".
- Automatización con avisos programados: el harness puede introducir un prompt programado con la etiqueta `<|harness|>` y el modelo decide qué nota revisar o qué recordatorio devolver al usuario.
- Integración en un backend ligero: al ser un modelo de 1,6 B, puede servirse con vLLM en una GPU de consumo y ser invocado mediante la API de completions estándar con temperatura 0, lo que simplifica la integración en una aplicación web o móvil.
- Auditoría y reproducibilidad para investigación: el formato de conversación en texto plano y la ausencia de plantilla de chat permiten inspeccionar cada paso del razonamiento y reproducir exactamente las llamadas a herramientas en un entorno controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: para 1,63 B parámetros en FP16 se sitúan alrededor de 3,3 GB de pesos, más overhead de KV cache; con cuantización a 8 bits bajaría a ~1,7 GB y a 4 bits a ~0,9 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM es suficiente; el modelo cabe holgadamente en una RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo, incluso en modelos con 8 GB si se usa cuantización o FP16 con contexto moderado; la ventana de 32.768 tokens exige más KV cache, por lo que en GPUs pequeñas conviene reducir `--max-model-len`.
- Opciones de despliegue: vLLM (documentado por el autor con `vllm serve gszauer/Mark-1.6B --max-model-len 32768`), transformers, o cualquier backend que ofrezca completions de texto; no se documenta soporte para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles. El autor recomienda temperatura 0, `skip_special_tokens=False` y hasta 4.096 tokens nuevos por turno, ya que un turno puede escribir un archivo completo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mark 1.6B | 1,63 B | 32.768 tokens (según vLLM) | Asistente de notas con 12 herramientas y formato textual propio | Apache 2.0 | Hugging Face (gszauer/Mark-1.6B) |
| IBM Granite 4.0 1B base | 1 B aprox. (base del fine-tune) | no disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face (ibm-granite/granite-4.0-1b-base) |
| Asistentes generalistas pequeños (p. ej. familias 1-3 B con tool calling JSON) | 1-3 B | variable | Chat general y tool calling en JSON | variable | Hugging Face |

La comparativa es limitada: no se dispone de benchmarks publicados del modelo ni de alternativas directas con el mismo protocolo textual. Frente a Granite 4.0 1B base, Mark añade el protocolo de cinco etiquetas, las doce herramientas y el comportamiento de rechazo de tareas ajenas, a costa de perder generalidad.

## Limitaciones y advertencias
- Modelo de propósito único: fuera de la gestión de notas responde que no puede ayudar; no es un asistente general ni un modelo de razonamiento o código.
- Solo inglés: no hay soporte documentado para otros idiomas, por lo que las instrucciones en castellano pueden degradar la calidad.
- Riesgo de alucinación en la confirmación de acciones: el modelo puede afirmar que un cambio se aplicó apoyándose en la salida del harness; la corrección depende de que el harness devuelva resultados reales y verificados.
- Formato frágil: el protocolo exige que el harness inyecte texto de usuario y archivos sin que aparezcan las cinco etiquetas especiales; cualquier etiqueta colada puede corromper el turno. El autor recomienda romperlas con espacios (por ejemplo, `<| call |>`).
- Requiere entorno propio: no funciona como chat aislado; necesita un programa que gestione archivos, ejecute las herramientas, controle el límite de 20 llamadas y, para `find`, disponga de un modelo de embeddings.
- Dependencia de que cada turno empiece con un pensamiento: si el modelo emite directamente `<|call|>` o `<|echo|>`, el autor sugiere sesgar el logit de esas etiquetas durante los primeros 12 tokens y repetir el turno; en producción conviene monitorizar este caso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM y de cualquier modelo de embeddings añadido por el harness.
- Tamaño del repositorio: 39,2 GB, considerablemente mayor que el peso del modelo, por la presencia de múltiples ficheros de pesos; conviene verificar antes de descargar.
- Sin benchmarks públicos: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que la evaluación debe hacerse con un conjunto de pruebas propio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-1.6B
- Modelo base IBM Granite 4.0 1B base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Documentación de vLLM (recomendada por el autor para servir el modelo): https://docs.vllm.ai
- Descargas y metadatos del repositorio: https://huggingface.co/gszauer/Mark-1.6B (sección Files and versions)

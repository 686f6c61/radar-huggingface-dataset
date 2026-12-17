# gszauer/Mark-1.6B

## Resumen

Mark-1.6B es un modelo de lenguaje de 1.631.750.144 parámetros desarrollado por el usuario gszauer, obtenido mediante un ajuste fino completo (full fine-tune) del modelo base IBM Granite 4.0 1B base. Su propósito es muy específico: actuar como asistente personal de notas en Markdown, interpretando instrucciones en lenguaje natural del tipo "añade limas a la lista de la compra" o "¿qué me queda pendiente?" y ejecutando operaciones sobre ficheros de texto plano mediante un protocolo propio de llamadas a herramientas.

La relevancia de este modelo radica en su enfoque de diseño poco convencional: no emplea plantilla de chat ni tool calling en formato JSON, sino un formato de conversación en texto plano con cinco etiquetas especiales (una por token) que marcan turnos del harness, del usuario, del asistente, de llamada a herramienta y de respuesta final. Requiere un programa externo (harness) que gestione los ficheros y ejecute las herramientas. Está disponible bajo licencia Apache 2.0 y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (según etiquetas del Hub); modelo base IBM Granite 4.0 1B base |
| Parámetros totales | 1.631.750.144 (aproximadamente 1,63 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor sugerido con `--max-model-len 32768` en vLLM); no confirmado como contexto nativo máximo |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repositorio 16,3 GB |

## Arquitectura y entrenamiento

El modelo deriva de IBM Granite 4.0 1B base, cuya arquitectura se etiqueta en el Hub como `granitemoehybrid`. No se dispone de información detallada en la model card sobre el número de capas, dimensiones ocultas, mecanismo de atención híbrido o composición del dataset de entrenamiento. El autor indica únicamente que se trata de un ajuste fino completo sobre el modelo base, sin mencionar si hubo RLHF, DPO u otras fases de alineamiento.

La innovación técnica principal no está en la arquitectura del transformer, sino en el protocolo de interacción: el modelo fue entrenado para emitir un "pensamiento" breve seguido exactamente de una etiqueta `call` (llamada a herramienta) o `echo` (respuesta al usuario), con cinco etiquetas de un solo token (`harness`, `user`, `assistant`, `call`, `echo`) que estructuran la conversación. Las llamadas se escriben en texto plano: nombre de herramienta, fichero y números en la primera línea, y contenido a escribir en las líneas siguientes. El modelo debe generar con temperatura 0 y detenerse en `harness` o `user`, permitiendo hasta 4.096 tokens nuevos por turno.

## Capacidades

- Generación de texto en inglés orientada a tareas de gestión de notas en Markdown.
- Llamada a herramientas mediante un protocolo propio de texto plano con doce herramientas entre las que figuran `read`, `search`, `find` y `append`.
- Razonamiento de varios pasos: cada turno incluye un pensamiento breve antes de decidir la siguiente acción, permitiendo cadenas de hasta 20 llamadas por mensaje.
- Gestión de ficheros Markdown: lectura con numeración de líneas (máximo 200 líneas por lectura), búsqueda de texto insensible a mayúsculas (hasta 20 coincidencias con cinco líneas de contexto antes y después), búsqueda por similitud semántica mediante la herramienta `find` (requiere un modelo de embeddings en el harness) y escritura o anexado de contenido.
- Interpretación de fechas y horas a partir de la línea de marca temporal que precede a cada mensaje del usuario (formato `Tue 2026-11-24 9:12 AM`).
- Respuestas conversacionales breves (una o dos frases) tras completar las operaciones.
- No dispone de modo de razonamiento extendido, visión, audio ni otras capacidades multimodales.
- Ámbito restringido: ante peticiones ajenas a las notas, el modelo declara que no puede atenderlas.

## Casos de uso

- **Asistente personal de notas en escritorio**: el modelo se integra en una aplicación local que expone ficheros Markdown al harness. El usuario dicta o escribe entradas ("recoger la tintorería", "dentista el día 14 a las 14:30") y el modelo decide si debe leer, buscar o añadir contenido, confirmando la operación en una frase. Es adecuado porque el protocolo de herramientas está diseñado específicamente para este flujo y el tamaño de 1,6B permite ejecución local.
- **Gestión de listas de la compra y tareas pendientes**: el ejemplo de la model card muestra cómo añade ítems como casillas `- [ ] limes` en `groceries.md` tras comprobar primero que no existen. Encaja en aplicaciones de productividad ligera donde el estado reside en ficheros de texto versionables.
- **Registro de actividad y diarios**: el modelo puede anexar entradas a ficheros como `workout.md` (41 líneas en el ejemplo) manteniendo el formato existente, ya que lee el fichero antes de escribir para respetar la convención de cada nota.
- **Búsqueda semántica sobre notas personales**: la herramienta `find` combina el modelo con un embedding externo en el harness para localizar líneas cercanas en significado a una frase, útil para recuperar información cuando el usuario no recuerda las palabras exactas.
- **Automatización de recordatorios programados**: el harness puede inyectar prompts programados con la etiqueta `harness` (por ejemplo, una revisión diaria de tareas), y el modelo responde consultando los ficheros y resumiendo pendientes.
- **Prototipado de agentes con protocolo de texto plano**: investigadores pueden estudiar cómo un modelo pequeño aprende un formato de tool calling no estándar sin plantilla de chat, útil para experimentos sobre formatos de interacción agente-modelo y sobre robustez frente a inyección de etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 1,63 mil millones de parámetros, en precisión completa (fp32) requiere aproximadamente 6,5 GB de pesos; en bf16/fp16 unos 3,3 GB; en cuantización de 8 bits unos 1,7 GB y en 4 bits en torno a 0,9 GB, más el espacio para la caché KV (hasta 32.768 tokens de contexto según la configuración sugerida).
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM puede servir el modelo en bf16 con contexto moderado; para el contexto completo de 32.768 tokens se recomienda una GPU de 16-24 GB (RTX 4090, A10, L4) o superior (A100, H100) si se necesita mayor concurrencia.
- **Consumer GPU**: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, e incluso en tarjetas de 8 GB si se cuantiza.
- **Opciones de despliegue**: vLLM es la opción documentada por el autor (`vllm serve gszauer/Mark-1.6B --max-model-len 32768`); también puede servirse con `transformers` cargando modelo y tokenizador y deteniendo la generación en las etiquetas `harness` y `user`. No se documentan despliegues con llama.cpp, Ollama ni TGI, aunque al estar en safetensors y ser compatible con endpoints estándar de completado de texto, son viables previa conversión.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mark-1.6B (gszauer) | 1,63B | 32.768 tokens (configuración sugerida) | Asistente de notas Markdown con protocolo propio de herramientas | Apache 2.0 | Hugging Face |
| IBM Granite 4.0 1B base | no disponible (modelo base de 1B) | no disponible | Modelo base de propósito general | no disponible en la información | Hugging Face |
| Modelos de 1-3B con tool calling JSON (familia no especificada) | no disponible | no disponible | Llamada a funciones en formato estándar | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas que permitan contrastar el rendimiento de Mark-1.6B con alternativas de la misma categoría. La comparación más directa es con su propio modelo base, IBM Granite 4.0 1B base, del que hereda arquitectura y pesos, pero la información disponible no incluye métricas de degradación o mejora tras el ajuste fino.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos, pero al ser un ajuste fino sobre un modelo base en inglés, hereda los sesgos del corpus original de Granite, no detallado en la model card.
- **Riesgo de alucinación**: el modelo puede emitir llamadas a herramientas con parámetros incorrectos o respuestas que no reflejen el contenido real de los ficheros; el harness debe validar las operaciones y el modelo depende de los resultados devueltos por el harness para confirmar acciones.
- **Inyección de etiquetas**: cualquier texto externo (mensajes del usuario, contenido de ficheros) debe sanitizarse para que no contenga las cinco etiquetas especiales (`harness`, `user`, `assistant`, `call`, `echo`), ya que el modelo las interpreta como control de turno. El autor recomienda romperlas (por ejemplo, como `<| call |>`).
- **Limitaciones de idioma**: solo inglés; no hay soporte multilingüe documentado.
- **Dependencia del harness**: el modelo no es autónomo; requiere un programa externo que gestione los ficheros, ejecute las herramientas y, para `find`, disponga de un modelo de embeddings adicional.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no obstante, el modelo base IBM Granite 4.0 1B base debe verificarse por si impone condiciones adicionales.
- **Caveats para producción**: temperatura 0 obligatoria, máximo de 20 llamadas por mensaje, límite de 4.096 tokens nuevos por turno, y necesidad de detener la generación en `harness` o `user`. El modelo está marcado como de propósito único: las peticiones fuera del ámbito de notas no se atienden correctamente.
- **Madurez**: el modelo tiene 171 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/gszauer/Mark-1.6B
- Modelo base IBM Granite 4.0 1B base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Documentación de vLLM: https://docs.vllm.ai

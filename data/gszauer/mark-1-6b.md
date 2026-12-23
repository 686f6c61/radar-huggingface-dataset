# gszauer/Mark-1.6B

## Resumen
Mark 1.6B es un modelo de lenguaje de 1.631.750.144 parámetros (aproximadamente 1,63 mil millones) desarrollado por el usuario gszauer como un ajuste completo (full fine-tune) de IBM Granite 4.0 1B base. Su propósito es muy concreto: actuar como asistente personal de notas, guardando, buscando y modificando información en archivos Markdown en texto plano a través de un conjunto de doce herramientas (entre ellas `read`, `search`, `find` y `append`).

El modelo no emplea plantilla de chat ni llamadas a herramientas en JSON. En su lugar define un formato de conversación propio en texto plano con cinco etiquetas especiales (`<|harness|>`, `<|user|>`, `<|assistant|>`, `<|call|>` y `<|echo|>`), cada una tokenizada como un único token, y requiere un pequeño programa externo (harness) que gestiona los archivos, ejecuta las herramientas y devuelve los resultados. Cada turno del asistente consta de un breve pensamiento seguido exactamente de una llamada a herramienta o de una respuesta al usuario.

Es relevante porque demuestra un caso de uso de "modelo pequeño y especializado" (SLM) orientado a agentes con tool calling sobre archivos locales, con licencia Apache 2.0, y porque su diseño de formato de conversación y bucle de ejecución está documentado de forma explícita para integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (según tag de Hugging Face); transformer híbrido derivado de IBM Granite 4.0 1B base |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`); el README indica permitir hasta 4.096 tokens nuevos por turno |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de IBM Granite 4.0 1B base, etiquetado en Hugging Face como `granitemoehybrid`, y ha sido sometido a un ajuste completo (full fine-tune) de todos sus pesos (1,63 mil millones). No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura del backbone sino en el protocolo de interacción: un formato de conversación en texto plano con cinco etiquetas de un solo token, un esquema de herramientas de línea de comandos (`read FILE`, `read FILE 12-17`, `search TEXT`, `find`, `append`, etc.) y un bucle de ejecución determinista (temperatura 0, parada en `<|harness|>` o `<|user|>`, máximo de 20 llamadas por mensaje). La herramienta `find` requiere además un pequeño modelo de embeddings en el harness. Se recomienda un sesgo de logits de -100 sobre las etiquetas `<|call|>`, `<|echo|>`, `<|user|>` y `<|harness|>` durante los primeros 12 tokens cuando el modelo abre un turno directamente con una llamada o una respuesta sin pensamiento previo.

## Capacidades
- Generación de texto en inglés orientada a tareas de gestión de notas.
- Llamada a herramientas (tool calling) mediante un formato propietario en texto plano, no JSON: doce herramientas entre las que se citan `read`, `search`, `find` y `append`.
- Razonamiento de un paso explícito: cada turno incluye un "pensamiento" breve antes de la llamada o la respuesta.
- Ejecución multi-paso dentro de un mismo mensaje del usuario, con un límite de 20 llamadas a herramienta.
- Lectura y escritura de archivos Markdown con numeración de líneas y edición por rangos (`read FILE 12-17`).
- Búsqueda textual insensible a mayúsculas en todos los archivos, con hasta 20 coincidencias y 5 líneas de contexto por coincidencia.
- Comprensión de fecha y hora a partir de la línea de marca temporal del mensaje del usuario (`Tue 2026-11-24 9:12 AM`).
- Modelo de propósito único: ante peticiones ajenas a las notas, declara que no puede atenderlas.
- No soporta visión, audio, modo de razonamiento extendido ni plantilla de chat estándar.

## Casos de uso
- Asistente personal de notas locales: el modelo guarda, busca y modifica entradas en archivos Markdown mediante las herramientas `append`, `read` y `search`, lo que permite mantener un sistema de notas sin base de datos ni servicios en la nube.
- Gestión de listas de la compra y tareas: el ejemplo del README muestra cómo añade elementos con formato de casilla (`- [ ] limes`) tras inspeccionar el archivo existente para respetar su estructura.
- Registro de eventos y recordatorios: la línea de marca temporal del mensaje permite al modelo interpretar fechas ("dentista el 14 a las 2:30") y escribir entradas con contexto temporal en archivos de agenda.
- Automatización de un asistente de voz o chat de bajo coste: al ser un modelo de 1,63 mil millones de parámetros con licencia Apache 2.0, puede desplegarse en una GPU de consumo y servir como backend de un asistente conversacional con herramientas.
- Integración en pipelines de agentes con harness propio: el protocolo de etiquetas y el bucle de ejecución documentado permiten implementar un agente determinista (temperatura 0) con trazas reproducibles, adecuado para entornos donde se exige auditabilidad.
- Búsqueda semántica sobre un corpus de notas: la herramienta `find`, que requiere un modelo de embeddings en el harness, permite recuperar información por similitud cuando la búsqueda literal no encuentra coincidencias.
- Prototipado de investigación en formatos de tool calling alternativos a JSON: el modelo sirve como referencia para estudiar protocolos de conversación basados en etiquetas de un solo token y su efecto en la latencia y la fiabilidad de las llamadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3,3 GB solo para pesos (1,63 mil millones de parámetros), más overhead de KV cache para contextos de hasta 32.768 tokens.
- En cuantización de 8 bits: alrededor de 1,7 GB de pesos; en 4 bits: alrededor de 0,9 GB (estimaciones basadas en el número de parámetros, no en datos publicados por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; A100, H100 o L40S para contextos largos y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: vLLM (el README incluye el comando `vllm serve gszauer/Mark-1.6B --max-model-len 32768`), transformers (carga estándar de modelo y tokenizador) y cualquier servidor compatible con la API de completions de texto.
- Latencia y throughput estimados: no disponibles. El README recomienda temperatura 0 y un máximo de 4.096 tokens nuevos por turno, lo que sugiere turnos de generación relativamente cortos.
- El repositorio ocupa 39,2 GB, lo que indica que contiene múltiples artefactos además de los pesos en safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Mark 1.6B | 1,63 mil millones | 32.768 tokens | Apache 2.0 | Asistente de notas con tool calling en texto plano | Hugging Face (gszauer/Mark-1.6B) |
| IBM Granite 4.0 1B base | 1,63 mil millones (base) | no disponible | Apache 2.0 | Modelo base generalista en inglés | Hugging Face (ibm-granite/granite-4.0-1b-base) |
| Qwen2.5 1.5B Instruct | 1,54 mil millones | 32.768 tokens | Apache 2.0 | Asistente generalista con plantilla de chat y tool calling JSON | Hugging Face (Qwen/Qwen2.5-1.5B-Instruct) |
| Llama 3.2 1B Instruct | 1,24 mil millones | 131.072 tokens | Llama 3.2 Community License | Asistente generalista multilingüe | Hugging Face (meta-llama/Llama-3.2-1B-Instruct) |

Mark 1.6B se diferencia de los modelos generalistas de su tamaño por su especialización en un único dominio (notas en Markdown) y por un protocolo de herramientas propio en lugar de JSON. Frente a su modelo base, añade el ajuste completo para el formato de conversación y las doce herramientas. Los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias
- Modelo de propósito único: fuera del dominio de gestión de notas responde que no puede atender la petición; no es adecuado como asistente generalista.
- Solo inglés: el tag de idioma es `en` y no se documenta soporte multilingüe.
- No usa plantilla de chat ni llamadas a herramientas en JSON, lo que impide su integración directa con frameworks estándar de agentes que esperan esos formatos.
- Requiere un harness externo que gestione los archivos, ejecute las herramientas y devuelva los resultados; el modelo por sí solo no puede leer ni escribir archivos.
- La herramienta `find` necesita un modelo de embeddings adicional en el harness, lo que añade una dependencia no incluida en el repositorio.
- Riesgo de inyección de etiquetas: cualquier texto externo (mensajes del usuario, contenido de archivos) no debe contener las cinco etiquetas especiales; el README indica que deben romperse (por ejemplo, `<| call |>`) antes de insertarlas en la conversación.
- El modelo puede abrir un turno directamente con `<|call|>` o `<|echo|>` sin pensamiento previo; el README recomienda mitigarlo con un sesgo de logits de -100 durante los primeros 12 tokens, lo que indica cierta fragilidad del formato.
- Límite de 20 llamadas a herramienta por mensaje del usuario; superado ese límite, el harness debe forzar una respuesta.
- Riesgo de alucinación en la confirmación de cambios: el modelo puede afirmar que ha modificado un archivo sin que la herramienta se haya ejecutado correctamente; el harness debe verificar los resultados.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el modelo base y el fine-tune no incluyen garantías de exactitud.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a alternativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-1.6B
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Documentación de vLLM: https://docs.vllm.ai

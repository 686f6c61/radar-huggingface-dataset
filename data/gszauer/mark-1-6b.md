# gszauer/Mark-1.6B

## Resumen

Mark 1.6B es un ajuste fino completo de IBM Granite 4.0 1B base (1.631.750.144 pesos) desarrollado por el usuario gszauer y publicado en Hugging Face. No es un asistente conversacional de propósito general: es un modelo de propósito único entrenado para gestionar las notas personales de un usuario en archivos Markdown planos, interpretando mensajes en lenguaje natural y operando sobre ellos mediante doce herramientas pequeñas (`read`, `search`, `find`, `append`, entre otras).

El modelo emplea un formato de conversación propio en texto plano, con etiquetas de un solo token que distinguen turnos del programa anfitrión (harness), del usuario, del pensamiento del modelo, de las llamadas a herramientas y de la respuesta final. No usa plantilla de chat ni llamadas a herramientas en JSON: cada turno del modelo consiste en un pensamiento breve seguido de exactamente una llamada a herramienta o una respuesta al usuario. Requiere un programa externo (harness) que gestione los archivos, ejecute las herramientas y devuelva los resultados.

Es relevante porque muestra una tendencia práctica: modelos pequeños (1,6 B de parámetros) especializados en una tarea acotada con protocolo explícito, desplegables en hardware modesto con vLLM o transformers, y con licencia Apache 2.0. La model card documenta el formato de conversación, el bucle de ejecución y las reglas de seguridad del protocolo con detalle suficiente para integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (según tags del Hub); transformer híbrido derivado de Granite 4.0 1B base |
| Parametros totales | 1.631.750.144 (1,63 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite 4.0 1B base, etiquetado en el Hub como `granitemoehybrid`, y se ha sometido a un ajuste fino completo (full fine-tune) sobre 1,63 B de pesos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovación técnica principal no está en la arquitectura sino en el protocolo: un formato de conversación en texto plano con cinco etiquetas de un solo token (`<|harness|>`, `<|user|>`, `<|assistant|>`, `<|call|>`, `<|echo|>`) que estructuran cada turno. El modelo genera siempre un pensamiento seguido de una única llamada a herramienta o de una respuesta al usuario, lo que permite un bucle determinista de ejecución de herramientas controlado por el harness. La generación se realiza con temperatura 0 y parada en `<|harness|>` o `<|user|>`, con hasta 4.096 tokens nuevos por turno (un turno puede escribir un archivo completo). Se recomienda limitar a 20 llamadas por mensaje y aplicar un sesgo de logits de -100 sobre `<|call|>`, `<|echo|>`, `<|user|>` y `<|harness|>` durante los primeros 12 tokens si el modelo abre un turno sin pensamiento.

## Capacidades

- Gestión de notas personales en archivos Markdown: crear, leer, buscar, encontrar y añadir contenido mediante llamadas a herramientas.
- Llamada a herramientas en formato de texto plano propio (no JSON), con doce herramientas documentadas parcialmente en la model card (`read`, `search`, `find`, `append`, entre otras).
- Razonamiento de varios pasos dentro de un mismo mensaje: el modelo encadena pensamiento, llamada, resultado del harness y nueva llamada hasta responder.
- Interpretación de fecha y hora a partir de una línea de marca temporal en el mensaje del usuario (`Tue 2026-11-24 9:12 AM`).
- Respuestas breves en una o dos frases tras completar las operaciones.
- Rechazo explícito de peticiones fuera del dominio de las notas (según la sección "What to expect" de la model card).
- Soporte multilingüe: solo inglés.
- No soporta plantilla de chat estándar ni tool calling en JSON; requiere un harness externo.

## Casos de uso

- Asistente personal de notas en local: el modelo recibe mensajes como "picked up the dry cleaning" o "dentist on the 14th at 2:30" y los guarda en archivos Markdown mediante `append`, con un harness que mantiene los archivos en disco. Es adecuado por su tamaño reducido y su protocolo determinista con temperatura 0.
- Listas de la compra y tareas: el ejemplo de la model card muestra cómo añade elementos como casillas `- [ ]` en `groceries.md` tras buscar duplicados y leer el archivo para imitar su formato.
- Registro de hábitos y diarios: archivos como `workout.md` con 41 líneas se consultan y actualizan mediante `read` (hasta 200 líneas por llamada) y `append`, lo que permite llevar un historial cronológico sin base de datos.
- Búsqueda en el corpus de notas: la herramienta `search` localiza texto ignorando mayúsculas y devuelve hasta 20 coincidencias con 5 líneas de contexto anterior y posterior; útil para responder "what's still on my list?".
- Automatización de recordatorios: el harness puede inyectar un prompt programado con la etiqueta `<|harness|>` y el modelo responde o modifica notas sin intervención del usuario.
- Integración en pipelines de agentes locales: al servirse con vLLM (`vllm serve gszauer/Mark-1.6B --max-model-len 32768`) o transformers, puede incrustarse en aplicaciones de escritorio o servidores personales que necesiten un asistente de notas con control total sobre los archivos.
- Evaluación de protocolos de tool calling en texto plano: útil como referencia para investigadores que estudien formatos de conversación alternativos a JSON y plantillas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 1,63 B de parámetros, en fp16 serían aproximadamente 3,3 GB de pesos; en cuantizaciones de 8 o 4 bits, alrededor de 1,7 GB y 0,9 GB respectivamente (estimación basada en el tamaño, no en datos publicados).
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPU de consumo como RTX 4090, RTX 3090 o inferiores con suficiente VRAM; también en A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16 (estimación).
- Opciones de despliegue: vLLM (documentado en la model card con `--max-model-len 32768`), transformers (carga estándar de modelo y tokenizador, tokenizando sin tokens especiales adicionales y parando en `<|harness|>` y `<|user|>`), y cualquier servidor compatible con completions de texto.
- Latencia y throughput estimados: no disponible.
- Nota: el tamaño del repositorio en el Hub es de 29,4 GB, muy superior al de los pesos en fp16, lo que sugiere la presencia de múltiples artefactos o checkpoints; no se detalla su contenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mark 1.6B | 1,63 B | 32.768 tokens | Asistente de notas con protocolo de herramientas propio | Apache 2.0 | Hugging Face (gszauer/Mark-1.6B) |
| IBM Granite 4.0 1B base | 1 B (aprox.) | no disponible | Modelo base de propósito general | Apache 2.0 | Hugging Face (ibm-granite/granite-4.0-1b-base) |
| Alternativas de asistente de notas con tool calling en texto plano | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base IBM Granite 4.0 1B es la referencia directa: Mark 1.6B lo especializa en una tarea concreta con un protocolo de conversación propio, a costa de perder generalidad y de requerir un harness externo. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un ajuste fino sobre Granite 4.0 1B, hereda los sesgos del modelo base, no documentados en la información proporcionada.
- Riesgo de alucinación: el modelo puede abrir un turno directamente con `<|call|>` o `<|echo|>` sin pensamiento, algo que la model card describe como raro pero más probable cuando el modelo duda; se mitiga con sesgo de logits de -100 durante los primeros 12 tokens.
- Limitaciones de contexto e idioma: solo inglés; contexto de 32.768 tokens según el ejemplo de despliegue; `read` devuelve como máximo 200 líneas por llamada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de un harness externo y de un modelo de embeddings para la herramienta `find`, cuyas licencias no se detallan.
- Caveats para producción: no usa plantilla de chat ni tool calling en JSON, por lo que no es compatible con APIs estándar de function calling; requiere implementar el bucle de ejecución descrito (construir conversación, generar con temperatura 0, dividir en `<|call|>` o `<|echo|>`, ejecutar herramienta y devolver resultado); limitar a 20 llamadas por mensaje; y sanear cualquier texto externo para que no contenga las cinco etiquetas del protocolo (por ejemplo, rompiéndolas como `<| call |>`).
- El tamaño del repositorio (29,4 GB) es desproporcionado respecto a los pesos del modelo; conviene revisar qué artefactos adicionales contiene antes de descargarlo.
- Solo 442 descargas y 0 likes en el momento de la consulta: proyecto con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-1.6B
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Documentación de vLLM: https://docs.vllm.ai

# gszauer/Mark-135M

## Resumen

Mark-135M es un modelo de lenguaje especializado en la gestion de notas personales mediante llamadas a herramientas, desarrollado por el usuario gszauer. Se trata de un ajuste fino completo (full fine-tune) de SmolLM2-135M, un transformer decoder-only de 134,5 millones de parametros, disenado especificamente para interpretar instrucciones en lenguaje natural sobre ficheros Markdown y ejecutar operaciones sobre ellos a traves de once herramientas como `read`, `search`, `append` o `make`.

El modelo no es un asistente conversacional de proposito general: su unico cometido es guardar, buscar y modificar notas en ficheros Markdown planos. Para ello emplea un formato de conversacion propio en texto plano con cinco etiquetas especiales (`<|harness|>`, `<|user|>`, `<|assistant|>`, `<|call|>`, `<|echo|>`) y requiere un programa externo (harness) que gestione los ficheros y ejecute las herramientas. No utiliza plantilla de chat ni tool calling en formato JSON.

Su relevancia radica en que demuestra que un modelo de tan solo 135 millones de parametros puede orquestar flujos de trabajo con herramientas de forma fiable en un dominio acotado, con un coste computacional minimo. El autor lo presenta como la variante mas pequena de la familia Mark, existiendo tambien una version de 1.6B con el mismo formato y las mismas herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens en despliegue (segun ejemplo con vLLM); limite nativo no especificado |
| Tipos de cuantizacion | No disponible (repo incluye safetensors y ONNX; no se listan cuantizaciones GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Mark-135M es un ajuste fino completo de SmolLM2-135M, un transformer decoder-only de 135 millones de parametros. El modelo conserva la arquitectura del modelo base, pero sustituye el comportamiento conversacional generalista por un formato de dialogo propio en texto plano estructurado en turnos. Cada turno del asistente consiste en un breve razonamiento seguido de exactamente una llamada a herramienta (`<|call|>`) o una respuesta al usuario (`<|echo|>`), lo que fuerza al modelo a planificar antes de actuar y a producir una sola accion por turno.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que es un full fine-tune y que comparte formato de conversacion y conjunto de herramientas con Mark-1.6B, lo que sugiere un pipeline de entrenamiento comun para la familia. La innovacion principal no reside en la arquitectura sino en el diseno del protocolo: un formato de texto plano con etiquetas de un solo token que evita la complejidad del tool calling en JSON y permite servir el modelo con cualquier motor de completado de texto, incluyendo decodificacion determinista con temperatura 0 y parada en etiquetas especificas.

## Capacidades

- Gestion de notas en ficheros Markdown: crear, leer, buscar, anadir, modificar y eliminar lineas de ficheros planos.
- Llamada a herramientas mediante un protocolo de texto plano con once herramientas (`read`, `search`, `make`, `append`, y otras no detalladas en el extracto disponible).
- Razonamiento de multiples pasos: cada turno incluye un pensamiento breve antes de la accion, y el modelo encadena llamadas sucesivas hasta completar la tarea.
- Interpretacion de marcas temporales: lee la fecha y hora del mensaje del usuario para contextualizar operaciones.
- Busqueda de texto en todos los ficheros ignorando mayusculas y minusculas, con contexto de cinco lineas alrededor de cada coincidencia.
- Lectura parcial de ficheros por rango de lineas (por ejemplo, `read FILE 12-17`).
- Generacion de respuestas breves al usuario (una o dos frases) tras completar las operaciones.
- No soporta vision, audio, matematicas avanzadas ni conversacion general fuera del dominio de notas.
- No emplea plantilla de chat ni tool calling en JSON; requiere un harness externo.

## Casos de uso

- Asistente personal de notas por linea de comandos: el modelo recibe mensajes como "apunta comprar lima" y ejecuta la secuencia de busqueda, lectura y escritura sobre ficheros Markdown locales, gestionado por un harness en Python que controla el sistema de ficheros.
- Integracion en un bot de mensajeria: el harness conecta el modelo a un canal de chat (Telegram, Slack) y traduce los mensajes entrantes al formato de conversacion de Mark, permitiendo gestionar listas de la compra, tareas o recordatorios desde el movil.
- Gestion de listas de tareas y compras: el modelo interpreta el formato de checkboxes (`- [ ]` / `- [x]`) y puede anadir, marcar o consultar elementos en ficheros como `groceries.md`, gracias a que lee el contenido existente antes de escribir.
- Registro de habitos y diarios personales: con ficheros como `workout.md` con titulo y descripcion en las dos primeras lineas, el modelo localiza el fichero adecuado por su metadata y anade entradas con fecha.
- Automatizacion de apuntes en entornos de documentacion: el harness puede exponer ficheros Markdown de un repositorio y usar el modelo para localizar y actualizar secciones concretas mediante busqueda y reemplazo de lineas.
- Despliegue en dispositivos con recursos limitados: al ocupar aproximadamente 270 MB en safetensors y requerir muy poca VRAM, puede ejecutarse en CPU o en GPUs de gama baja para asistentes de notas offline, con latencia baja gracias a su tamano reducido.
- Prototipado de agentes con herramientas: sirve como banco de pruebas de bajo coste para validar harnesses y protocolos de tool calling antes de migrar a Mark-1.6B en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no proporciona metricas cuantitativas (MMLU, HumanEval, GSM8K ni evaluaciones especificas de la tarea) y senala cualitativamente que Mark-135M comete mas errores que Mark-1.6B: es mas propenso a elegir el fichero equivocado, a pasar por alto peticiones enterradas en conversacion y a fallar en tareas de muchos pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 (270 MB de pesos) y en torno a 0,15 GB en int8; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad, y es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas y dispositivos de borde.
- Opciones de despliegue: vLLM (el autor documenta `vllm serve gszauer/Mark-135M --max-model-len 32768`), transformers con parada en las etiquetas `<|harness|>` y `<|user|>`, y cualquier motor de completado de texto compatible con la API de OpenAI. El repo incluye pesos ONNX para despliegue sin PyTorch.
- Latencia y throughput estimados: no disponibles de forma numerica; por el tamano del modelo se espera latencia de decenas de milisegundos por turno en GPU y de pocos cientos de milisegundos en CPU, con generacion limitada a 4.096 tokens nuevos por turno y un maximo de 20 llamadas por mensaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mark-135M | 134,5 M | Hasta 32.768 tokens en despliegue | Asistente de notas con herramientas, formato propio | Apache 2.0 | Hugging Face (gszauer/Mark-135M) |
| Mark-1.6B | 1.600 M (aproximado) | No disponible | Mismo formato y herramientas, mayor fiabilidad | No disponible en la informacion | Hugging Face (gszauer/Mark-1.6B) |
| SmolLM2-135M | 135 M | No disponible | Modelo base de proposito general | Apache 2.0 | Hugging Face (HuggingFaceTB/SmolLM2-135M) |

La comparacion directa mas relevante es con Mark-1.6B, del mismo autor: comparte protocolo y herramientas, pero Mark-135M es aproximadamente doce veces mas pequeno y, segun el autor, comete mas errores en seleccion de ficheros, deteccion de peticiones y tareas de multiples pasos. Frente a SmolLM2-135M, el modelo base, Mark-135M sacrifica capacidades generales de conversacion a cambio de especializacion en la tarea de gestion de notas.

## Limitaciones y advertencias

- Modelo de proposito unico: no mantiene conversacion sobre otros temas ni responde a preguntas generales; fuera del dominio de notas su comportamiento no esta garantizado.
- Mayor tasa de error que Mark-1.6B: el autor advierte de fallos en la eleccion de fichero, en la deteccion de peticiones embebidas en conversacion y en tareas de muchos pasos.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Requiere un harness externo: no funciona de forma autonoma; necesita un programa que gestione los ficheros, ejecute las herramientas y devuelva los resultados, ademas de aplicar el limite de 20 llamadas por mensaje.
- Riesgo de inyeccion de etiquetas: cualquier texto externo (mensajes de usuario, contenido de ficheros) debe sanearse para que no contenga las cinco etiquetas del protocolo, ya que de lo contrario podria alterar el flujo de la conversacion.
- Riesgo de alucinacion: puede afirmar que ha realizado una operacion sin que el resultado de la herramienta lo confirme, o malinterpretar el contenido de un fichero; el harness deberia validar las acciones antes de aplicarlas.
- Formato rigido: no usa plantilla de chat ni JSON; cualquier integracion debe respetar exactamente el formato de texto plano y la convencion de fecha y hora en el mensaje del usuario.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Sin datos de benchmarks ni evaluacion cuantitativa publicada, lo que dificulta estimar su fiabilidad antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gszauer/Mark-135M
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Version mayor de la familia, Mark-1.6B: https://huggingface.co/gszauer/Mark-1.6B
- Documentacion de vLLM: https://docs.vllm.ai

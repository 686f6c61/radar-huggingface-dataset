# ambitionmagician/drbrentallenjensen-robot-design

## Resumen

Robot Design Specialist (Demo) es un modelo derivado de SmolLM3-3B, publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se trata de un ajuste especializado en diseño de robots —mecánica, sensado y control— distribuido unicamente en formato GGUF Q4_K_M (unos 1,9 GB), pensado para ejecutarse en local sin conexion ni cuentas en la nube.

El modelo parte de los 3.075.098.624 parametros de HuggingFaceTB/SmolLM3-3B, al que se ha fusionado un adaptador especializado en robotica y posteriormente cuantizado. Su propuesta es funcionar como companero de estudio y referencia tecnica: explicar conceptos, comparar opciones de sensores y actuadores, recorrer ejemplos resueltos o generar preguntas para un experto humano.

Es relevante ahora por su enfoque de despliegue extremadamente ligero (Ollama o cualquier runner compatible con llama.cpp) y por su licencia Apache-2.0, aunque se trata de una demo pequena con 145 descargas y 0 likes en el momento de redactar la ficha, y el propio autor advierte de que puede ser fluido y equivocado al mismo tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de HuggingFaceTB/SmolLM3-3B con adaptador fusionado; detalles internos no disponibles) |
| Parametros totales | 3.075.098.624 (~3,08 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Tamano del repositorio | 1,9 GB |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de SmolLM3-3B (3,08 mil millones de parametros) y anade un adaptador especializado en diseno de robots que, segun la model card, se ha fusionado en los pesos base antes de cuantizar a GGUF Q4_K_M. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El autor aporta una unica metrica de evaluacion: un incremento de +0,6759 en F1 medio de conjuntos de tokens (mean token-set F1) sobre el modelo base en un examen held-out de Robot Design propio, compuesto por ejercicios con plantilla dentro de la distribucion. El propio autor matiza que una puntuacion de simulacro no garantiza el comportamiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles orientada a robotica: mecanica, sensado y control.
- Explicacion de conceptos de ingenieria a distintos niveles de profundidad.
- Comparacion de alternativas tecnicas (sensores, actuadores, enfoques de control).
- Resolucion de ejemplos guiados paso a paso.
- Generacion de preguntas tipo examen y simulacros de evaluacion.
- Redaccion de preguntas tecnicas para consultar a un especialista humano.
- Ejecucion completamente offline en hardware de consumo.
- No consta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- No consta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Estudio y repaso de robotica: el modelo actua como companero de estudio que explica conceptos de cinematica, sensado o control y genera preguntas de autoevaluacion orientadas a un examen.
- Borrador inicial de arquitectura de un robot: a partir de una descripcion textual de la tarea, se le pide proponer combinaciones de sensores y actuadores y justificar la eleccion.
- Comparativa de componentes: consultas del tipo "compara encoder optico frente a magnetico para una articulacion de bajo coste" para obtener un resumen estructurado antes de consultar las hojas de datos.
- Depuracion sobre papel de un diseno: revisar un esquema descrito en texto para detectar incoherencias de alimentacion, limites de par o ausencia de realimentacion.
- Uso en campo sin conectividad: al ejecutarse con Ollama o llama.cpp en un portatil, sirve como referencia tecnica en aviones, talleres o zonas sin cobertura.
- Generacion de preguntas para expertos: redactar cuestiones concretas y bien formuladas que llevar a un ingeniero o proveedor antes de comprometer una compra.
- Formacion y divulgacion: preparar guiones de explicaciones sencillas sobre robotica para talleres o clases introductorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica facilitada por el autor es interna y no comparable:

| Evaluacion | Modelo | Modelo base | Delta |
|---|---|---|---|
| Examen propio de Robot Design (mean token-set F1, held-out) | Adaptador fusionado | SmolLM3-3B | +0,6759 |

Segun la model card, el examen consiste en ejercicios con plantilla dentro de la distribucion, por lo que no debe interpretarse como una garantia de rendimiento en campo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 a 3,5 GB para inferencia con GGUF Q4_K_M (fichero de 1,9 GB mas overhead de contexto y cache KV). El contexto exacto no esta disponible, por lo que la cifra es orientativa.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y GPUs de datacenter como A100 o H100, si bien estas ultimas estan sobredimensionadas para un modelo de 3B cuantizado.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con 4 GB o mas; tambien funciona en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-robot-design`), llama.cpp y cualquier runner compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-robot-design | 3,08B | No disponible | GGUF Q4_K_M | Apache-2.0 | Especialista en diseno de robots (demo) |
| HuggingFaceTB/SmolLM3-3B | 3B | No disponible en esta ficha | Safetensors (modelo base) | No disponible en esta ficha | Modelo generalista base |
| Otros especialistas GGUF de ~3B | No disponible | No disponible | GGUF | Variable | No disponible |

La comparacion mas directa es con su propio modelo base, SmolLM3-3B: el especialista sacrifica generalidad a cambio de un ajuste demostrado (+0,6759 de F1 en el examen del autor) en tareas de robotica, y anade la ventaja practica de distribuirse ya cuantizado en GGUF. No se dispone de datos para comparar con otros especialistas de robotica o con modelos de 3B alternativos.

## Limitaciones y advertencias

- El propio autor advierte de que es una demo pequena que "puede ser fluida y equivocada": riesgo real de alucinacion en datos tecnicos como especificaciones, normativa o valores numericos.
- Solo esta entrenado y evaluado en ingles; no consta soporte multilingue, y en castellano su rendimiento es impredecible.
- La unica evaluacion disponible es un examen interno con ejercicios de plantilla dentro de la distribucion; no hay benchmarks publicos independientes.
- No es apto como sustituto del juicio de un profesional titulado, de la normativa vigente ni de los procedimientos de seguridad de un emplazamiento.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base en safetensors; no se publican otras cuantizaciones ni pesos sin cuantizar.
- La longitud de contexto no se documenta, lo que impide planificar conversaciones o documentos largos con garantias.
- No consta soporte de tool calling ni de pipelines agenticos, por lo que no debe usarse como backend de automatizacion sin validacion adicional.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero al derivar de SmolLM3-3B conviene verificar las condiciones del modelo base antes de redistribuir.
- El proyecto mezcla una demo gratuita con un kit Pro de pago, segun la model card; es un producto de un autor independiente con trayectoria y soporte limitados (145 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-robot-design
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-robot-design
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B (enlace de referencia al modelo base citado en los metadatos)

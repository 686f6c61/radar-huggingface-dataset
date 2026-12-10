# 201STS102/STS_V5-GGUF

## Resumen

STS_V5 es un ajuste fino (fine-tuning) mediante LoRA del modelo Qwen3-0.6B de Alibaba, desarrollado por el usuario 201STS102 y distribuido en formato GGUF con cuantizacion Q4_K_M. Se trata de un modelo de 0,6 mil millones de parametros (596.049.920 exactamente) orientado a tareas verificables de tipo examen: aritmetica basica, conversion de unidades, seguimiento de instrucciones, formato de salida, manejo de simbolos y conocimiento general elemental. No es un asistente conversacional de proposito general, sino un modelo afinado para resolver de forma directa un conjunto fijo de tareas.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, heredando su ventana de contexto y su tokenizador, pero ha sido entrenado para responder sin bloque de razonamiento (sin etiquetas think), lo que lo hace adecuado para entornos con recursos muy limitados como dispositivos moviles. Su repo ocupa 0,4 GB y el archivo GGUF pesa aproximadamente 379 MB, lo que permite ejecutarlo en telefonos y equipos de gama baja mediante llama.cpp y frontends compatibles.

Es relevante ahora por su enfoque de evaluacion: el autor publica un examen propio de 120 preguntas con resultados por categoria, lo que permite medir de forma transparente la mejora respecto a versiones anteriores (15,8% en la base frente a 74,2% en esta version). Aun asi, su alcance es limitado y sus propios fallos documentados (logica con modulo al 0%) deben tenerse en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens recomendados por el autor (contexto nativo de Qwen3-0.6B no indicado en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: STS_V5-Q4_K_M.gguf) |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-0.6B, un transformer denso de la familia Qwen3. El ajuste se realizo mediante LoRA sobre un "examen fijo de tareas verificables" que cubre aritmetica, unidades, instrucciones, formato, simbolos y conocimiento basico. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el autor solo indica que el entrenamiento fue local y que el modelo responde de forma directa, sin bloque de razonamiento (sin etiquetas think).

La innovacion principal no es arquitectonica sino metodologica: el autor define un examen propio de 120 preguntas con categorias ponderadas y publica la evolucion entre versiones (STS_V1 base 15,8%, STS_V4 68,3%, STS_V5 74,2%). El resultado se distribuye unicamente en GGUF Q4_K_M, lo que sugiere un objetivo de despliegue en dispositivos de bajos recursos mas que de reentrenamiento o investigacion.

## Capacidades

- Generacion de texto conversacional breve y directa, en espanol e ingles.
- Aritmetica basica (75% de acierto en el examen propio del autor).
- Conversion de unidades (100% en el examen propio).
- Seguimiento de formato de salida (100% en el examen propio).
- Manejo de simbolos (90% en el examen propio).
- Conocimiento general basico (100% en el examen propio).
- Seguimiento de instrucciones simples (55% en el examen propio).
- No dispone de modo de razonamiento explicito (el autor indica que responde sin bloque de razonamiento).
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Asistente offline en movil para consultas factuales simples: al pesar 379 MB en Q4_K_M y requerir unos 4 hilos, puede ejecutarse en PocketPal AI, ChatterUI o Layla para responder preguntas de conocimiento basico y conversiones de unidades sin conexion.
- Conversion de unidades en aplicaciones de campo: con un 100% de acierto en la categoria de unidades del examen propio, es adecuado para integrarse en utilidades de medida (longitud, peso, temperatura) donde la latencia importa mas que la profundidad de razonamiento.
- Normalizacion y formateo de texto: su 100% en la categoria de formato lo hace util para tareas de reescritura con estructura fija (por ejemplo, convertir entradas libres en campos tabulados) en pipelines ligeros.
- Clasificacion y extraccion de simbolos: con un 90% en manejo de simbolos, puede emplearse para tareas de parseo simple o deteccion de notacion en textos cortos.
- Prototipado y pruebas de concepto de asistentes conversacionales: sirve como modelo de referencia para validar interfaces de chat en llama.cpp antes de escalar a modelos mayores.
- Educacion basica y entrenamiento de operaciones aritmeticas: util como tutor de aritmetica elemental en entornos sin GPU, siempre que se validen las respuestas por su 75% de acierto en esa categoria.
- Filtrado previo en pipelines de bajo coste: puede actuar como primer nivel de respuesta para consultas triviales y derivar el resto a un modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del examen propio del autor (120 preguntas), no benchmarks estandar:

| Evaluacion | Resultado |
|---|---|
| STS_V1 (base) | 15,8% |
| STS_V4 | 68,3% |
| STS_V5 | 74,2% |
| Unidades | 100% |
| Conocimiento | 100% |
| Formato | 100% |
| Simbolos | 90% |
| Aritmetica | 75% |
| Instrucciones | 55% |
| Logica | 0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB con Q4_K_M (el archivo pesa 379 MB; hay que sumar el contexto y el overhead del runtime).
- GPU recomendadas: cualquier GPU consumer con 1 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en cualquier GPU consumer moderna (GTX 1050, RTX 3050, RTX 4090, etc.) y en moviles de gama media-alta.
- Opciones de despliegue: llama.cpp, PocketPal AI, ChatterUI, Layla y frontends compatibles con GGUF. Tambien es compatible con endpoints de tipo OpenAI segun los tags del repo.
- Latencia y throughput: no disponibles; el autor recomienda 4 hilos en movil y un contexto de 2048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| STS_V5 | 0,6B | 2048 recomendado | Apache-2.0 | GGUF Q4_K_M | Ajuste LoRA especializado en examen propio; sin benchmarks estandar |
| Qwen3-0.6B (base) | 0,6B | No indicado en la informacion disponible | Apache-2.0 | safetensors, GGUF | Modelo generalista; el autor reporta 15,8% en su examen |
| SmolLM2-360M | 0,36B | No indicado en la informacion disponible | Apache-2.0 | safetensors, GGUF | Alternativa de tamano similar para entornos moviles; sin datos comparativos en esta ficha |

## Limitaciones y advertencias

- Modelo muy pequeno (0,6B): el propio autor advierte que no es un asistente general.
- Fallo documentado en logica con modulo (por ejemplo, calculo de dias de la semana): 0% en el examen propio.
- Seguimiento de instrucciones limitado: 55% en la categoria correspondiente.
- Riesgo de alucinacion elevado en conocimiento fuera del examen de entrenamiento, dado el tamano y el ajuste especifico.
- Contexto recomendado de solo 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sin bloque de razonamiento: no es adecuado para tareas que requieran cadena de pensamiento explicita.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe integrarse en pipelines que dependan de function calling.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y debe verificarse el cumplimiento de las condiciones de Qwen3-0.6B.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/201STS102/STS_V5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B

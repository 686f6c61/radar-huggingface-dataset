# khalit/t5gemma2-1b-enc-270m-dec-stitched

## Resumen

T5Gemma 2 1B encoder + 270M decoder es un modelo encoder-decoder "empalmado" (stitched) creado por el usuario khalit a partir de dos modelos de Google: el encoder de T5Gemma 2 1B-1B y el decoder de T5Gemma 2 270M-270M. La conexion entre ambos se realiza mediante una unica capa lineal inicializada con un ajuste de regresion ridge desde las salidas del encoder de 1B a las del encoder de 270M. El resultado concentra la mayor parte de los parametros (1.270 millones en total) en el encoder, que es el lado que procesa la entrada larga.

El modelo esta afinado de extremo a extremo para una tarea concreta: leer una transcripcion de conversacion con lineas numeradas y una pregunta con opciones de respuesta definidas, y producir un JSON con los numeros de linea de evidencia, la opcion elegida y un resumen. Forma parte del proyecto encoder-decoder-vs-decoder-only, que compara arquitecturas encoder-decoder y decoder-only en tareas de entrada larga y salida corta.

Es relevante porque explora empiricamente si vale la pena asignar mas capacidad al encoder en lugar del decoder cuando la tarea consiste en leer mucho contexto y generar poco texto, un patron comun en analisis de transcripciones, atencion al cliente y QA documental. El modelo se distribuye bajo licencia Gemma y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (T5Gemma 2 hibrido: encoder de 1B + decoder de 270M unidos por una capa lineal) |
| Parametros totales | 1.270 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens en entrenamiento (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | ingles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (repo de 2,6 GB, cargado con codigo del repositorio, no con `transformers` estandar) |

## Arquitectura y entrenamiento

El modelo combina el encoder de T5Gemma 2 1B-1B con el decoder de T5Gemma 2 270M-270M. Ambos son modelos derivados de Gemma 3 con arquitectura encoder-decoder. La union se hace mediante una capa lineal que inicializa con una regresion ridge ajustada para mapear las salidas del encoder de 1B a las del encoder de 270M, de modo que el decoder de 270M pueda hacer cross-attention sobre representaciones del encoder de 1B. La arquitectura no esta definida en `transformers`; se carga con el codigo del repositorio del proyecto.

El afinado es de extremo a extremo, con todos los parametros, durante una epoca, sin etapa de adaptacion intermedia. Se uso AdamW de 8 bits, tasa de aprendizaje 1e-5, lotes de 32 secuencias de hasta 16.384 tokens y paralelismo de datos en dos GPUs RTX 5090. Los datos de entrenamiento son pares (transcripcion, pregunta) de dialogos de call-center de AppTek, Taskmaster, visitas clinicas ACI-Bench y episodios de podcast SPoRC, etiquetados por LLMs (un modelo abierto local para preguntas generales y Claude Sonnet para eventos raros sobre vulnerabilidad, quejas e insatisfaccion). Solo la parte de preguntas generales con licencia permisiva es publica, como el dataset khalit/transcript-qa.

## Capacidades

- Generacion de JSON estructurado con tres campos: `evidence` (numeros de linea), `answer` (opcion elegida) y `summary` (resumen).
- Razonamiento extractivo sobre transcripciones largas con lineas numeradas: localiza evidencia concreta en el texto de entrada.
- Seleccion de respuesta entre opciones predefinidas (multiple choice) fundamentada en la transcripcion.
- Procesamiento de entradas largas: entrenado con secuencias de hasta 16.384 tokens, adecuado para transcripciones extensas.
- Comprension de dialogos multi-turno (conversaciones de call-center, entrevistas, visitas clinicas, podcasts).
- No soporta tool calling ni function calling.
- No es un modelo de chat ni de proposito general: solo funciona en el formato de tarea para el que fue entrenado.
- Solo ingles.

## Casos de uso

- Analisis de transcripciones de call-center: el modelo lee la transcripcion completa de una llamada y extrae las lineas que evidencian una queja o un problema, devolviendo la opcion de respuesta y un resumen. Es adecuado porque la mayor parte de los parametros esta en el encoder, que es el que procesa el texto largo.
- QA sobre visitas clinicas (ACI-Bench): dado un dialogo medico y una pregunta con opciones, localiza la evidencia en la transcripcion y selecciona la respuesta, util para auditoria de registros clinicos.
- Analisis de entrevistas y podcasts (SPoRC, Taskmaster): extraccion de evidencia y resumen de momentos concretos en episodios largos, aprovechando la ventana de 16.384 tokens.
- Moderacion y deteccion de insatisfaccion: con preguntas de opciones sobre vulnerabilidad, quejas o insatisfaccion, el modelo senala las lineas relevantes para revision humana.
- Generacion de resumenes con trazabilidad: el campo `summary` va acompanado de `evidence`, lo que permite auditar cada resumen contra las lineas citadas.
- Evaluacion comparativa de arquitecturas: util como referencia en experimentos que comparan encoder-decoder frente a decoder-only en tareas de entrada larga y salida corta.
- Anotacion asistida de datasets de transcripciones: el modelo puede pre-etiquetar pares (transcripcion, pregunta) para revision posterior, dado que fue entrenado con etiquetas de LLM.

## Benchmarks y rendimiento

Resultados sobre el split de test limpio de khalit/transcript-qa, evaluados con su `score.py`, una sola semilla. Las puntuaciones son acuerdo con el etiquetador LLM del dataset, no exactitud contra etiquetas humanas.

| Metrica | Este modelo | Suelo (respuesta mayoritaria, sin evidencia) |
|---|---|---|
| Preguntas de entrenamiento | 0,800 | 0,553 |
| Preguntas held-out sin gemelo | 0,641 | 0,582 |
| Evidencia | 0,716 | 0,204 |

El split inverso (encoder de 270M, decoder de 1B, mismo tamano total) obtiene 0,772 / 0,565 / 0,680. El autor advierte que diferencias de 0,01 a 0,05 entre modelos estan dentro de lo que podria mover una segunda semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,6 GB en safetensors; en fp16 se estiman unos 2,5-3 GB de pesos, mas memoria para activaciones y KV cache con contexto largo. Con 16.384 tokens de contexto la memoria de activaciones puede ser considerable.
- GPU recomendadas: el autor entreno en dos RTX 5090; para inferencia, una GPU consumer con 24 GB o mas (RTX 4090, RTX 5090) es suficiente para contexto moderado. Para contexto completo de 16.384 tokens se recomienda 24-48 GB (A6000, L40S, A100).
- Cabe en GPU consumer: si, en tarjetas de 24 GB para secuencias moderadas; para secuencias maximas conviene mas VRAM.
- Opciones de despliegue: el modelo requiere el codigo del repositorio (backend `stitched`), no es compatible con `transformers` estandar ni con llama.cpp, Ollama o vLLM sin adaptacion. El script de generacion del repo es la via soportada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test limpio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (1B enc + 270M dec) | 1,27B | 16.384 tokens (entrenamiento) | 0,800 / 0,641 / 0,716 | Gemma | Hugging Face, requiere codigo del repo |
| Split inverso (270M enc + 1B dec) | 1,27B | 16.384 tokens (entrenamiento) | 0,772 / 0,565 / 0,680 | Gemma | Hugging Face, mismo proyecto |
| google/t5gemma-2-1b-1b | 1B | no disponible en la informacion | no disponible | Gemma | Hugging Face, transformers |
| google/t5gemma-2-270m-270m | 270M | no disponible en la informacion | no disponible | Gemma | Hugging Face, transformers |

## Limitaciones y advertencias

- Solo ingles y solo el formato de tarea concreto; no es un modelo de chat ni de proposito general.
- Entrenado y evaluado contra etiquetas de LLM, por lo que hereda los errores de los etiquetadores; las puntuaciones son acuerdo con el etiquetador, no exactitud humana.
- Una sola semilla y sin intervalos de confianza; diferencias de 0,01 a 0,05 entre modelos no son concluyentes.
- La arquitectura no esta en `transformers`: requiere clonar el repositorio en el commit `25daddb` y usar el backend `stitched`. No hay soporte en vLLM, llama.cpp ni Ollama.
- El modelo base exige aceptar los terminos de Gemma en Hugging Face antes de cargar los pesos.
- Licencia Gemma: uso sujeto a las restricciones de la seccion 3.2 de los terminos y a la Gemma Prohibited Use Policy; revisar antes de uso comercial.
- Riesgo de alucinacion en el campo `summary` y en los numeros de linea de evidencia; conviene validar contra la transcripcion original.
- El dataset publico solo cubre la parte de preguntas generales; los datos de eventos raros (vulnerabilidad, quejas) no son publicos, lo que limita la reproducibilidad de esa parte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khalit/t5gemma2-1b-enc-270m-dec-stitched
- Dataset: https://huggingface.co/datasets/khalit/transcript-qa
- Codigo fuente: https://github.com/khalit7/encoder-decoder-vs-decoder-only (commit `25daddb`)
- Modelo base encoder: https://huggingface.co/google/t5gemma-2-1b-1b
- Modelo base decoder: https://huggingface.co/google/t5gemma-2-270m-270m
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/

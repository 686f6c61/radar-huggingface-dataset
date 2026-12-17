# khalit/t5gemma2-1b-1b-line-pooled

## Resumen

`khalit/t5gemma2-1b-1b-line-pooled` es un ajuste fino de `google/t5gemma-2-1b-1b`, un modelo encoder-decoder de la familia T5Gemma 2 (construido sobre Gemma 3), orientado a una unica tarea: leer transcripciones de conversaciones con lineas numeradas y una pregunta con opciones definidas, y devolver un JSON con las lineas de evidencia, la opcion de respuesta y un resumen. Lo desarrolla el usuario de Hugging Face `khalit` como parte del proyecto comparativo `encoder-decoder-vs-decoder-only`, que evalua modelos encoder-decoder frente a decoder-only en tareas de entrada larga y salida corta.

La innovacion principal es el pooling por lineas: las salidas del encoder sobre el contenido de cada linea se promedian en un unico vector antes de la atencion cruzada, de modo que el decoder atiende sobre una memoria mucho mas corta (una representacion por linea en lugar de una por token), manteniendo vectores propios para los numeros de linea, la pregunta y las instrucciones. El modelo tiene 2.115.977.456 parametros segun los metadatos del Hub (la model card indica 1,70B), un tamano de repositorio de 4,3 GB y esta entrenado sobre contextos de hasta 16.384 tokens. Su relevancia radica en que muestra que el pooling agresivo de la memoria del encoder reduce coste de atencion con una perdida pequena de calidad (0,802 frente a 0,811 en preguntas de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (T5Gemma 2, basado en Gemma 3) con pooling por lineas en la memoria del encoder |
| Parametros totales | 2.115.977.456 (metadatos del Hub); 1,70B segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens durante el entrenamiento; longitud maxima de inferencia no disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma) |
| Formato de pesos | safetensors (libreria `transformers`, con codigo de arquitectura propio del repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `google/t5gemma-2-1b-1b`, un encoder-decoder de aproximadamente 1B de parametros en el encoder y 1B en el decoder. El ajuste introduce una modificacion en la memoria de atencion cruzada: las representaciones del encoder correspondientes al contenido de cada linea de la transcripcion se promedian en un solo vector, mientras que los numeros de linea, la pregunta y las instrucciones conservan sus propios vectores. Esto permite que el decoder atienda sobre una secuencia mucho mas corta y que los numeros de linea citados sigan siendo legibles en la salida. El pooling se activa mediante el campo `pool_lines` de `train_config.json`, que lee el cargador del repositorio. No se anaden pesos nuevos.

El ajuste fino es de parametros completos, end-to-end, durante una epoca, sin etapa de adaptacion intermedia. Se uso AdamW de 8 bits, tasa de aprendizaje 1e-5, lotes de 32 secuencias de hasta 16.384 tokens y paralelismo de datos en dos GPU RTX 5090. Los datos de entrenamiento son pares (transcripcion, pregunta) procedentes de dialogos de centro de llamadas de AppTek, Taskmaster, visitas clinicas ACI-Bench y episodios de podcast SPoRC, etiquetados por LLM: un modelo abierto local para las preguntas generales y Claude Sonnet para las preguntas de eventos raros sobre vulnerabilidad, quejas e insatisfaccion. Solo la parte de preguntas generales con licencia permisiva es publica, como el dataset `khalit/transcript-qa`.

## Capacidades

- Generacion de texto en formato JSON estructurado con los campos `evidence` (numeros de linea), `answer` (opcion elegida) y `summary`.
- Extraccion de evidencia sobre transcripciones largas con lineas numeradas, gracias al pooling por lineas y a contextos de hasta 16.384 tokens.
- Respuesta a preguntas de opcion multiple sobre el contenido de la conversacion.
- Resumen breve de la conversacion orientado a justificar la respuesta.
- Procesamiento de entradas largas con salida corta (tarea para la que fue disenado el proyecto comparativo).
- No es un modelo de chat ni soporta tool calling, function calling, agentes o razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de pensamiento.
- Multilingue: no; solo ingles.

## Casos de uso

- Analisis de calidad en centros de llamadas: el modelo recibe la transcripcion numerada de una llamada y una pregunta con opciones (por ejemplo, si se ofrecio informacion sobre plazos) y devuelve la opcion elegida junto con las lineas exactas que la justifican, lo que permite auditar agentes humanos con trazabilidad.
- Revision de visitas clinicas: sobre transcripciones de ACI-Bench, se pueden formular preguntas de opcion multiple sobre sintomas, medicacion o recomendaciones y obtener evidencia citada por numero de linea para revision clinica o de calidad.
- Extraccion de evidencia en podcasts o entrevistas largas: con entradas de hasta 16.384 tokens, el modelo localiza las lineas relevantes de un episodio (por ejemplo, SPoRC) para responder preguntas factuales con resumen.
- Evaluacion comparativa de arquitecturas: es una pieza del proyecto `encoder-decoder-vs-decoder-only`, util para reproducir experimentos sobre el compromiso entre longitud de memoria del decoder y calidad en tareas de entrada larga y salida corta.
- Filtrado y anotacion de datos de dialogo: el JSON de salida (evidencia, respuesta, resumen) puede alimentar pipelines de etiquetado o control de calidad de datasets de conversaciones.
- Investigacion sobre pooling de memoria en encoder-decoder: sirve como referencia reproducible (codigo en commit `25daddb`, configuracion en `train_config.json`) para estudiar reduccion de coste de atencion cruzada sin pesos nuevos.

## Benchmarks y rendimiento

Resultados en el split de test limpio de `khalit/transcript-qa`, evaluados con su `score.py`, una semilla:

| Modelo | Preguntas de entrenamiento | Preguntas no vistas, sin gemela | Evidencia |
|---|---|---|---|
| Este modelo (con pooling) | 0,802 | 0,679 | 0,717 |
| Mismo modelo sin pooling | 0,811 | 0,686 | 0,727 |
| Suelo (respuesta mayoritaria, sin evidencia) | 0,553 | 0,582 | 0,204 |

Las puntuaciones miden acuerdo con el etiquetador LLM del dataset, no exactitud frente a etiquetas humanas; diferencias de 0,01 a 0,05 entre modelos estan dentro de lo que podria mover una segunda semilla. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,12B parametros en safetensors (4,3 GB de repositorio), la inferencia en fp16/bf16 requiere del orden de 4-5 GB de VRAM mas la memoria de activaciones para contextos de hasta 16.384 tokens.
- GPU recomendadas: el entrenamiento se realizo en dos RTX 5090; para inferencia cabe en GPU consumer de gama alta (RTX 4090, RTX 5090) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, en tarjetas con al menos ~8 GB de VRAM en bf16, sujeto a la longitud de contexto efectiva.
- Opciones de despliegue: el cargador del repositorio `encoder-decoder-vs-decoder-only` (backend `hf_encdec`); la arquitectura no esta en `transformers`, por lo que no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `khalit/t5gemma2-1b-1b-line-pooled` | 2,12B (1,70B segun model card) | hasta 16.384 tokens en entrenamiento | QA sobre transcripciones con evidencia | Gemma Terms of Use | Hugging Face, 14 descargas |
| `google/t5gemma-2-1b-1b` (base) | ~1B encoder + ~1B decoder | no disponible | proposito general encoder-decoder | Gemma Terms of Use | Hugging Face |
| Mismo modelo sin pooling (variante del proyecto) | 2,12B | hasta 16.384 tokens | QA sobre transcripciones | Gemma Terms of Use | repositorio del proyecto |

Frente a la base `google/t5gemma-2-1b-1b`, este ajuste anade la tarea especifica de QA con evidencia y el pooling por lineas, a cambio de perder generalidad y soporte de otros formatos. Frente a la variante sin pooling, reduce la longitud de la memoria del decoder con una perdida de 0,009 en preguntas de entrenamiento, 0,007 en preguntas no vistas y 0,010 en evidencia. No se dispone de comparativas con modelos decoder-only del mismo proyecto en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles y solo el formato de tarea entrenado (JSON con `evidence`, `answer` y `summary`); no es un modelo de chat.
- Entrenado y evaluado contra etiquetas generadas por LLM, por lo que hereda los errores de los etiquetadores.
- Resultados con una sola semilla y sin intervalos de confianza; las diferencias pequenas entre variantes no son concluyentes.
- La arquitectura se define en el repositorio y no en `transformers`; es necesario clonar el codigo en el commit `25daddb` y aceptar los terminos de Gemma del modelo base antes de cargar los pesos.
- Licencia Gemma Terms of Use: sujeto a las restricciones de uso de la seccion 3.2 y a la Gemma Prohibited Use Policy; es un modelo derivado de Gemma.
- El dataset publico solo cubre la parte de preguntas generales; las preguntas de eventos raros (vulnerabilidad, quejas, insatisfaccion) no estan disponibles publicamente.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la salida cita numeros de linea, pero no hay garantia de que la evidencia sea correcta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khalit/t5gemma2-1b-1b-line-pooled
- Modelo base: https://huggingface.co/google/t5gemma-2-1b-1b
- Dataset: https://huggingface.co/datasets/khalit/transcript-qa
- Repositorio de codigo: https://github.com/khalit7/encoder-decoder-vs-decoder-only (commit `25daddb`)
- Articulo: https://levelup.gitconnected.com/encoder-decoder-vs-decoder-only-llm-e9812c936f32
- Politica de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/

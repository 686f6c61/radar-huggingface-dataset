# khalit/t5gemma2-1b-enc-270m-dec-stitched

## Resumen

khalit/t5gemma2-1b-enc-270m-dec-stitched es un modelo encoder-decoder experimental publicado por el usuario khalit que combina el encoder de google/t5gemma-2-1b-1b con el decoder de google/t5gemma-2-270m-270m. La particularidad reside en la "costura" entre ambas mitades: una unica capa lineal, inicializada mediante un ajuste de regresion ridge desde las salidas del encoder de 1B hasta las del encoder de 270M, permite que el decoder asista de forma cruzada a un encoder de distinta familia. El conjunto suma 1,27B de parametros activos en total, concentrados mayoritariamente en el encoder, que es la parte que procesa la entrada larga.

El modelo resuelve una tarea muy concreta: leer transcripciones de conversaciones con lineas numeradas junto a una pregunta con opciones definidas y emitir un JSON con `{"evidence": [numeros de linea], "answer": <opcion>, "summary": "..."}`. Se ha afinado de extremo a extremo durante una epoca sobre el conjunto khalit/transcript-qa, con secuencias de hasta 16.384 tokens y sin etapa de adaptacion intermedia.

Su relevancia es metodologica: forma parte del proyecto encoder-decoder-vs-decoder-only, que compara arquitecturas encoder-decoder frente a decoder-only en tareas de entrada larga y salida corta. Los resultados publicados (0,800 en preguntas vistas, 0,641 en preguntas reservadas sin gemela) superan el suelo de mayoria (0,553 y 0,582) y superan ligeramente a la variante inversa de mismo tamano (0,772 y 0,565).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5Gemma 2), encoder de 1B y decoder de 270M unidos por una capa lineal |
| Parametros totales | 1,27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento (hasta 16.384 por secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (repo de 2,6 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un híbrido de dos modelos T5Gemma 2. El encoder proviene de google/t5gemma-2-1b-1b y el decoder de google/t5gemma-2-270m-270m. Para que el decoder pueda atender al encoder de mayor tamano se introduce una capa lineal de proyeccion, inicializada mediante regresion ridge sobre las salidas del encoder de 1B hacia las del encoder de 270M. La arquitectura no esta definida en `transformers`, sino en el repositorio del autor (commit `25daddb`), por lo que hay que cargarla con el codigo del proyecto.

El afinado es de parametros completos con AdamW de 8 bits, tasa de aprendizaje 1e-5 y lotes de 32 secuencias de hasta 16.384 tokens, en paralelo de datos sobre dos RTX 5090 durante una epoca. Los datos de entrenamiento son pares (transcripcion, pregunta) de dialogos de centro de llamadas de AppTek, Taskmaster, visitas clinicas ACI-Bench y episodios de podcast SPoRC, etiquetados por LLMs: un modelo abierto local para preguntas generales y Claude Sonnet para preguntas de eventos raros sobre vulnerabilidad, quejas e insatisfaccion. Solo la parte de preguntas generales con licencia permisiva es publica, como khalit/transcript-qa. No se especifica numero total de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto estructurada en JSON para la tarea de QA sobre transcripciones.
- Extraccion de evidencia: devuelve numeros de linea concretos del transcript como justificacion.
- Seleccion de respuesta entre opciones definidas en el prompt.
- Generacion de resumen breve asociado a la respuesta.
- Procesamiento de entradas largas (hasta 16.384 tokens) con salida corta.
- Solo funciona en ingles y en el formato de tarea exacto con el que fue entrenado.
- No es un modelo conversacional ni soporta tool calling, agentes ni modos de razonamiento.
- Sin capacidades de vision, audio ni multilingues.

## Casos de uso

- Analisis de calidad en centros de llamadas: procesar transcripciones de grabaciones de atencion al cliente para localizar lineas concretas que justifican una queja o un incumplimiento, aprovechando la salida con numeros de linea.
- Revision de visitas clinicas: revisar transcripciones ACI-Bench-like para responder preguntas sobre sintomas, medicacion o diagnosticos citados, con evidencia trazable a la linea del transcript.
- Indexado y busqueda de podcasts: segmentar episodios de podcast transcritos y responder preguntas sobre contenido especifico (invitados, temas, afirmaciones) con referencias de linea.
- Investigacion sobre arquitecturas encoder-decoder: servir como punto de comparacion reproducible frente a modelos decoder-only en tareas de entrada larga y salida corta dentro del proyecto del autor.
- Evaluacion de tecnicas de "stitching" de modelos de distinto tamano: el modelo sirve como referencia de como inicializar la proyeccion entre encoder y decoder de familias distintas.
- Filtrado de anomalias en conjuntos de dialogos sinteticos: anotar con evidencia y etiqueta las preguntas raras (vulnerabilidad, quejas) de un corpus sin anotar, aunque el rendimiento en esas preguntas no se reporta publicamente.

## Benchmarks y rendimiento

Resultados publicados en el split de test limpio de khalit/transcript-qa, evaluados con su `score.py`, una semilla, como acuerdo con el etiquetador LLM del dataset (no exactitud contra etiquetas humanas):

| Metrica | Trained questions | Held-out, no twin | Evidence |
|---|---|---|---|
| Este modelo (1B enc / 270M dec) | 0,800 | 0,641 | 0,716 |
| Variante inversa (270M enc / 1B dec) | 0,772 | 0,565 | 0,680 |
| Suelo (mayoria, sin evidencia) | 0,553 | 0,582 | 0,204 |

No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar publicados en la informacion disponible. El autor advierte que diferencias de 0,01 a 0,05 entre modelos pueden quedar dentro del rango de variacion de una segunda semilla.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB en fp16 para 1,27B de parametros, mas la KV cache; con cuantizacion de 8 bits o 4 bits (no confirmada para esta arquitectura) bajararia a ~1,5-2 GB.
- GPU recomendadas: el modelo cabe en consumer GPU como RTX 4090, RTX 5090 (el autor entreno sobre dos 5090) y cualquier GPU con al menos 3-4 GB de VRAM.
- Despliegue: el modelo exige el codigo del repositorio (`src.train.generate` con `--backend stitched`). No hay soporte en vLLM, llama.cpp, Ollama ni TGI confirmado en la informacion disponible.
- La carga requiere aceptar los terminos de Gemma en Hugging Face para los modelos base google/t5gemma-2-1b-1b y google/t5gemma-2-270m-270m; el loader construye el modelo desde sus configuraciones y luego carga los pesos cosidos.
- Decodificacion codiciosa (greedy) y prompts con el formato `src/train/data.record_prompt`. Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados (trained / held-out / evidence) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (1B enc / 270M dec) | 1,27B | 16.384 | 0,800 / 0,641 / 0,716 | Gemma Terms | Hugging Face + repo |
| Variante inversa (270M enc / 1B dec) | ~1,27B | 16.384 | 0,772 / 0,565 / 0,680 | Gemma Terms | repo del autor |
| google/t5gemma-2-1b-1b | 1B | no disponible | no disponible | Gemma Terms | Hugging Face |
| google/t5gemma-2-270m-270m | 270M | no disponible | no disponible | Gemma Terms | Hugging Face |

No hay comparativas con modelos decoder-only en tareas similares publicadas en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles y solo el formato exacto de tarea (JSON de evidence/answer/summary); no es un chat ni un modelo general.
- Entrenado y evaluado contra etiquetas generadas por LLMs, por lo que hereda los errores de los etiquetadores; las metricas miden acuerdo, no exactitud humana.
- Una sola semilla y sin intervalos de confianza; diferencias pequenas entre modelos no son estadisticamente significativas.
- El contexto de 16.384 tokens implica atencion cuadratica en encoder y decoder: entradas mas largas no son soportadas.
- La licencia Gemma Terms of Use impone restricciones de uso (seccion 3.2) y la Gemma Prohibited Use Policy; es un Model Derivative de Gemma.
- Requiere aceptar terminos de los modelos base en Hugging Face y cargar codigo del repositorio; no funciona con herramientas estandar sin backend `stitched`.
- El repo de dataset publico solo contiene las preguntas generales; las preguntas de eventos raros no se pueden reproducir publicamente.
- El modelo base viene de T5Gemma 2, con datos de entrenamiento no detallados en la informacion disponible, por lo que no se pueden evaluar sesgos mas alla del dominio ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khalit/t5gemma2-1b-enc-270m-dec-stitched
- Repositorio del proyecto: https://github.com/khalit7/encoder-decoder-vs-decoder-only (commit `25daddb`)
- Articulo: https://levelup.gitconnected.com/encoder-decoder-vs-decoder-only-llm-e9812c936f32
- Dataset: https://huggingface.co/datasets/khalit/transcript-qa
- Modelo base encoder: https://huggingface.co/google/t5gemma-2-1b-1b
- Modelo base decoder: https://huggingface.co/google/t5gemma-2-270m-270m
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/

# anguoyang/minilm-v2-qcs6490

## Resumen

`anguoyang/minilm-v2-qcs6490` no es un modelo nuevo, sino una ficha de medicion publicada sobre el modelo upstream `sentence-transformers/all-MiniLM-L6-v2`. El repositorio documenta la primera medicion publica de ese modelo de embeddings sobre el SoC Qualcomm QCS6490, montado en el kit Dragonwing RB3 Gen 2 Vision Kit. El autor, anguoyang, no distribuye pesos ni artefactos compilados: solo publica numeros medidos y el metodo empleado.

El modelo subyacente es un transformer encoder de 22 millones de parametros que produce embeddings de 384 dimensiones, pensado para similitud semantica, busqueda vectorial y clustering de frases. Su relevancia aqui es de caracter practico: establece una referencia de latencia en hardware edge (39,6 ms por inferencia de 128 tokens en fp32 con el runtime QNN), un dato que no existia en el `perf.yaml` de `qai-hub-models` 0.66.0.

La ficha forma parte de la coleccion `qcs-model-zoo` (28 modelos, 14 categorias) y del repositorio `qcs-bench`. Conviene tratarla como una entrada de benchmark reproducible, no como un checkpoint listo para descargar y usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L6-v2, 6 capas) |
| Parametros totales | 22 millones (aprox.) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada; la medicion usa entradas de 128 tokens |
| Dimension del embedding | 384 |
| Tipos de cuantizacion | fp32 ONNX con opciones de compilacion por defecto de AI Hub (sin cuantizacion explicita); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo upstream all-MiniLM-L6-v2) |
| Formato de pesos | no se publican pesos; el artefacto medido es un ONNX de 90.328.532 bytes exportado desde `qai-hub-models` 0.66.0 |
| Runtime medido | QNN (Qualcomm Neural Network) |
| Dispositivo de referencia | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |

## Arquitectura y entrenamiento

El modelo base es all-MiniLM-L6-v2: un transformer encoder de 6 capas y 22 millones de parametros que mapea texto a un espacio vectorial de 384 dimensiones. Se entrena con objetivos de similitud de frases (contrastivos) para producir embeddings normalizados utiles en recuperacion semantica. Esta ficha no aporta informacion nueva sobre el entrenamiento del modelo original: no se detallan volumen de tokens, composicion del dataset ni fases de RLHF o DPO.

La contribucion tecnica del repositorio es el procedimiento de medicion. Se exporta el modelo a ONNX desde la definicion `minilm_v2` de `qai-hub-models` 0.66.0 y se compila y perfila mediante la API de Qualcomm AI Hub con `submit_inference_job(..., profile=True)`. El valor reportado (39.624 microsegundos) corresponde a `execution_summary.estimated_inference_time`, es decir, una estimacion por grafo y no una latencia extremo a extremo de aplicacion. Los identificadores de trabajo documentados son `jp8kdoxzp` (compilacion) y `jgkkwz4yg` (perfilado).

## Capacidades

- Generacion de embeddings de frases: salida de vectores de 384 dimensiones para similitud semantica y recuperacion.
- Busqueda semantica y recuperacion densa (dense retrieval) sobre corpus de documentos.
- Clustering y deduplicacion de textos por proximidad vectorial.
- Clasificacion de texto mediante embeddings como caracteristica de entrada.
- Ejecucion en hardware edge Qualcomm via QNN, con perfilado reproducible en AI Hub.
- No soporta generacion de texto, razonamiento generativo, tool calling ni capacidades multimodales: es un encoder, no un modelo causal.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en dispositivos edge: indexar y consultar un corpus local en el RB3 Gen 2 sin conexion a la nube, usando los 39,6 ms por consulta de 128 tokens como presupuesto de latencia.
- Deduplicacion de registros en gateways IoT: agrupar lecturas o mensajes de texto similares antes de reenviarlos, aprovechando el bajo coste por inferencia en el QCS6490.
- Clasificacion de incidencias en campo: convertir descripciones de texto en embeddings y asignar categoria por vecino mas cercano contra un conjunto etiquetado, con el modelo ejecutandose en el propio dispositivo.
- Filtrado previo de contenido: descartar o agrupar textos irrelevantes en un pipeline local antes de enviar solo lo necesario a un modelo mayor en servidor.
- Recomendacion de articulos o FAQ: calcular similitud entre la consulta del usuario y un catalogo de respuestas precalculadas en el dispositivo.
- Validacion de pipelines de despliegue edge: usar la medicion como referencia de regresion al cambiar versiones de `qai-hub-models`, opciones de compilacion o cuantizacion en el QCS6490.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 39,6 ms (39.624 microsegundos) |
| Entrada | 1 x 128 tokens (`input_ids`, `attention_mask`) |
| Salida | 1 x 384 embedding |
| Precision | fp32 ONNX, opciones por defecto de AI Hub |
| Runtime | QNN |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Fecha de medicion | 2026-11-18 |

No se han publicado resultados de benchmarks de calidad (MMLU, MTEB u otros) en la informacion disponible. El unico dato de rendimiento es la latencia de inferencia descrita.

## Requisitos de hardware

- Hardware de referencia: kit Dragonwing RB3 Gen 2 con SoC Qualcomm QCS6490 (plataforma edge, no GPU de escritorio).
- VRAM: no aplica; el modelo corre en la NPU/SoC del dispositivo. No se dispone de cifras de memoria del perfilado.
- GPU dedicadas (A100, H100, RTX 4090): no evaluadas en esta ficha; el modelo es lo bastante pequeno (22 M de parametros) para ejecutarse en CPU convencional, pero no hay mediciones publicadas aqui.
- Despliegue: runtime QNN via Qualcomm AI Hub; el flujo documentado pasa por exportacion a ONNX y compilacion con `qai-hub-models` 0.66.0. Opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un encoder de este tipo ni se han documentado.
- Throughput: no disponible; solo se publica el tiempo estimado por inferencia, no peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Contexto | Medicion en QCS6490 | Licencia |
|---|---|---|---|---|---|
| all-MiniLM-L6-v2 (este) | 22 M | 384 | no disponible | 39,6 ms (fp32, 128 tokens) | Apache-2.0 |
| Otras entradas de `qcs-model-zoo` | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de embeddings de la misma familia | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con otros modelos de embeddings en el mismo hardware.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos compilados; no es directamente utilizable como checkpoint. Para reproducir hay que exportar el modelo upstream y compilarlo.
- La cifra de 39,6 ms es una estimacion por grafo de AI Hub, no una latencia extremo a extremo de aplicacion; no incluye preprocesado, tokenizacion ni postprocesado.
- La medicion usa entradas de 128 tokens; el rendimiento con secuencias mas largas no esta documentado.
- No hay datos de calidad (MTEB u otros) en esta ficha; la utilidad del modelo para una tarea concreta debe validarse con el modelo upstream.
- Idiomas soportados no documentados; el modelo base esta orientado principalmente a ingles, pero esto no se confirma en la informacion disponible.
- Riesgo de sesgo y alucinacion del modelo base no evaluado en esta ficha.
- La licencia Apache-2.0 se infiere del modelo upstream citado en la model card; el repositorio en si no declara licencia en los metadatos de Hugging Face.
- Sin descargas ni likes registrados; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/minilm-v2-qcs6490
- Coleccion qcs-model-zoo: https://huggingface.co/collections/anguoyang/qcs-model-zoo-6af6783416f932ebae149279
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
- Modelo upstream (citado en la model card): https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

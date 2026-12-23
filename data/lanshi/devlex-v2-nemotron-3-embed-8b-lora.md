# lanshi/devlex-v2-nemotron-3-embed-8b-lora

## Resumen

DevLex v2 es un adaptador LoRA de PEFT publicado por el usuario lanshi sobre el modelo de embeddings `nvidia/Nemotron-3-Embed-8B-BF16`. Su proposito es especializar el modelo base en recuperacion de terminologia tecnica (terminology retrieval) dentro del dominio DevLex, una tarea de similitud semantica y busqueda de conceptos donde cada consulta debe recuperar la entrada correcta de un glosario o base terminologica.

El adaptador se entrena con un conjunto de 9.892 ejemplos de entrenamiento, 4.612 de validacion y un benchmark de 720 consultas que cubre 300 conceptos, durante 1.860 pasos globales con pooling de tipo mean. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, por lo que requiere cargar el modelo base de 8.000 millones de parametros para su uso.

Es relevante porque demuestra una mejora medible sobre el modelo base en recuperacion top-1 (de 0,9222 a 0,9764 de Recall@1 en el benchmark, y de 0,8812 a 0,9792 en validacion) con un coste de almacenamiento minimo, lo que permite adaptar un modelo de embeddings grande a un vocabulario especializado sin reentrenarlo por completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer de embeddings; arquitectura del modelo base no disponible |
| Parametros totales | Modelo base de 8B (segun el identificador `Nemotron-3-Embed-8B-BF16`); numero exacto de parametros entrenables no disponible (la model card muestra una plantilla sin resolver) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base se referencia en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base `nvidia/Nemotron-3-Embed-8B-BF16` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) gestionado mediante la libreria PEFT, pensado para aplicarse sobre el modelo de embeddings `nvidia/Nemotron-3-Embed-8B-BF16`. El pipeline declarado es `feature-extraction`, es decir, el modelo produce representaciones vectoriales (embeddings) en lugar de texto generativo. El pooling utilizado durante el entrenamiento y la evaluacion es de tipo mean sobre las representaciones del modelo base.

El entrenamiento se realizo sobre 9.892 ejemplos de entrenamiento y 4.612 de validacion, con un benchmark de evaluacion de 720 consultas que abarcan 300 conceptos, durante 1.860 pasos globales. No se dispone de informacion sobre la composicion del dataset, el regimen de hiperparametros (salvo el pooling mean), ni sobre el uso de tecnicas como RLHF o DPO, que no aplican a un modelo de embeddings. El repositorio incluye artefactos de evaluacion (`evaluation/metrics.json`, `report.md`, `training_summary.json`, `config.yaml`) que documentan el proceso, aunque su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica y recuperacion de informacion (feature-extraction).
- Recuperacion de terminologia tecnica especializada (terminology retrieval) en el dominio DevLex.
- Busqueda semantica sobre glosarios y bases de conceptos, con evaluacion especifica en Recall@1, Recall@3, Recall@5, MRR@5 y NDCG@5.
- Pooling de tipo mean para obtener una unica representacion vectorial por consulta o documento.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking; el pipeline es exclusivamente de extraccion de caracteristicas.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Busqueda terminologica en documentacion tecnica: el adaptador mejora el Recall@1 de 0,9222 a 0,9764 sobre el modelo base, por lo que es adecuado para indexar glosarios y recuperar el concepto correcto ante consultas de usuarios.
- Sistemas de preguntas frecuentes especializadas: al mapear consultas a conceptos de un dominio concreto, permite enrutar preguntas hacia la entrada de glosario o articulo correcto con alta precision top-1.
- Deduplicacion y normalizacion de terminos: los embeddings mean-pooled permiten agrupar variantes de un mismo concepto y detectar entradas duplicadas en bases de conocimiento.
- RAG sobre documentacion de dominio: como codificador de consultas y pasajes en un pipeline de recuperacion aumentada, aprovechando la mejora en MRR@5 (de 0,9541 a 0,9882) para priorizar los fragmentos mas relevantes.
- Clasificacion y etiquetado de contenido por concepto: usando la similitud coseno entre el embedding de un texto y los embeddings de los 300 conceptos del benchmark, se pueden asignar etiquetas tematicas.
- Evaluacion comparativa de adaptadores: el repositorio incluye metricas y artefactos de evaluacion que permiten reproducir el benchmark y comparar el efecto del fine-tuning LoRA frente al modelo base en tareas de recuperacion.
- Integracion en motores de busqueda vectorial: al ser un adaptador ligero (0,2 GB) sobre un modelo base de 8B, se puede desplegar en infraestructura existente que ya sirva el modelo base, anadiendo la especializacion sin duplicar el almacenamiento del modelo completo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark v2 de 720 consultas (300 conceptos):

| Metrica | Modelo base | LoRA fine-tuned |
|---|---:|---:|
| Benchmark R@1 | 0,9222 | 0,9764 |
| Benchmark R@3 | 0,9861 | 1,0000 |
| Benchmark R@5 | 0,9931 | 1,0000 |
| MRR@5 | 0,9541 | 0,9882 |
| NDCG@5 | 0,8588 | 0,8572 |
| Val Recall@1 | 0,8812 | 0,9792 |

La mejora es consistente en Recall@1, Recall@3, Recall@5 y MRR@5, mientras que NDCG@5 presenta un ligero descenso (de 0,8588 a 0,8572). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el modelo base de 8B en BF16 se requieren aproximadamente 16 GB de VRAM solo para los pesos, mas el adaptador LoRA (0,2 GB en disco) y el overhead de activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, encajan GPUs con 24 GB o mas (por ejemplo, A10G, L4 de 24 GB, RTX 4090, A100, H100), aunque el dato no esta confirmado por el autor.
- Cabe en GPU consumer: previsiblemente si en GPUs de 24 GB o mas en BF16, o en GPUs de 16 GB con cuantizacion del modelo base; no confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante `transformers` + `peft` segun el ejemplo de la model card (`AutoModel`, `AutoTokenizer`, `PeftModel.from_pretrained`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevLex v2 LoRA (este) | Base 8B + adaptador LoRA | No disponible | R@1 0,9764; MRR@5 0,9882 (benchmark propio) | No disponible | Hugging Face, 0 descargas, 0 likes |
| Nemotron-3-Embed-8B-BF16 (base) | 8B | No disponible | R@1 0,9222; MRR@5 0,9541 (mismo benchmark) | No disponible | Hugging Face (referenciado como base) |
| Otros adaptadores de retrieval terminologico | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa disponible es frente al modelo base, sobre el mismo benchmark. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en el dominio DevLex y en recuperacion de terminologia; su rendimiento fuera de ese dominio no esta documentado y podria degradarse respecto al modelo base.
- NDCG@5 empeora ligeramente tras el fine-tuning (0,8588 a 0,8572), lo que sugiere que la mejora en top-1 no se traduce necesariamente en una mejor ordenacion de los resultados mas alla del primer acierto.
- La model card contiene una plantilla sin resolver en el campo de parametros entrenables (`{ts.get("trainable_params",0):,}`), por lo que no se conoce el numero exacto de parametros del adaptador.
- No se especifica la licencia del adaptador ni del modelo base en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido.
- No se documentan idiomas soportados; el comportamiento multilingue es desconocido.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir falsos positivos en recuperacion si la consulta queda fuera de la distribucion del dominio entrenado.
- Es imprescindible cargar el modelo base `nvidia/Nemotron-3-Embed-8B-BF16`; el adaptador por si solo no es funcional.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/lanshi/devlex-v2-nemotron-3-embed-8b-lora
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Libreria PEFT: https://huggingface.co/docs/peft
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.

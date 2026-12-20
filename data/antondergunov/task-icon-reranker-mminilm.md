# AntonDergunov/task-icon-reranker-mminilm

## Resumen

`task-icon-reranker-mminilm` es un cross-encoder de reordenamiento (reranker) desarrollado por AntonDergunov, pensado para asignar iconos de Material Symbols a tareas de una lista de tareas pendientes. Recibe como entrada la descripcion textual de una tarea y la descripcion textual de un icono, y devuelve un unico logit de relevancia. No es un modelo generativo: es un clasificador de pares (texto de tarea, texto de icono) que puntua la afinidad semantica entre ambos.

El modelo parte de `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` (118 millones de parametros) y se ha ajustado fino sobre listas de tareas e iconos con puntuaciones graduadas. Se distribuye en formato ONNX con pesos en fp16 y salida en fp32, con un tokenizador XLM-R SentencePiece. Su relevancia actual es acotada pero concreta: actua como segunda etapa de un pipeline de seleccion de iconos, reordenando los 20 mejores candidatos que produce el encoder `task-icon-encoder-e5-large-v2` del mismo autor.

Segun la model card, se trata de un checkpoint de investigacion (fecha 2026-12-19) y el trabajo sigue en curso, por lo que el autor recomienda fijar una revision concreta si se depende del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (mMiniLMv2-L12-H384) |
| Parametros totales | 118 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (H384 de la base); truncado a 256 tokens en el ejemplo de uso, cortando solo la descripcion del icono |
| Tipos de cuantizacion | fp16 en los pesos del ONNX, salida fp32 |
| Idiomas soportados | ingles, espanol, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`) + `tokenizer.json` (XLM-R SentencePiece) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de la familia MiniLM: un transformer de 12 capas y dimension oculta 384 derivado de `mmarco-mMiniLMv2-L12-H384-v1`. Procesa conjuntamente la tarea y la descripcion del icono en una sola secuencia y produce un logit escalar por par. La exportacion a ONNX acepta `input_ids` y `attention_mask` (int64, forma `[batch, seq]`) y devuelve `logits` (float32, forma `[batch, 1]`).

El ajuste fino se hizo sobre listas de tareas generadas por el encoder de primera etapa: para cada tarea de entrenamiento se tomaron los 20 mejores iconos candidatos y se etiquetaron con las notas de un juez LLM (3, 2, 1 y 0 para iconos vistos y descartados), ademas de listas reordenadas por un LLM mirando las imagenes de los glifos. La funcion de perdida es ListNet (entropia cruzada entre el softmax de las puntuaciones del modelo y las ganancias normalizadas). Los iconos que el juez no vio no se enmascaran: se mezcla en el objetivo el softmax del encoder sobre la lista. Las descripciones de los iconos son las mismas que las del encoder, escritas por un LLM, y sin incluir los nombres de los iconos.

## Capacidades

- Puntuacion de relevancia entre una tarea en texto plano y la descripcion de un icono de Material Symbols.
- Reordenamiento de una lista de hasta 20 candidatos en una sola pasada por lote.
- Soporte multilingue en ingles, espanol y ruso (heredado del base mMARCO).
- Integracion con un pipeline de dos etapas: el encoder propone candidatos y este modelo los reordena mediante una mezcla ponderada de z-scores (peso `w = 0.4` para el reranker).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Asignacion automatica de iconos en gestores de tareas: dado el titulo de una tarea (o `<parent>: <title>` si tiene encabezado padre), se reordenan los 20 iconos propuestos por el encoder y se elige el de mayor puntuacion combinada. Es adecuado porque el reranker aporta +0.017 nDCG@5 sobre el encoder solo.
- Planificadores de agenda basados en agentes: el modelo encaja como etapa de reordenamiento en el proyecto `agentic-org-planner`, donde el encoder de primera etapa sugiere iconos y este reranker desempata.
- Clasificacion de tareas por categoria visual en aplicaciones de productividad: la salida logit permite umbralizar y decidir si un icono es relevante o descartarlo.
- Sistemas de recomendacion de iconografia en editores de tableros o wikis: se reordena un catalogo reducido de iconos candidatos segun la descripcion semantica de la tarea.
- Procesamiento por lotes en CPU para entornos sin GPU: al ser un modelo de 118 millones de parametros exportado a ONNX fp16, se puede ejecutar con `CPUExecutionProvider` de ONNX Runtime en servidores modestos.
- Filtrado de candidatos en pipelines multilingues: al soportar ingles, espanol y ruso, sirve para tareas redactadas en esos tres idiomas con descripciones de iconos en ingles.

## Benchmarks y rendimiento

Los datos de evaluacion publicados en la model card se refieren al sistema de mezcla (encoder + reranker) sobre 3.230 tareas de desarrollo retenidas, etiquetadas por jueces LLM (etiquetas "silver", no humanas):

| Metrica | Encoder solo | Mezcla con w = 0.4 |
|---|---|---|
| nDCG@5 | 0.661 | 0.679 |
| Hit@1 | 0.782 | 0.812 |

La ganancia de la mezcla frente al encoder solo es de +0.017 nDCG@5, con intervalo de confianza al 95 % de +0.014 a +0.021, calculado eligiendo el peso en la mitad de las tareas y evaluando en la otra mitad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 118 millones de parametros en fp16, lo que supone aproximadamente 0,24 GB de pesos; con el tokenizador y los buffers de ejecucion, cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; el modelo tambien corre en CPU con ONNX Runtime.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` o `CUDAExecutionProvider`), con el tokenizador de Hugging Face `tokenizers`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| task-icon-reranker-mminilm | 118 M | 512 (uso a 256) | Reranker de iconos | Apache 2.0 | Hugging Face, ONNX |
| task-icon-encoder-e5-large-v2 | no disponible | no disponible | Encoder de primera etapa para iconos | no disponible | Hugging Face |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | 118 M | 512 | Cross-encoder generico multilingue | Apache 2.0 | Hugging Face |

La comparativa con modelos de proposito general no es directa: este modelo esta especializado en un dominio muy concreto (iconos de Material Symbols para tareas). Frente a su base `mmarco-mMiniLMv2-L12-H384-v1`, comparte arquitectura y tamano, pero el ajuste fino lo orienta a la puntuacion de pares tarea-icono. Frente al encoder de primera etapa del mismo autor, el reranker no sustituye al encoder: la model card indica que, por si solo, es mas debil que la primera etapa.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento y evaluacion provienen de jueces LLM; las etiquetas humanas aun se estan recogiendo.
- El modelo base se entreno con mMARCO, una traduccion automatica de MS MARCO, cuyos terminos de uso restringen el uso a investigacion no comercial. Conviene revisar esa restriccion antes de un despliegue comercial, aunque la licencia declarada del checkpoint sea Apache 2.0.
- Es un checkpoint de investigacion: el autor advierte de que puede ser reemplazado por un modelo mejor y recomienda fijar una revision.
- El reranker por si solo rinde peor que el encoder de primera etapa; su uso previsto es como segunda etapa con mezcla ponderada (`w = 0.4`).
- El truncado a 256 tokens solo corta la descripcion del icono, no la tarea; descripciones muy largas pueden perder informacion.
- El dominio esta limitado a iconos de Material Symbols y a tareas en ingles, espanol y ruso.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de puntuaciones erroneas en tareas fuera del dominio o con descripciones de iconos ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntonDergunov/task-icon-reranker-mminilm
- Encoder de primera etapa: https://huggingface.co/AntonDergunov/task-icon-encoder-e5-large-v2
- Proyecto agentic-org-planner: https://github.com/anton-dergunov/agentic-org-planner
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Material Symbols (Google Fonts): https://fonts.google.com/icons

# maxdemarzi/bjj-reranker-v3-onnx

## Resumen

BJJ Cross-Encoder Re-Ranker v3.4 es un modelo de reordenación (reranking) de tipo cross-encoder especializado en el dominio del jiu-jitsu brasileño (BJJ). Lo desarrolla Max DeMarzi (usuario `maxdemarzi` en Hugging Face) y parte de `BAAI/bge-reranker-base`, un transformer de 278 millones de parámetros basado en la arquitectura XLM-RoBERTa. El modelo resuelve un problema concreto: mejorar la precisión de la recuperación de fragmentos documentales en un corpus técnico de BJJ, donde la terminología específica (posiciones, sumisiones, transiciones) genera ambigüedad semántica que los rerankers genéricos no resuelven bien.

El autor lo ha ajustado sobre 4.346 tripletas verificadas de cinco vías con negativos duros, compuestas por 3.596 tripletas de citas de guías con contexto de lección y capítulo, 450 tripletas de demostraciones visuales con keyframes y 300 tripletas de taxonomía desambiguada (por ejemplo, `cow-catcher` frente a `knee-tap`, o `half-butterfly` frente a `butterfly-guard`). El resultado se distribuye en formato ONNX, tanto en FP32 (1,06 GB) como en UINT8 cuantizado dinámicamente (266 MB, 4 veces más pequeño), lo que permite inferencia en CPU sin dependencia de PyTorch.

Su relevancia actual es doble: por un lado, demuestra un patrón de adaptación de dominio muy económico (fine-tuning de un reranker pequeño para un vertical concreto); por otro, la exportación a ONNX con cuantización INT8 lo convierte en una pieza desplegable en entornos sin GPU, algo habitual en aplicaciones de nicho donde el coste de infraestructura es determinante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (transformer) |
| Parametros totales | 278 millones (modelo base `BAAI/bge-reranker-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `max_length=384` en la exportación ONNX (eje dinámico de secuencia) |
| Tipos de cuantizacion | FP32 (`model.onnx`, 1,06 GB) y UINT8 dinámica (`model_int8.onnx`, 266 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 e INT8 dinámico) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe un par (consulta, documento) y produce una puntuación de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. Se construye sobre `BAAI/bge-reranker-base`, un XLM-RoBERTa de 278 millones de parámetros, y se exporta a ONNX con ejes dinámicos en `batch_size` y `sequence`, con una longitud máxima de 384 tokens. La inferencia se sirve con `onnxruntime` usando `CPUExecutionProvider` y preferencia automática por el modelo INT8.

El entrenamiento combina dos objetivos: una pérdida InfoNCE listwise de cinco vías con temperatura τ = 0,7 y una pérdida de ranking por márgenes pairwise con margen m = 1,25 y peso α = 0,25. El corpus de ajuste son 4.346 tripletas de cinco vías con negativos duros, divididas en 3.596 tripletas de citas de guías (con contexto de lección y capítulo antepuesto y deduplicación de párrafos co-positivos), 450 tripletas de demostraciones visuales con keyframes y 300 tripletas de taxonomía desambiguada que cubren términos como `cow-catcher`, `knee-tap`, `whizzer`, `body-lock`, `front-headlock`, `half-butterfly` frente a `butterfly-guard`, `ouchi-gari`, `osoto-gari`, `bridge-and-roll`, `von-flue-choke` y `paper-cutter-choke`. La innovación técnica principal es la inclusión de contexto antepuesto (lección, capítulo y cita textual) para desambiguar fragmentos que, aislados, serían indistinguibles.

## Capacidades

- Reordenación de pares consulta-documento con puntuación de relevancia calibrada para el dominio BJJ.
- Desambiguación de terminología técnica específica de jiu-jitsu brasileño (posiciones, sumisiones, barridos, transiciones).
- Manejo de contexto documental antepuesto: lección, capítulo y citas en bloque dentro del propio fragmento.
- Procesamiento de descripciones de demostraciones visuales mediante keyframes.
- Inferencia en CPU sin PyTorch gracias a la exportación ONNX.
- Cuantización INT8 con degradación mínima (las métricas reportadas corresponden a la versión ONNX + INT8).
- Idioma: únicamente inglés; no se documenta soporte multilingüe.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo de ranking, no generativo.

## Casos de uso

- Búsqueda semántica en una base de conocimiento de BJJ: tras una recuperación inicial con un bi-encoder, el reranker reordena los 10-50 candidatos y coloca en primera posición el fragmento correcto, con un Recall@1 del 95,6 % en los pools de evaluación del autor.
- Asistente conversacional de entrenamiento: integrado en un chatbot que responde dudas técnicas ("¿cómo se defiende un triangle desde la guardia cerrada?"), el modelo selecciona el pasaje más relevante del corpus antes de que un LLM genere la respuesta.
- Desambiguación de nomenclatura en taxonomías de técnicas: distingue términos que comparten léxico parcial (`half-butterfly` frente a `butterfly-guard`, `ouchi-gari` frente a `osoto-gari`), útil en glosarios y sistemas de etiquetado.
- Indexación de contenido audiovisual: las tripletas de keyframes permiten puntuar descripciones de fotogramas clave de demostraciones y enlazarlas con la lección textual correspondiente.
- Despliegue en entornos sin GPU: gracias al modelo INT8 de 266 MB, puede ejecutarse en contenedores CPU de bajo coste o en hardware de borde, con `onnxruntime` como única dependencia de inferencia.
- Filtrado de resultados en un motor de búsqueda vertical: como segunda etapa de un pipeline de recuperación en una web o aplicación de contenido marcial, reduciendo falsos positivos del primer nivel.
- Evaluación de calidad de un corpus documental: el reranker puede usarse para detectar fragmentos mal etiquetados o duplicados semánticos en una base de datos de técnicas.

## Benchmarks y rendimiento

Evaluación sobre 250 pools retenidos de 10 candidatos (`data/reranker_v3_eval_report.json`), comparando con el modelo base:

| Metrica | Baseline (`BAAI/bge-reranker-base`) | `bjj-reranker-v3.4` (ONNX + INT8) | Delta |
|---|---|---|---|
| MRR@10 | 0,8217 | 0,9780 | +0,1563 |
| Recall@1 | 67,2 % | 95,6 % | +28,4 % |
| Recall@3 | 94,0 % | 100,0 % | +6,0 % |
| Recall@6 | 99,6 % | 100,0 % | +0,4 % |
| Mean Rank | 1,44 | 1,04 | -0,40 |

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para inferencia en CPU con `onnxruntime`.
- Modelo FP32: 1,06 GB en disco; pico de memoria en CPU del orden de 1,5-2 GB según lote y longitud de secuencia.
- Modelo INT8: 266 MB en disco; pico de memoria en CPU del orden de 500 MB-1 GB.
- GPU recomendadas: no se documentan; cualquier GPU compatible con ONNX Runtime (por ejemplo, A100, H100, RTX 4090) podría usarse con `CUDAExecutionProvider`, pero el autor solo valida `CPUExecutionProvider`.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el caso de uso declarado es CPU.
- Opciones de despliegue: `onnxruntime` (Python), servidor propio del autor (`embed/server.py` en el repositorio `maxdemarzi/bjj-coach`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| `maxdemarzi/bjj-reranker-v3-onnx` | 278 M | 384 tokens | BJJ (inglés) | Apache 2.0 | ONNX FP32/INT8 |
| `BAAI/bge-reranker-base` | 278 M | 512 tokens (típico) | General multilingüe | MIT | Safetensors/PyTorch |
| `BAAI/bge-reranker-large` | 560 M | 512 tokens (típico) | General multilingüe | MIT | Safetensors/PyTorch |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | 22 M | 512 tokens | General (MS MARCO) | Apache 2.0 | PyTorch/ONNX |

El modelo de este análisis sacrifica cobertura multilingüe y generalidad a cambio de una mejora sustancial en su vertical: +28,4 puntos de Recall@1 frente a su propio modelo base en los pools de evaluación del autor. Frente a alternativas genéricas más pequeñas como `ms-marco-MiniLM-L-6-v2`, la comparación directa no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está ajustado para contenido de BJJ en inglés; su rendimiento fuera de ese dominio no está evaluado y probablemente sea inferior al de un reranker genérico.
- Evaluación limitada: las métricas provienen de 250 pools retenidos del propio autor, no de un benchmark independiente; el tamaño y la composición del conjunto de evaluación no están detallados más allá de "10 candidatos por pool".
- Sesgo de dominio: el corpus de entrenamiento procede de guías y demostraciones concretas, por lo que puede favorecer el vocabulario y el estilo de esas fuentes.
- Riesgo de falsos positivos en términos léxicamente próximos no cubiertos por las 300 tripletas de desambiguación.
- Idioma único: no soporta consultas ni documentos en castellano; requiere traducción previa o un modelo multilingüe.
- Longitud de contexto limitada a 384 tokens; documentos más largos deben truncarse o dividirse, con posible pérdida de señal.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `BAAI/bge-reranker-base` (MIT) y de los datasets de entrenamiento, cuyos términos no se detallan.
- Sin datos de latencia ni throughput publicados; el rendimiento en producción debe medirse en el hardware objetivo.
- Cero descargas y cero likes en el momento de la consulta: no hay validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxdemarzi/bjj-reranker-v3-onnx
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Dataset de evaluación: https://huggingface.co/datasets/maxdemarzi/bjj-bench-500
- Dataset de evaluación: https://huggingface.co/datasets/maxdemarzi/bjj-bench-250
- Repositorio del proyecto: https://github.com/maxdemarzi/bjj-coach
- Servidor de inferencia: `embed/server.py` dentro del repositorio anterior

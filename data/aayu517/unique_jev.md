# AAYu517/unique_jev

## Resumen

`unique_jev` es un modelo de decisión de un solo paso (single-forward) construido sobre el backbone de Qwen3.8-27B y publicado por el usuario AAYu517. No es un modelo generativo al uso: recibe un estado textual y un conjunto de preguntas con opciones, y devuelve una distribución de probabilidad sobre 255 códigos de respuesta predefinidos. Su propósito es resolver tareas de elección cerrada (conocimiento, idioma, recuperación, herramientas y artes) dentro de un pipeline de evaluación tipo benchmark.

El modelo se entrenó con un dataset curado interno y posteriormente se aplicó promediado de checkpoints (checkpoint averaging). El backbone se mantiene en BF16 y la cabeza de lectura (readout) en FP32. La arquitectura emplea capas de atención completa no causal, lo que permite que cada token atienda a todo el contexto sin restricción direccional, algo coherente con un uso de extracción de características y decisión más que de generación autoregresiva.

Es relevante ahora porque propone un paradigma distinto al de los LLM conversacionales: en lugar de generar texto libre, emite probabilidades calibradas sobre opciones, lo que facilita la evaluación automática y el uso en sistemas de enrutamiento o clasificación. Con 26.085.330.160 parámetros reales (según safetensors) y licencia Apache-2.0, es un artefacto de investigación con trazabilidad de evaluación pública, aunque sin validación privada oficial todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone Qwen3.8-27B y capas de atención completa no causal; cabeza de decisión de 255 vías |
| Parametros totales | 26.085.330.160 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card declara que no hay truncación fija de longitud de texto) |
| Tipos de cuantizacion | no disponible (backbone en BF16, readout en FP32; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B como backbone y le añade una cabeza de lectura de 255 vías que produce probabilidades sobre los códigos de respuesta. Las capas de atención son completas y no causales, de modo que la representación de cada posición integra todo el contexto de entrada, lo que encaja con la tarea de decisión sobre un estado y un conjunto de preguntas. El backbone se conserva en BF16 y el readout en FP32, presumiblemente para estabilidad numérica en la salida de probabilidades.

El entrenamiento se realizó con un dataset curado interno no especificado en la información disponible, seguido de promediado de checkpoints. No se documentan el número de tokens, la composición del dataset ni si hubo RLHF/DPO. El paquete incluye el runtime de decisión, que se apoya en la implementación Apache-2.0 de D3 (según `NOTICE` y `LICENSE`), y el manifiesto `MODEL_MANIFEST.json` se reconstruye con digests SHA-256 y tamaños de archivo. No se incluyen estados de optimizador ni de reanudación de entrenamiento. La model card indica que el checkpoint no es un release oficial del proyecto upstream del runtime.

## Capacidades

- Decisión de elección cerrada: devuelve probabilidades sobre las opciones proporcionadas en cada pregunta, con un espacio de 255 códigos de respuesta.
- Evaluación en cinco dominios declarados: conocimiento (Knowledge), idioma (Language), recuperación (Retrieval), herramientas (Tools) y artes (Arts).
- Extracción de características: el pipeline declarado es `feature-extraction`, por lo que puede usarse para representaciones internas del backbone.
- Procesamiento por lotes: soporta `batch_size` configurable (8 en la evaluación pública) y `max_batch_tokens` (8192 en el adaptador de un solo request).
- Manejo de OOM: el adaptador reintenta forward-pass con lotes más pequeños y reporta `Unsupported("cuda_oom")` si falla a tamaño de lote uno.
- Sin truncación fija de texto: la model card declara que no hay truncación de longitud de texto y que opciones y texto de entrada nunca se acortan.
- Tool calling / function calling: no disponible como capacidad generativa; el dominio "Tools" se refiere a la evaluación de decisión, no a invocación de funciones.
- Agentes y razonamiento multi-paso: no disponible; el modelo es de un solo forward.
- Capacidades multilingües: no disponible (idiomas no declarados; el dominio Language obtuvo 74.55 en la evaluación pública).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación automática de modelos de decisión: el modelo puede integrarse en suites de benchmark que construyan preguntas con opciones y comparen la distribución de probabilidad emitida con la respuesta correcta, gracias a su readout de 255 vías y a la ausencia de truncación fija.
- Enrutamiento de consultas en pipelines de NLP: dado un estado textual y un conjunto de etiquetas candidatas, el modelo devuelve probabilidades que pueden usarse para clasificar la intención o el dominio de una petición antes de derivarla a un módulo especializado.
- Clasificación de conocimiento y recuperación: en tareas de "Knowledge" y "Retrieval" (61.01 y 69.81 en la evaluación pública), puede emplearse para decidir si una consulta requiere recuperación externa o puede responderse con conocimiento paramétrico.
- Selección de herramientas en sistemas compuestos: el dominio "Tools" (86.57) sugiere que el modelo discrimina bien entre opciones de herramientas; puede usarse como selector de herramienta dentro de un orquestador, siempre que las opciones se presenten como preguntas de elección.
- Investigación sobre calibración de probabilidades: al emitir FP32 en el readout, es adecuado para estudiar calibración y comparar distribuciones frente a modelos generativos en tareas de elección cerrada.
- Extracción de características para downstream: con pipeline `feature-extraction`, el backbone puede alimentar clasificadores o modelos de ranking que necesiten representaciones contextuales completas (atención no causal).
- Evaluación comparativa de checkpoints: el promediado de checkpoints y la preservación del alias `unique_jev_retrain_selected` en el ledger facilitan reproducir y comparar variantes del modelo en el mismo harness.

## Benchmarks y rendimiento

La model card reporta resultados de la evaluación pública "Decision Index Public Text 0.3", con 140.178 peticiones puntuadas y cobertura completa (el ledger original contiene 140.620 peticiones incluyendo exclusiones oficiales). Son resultados públicos locales, no privados ni "Full"; la evaluación privada oficial y las comprobaciones de latencia están pendientes.

| Dominio | Puntuacion |
|---|---:|
| Knowledge | 61.01 |
| Language | 74.55 |
| Retrieval | 69.81 |
| Tools | 86.57 |
| Arts | 59.82 |
| Total publico | 70.83 |

Condiciones de inferencia declaradas: dos nodos con ocho A800 80GB cada uno, ocho peticiones concurrentes por nodo, batch de preguntas de 8 y sin promediado de permutaciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26.085 millones de parámetros en BF16, el peso ronda los 52 GB; se necesita al menos una GPU de 80 GB para cargar el checkpoint completo sin cuantizar. El tamaño del repo (52,2 GB) es coherente con esta estimación.
- GPU recomendadas: A800 80GB y A100 80GB son las empleadas en la evaluación pública; H100 80GB es igualmente adecuada por memoria. Para consumer GPU no cabe en BF16.
- Cabe en consumer GPU: no en BF16. No se documentan cuantizaciones (GGUF, AWQ, GPTQ) que permitan reducir por debajo de 24 GB, por lo que no se puede confirmar su viabilidad en RTX 4090 (24 GB) o similares.
- Opciones de despliegue: el runtime nativo vía `transformers` con `trust_remote_code=True` y el adaptador `unique_jev_engine:UniqueJevEngine`; el adaptador de un solo request está pensado para evaluación del mantenedor, mientras que la ejecución pública histórica usó un wrapper de planificación multi-GPU local cuyo commit original no se registró. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; las comprobaciones oficiales de latencia están pendientes. La evaluación pública usó 8 peticiones concurrentes por nodo y batch de preguntas de 8.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de decisión de elección cerrada con readout de 255 vías en la documentación proporcionada. Como referencia de backbone, se compara con el modelo base del que deriva.

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unique_jev | 26.085 M | no disponible | Decision, 255 vías, atención no causal | apache-2.0 | Hugging Face (AAYu517) |
| Qwen/Qwen3.8-27B | no disponible en la informacion | no disponible en la informacion | Generativo (backbone) | no disponible en la informacion | Hugging Face (Qwen) |
| Alternativas de decision comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados solo públicos y locales: el 70.83 del Decision Index Public Text 0.3 no es una puntuación privada ni "Full"; la evaluación privada oficial y las pruebas de latencia están pendientes.
- Sin datos de entrenamiento: se desconoce el dataset, el número de tokens y si hubo RLHF/DPO, lo que impide evaluar sesgos de composición.
- Idiomas no declarados: no hay lista de idiomas soportados; el rendimiento multilingüe solo puede inferirse del dominio Language (74.55), insuficiente para garantizar cobertura.
- Riesgo de alucinación: al ser un modelo de decisión sobre opciones, el riesgo se traslada a una mala calibración de probabilidades; no se han publicado métricas de calibración (ECE, Brier).
- Sin cuantizaciones documentadas: no se puede desplegar en hardware de menos de 80 GB sin trabajo adicional de cuantización no validado.
- Dependencia de código remoto: requiere `trust_remote_code=True` y un runtime propio (`unique_jev_engine`), lo que añade superficie de auditoría y riesgo de suministro.
- Reproducibilidad parcial: el wrapper de planificación multi-GPU usado en la ejecución pública no tiene commit registrado, y el alias `unique_jev_retrain_selected` se conserva en el ledger sin modificar.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no es un release oficial del proyecto upstream del runtime (D3); deben respetarse `NOTICE` y `LICENSE`.
- Sin modo generativo: no produce texto libre, por lo que no sustituye a un LLM conversacional en tareas abiertas.
- Advertencia de producción: el adaptador de un solo request está pensado para evaluación del mantenedor; para producción habría que validar el wrapper de batching y el manejo de OOM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AAYu517/unique_jev
- Resultados de evaluación: https://huggingface.co/datasets/AAYu517/unique_jev-results
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.

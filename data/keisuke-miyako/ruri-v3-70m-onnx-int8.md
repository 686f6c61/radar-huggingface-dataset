# keisuke-miyako/ruri-v3-70m-onnx-int8

## Resumen

`keisuke-miyako/ruri-v3-70m-onnx-int8` es una conversión a ONNX con cuantización INT8 del modelo `cl-nagoya/ruri-v3-70m`, un modelo de la familia Ruri v3 desarrollada por el laboratorio cl-nagoya (Nagoya University) orientado a japonés y basado en la arquitectura ModernBERT. El modelo original está pensado para tareas de representación de texto (embeddings y clasificación) en japonés, y esta variante publicada por el usuario keisuke-miyako lo empaqueta en formato ONNX cuantizado para facilitar su despliegue en entornos de inferencia ligeros, sin necesidad de GPU de gran tamaño ni de frameworks de Python pesados.

La relevancia de esta ficha radica en que se trata de una variante de despliegue (quantized ONNX) de un modelo compacto de ~70 millones de parámetros, con un tamaño de repositorio de 0,1 GB, lo que lo hace adecuado para inferencia en CPU y en entornos con restricciones de memoria. La model card del repositorio es mínima (solo metadatos de idioma y modelo base), por lo que gran parte de las especificaciones se derivan de los metadatos de Hugging Face y de la arquitectura conocida de la familia Ruri v3 / ModernBERT, indicando explícitamente "no disponible" cuando no hay dato confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención lineal y RoPE) |
| Parametros totales | ~70 millones (según el nombre del modelo base `ruri-v3-70m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (ModernBERT soporta hasta 8192 tokens en la arquitectura base; no confirmado para esta variante) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (cuantizado INT8) |

## Arquitectura y entrenamiento

El modelo base `cl-nagoya/ruri-v3-70m` pertenece a la familia Ruri v3 de cl-nagoya, construida sobre ModernBERT, un encoder transformer que incorpora atención lineal (linear attention) y codificación posicional rotatoria (RoPE), lo que permite contextos más largos que los transformers clásicos con atención cuadrática. Con ~70 millones de parámetros, es un modelo compacto orientado a representaciones de texto en japonés (embeddings para búsqueda semántica, clasificación y tareas de retrieval).

La variante `onnx-int8` es una conversión realizada por keisuke-miyako que aplica cuantización INT8 sobre los pesos y exporta el grafo a formato ONNX. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones específicas de esta conversión (por ejemplo, si se usó cuantización dinámica o estática). Estos datos figuran como no disponibles.

## Capacidades

- Generación de representaciones de texto (embeddings) en japonés para búsqueda semántica, similitud y retrieval.
- Clasificación de texto y tareas de understanding en japonés (encoder, no generativo).
- Inferencia en formato ONNX, lo que permite ejecución en runtimes como ONNX Runtime, sin dependencia de PyTorch en producción.
- Cuantización INT8 que reduce el tamaño del modelo (~0,1 GB en el repositorio) y el consumo de memoria en CPU.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al japonés según los metadatos (`language: ja`).
- No se dispone de información sobre modos especiales (thinking, visión, audio).

## Casos de uso

- Búsqueda semántica en japonés: el modelo genera embeddings que pueden indexarse en un motor vectorial (por ejemplo, FAISS o pgvector) para recuperar documentos relevantes en aplicaciones de búsqueda interna o bases de conocimiento en japonés.
- Clasificación de texto en producción: al ser un encoder compacto en ONNX INT8, puede desplegarse en CPU para tareas de moderación, etiquetado o enrutamiento de tickets en japonés con baja latencia.
- Sistemas de recomendación basados en contenido: los embeddings de ítems y consultas permiten calcular similitud coseno para recomendar artículos o productos en japonés.
- Detección de duplicados y clustering de documentos: la representación vectorial facilita agrupar textos similares en pipelines de deduplicación de corpus en japonés.
- RAG ligero en entornos sin GPU: al ejecutarse en ONNX Runtime con cuantización INT8, puede integrarse como componente de recuperación en sistemas RAG que corren en servidores CPU o edge.
- Filtrado previo en pipelines de datos: clasificar o puntuar grandes volúmenes de texto japonés antes de pasarlos a un modelo generativo más costoso, reduciendo el coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de ~70M parámetros en INT8, el peso ocupa aproximadamente 70 MB; en CPU el consumo de RAM es del orden de cientos de MB incluyendo el runtime.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en consumer GPU y en CPU convencional; el repositorio ocupa 0,1 GB.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integración con frameworks que acepten ONNX; no se indica soporte específico para vLLM, llama.cpp, Ollama o TGI (no disponibles para este formato).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| keisuke-miyako/ruri-v3-70m-onnx-int8 | ~70M | no disponible | ONNX INT8 | no disponible | Variante cuantizada para despliegue ligero |
| cl-nagoya/ruri-v3-70m | ~70M | no disponible | safetensors (PyTorch) | no disponible | Modelo base original en japonés |
| cl-nagoya/ruri-v3-310m | ~310M | no disponible | safetensors (PyTorch) | no disponible | Versión más grande de la misma familia |
| ModernBERT-base | ~149M | hasta 8192 | safetensors (PyTorch) | no disponible | Arquitectura base multilingüe/inglés |

La comparativa se limita a modelos de la misma familia y arquitectura; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no se documentan sesgos, datos de entrenamiento ni evaluación, por lo que el riesgo de sesgos en japonés no está caracterizado.
- Al ser un encoder de representación y no un modelo generativo, no debe usarse para generación de texto ni para tareas de razonamiento conversacional.
- La cuantización INT8 puede introducir una ligera degradación en la calidad de los embeddings frente al modelo base en FP32; no se han publicado métricas de esa pérdida.
- El soporte de idiomas se limita al japonés según los metadatos; el rendimiento en otros idiomas no está garantizado.
- La licencia no está indicada en la información disponible, por lo que debe verificarse antes de un uso comercial.
- La longitud de contexto no está confirmada para esta variante cuantizada; conviene validar el comportamiento con secuencias largas antes de producción.
- El repositorio tiene muy pocas descargas (4) y ningún like, lo que sugiere que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/keisuke-miyako/ruri-v3-70m-onnx-int8
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-70m
- Organización cl-nagoya: https://huggingface.co/cl-nagoya

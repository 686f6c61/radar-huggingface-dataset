# Aureliolo/steamgauge-search-reranker

## Resumen

SteamGauge search reranker es una exportación a ONNX en precisión media (fp16) del modelo Qwen/Qwen3-Reranker-0.6B, publicada por el usuario Aureliolo para el proyecto SteamGauge, una herramienta de búsqueda semántica sobre reseñas de Steam. El modelo actúa como re-ranker: recibe una consulta y un pasaje candidato y devuelve una puntuación de pertinencia, ordenando los resultados que previamente ha recuperado un encoder de búsqueda. No es un modelo entrenado desde cero: el peso técnico del desarrollo corresponde a Qwen, y esta publicación se limita a la conversión y empaquetado para inferencia con ONNX Runtime.

La ficha es relevante porque ejemplifica un patrón habitual en despliegues locales: tomar un reranker de 0,6B parámetros de la familia Qwen3, convertirlo a ONNX en fp16 y consumirlo desde aplicaciones de escritorio o entornos sin GPU dedicada (el autor menciona DirectML). Con 1,3 GB de repositorio, la huella del artefacto es manejable para distribución y ejecución en hardware modesto.

El modelo se publica bajo licencia Apache-2.0, la misma del modelo base, y está orientado exclusivamente a la tarea de ranking de texto (pipeline `text-ranking`). No se documentan capacidades generativas, de visión ni de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de la familia Qwen3, exportado a grafo ONNX |
| Parametros totales | 0,6B (heredados de Qwen/Qwen3-Reranker-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (precisión media en ONNX); no se indican otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) junto con `tokenizer.json` |

Detalles de la interfaz de inferencia:

| Elemento | Valor |
|---|---|
| Entradas | `input_ids` y `attention_mask`, con padding a la derecha |
| Salida | `score`, probabilidad de que un pasaje responda a la consulta |
| Mecanismo de puntuación | Probabilidad derivada de los tokens "yes" y "no" en el último token; solo se conservan esas dos filas de la capa de salida |
| Prompt | Formato propio del reranker con turnos de sistema y usuario que contienen `Instruct`, `Query` y `Document` |
| Validación | Script `training/export_search.py` en el repositorio GitHub, que mide la desviación de puntuaciones respecto al modelo original sobre DirectML |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Reranker-0.6B, un transformer encoder de la familia Qwen3 especializado en ranking. La publicación de Aureliolo no incluye entrenamiento propio: es una exportación a un grafo ONNX en FP16 del checkpoint original. La innovación técnica concreta está en el recorte de la cabeza de clasificación: en lugar de mantener el vocabulario completo, se conservan únicamente las dos filas correspondientes a los tokens "yes" y "no", de modo que la salida del grafo se reduce a una única probabilidad por par consulta-pasaje. El prompt concatena sistema y usuario con las etiquetas `Instruct`, `Query` y `Document`, siguiendo el formato documentado en la model card del modelo base.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon etapas de RLHF, DPO o aprendizaje por preferencias. Tampoco constan detalles sobre la etapa de conversión: número de operadores fusio­nados, versión de opset ni precisión exacta de la calibración. La verificación propuesta por el autor consiste en comparar las puntuaciones del grafo ONNX frente a las del modelo original ejecutando ambos sobre DirectML, lo que sugiere que el objetivo de despliegue principal es Windows con aceleración DirectML.

## Capacidades

- Ranking de texto para pares consulta-pasaje: devuelve una probabilidad calibrada entre 0 y 1 de que el documento responda a la consulta.
- Re-ranking en pipelines de recuperación en dos etapas: el encoder recupera candidatos y este modelo los reordena por relevancia semántica.
- Búsqueda semántica sobre reseñas de Steam: es el caso de uso declarado por el autor dentro de SteamGauge.
- Procesamiento en fp16 sobre ONNX Runtime, con soporte documentado para DirectML.
- No tiene capacidades generativas: no produce texto, solo una puntuación.
- No se documentan tool calling, function calling, uso como agente ni razonamiento multietapa.
- No se documentan capacidades multilingües explícitas ni modos especiales como thinking.
- Sin capacidades de visión ni audio.

## Casos de uso

- Búsqueda semántica en catálogos de reseñas: el modelo puntúa cada reseña candidata frente a una consulta en lenguaje natural ("el juego tiene problemas de rendimiento en AMD") y reordena los resultados recuperados por el encoder. Es el uso para el que fue publicado.
- Motor de búsqueda interno en una aplicación de escritorio: con un grafo ONNX de 0,6B ejecutado con ONNX Runtime y DirectML, se integra en clientes Windows sin depender de una API externa ni de una GPU NVIDIA.
- Moderación y filtrado de contenido: dado un conjunto de criterios expresados en texto, el reranker puntúa qué reseñas cumplen cada criterio y permite ordenarlas por riesgo o relevancia para revisión humana.
- Asistentes de soporte sobre base documental: en preguntas frecuentes o documentación técnica, reordena los fragmentos recuperados antes de mostrarlos o de pasarlos a un modelo generativo.
- Sistemas de recomendación explicables: cada recomendación lleva asociada la puntuación consulta-recurso, lo que facilita depuración y trazabilidad frente a modelos de ranking puramente embebidos.
- Evaluación de calidad de recuperación: en pipelines de evaluación offline, se usa como juez de relevancia consulta-documento para anotar o comparar conjuntos de resultados generados por distintos sistemas de búsqueda.
- Portales de ticketing y quejas: puntuación de miles de mensajes frente a una consulta de incidencia ("pérdida de guardado tras actualizar") para agrupar y priorizar tickets relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica mencionada por el autor es cualitativa: el script `training/export_search.py` mide cuánto se alejan las puntuaciones del grafo ONNX de las del modelo original sobre DirectML, sin números concretos publicados.

## Requisitos de hardware

- VRAM estimada en FP16 para un modelo de 0,6B: del orden de 1,2 a 1,5 GB para los pesos, más la memoria de activaciones y KV/atención, que en un encoder depende de la longitud de secuencia del prompt. No hay cifras oficiales.
- GPU con soporte DirectML para el flujo documentado por el autor (GPU integradas e independientes de Windows).
- GPU CUDA como alternativa habitual en ONNX Runtime (no documentada en la ficha).
- Cabe en GPUs de consumo: la huella de pesos de 0,6B en FP16 es compatible con tarjetas de 4 GB o menos en modelos de escritorio; no hay mediciones publicadas.
- Despliegue: ONNX Runtime (incluido ONNX Runtime con EP de DirectML). No se documentan conversiones a GGUF, ni soporte de llama.cpp, Ollama, vLLM o TGI para esta publicación concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Aureliolo/steamgauge-search-reranker | 0,6B | No disponible | Re-ranking de texto | Apache-2.0 | ONNX FP16 | Exportación para DirectML; interfaz de un único score |
| Qwen/Qwen3-Reranker-0.6B | 0,6B | No disponible | Re-ranking de texto | Apache-2.0 | Safetensors | Modelo base; el anterior es su conversión |
| Rerankers de la familia BGE (por ejemplo, bge-reranker-base) | Del orden de 0,3B | No disponible | Re-ranking de texto | Según versión (MIT o licencia propia) | Safetensors, ONNX | Alternativa popular en recuperación multilingüe |
| Cross-encoders tipo MiniLM | Del orden de 0,02B a 0,1B | 512 tokens en muchas configuraciones | Re-ranking de texto | Apache-2.0 o MIT | Safetensors, ONNX | Mucho más ligeros, con menor capacidad semántica |

Nota: las cifras de contexto y rendimiento de los modelos comparables no se han obtenido de la información disponible en esta búsqueda y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Es una exportación de terceros: el trabajo del modelo es de Qwen y el autor de esta publicación solo empaqueta el grafo ONNX. La model card lo declara explícitamente.
- No está publicada la longitud máxima de contexto ni las restricciones de longitud de secuencia del grafo ONNX; un prompt `Instruct`+`Query`+`Document` largo puede fallar si el grafo tiene un límite fijo.
- El recorte de la cabeza de clasificación a dos filas ("yes"/"no") es una optimización de tamaño que asume el formato de prompt exacto del reranker original; desviarse del prompt documentado puede producir puntuaciones sin sentido.
- El modelo solo está validado según el autor mediante comparación contra el original en DirectML; no consta evaluación en CUDA, CPU u otros runtimes.
- Al ser un cross-encoder, el coste de inferencia crece linealmente con el número de candidatos, lo que limita su uso como recuperador sobre corpus completos.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto), pero sí puede asignar puntuaciones altas a documentos incorrectos si el texto comparte vocabulario superficial con la consulta.
- Sesgos y cobertura de idiomas: no documentados; son los heredados del modelo base y deberían verificarse si se usa con reseñas en idiomas distintos del inglés.
- Licencia Apache-2.0: permite uso comercial y modificaciones con atribución; el modelo deriva de Qwen/Qwen3-Reranker-0.6B y los términos de ambos deben respetarse.
- Número de descargas 0 y un único "me gusta" en el momento de la consulta: es una publicación reciente y sin evidencia de uso extendido.
- El repositorio ocupa 1,3 GB para un modelo de 0,6B en FP16, por lo que pueden existir copias adicionales o artefactos auxiliares que conviene inspeccionar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Aureliolo/steamgauge-search-reranker
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Repositorio GitHub de SteamGauge: https://github.com/Aureliolo/steamgauge
- Script de validación de la exportación: https://github.com/Aureliolo/steamgauge/blob/main/training/export_search.py
- DOI: 10.57967/hf/10733

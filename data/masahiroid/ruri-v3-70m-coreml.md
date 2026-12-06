# masahiroid/ruri-v3-70m-coreml

## Resumen

ruri-v3-70m-coreml es una conversión del checkpoint de embeddings semánticos en japonés cl-nagoya/ruri-v3-70m al formato Core ML ML Program, publicada por el usuario masahiroid. No se trata de un modelo nuevo ni de un fine-tuning: es una exportación directa del checkpoint original (revisión 07a8b0aba47d29d2ca21f89b915c1efe2c23d1cc) que preserva los pesos en precisión F32, sin cuantización de 4 bits, y que incorpora en el grafo el pooling medio con máscara y la normalización L2.

El modelo subyacente es un encoder ModernBERT de 70 millones de parámetros orientado a recuperación de información (retrieval) y similitud semántica en japonés, que genera embeddings de 384 dimensiones. La conversión está pensada para ejecutar inferencia en el ecosistema Apple (macOS 14/iOS 17 en adelante) sobre Apple Silicon, con formas fijas y batch size 1.

Su relevancia es práctica: permite desplegar búsqueda semántica y recuperación documental en japonés dentro de aplicaciones nativas de Apple sin depender de PyTorch en tiempo de ejecución. La validación numérica reportada frente al checkpoint original es muy alta (diferencia absoluta máxima de 2,18e-07 y similitud coseno mínima de 0,999999999999), aunque con la limitación importante de que la ventana de contexto exportada se recorta a 128 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), exportado como Core ML ML Program |
| Parámetros totales | 70 millones (heredados del checkpoint base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens en esta exportación (forma fija); el checkpoint original soporta contextos más largos, no expuestos aquí |
| Tipos de cuantización | F32 (línea base F32, no cuantización de 4 bits); no se ofrecen otras variantes |
| Idiomas soportados | Japonés (principal); pruebas puntuales con inglés; idiomas completos no disponibles |
| Licencia | Apache-2.0 (pesos originales); MIT para el código de conversión y runtime |
| Formato de pesos | Core ML ML Program (*.mlpackage); datos guardados sin checkpoints pickle |
| Dimensión de embedding | 384 |
| Tamaño del repo | 0,3 GB |
| Entrada | input_ids [1, 128], attention_mask [1, 128] |
| Plataforma objetivo | macOS 14 / iOS 17; validado en macOS 27.2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT, un encoder transformer con atención de longitud completa que el proyecto original entrena para tareas de recuperación y similitud semántica en japonés. El modelo produce embeddings de 384 dimensiones aplicando pooling medio consciente de la máscara de atención y normalización L2, ambos integrados en el grafo exportado. Para tareas de recuperación, el modelo original espera prefijos específicos en las entradas: «検索クエリ: » para consultas y «検索文書: » para documentos.

Esta ficha corresponde exclusivamente a la conversión de formato, no al entrenamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en esta conversión. El autor declara explícitamente que no hay nuevo fine-tuning ni reemplazo de checkpoint, y que no se reclama ninguna mejora de calidad, robustez o velocidad en dispositivo. La conversión fija formas estáticas y batch size 1, por lo que no expone longitudes de contexto superiores a 128 tokens aunque el checkpoint fuente las soporte.

## Capacidades

- Generación de embeddings de texto en japonés para similitud semántica y recuperación de información.
- Codificación de consultas y documentos con prefijos diferenciados («検索クエリ: » y «検索文書: »).
- Pooling medio con máscara y normalización L2 integrados en el grafo, lo que devuelve vectores listos para comparar por producto escalar o distancia coseno.
- Procesamiento de entradas en japonés, con pruebas también en inglés y en entrada vacía.
- Inferencia en Apple Silicon mediante Core ML, con helpers incluidos para tokenización y conversión de formas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de embeddings, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en aplicaciones iOS/macOS: indexar documentos en japonés y recuperar los más relevantes ante una consulta del usuario, ejecutando el encoder en el dispositivo vía Core ML sin servidor.
- Motor de preguntas frecuentes offline: embeber un corpus de respuestas y emparejar la consulta del usuario por similitud coseno, útil en apps que deben funcionar sin conexión.
- Deduplicación y agrupación de textos: calcular embeddings de registros o artículos y agrupar por cercanía vectorial para eliminar duplicados en pipelines de datos japoneses.
- Filtrado previo en sistemas RAG: usar el modelo como recuperador ligero en el dispositivo para preseleccionar pasajes antes de enviar contexto a un LLM, reduciendo coste y latencia de red.
- Clasificación y enrutado por similitud: comparar la consulta con embeddings de referencia de cada categoría para dirigir tickets o mensajes al departamento adecuado.
- Detección de contenido similar en moderación: comparar embeddings de mensajes entrantes contra una base de ejemplos conocidos para señalar duplicados o variantes.
- Prototipado rápido en Mac: validar pipelines de recuperación en japonés con coremltools y el código de inferencia incluido antes de decidir un despliegue a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es la fidelidad numérica de la conversión frente al checkpoint PyTorch original:

| Métrica de validación | Valor |
|---|---|
| Diferencia absoluta máxima de salida | 2,1792948e-07 |
| Similitud coseno mínima | 0,999999999999 |
| Casos de prueba | Prefijos de retrieval en japonés, texto japonés, inglés y entrada vacía |

El autor no reclama mejoras de velocidad en dispositivo y no se ha medido el rendimiento en iPhone.

## Requisitos de hardware

- Almacenamiento: el repo ocupa 0,3 GB; el modelo de 70M en F32 requiere aproximadamente 280 MB de pesos más el grafo Core ML.
- Memoria: al ser un encoder de 70M con contexto fijo de 128 tokens y batch 1, la huella de memoria es reducida y cabe holgadamente en dispositivos Apple modernos; no se dispone de cifras medidas de VRAM o memoria unificada.
- GPU recomendadas: Apple Silicon (validado en macOS 27.2); no aplica a GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; el rendimiento en iPhone no se ha medido.
- Despliegue: Core ML ML Program con coremltools 9.0, numpy y transformers 4.57.3; el autor publica también variantes en MLX y Core AI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| masahiroid/ruri-v3-70m-coreml | 70M | 128 tokens (exportación) | Core ML | Apache-2.0 / MIT (código) | Conversión F32 para Apple Silicon |
| cl-nagoya/ruri-v3-70m | 70M | Contexto original más largo | PyTorch (safetensors) | Apache-2.0 | Checkpoint fuente; requiere PyTorch |
| masahiroid/ruri-v3-70m-mlx | 70M | no disponible | MLX | Apache-2.0 / MIT (código) | Misma conversión para el framework MLX |
| masahiroid/ruri-v3-70m-coreai | 70M | no disponible | Core AI | Apache-2.0 / MIT (código) | Misma conversión para Core AI |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Contexto recortado: la exportación fija 128 tokens con truncado, por lo que documentos más largos pierden contenido; el checkpoint original soporta contextos mayores.
- Batch size fijo de 1 y formas estáticas: no apta para indexación masiva por lotes sin adaptar el grafo.
- Especialización en japonés: el rendimiento en otros idiomas no está garantizado ni documentado.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona y no soporta herramientas ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud semántica puede producir recuperaciones irrelevantes en dominios muy especializados.
- Sesgos: no se documentan análisis de sesgo del checkpoint original en esta conversión.
- Licencia: los pesos son Apache-2.0, lo que permite uso comercial; el código de conversión y runtime es MIT. Debe conservarse la atribución a los autores del checkpoint original.
- El autor advierte de revisar el código Python incluido antes de ejecutarlo y de que los datos se guardan sin checkpoints pickle.
- No se ha medido el rendimiento en iPhone ni se reclama mejora de velocidad o robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/ruri-v3-70m-coreml
- Checkpoint base: https://huggingface.co/cl-nagoya/ruri-v3-70m
- Revisión del checkpoint fuente: https://huggingface.co/cl-nagoya/ruri-v3-70m/tree/07a8b0aba47d29d2ca21f89b915c1efe2c23d1cc
- Variante MLX: https://huggingface.co/masahiroid/ruri-v3-70m-mlx
- Variante Core AI: https://huggingface.co/masahiroid/ruri-v3-70m-coreai

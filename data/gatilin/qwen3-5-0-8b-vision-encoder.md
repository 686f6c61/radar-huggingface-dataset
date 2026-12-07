# gatilin/qwen3.5-0.8b-vision-encoder

## Resumen

`gatilin/qwen3.5-0.8b-vision-encoder` es un componente extraído de forma no oficial del modelo multimodal Qwen3.5-0.8B, publicado por el usuario independiente gatilin. No se trata de un modelo completo, sino de un export aislado del codificador visual y el merger (153 tensores `model.visual.*`) del modelo original de Qwen. El repositorio contiene únicamente la parte de visión: el patch embedder, los bloques transformer visuales y el merger que proyecta las características visuales al espacio del modelo de lenguaje. El modelo de lenguaje y el pipeline multimodal completo no están incluidos.

El interés de esta ficha es acotado y muy técnico: sirve para investigadores que quieran estudiar o reutilizar el codificador visual de Qwen3.5-0.8B de forma aislada, sin cargar el modelo completo. El autor documenta además una comparación controlada de atención entre el codificador base y dos variantes visuales denominadas VisionPsy2 (850M y 490M) sobre el conjunto COCO128, con divergencias Jensen-Shannon por capa. Es, por tanto, más una pieza de análisis de arquitectura que un modelo listo para producción.

El componente pesa 0,2 GB y contiene 100.592.896 parámetros en formato safetensors. La licencia es apache-2.0, heredada del modelo fuente. No hay descargas ni likes registrados, y la model card advierte explícitamente de que se trata de un export independiente, no de un lanzamiento oficial de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual transformer (componente extraido de Qwen3.5-0.8B), con patch embedder, bloques transformer y merger |
| Parametros totales | 100.592.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente es un extracto de los tensores `model.visual.*` del modelo Qwen3.5-0.8B en la revision `2fc06364715b967f1860aea9cf38778875588b17`. Incluye el patch embedder visual, los bloques transformer del codificador y el merger que transforma las características visuales. Los nombres y valores de los tensores se preservan respecto al original. El loader reconstruye los buffers RoPE no persistentes, que no forman parte del checkpoint. No se ha entrenado ni ajustado de forma independiente: es un export de pesos existentes.

La validación realizada por el autor incluye una prueba de humo en CPU con FP32 sobre una imagen de COCO128 redimensionada a 64 × 64, usando el patch, la normalización y la configuración de merge del modelo fuente; las salidas fueron finitas. Los 153 tensores cargan estrictamente en la clase oficial `Qwen3_5VisionModel` de Transformers. El autor advierte de que esta prueba a resolución reducida no cubre el presupuesto de píxeles por defecto del procesador de imagen completo, ni vídeo, ni el modelo de lenguaje, ni la calidad de tarea de extremo a extremo. La procedencia se verificó contra un espejo de ModelScope con coincidencia de SHA-256 y tamaño del shard fuente, aunque los ficheros completos originales no se descargaron ni hashearon de forma independiente.

## Capacidades

- Extracción de características visuales (image feature extraction): genera representaciones a partir de imágenes mediante el codificador visual y el merger.
- Procesamiento de parches visuales: incluye el patch embedder y los bloques transformer del codificador.
- Proyección al espacio del modelo de lenguaje mediante el merger incluido.
- No genera texto, no razona, no responde preguntas ni realiza recuperación multimodal por sí mismo.
- No incluye tool calling, function calling ni capacidades de agente.
- No incluye capacidades multilingües propias (dependen del modelo de lenguaje, que no está incluido).
- No incluye modo thinking, audio ni otras capacidades especiales del modelo completo.
- Sirve como base para análisis de atención y comparación de variantes visuales (el autor documenta comparaciones con VisionPsy2 850M y 490M).

## Casos de uso

- Análisis de arquitectura visual: cargar el codificador aislado para inspeccionar los 153 tensores, la estructura de bloques y el merger sin cargar el modelo completo de 0,8B. Adecuado para investigación y docencia sobre arquitecturas multimodales.
- Comparación de codificadores visuales: el autor proporciona protocolo y resultados de divergencia Jensen-Shannon de atención entre el codificador base y variantes VisionPsy2 sobre COCO128, reutilizable como base metodológica para comparar codificadores propios.
- Extracción de características para retrieval visual: usar el codificador y el merger para obtener representaciones de imagen que alimenten un índice de búsqueda, siempre que se aporte el pipeline de inferencia completo por separado.
- Prototipado de pipelines multimodales: integrar el componente en un pipeline propio junto con el modelo de lenguaje y el procesador de imagen del modelo fuente, para experimentar con la parte visual de forma aislada.
- Validación y auditoría de exports: el repositorio incluye `extraction.json`, `tensor_mapping.json` y `validation.json`, útiles como plantilla para verificar exports de componentes de otros modelos.
- Estudio de sensibilidad a resolución: el autor documenta comparaciones a 128 × 128 y 256 × 256, reutilizables para evaluar cómo cambia la atención visual con la resolución de entrada.
- Reproducción de pruebas de humo: la prueba en CPU FP32 con una imagen de COCO128 a 64 × 64 sirve como test mínimo de integridad del checkpoint en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo aporta métricas de comparación de atención entre codificadores, no de calidad de tarea.

| Comparacion | Capa 0 (nats) | Capa 5 (nats) | Capa 11 (nats) |
|---|---|---|---|
| Base vs VisionPsy2 850M (128 × 128) | 0,000214 | 0,002476 | 0,017040 |
| Base vs VisionPsy2 490M (128 × 128) | 0,000543 | 0,004508 | 0,023133 |
| Base vs VisionPsy2 850M (256 × 256) | 0,000264 | 0,005159 | 0,031445 |
| Base vs VisionPsy2 490M (256 × 256) | 0,000674 | 0,007218 | 0,035987 |

Divergencia Jensen-Shannon media de atención por capa. El autor advierte de que COCO128 es un conjunto de conveniencia, que la coincidencia de índices de cabeza es estructural y que estos números no establecen contribuciones causales ni rendimiento downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,2 GB en safetensors; en FP32 ocupa aproximadamente 0,4 GB de memoria de pesos, más activaciones y buffers.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para el componente aislado; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 en adelante) e incluso en CPU, como demuestra la prueba de humo del autor en FP32.
- Opciones de despliegue: el autor proporciona un helper `load_visual` que carga la clase oficial `Qwen3_5VisionModel` de Transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este componente aislado.
- Latencia y throughput: no disponibles. La única referencia es una prueba de humo en CPU FP32 con una imagen de 64 × 64, sin métricas de tiempo publicadas.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (exports aislados de codificadores visuales) con parámetros, contexto, rendimiento y licencia verificables. El único punto de comparación documentado son las variantes VisionPsy2 850M y 490M, pero no se dispone de sus fichas ni especificaciones completas.

## Limitaciones y advertencias

- No es un modelo completo: no responde preguntas, no realiza recuperación multimodal ni reproduce el comportamiento del modelo original. Requiere el modelo de lenguaje y el procesador de imagen del modelo fuente para cualquier tarea de extremo a extremo.
- Export no oficial: es un componente independiente, no un lanzamiento de los autores originales de Qwen.
- Validación limitada: la prueba de humo usa una sola imagen a 64 × 64 en CPU FP32; no cubre el presupuesto de píxeles por defecto, vídeo, el modelo de lenguaje ni la calidad de tarea.
- Procedencia parcial: los ficheros completos originales no se descargaron ni hashearon de forma independiente; solo se verificó un espejo de ModelScope.
- Las comparaciones de atención con VisionPsy2 son estructurales y no establecen mecanismos causales ni rendimiento downstream.
- Sin datos de sesgos, alucinación ni comportamiento multilingüe para este componente aislado.
- Licencia apache-2.0 heredada del modelo fuente: permite uso comercial, pero conviene revisar la model card y la licencia upstream de Qwen para los términos completos.
- Sin descargas ni validación de la comunidad: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/qwen3.5-0.8b-vision-encoder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revision del modelo base: `2fc06364715b967f1860aea9cf38778875588b17`
- Resumen de comparación de atención (tres modelos, 128 imágenes): `comparisons/qwen35_three_model_attention_128_summary.json`
- Resultados por imagen: `comparisons/qwen35_three_model_attention_128.json`
- Figura por capas: `comparisons/qwen35_three_model_attention_128_summary.png`
- Mapas de atención recibida: `comparisons/qwen35_three_model_received_maps_128.npz`
- Comparación de resolución: `comparisons/qwen35_three_model_resolution_comparison.json`
- Figura de resolución: `comparisons/qwen35_three_model_resolution_comparison.png`
- Resultados a 256 píxeles: `comparisons/qwen35_three_model_attention_256px_128images.json`
- Mapas de atención a 256 píxeles: `comparisons/qwen35_three_model_received_maps_256px.npz`
- Metadatos de extracción: `extraction.json`, `tensor_mapping.json`, `validation.json`

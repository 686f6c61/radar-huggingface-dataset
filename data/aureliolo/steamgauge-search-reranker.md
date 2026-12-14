# Aureliolo/steamgauge-search-reranker

## Resumen

SteamGauge search reranker es una exportación a ONNX en media precisión del modelo Qwen/Qwen3-Reranker-0.6B, publicada por el usuario Aureliolo. Se trata de un reranker de texto (pipeline `text-ranking`) diseñado para ordenar pasajes según su relevancia respecto a una consulta, dentro del proyecto SteamGauge, una herramienta de búsqueda semántica sobre reseñas de Steam.

El modelo no es un desarrollo propio desde cero: hereda la arquitectura y los pesos de Qwen3-Reranker-0.6B, un transformer de 0,6 mil millones de parámetros, y añade un grafo ONNX optimizado que expone únicamente dos filas de la capa de salida (los tokens "yes" y "no"), devolviendo una probabilidad de que el documento responda a la consulta. El repositorio ocupa 1,3 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que facilita el despliegue en entornos ligeros (incluido DirectML en Windows) sin necesidad de cargar el modelo original en PyTorch, manteniendo la lógica de prompt del reranker original con las etiquetas `<Instruct>`, `<Query>` y `<Document>`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-Reranker-0.6B), exportado a grafo ONNX |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-Reranker-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Media precisión (half-precision) en ONNX; no se detallan otras |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) junto con `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una exportación a ONNX en media precisión del reranker Qwen/Qwen3-Reranker-0.6B. La arquitectura subyacente es un transformer de 0,6B parámetros propio de la familia Qwen3, adaptado por Qwen para tareas de ranking de texto. La exportación conserva el tokenizador original (`tokenizer.json`) y espera `input_ids` y `attention_mask` con padding a la derecha.

La innovación práctica de esta versión es la poda de la capa de salida: solo se mantienen las dos filas correspondientes a los tokens "yes" y "no", de modo que la salida `score` es directamente la probabilidad de que el pasaje responda a la consulta. El prompt de entrada sigue el formato del reranker original, con turnos de sistema y usuario que contienen las etiquetas `<Instruct>`, `<Query>` y `<Document>`. El repositorio incluye un script (`training/export_search.py`) para medir la desviación de las puntuaciones respecto al modelo original en DirectML. No se dispone de información sobre datos de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Ranking de pasajes de texto por relevancia respecto a una consulta (pipeline `text-ranking`).
- Generación de una puntuación probabilística (`score`) de que un documento responde a una query, a partir de los tokens "yes" y "no".
- Integración en pipelines de búsqueda semántica en dos fases: un encoder recupera candidatos y este reranker los ordena.
- Procesamiento de prompts estructurados con etiquetas `<Instruct>`, `<Query>` y `<Document>`.
- Ejecución en ONNX Runtime, incluido DirectML en Windows.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica sobre reseñas de Steam: el modelo ordena las reseñas recuperadas por un encoder según su relevancia para la consulta del usuario, mejorando la precisión del top-k final.
- Motor de búsqueda interno para catálogos de opiniones de usuarios: se usa como segunda etapa de ranking tras una recuperación aproximada, con la ventaja de que el grafo ONNX se ejecuta en CPU o GPU con DirectML sin dependencias de PyTorch.
- Filtrado de reclamaciones relevantes en análisis de opiniones: dado un conjunto de afirmaciones extraídas de reseñas, el reranker puntúa cuáles responden a una pregunta concreta, tal como describe el script de evaluación del repositorio.
- Despliegue en aplicaciones de escritorio o entornos Windows: al ser un ONNX de media precisión, puede integrarse en herramientas nativas que usen DirectML, reduciendo la huella de memoria frente al modelo en punto flotante completo.
- Reranking en pipelines de RAG ligeros: para bases documentales pequeñas donde no se justifica un reranker de mayor tamaño, el modelo de 0,6B ofrece una latencia baja y una licencia permisiva.
- Evaluación comparativa de recuperadores: el script `export_search.py` permite medir la fidelidad de las puntuaciones frente al modelo original, útil para validar exportaciones en proyectos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,3 GB en media precisión; se estima un consumo de memoria en torno a 1,5-2 GB incluyendo el tokenizador y buffers de ONNX Runtime, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo cita ejecución en DirectML, lo que sugiere compatibilidad con GPUs Windows (AMD, Intel, NVIDIA).
- Cabe en GPU de consumo: sí, por tamaño (0,6B en media precisión) es apto para GPUs de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (incluido DirectML); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aureliolo/steamgauge-search-reranker | 0,6B | No disponible | Apache-2.0 | ONNX (half) | Exportación podada a yes/no; orientada a DirectML |
| Qwen/Qwen3-Reranker-0.6B | 0,6B | No disponible | Apache-2.0 | PyTorch/safetensors | Modelo base original |
| Otros rerankers de la familia Qwen3 | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo es una exportación del trabajo de Qwen; los sesgos y limitaciones del modelo base se heredan sin cambios documentados.
- La poda de la capa de salida a los tokens "yes" y "no" implica que solo se obtiene una probabilidad binaria de relevancia, sin puntuaciones graduadas ni explicaciones.
- No hay información sobre idiomas soportados; el uso está orientado a reseñas de Steam, mayoritariamente en inglés, pero no se confirma cobertura multilingüe.
- No se documentan datos de entrenamiento ni evaluación, por lo que no es posible verificar su rendimiento frente al modelo original más allá del script de comparación incluido.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Reranker-0.6B.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- No se especifica la longitud máxima de contexto del grafo ONNX, lo que puede provocar errores con entradas largas si no se truncan adecuadamente.

## Enlaces

- Hugging Face: https://huggingface.co/Aureliolo/steamgauge-search-reranker
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Repositorio SteamGauge: https://github.com/Aureliolo/steamgauge
- DOI: https://doi.org/10.57967/hf/10733

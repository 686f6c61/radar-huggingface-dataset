# ml-intern-internal/ml-eval-arxiv-long-docs-c5a8f4-r0

## Resumen

`ml-intern-internal/ml-eval-arxiv-long-docs-c5a8f4-r0` es un repositorio de Hugging Face que contiene únicamente la configuración de entrenamiento de un clasificador de texto de documentos largos, no un modelo entrenado. El objetivo declarado es predecir la categoría temática de un artículo de arXiv a partir de su texto completo, sobre el dataset `ccdv/arxiv-classification` en la configuración `no_ref`. El modelo base previsto es `answerdotai/ModernBERT-base`, un encoder de 149,7 millones de parámetros con contexto nativo de 8192 tokens.

El estado actual es "NOT YET TRAINED": los pesos no existen todavía porque la sesión de entrenamiento careció de las herramientas de ejecución de trabajos necesarias. Las métricas que se muestran en la model card corresponden a expectativas y no a resultados medidos. Por tanto, el repositorio es relevante únicamente como plantilla reproducible de un pipeline de *fine-tuning* de clasificación de documentos de 8k tokens con ModernBERT, no como un artefacto usable en producción.

El autor es la cuenta `ml-intern-internal`, y la licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-base) para clasificación de secuencias |
| Parámetros totales | 149,7 millones (modelo base); el modelo derivado no está entrenado |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (truncado por la cabeza si se excede) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se han publicado pesos) |

## Arquitectura y entrenamiento

La arquitectura prevista es un encoder transformer derivado de `answerdotai/ModernBERT-base`, de 149,7M de parámetros y ventana nativa de 8192 tokens. Se aplica una cabeza de clasificación para 11 clases de categorías de arXiv, con etiqueta única. La configuración de entrenamiento es de 1 época sobre 28.388 documentos de entrenamiento (más 2.500 de validación y 2.500 de test), con truncado y agrupación por longitud, *padding* dinámico, precisión bf16, optimizador AdamW con tasa de aprendizaje 8e-5, programación lineal, 10 % de calentamiento y decaimiento de pesos 0,01. El tamaño de lote efectivo es 16 (8 por dispositivo con 2 pasos de acumulación de gradientes).

Las hiperparámetros siguen la convención de *fine-tuning* de ModernBERT descrita en arXiv:2412.13663. No se ha ejecutado ningún entrenamiento: el script `train.py` incluido corre de extremo a extremo pero no se lanzó en el momento de publicar la model card. El dataset `ccdv/arxiv-classification` en configuración `no_ref` elimina las etiquetas de categoría incrustadas en el texto (por ejemplo `[cs.AI]`), de modo que el modelo no puede leer la respuesta de forma trivial.

## Capacidades

- Clasificación de textos largos (documentos de más de 4000 tokens) en 11 categorías de arXiv, en un único paso de inferencia sobre hasta 8192 tokens.
- Seguimiento de la categoría temática principal de artículos científicos con las referencias eliminadas del texto.
- No dispone de generación, razonamiento, código, visión ni capacidades conversacionales.
- No incluye soporte de *tool calling*, agentes ni modo de razonamiento.
- Como encoder, puede adaptarse a clasificación o etiquetado de secuencias si se entrena.
- Estado actual: **no entrenado**, por lo que no ejecuta ninguna clasificación útil.

## Casos de uso

- Clasificación automática de archivos de artículos: usar el modelo (una vez entrenado) para asignar las 11 categorías de arXiv a PDFs convertidos a texto antes de almacenarlos, evitando revisión manual.
- Enrutamiento de contenido científico en repositorios: ordenar artículos subidos por temática para alimentar un buscador semántico o un sistema de recomendaciones.
- Filtrado de feeds de preprints: etiquetar en lote nuevos artículos para seleccionar solo los de las categorías de interés del usuario.
- Análisis de tendencias: etiquetar corpus históricos para contar artículos por área y seguir su evolución temporal.
- Asistencia a la revisión editorial: pre-clasificar manuscritos para asignarlos a editores o revisores especializados.
- Benchmarking de modelos de documentos largos: usar este repositorio como línea base reproducible de ModernBERT-base sobre `ccdv/arxiv-classification` en 8192 tokens.
- Investigación de *fine-tuning* de contexto largo: reutilizar la configuración (lote, tasa de aprendizaje, agrupación por longitud, bf16) en experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks reales en la información disponible. La model card indica un objetivo orientativo de aproximadamente 0,78 de exactitud y macro-F1, basado en un modelo comparable de 32M de parámetros entrenado sobre el mismo dataset; no son cifras medidas de este modelo. Tampoco se han hallado resultados en la búsqueda web.

## Requisitos de hardware

- No hay pesos publicados, por lo que no se puede medir el consumo actual.
- Inferencia estimada para un encoder de 149,7M de parámetros: aproximadamente 300 MB en fp16 y unos 1,5 GB en fp32 para los pesos, más el costo de activaciones que depende de la longitud. Con 8192 tokens, la memoria de activación puede dominar, por lo que se recomienda bf16/fp16 y atención con memoria eficiente si se usa.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) o una RTX 3080/4080 de 16 GB pueden manejar lotes pequeños a 8192 tokens; en una RTX 3060 (12 GB) se requieren lotes muy reducidos o gradientes acumulados.
- Entrenamiento: el script usa lote 8 por dispositivo y precisión bf16, lo que apunta a una GPU con 24 GB o superior; el tamaño de activaciones a 8192 tokens suele ser el factor limitante.
- Despliegue: el modelo base es compatible con Transformers, ONNX, TGI y vLLM en modo encoder; llama.cpp/Ollama no están declarados.
- Latencia y *throughput*: no disponibles. No se conocen datos de rendimiento medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ml-eval-arxiv-long-docs-c5a8f4-r0 | 149,7M (previsto) | 8192 | Clasificación de 11 categorías de arXiv | Apache 2.0 | Sin pesos (no entrenado) |
| answerdotai/ModernBERT-base | 149,7M | 8192 | Encoder base | Apache 2.0 | Disponible |
| Modelo de 32M de encoder mencionado en la card | 32M | 8192 | Misma tarea sobre `ccdv/arxiv-classification` | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo entrenado.
- Las métricas mencionadas (~0,78 de exactitud y macro-F1) son estimaciones, no resultados reales.
- El truncado a 8192 tokens por la cabeza descarta el final de documentos más largos, lo que puede eliminar la conclusión del artículo.
- El dataset tiene 11 clases con desbalance moderado, por lo que la exactitud puede ocultar mal rendimiento en clases minoritarias; conviene usar macro-F1.
- La eliminación de las etiquetas `no_ref` es imprescindible para evitar fuga de información; sin ella, las métricas serían engañosas.
- No se especifican idiomas soportados, aunque el corpus base es en inglés.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede clasificar erróneamente temas limítrofes entre categorías.
- Para uso comercial, la licencia Apache 2.0 del modelo base y de este repositorio es Permissive; sin embargo, el uso real requiere completar el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-c5a8f4-r0
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Artículo sobre clasificación de documentos largos (He et al.): DOI 10.1109/ACCESS.2019.2907992
- Búsqueda web: solo devolvió resultados irrelevantes (https://fr.m.wikipedia.org/wiki/ML)

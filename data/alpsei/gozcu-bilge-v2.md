# alpsei/gozcu-bilge-v2

## Resumen

Gözcü-Bilge v2 es un adaptador multimodal de recuperación imagen-texto para turco, desarrollado por el usuario alpsei y derivado de dos modelos base: el codificador de texto `BILGEM-AI/Bilge-embedding-1B` (de TÜBİTAK BİLGEM) y el codificador visual `google/siglip-so400m-patch14-384`. El modelo proyecta embeddings de imagen y de texto a un espacio común de 768 dimensiones mediante un módulo `DualResidualMLP`, lo que permite realizar búsqueda semántica entre consultas en turco e imágenes.

La versión v2 mantiene la arquitectura de v1 y añade el conjunto de datos ChartQA-TR (5.000 ejemplos de gráficos) al entrenamiento, mejorando la recuperación de gráficos de columnas frente a facturas en consultas con valores numéricos. Sobre la validación COCO-2017 Turkish (5.000 imágenes) alcanza un T2I R@1 del 30,66 %, R@5 del 59,84 % y R@10 del 71,9 %. Es relevante porque cubre un nicho poco atendido: recuperación multimodal en turco con soporte específico para gráficos, aunque su adopción actual es mínima (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador `DualResidualMLP` sobre SigLIP SO400M (visión) y Bilge-embedding-1B (texto); espacio común de 768 dimensiones |
| Parametros totales | No disponible (el adaptador tiene `num_blocks=1`, `img_dim=1152`, `txt_dim=2048`, `proj_dim=768`, `dropout=0.4`; el tamaño exacto del adaptador no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | GPL-3.0 (repo); los modelos base tienen licencias propias (Bilge Community License 1.0 para Bilge-embedding-1B) |
| Formato de pesos | safetensors (`model.safetensors`) + código Python (`modeling_gozcu.py`) |

## Arquitectura y entrenamiento

El modelo es un adaptador multimodal que combina dos torres congeladas: el codificador visual `google/siglip-so400m-patch14-384` (que produce embeddings de imagen de 1152 dimensiones) y el codificador de texto `BILGEM-AI/Bilge-embedding-1B` (embeddings de texto de 2048 dimensiones). Un módulo `DualResidualMLP` con un bloque residual (`num_blocks=1`) y dropout 0,4 proyecta ambas modalidades a un espacio compartido de 768 dimensiones, donde se calcula la similitud para la recuperación imagen-texto. Los pesos de los modelos base no se incluyen en el repositorio.

El entrenamiento se realizó con la unión de `alpsei/coco-2017-turkish-35k` (30.000 ejemplos de entrenamiento) y `alpsei/chartqa-turkish-5k` (5.000 ejemplos de gráficos en turco, licencia GPL-3.0). No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable de v2 es la incorporación de datos de ChartQA-TR, que eleva la puntuación vectorial de gráficos de columnas frente a v1 en consultas numéricas o de etiquetas.

## Capacidades

- Recuperación imagen-texto (image-text retrieval) en turco: búsqueda de imágenes a partir de consultas textuales y viceversa.
- Representación conjunta de imágenes y texto en un espacio de 768 dimensiones.
- Manejo de gráficos y diagramas (charts) gracias al entrenamiento con ChartQA-TR.
- Soporte específico para consultas con valores numéricos y etiquetas en gráficos de columnas.
- Integración recomendada con RapidOCR y SQLite FTS5 para búsqueda híbrida en coincidencias exactas de números.
- Capacidades multilingües: limitadas al turco según la etiqueta de idioma del modelo.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión generativa; el modelo es un encoder de recuperación, no un modelo generativo.

## Casos de uso

- Búsqueda semántica de imágenes en catálogos turcos: indexar un corpus de imágenes con el codificador SigLIP y consultar en turco mediante el codificador Bilge, usando el adaptador para proyectar ambos a 768 dimensiones y recuperar las imágenes más similares por similitud coseno.
- Recuperación de gráficos en informes: localizar gráficos de columnas o diagramas dentro de un repositorio documental a partir de descripciones textuales en turco, aprovechando el entrenamiento con ChartQA-TR.
- Búsqueda híbrida en sistemas documentales: combinar la puntuación vectorial del adaptador con RapidOCR y SQLite FTS5 para consultas que incluyan cifras exactas (por ejemplo, "45.2" en un gráfico de columnas frente a una factura).
- Moderación o clasificación de contenido visual: usar los embeddings de imagen para agrupar o filtrar imágenes por similitud semántica en un pipeline de revisión.
- Sistemas de recomendación visual: calcular la similitud entre la descripción textual de un producto y las imágenes del catálogo para ordenar resultados en turco.
- Accesibilidad y descripción de imágenes: emparejar descripciones textuales en turco con imágenes para generar índices de búsqueda o etiquetado asistido.
- Análisis de documentos con gráficos: recuperar figuras relevantes de un conjunto de informes para responder preguntas sobre datos representados visualmente, apoyándose en la búsqueda híbrida cuando se requieran valores exactos.

## Benchmarks y rendimiento

Evaluación sobre COCO-2017 Turkish Validation (5.000 imágenes), según la model card:

| Metrica | v2 |
|---|---|
| T2I R@1 | 30,66 % |
| T2I R@5 | 59,84 % |
| T2I R@10 | 71,9 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con v1 más allá de la nota cualitativa sobre la mejora en gráficos de columnas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador es pequeño (un bloque MLP con proyecciones 1152→768 y 2048→768), pero la inferencia requiere cargar los codificadores base SigLIP SO400M y Bilge-embedding-1B, cuyos pesos no se incluyen en el repositorio.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los codificadores base (SigLIP SO400M y un modelo de embeddings de 1B), se requiere una GPU con memoria suficiente para ambos, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga manual mediante `huggingface_hub` + `safetensors` + `modeling_gozcu.py` (según el ejemplo de la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gözcü-Bilge v2 | Adaptador multimodal imagen-texto (turco) | No disponible (adaptador sobre SigLIP SO400M + Bilge-embedding-1B) | No disponible | T2I R@1 30,66 % en COCO-2017 TR val | GPL-3.0 (repo) | Hugging Face, 0 descargas |
| Gözcü-Bilge v1 | Adaptador multimodal imagen-texto (turco) | Misma arquitectura `DualResidualMLP` | No disponible | No disponible en la información | No disponible | Referenciado en la model card |
| SigLIP SO400M | Codificador visión-lenguaje | No disponible | No disponible | No disponible en la información | No disponible | google/siglip-so400m-patch14-384 |
| Bilge-embedding-1B | Codificador de texto (turco) | 1B (según nombre del modelo) | No disponible | No disponible en la información | Bilge Community License 1.0 | BILGEM-AI/Bilge-embedding-1B |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento queda limitada a los resultados de v2.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica directamente al ser un modelo de recuperación, pero la recuperación puede devolver resultados irrelevantes en consultas ambiguas; la model card recomienda búsqueda híbrida con FTS5 para coincidencias exactas de números.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente para turco (tr); no se documenta soporte para otros idiomas.
- Restricciones de licencia: el repositorio se distribuye bajo GPL-3.0 por la inclusión del dataset `alpsei/chartqa-turkish-5k` (GPL-3.0). Los modelos base tienen licencias propias: `BILGEM-AI/Bilge-embedding-1B` bajo Bilge Community License 1.0 y condiciones de uso Gemma/Bilge; `google/siglip-so400m-patch14-384` con su licencia correspondiente. El uso comercial debe verificar la compatibilidad de todas ellas.
- Los pesos de los modelos base no están incluidos en el repositorio, por lo que el despliegue requiere descargarlos por separado.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es de 0,0 GB, lo que sugiere una validación y adopción muy limitadas.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alpsei/gozcu-bilge-v2
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo base de texto: `BILGEM-AI/Bilge-embedding-1B`
- Modelo base de visión: `google/siglip-so400m-patch14-384`
- Dataset COCO-2017 Turkish: `alpsei/coco-2017-turkish-35k`
- Dataset ChartQA Turkish: `alpsei/chartqa-turkish-5k`
- Paper ChartQA (Masry et al., ACL 2022 Findings): https://aclanthology.org/2022.findings-acl.179/

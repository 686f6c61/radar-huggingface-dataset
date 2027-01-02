# cine-labs/cine-embed-bge-v2

## Resumen

cine-embed-bge-v2 es un modelo de embeddings de frases (sentence-transformers) desarrollado por cine-labs, especializado en recuperación de películas y series de televisión a partir de descripciones en texto libre en hebreo e inglés. Se trata de un fine-tune del modelo base BAAI/bge-m3 (licencia MIT) y constituye el sucesor de cine-embed-bge-v1, que era únicamente inglés. El modelo genera vectores de 1.024 dimensiones (frente a las 768 de v1), por lo que los vectores no son compatibles entre versiones y es necesario re-indexar todo el catálogo al migrar.

El modelo resuelve un problema concreto de búsqueda semántica y recomendación en catálogos audiovisuales: mapear consultas conversacionales o descripciones vagas ("una película de acción con un fuerte drama") hacia fichas de títulos con campos `Title:` y `Overview:`. Es relevante ahora porque añade cobertura en hebreo, un idioma con escasa representación en modelos de embeddings de dominio cinematográfico, manteniendo un rendimiento comparable al base en inglés en búsquedas cortas.

Con 567.754.752 parámetros y una ventana de contexto configurada de 8.194 posiciones (aunque el entrenamiento se limitó a 384 tokens), el modelo se distribuye en formato safetensors con un tamaño de repositorio de 2,3 GB, bajo licencia MIT y con soporte para text-embeddings-inference y endpoints compatibles. Se publica como versión preview (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (xlm-roberta, base BAAI/bge-m3) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.194 posiciones en config; entrenamiento con máximo de 384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | he (hebreo), en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.024 |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte del base BAAI/bge-m3, un transformer multimodal de embeddings (xlm-roberta), y se ha ajustado mediante fine-tuning supervisado para similitud de frases. El proceso empleó 800 pasos con batch de 128, learning rate de 2e-5 y semilla 42, con los embeddings de palabras congelados durante el entrenamiento. La longitud máxima de secuencia usada fue de 384 tokens, aunque la configuración del modelo permite hasta 8.194 posiciones.

Los pesos publicados corresponden al checkpoint `v8-w0.85`, obtenido mediante interpolación de pesos con alpha 0.85. No se menciona en la ficha técnica el número exacto de tokens de entrenamiento ni la composición del dataset, aunque el dominio es catálogos cinematográficos con fichas de título y sinopsis. Tampoco se detalla el uso de RLHF o DPO; por el tipo de tarea (embeddings), no se reportan etapas de alineamiento por preferencias. No se requieren prompts en ninguna de las dos partes: tanto consultas como entradas del catálogo se codifican como texto plano.

## Capacidades

- Generación de embeddings de frases y textos para búsqueda semántica (1.024 dimensiones).
- Recuperación cross-lingual parcial: consultas en hebreo e inglés contra un catálogo en inglés.
- Similitud semántica de títulos cinematográficos con señal de usuario (medida en el benchmark "similar title" con señal de usuario).
- Codificación de fichas con estructura `Title:` / `Overview:`.
- Búsqueda en texto largo en hebreo (rendimiento inferior al base, ver benchmarks).
- Clasificación de género implícita vía similitud (medida con Genre-Jaccard@5).
- No dispone de capacidades de generación de texto, tool calling, razonamiento agéntico ni visión; es exclusivamente un modelo de extracción de características.

## Casos de uso

- Buscador semántico de catálogo cinematográfico: el usuario escribe una descripción libre ("una película de acción con un fuerte drama") y el modelo devuelve las fichas más cercanas por similitud coseno. Adecuado porque está fine-tuned precisamente sobre fichas `Title:` / `Overview:` y maneja consultas cortas en inglés y hebreo.
- Búsqueda en hebreo para plataformas israelíes: el modelo cubre hebreo con Recall@10 de 0.821 en el conjunto de test, frente a 0.000 de la versión v1 y 0.692 del base, lo que lo hace directamente utilizable en interfaces en hebreo.
- Recomendación por similitud entre títulos: dado un título de referencia, se calculan los k vecinos más cercanos del catálogo. El modelo obtiene 0.682 en "similar title" (0.630 el base), con una mejora pequeña pero consistente.
- Agrupación y etiquetado por género: los embeddings permiten agrupar películas por género mediante clustering (Genre-Jaccard@5 de 0.430), útil para etiquetado automático de catálogos o detección de géneros faltantes.
- Recuperación aumentada (RAG) sobre documentación audiovisual: codificar sinopsis y fichas como embeddings y servir resultados a un LLM para responder preguntas sobre catálogo. Aunque el entrenamiento se hizo a 384 tokens, la configuración admite textos más largos (con la advertencia de que el texto largo en hebreo rinde peor que el base).
- Deduplicación y detección de títulos similares en catálogos: compara fichas entre sí para encontrar entradas duplicadas o variantes de un mismo título, aprovechando la estabilidad de los embeddings de fichas.
- Re-ranking en un pipeline de búsqueda léxica: usar el modelo como segunda etapa tras un filtro BM25 para reordenar los resultados por relevancia semántica.

## Benchmarks y rendimiento

| Test | bge-v2 | bge-v1 | BAAI/bge-m3 | v2 − v1 |
|---|---|---|---|---|
| Hebrew descriptions → film, Recall@10 | 0.821 | 0.000 | 0.692 | +0.821 [+0.752, +0.889] |
| English descriptions → film, Recall@10 | 0.812 | 0.615 | 0.846 | +0.197 [+0.094, +0.291] |
| Hebrew long-form text → film, Recall@10 | 0.560 | no ejecutado | 0.604 | no disponible |
| Similar title | 0.682 | 0.672 | 0.630 | +0.010 [+0.005, +0.015] |
| Similar title, user signal | 0.708 | 0.695 | 0.659 | +0.013 [+0.006, +0.020] |
| Genre-Jaccard@5 | 0.430 | 0.421 | 0.361 | +0.009 [+0.004, +0.014] |

Métricas del conjunto de desarrollo (dev-set) publicadas por el autor:

| Métrica | Valor |
|---|---|
| NDCG@10 | 0.168 |
| Hit@1 | 0.092 |
| Recall@10 | 0.273 |
| Ask-recall@10 | 0.862 |
| Hardneg AUC | 0.765 |

Frente al base, el modelo mejora la búsqueda corta en hebreo (+0.128 [+0.060, +0.205]), está a nivel en búsqueda corta en inglés (−0.034 [−0.094, +0.026]) y empeora en texto largo en hebreo (−0.044 [−0.060, −0.026]).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 2,3 GB de pesos más overhead de activaciones, por lo que se recomienda al menos 3-4 GB de VRAM.
- El autor reporta ~2,1 GB de RAM en CPU para inferencia en float32 sobre 4 núcleos.
- Cabe holgadamente en GPU de consumo: cualquier tarjeta con 4 GB o más (RTX 3050 6 GB, RTX 4060, RTX 4090, etc.) es suficiente.
- GPU de datacenter (A100, H100) no son necesarias para inferencia de un único modelo; su uso solo tiene sentido para batch masivo o cuantización de precisión mixta en pipelines de indexación.
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (TEI) del que el repo es compatible, endpoints compatibles de Hugging Face; no se confirma soporte GGUF/llama.cpp ni Ollama en la ficha.
- Latencia reportada en CPU: 89 ms por consulta en float32 con 4 núcleos, aproximadamente 3 veces más lento que v1 (32 ms). El throughput en GPU no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| cine-labs/cine-embed-bge-v2 | 567,75 M | 8.194 config / 384 entrenamiento | MIT | he, en | HF (safetensors) |
| cine-labs/cine-embed-bge-v1 | no disponible | no disponible | no disponible | en | HF (safetensors), embeddings de 768 dim |
| BAAI/bge-m3 (base) | 567,75 M (misma base) | 8.194 posiciones | MIT | multilingüe | HF, TEI, ampliamente desplegado |

Comparativa de rendimiento relevante: bge-v2 supera al base en búsqueda corta en hebreo (0.821 frente a 0.692) y en similitud de títulos (0.682 frente a 0.630), pero queda por debajo en búsqueda corta en inglés (0.812 frente a 0.846) y en texto largo en hebreo (0.560 frente a 0.604). Frente a v1, la mejora principal es la cobertura de hebreo (0.821 frente a 0.000), ya que v1 era exclusivamente inglés.

## Limitaciones y advertencias

- Es una versión preview de diciembre de 2026; la tabla del dev-set proviene del entrenamiento y la de comparación de un test separado, pero no se ha comprobado el solapamiento con los datos de entrenamiento.
- Los vectores de v2 (1.024 dim) no son compatibles con los de v1 (768 dim): migrar requiere re-indexar todo el catálogo.
- La ventana de entrenamiento fue de 384 tokens; entradas más largas quedan fuera de la distribución de entrenamiento y pueden degradar la calidad.
- El rendimiento en texto largo en hebreo es inferior al del base BAAI/bge-m3 (−0.044).
- Sesgos conocidos: no se documentan sesgos específicos en la ficha, pero el modelo hereda los del base bge-m3 y del catálogo sobre el que se fine-tuneó.
- Riesgo de alucinación no aplicable en sentido estricto (es un modelo de embeddings), pero las puntuaciones de similitud pueden no reflejar relevancia percibida por usuarios.
- Licencia MIT: permite uso comercial y modificación sin restricciones significativas, manteniendo la atribución.
- Latencia ~3 veces mayor que v1 en CPU (89 ms frente a 32 ms).

## Enlaces

- Hugging Face: https://huggingface.co/cine-labs/cine-embed-bge-v2
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Modelo v1: https://huggingface.co/cine-labs/cine-embed-bge-v1
- Documentación de Text Embeddings Inference: no disponible en la búsqueda
- Otros enlaces encontrados en la búsqueda web (cineatalante.com, allocine.fr, ugc.fr): dominios de cines y carteleras, no relacionados con el modelo, por lo que no se incluyen como referencias técnicas.

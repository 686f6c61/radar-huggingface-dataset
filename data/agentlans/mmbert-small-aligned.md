# agentlans/mmBERT-small-aligned

## Resumen

`agentlans/mmBERT-small-aligned` es un modelo de embeddings multilingües obtenido mediante ajuste fino (fine-tuning) de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT desarrollado por el JHU Center for Language and Speech Processing. El autor, `agentlans`, lo ha entrenado sobre el dataset propio `agentlans/multilingual-triplets` con el objetivo de alinear representaciones entre idiomas: las traducciones reales deben producir similitud coseno alta y las parejas no traducidas similitud baja.

El modelo resuelve una tarea concreta de similitud semántica multilingüe: detectar si dos textos en idiomas distintos son equivalentes (pares de frases, nombres de entidad, pasajes cortos). Con 140.493.696 parámetros y un repositorio de 0,6 GB en safetensors, es un encoder compacto orientado a producción con `sentence-transformers` y compatible con Text Embeddings Inference (TIE).

Su relevancia radica en la especialización: en lugar de un embedding multilingüe genérico, ofrece una señal calibrada para verificación de traducciones y recuperación entre idiomas, con licencia MIT y despliegue estándar en el ecosistema Hugging Face. Es un lanzamiento muy reciente (creado el 27 de diciembre de 2026) con 53 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.493.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni ONNX) |
| Idiomas soportados | multilingüe (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT (arquitectura transformer con atención de contexto largo y mejoras de eficiencia respecto a BERT clásico) y lo ajusta para la tarea de similitud de frases (`sentence-similarity`). El pipeline es `sentence-transformers`, por lo que la salida es un vector de embedding por texto, pensado para normalizarse y compararse con producto escalar (similitud coseno).

El entrenamiento se realizó sobre `agentlans/multilingual-triplets`, un dataset de tripletas (ancla, positiva, negativa) que combina nombres de entidades traducidos de Wikipedia, frases de Tatoeba y pasajes cortos de FineTranslations. No se documenta en la model card el número total de tokens de entrenamiento, la composición exacta del dataset, ni el uso de RLHF/DPO; al tratarse de un modelo de embeddings, la optimización es de tipo contrastivo (triplet loss o equivalente), aunque el detalle de la función de pérdida no está especificado. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto multilingües para similitud semántica y búsqueda.
- Alineación entre idiomas: puntúa alto en pares que son traducción real y bajo en pares no relacionados.
- Verificación de traducciones automáticas (puntuación coseno por par).
- Recuperación cross-lingual (búsqueda de fragmentos equivalentes en otro idioma).
- Deduplicación y agrupación de textos en múltiples idiomas.
- Compatibilidad con `sentence-transformers` y con Text Embeddings Inference para despliegue.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un encoder de embeddings, no un modelo generativo).
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Verificación de traducciones automáticas: dado un par (original, traducción), calcular la similitud coseno con `normalize_embeddings=True` y aplicar un umbral para marcar pares sospechosos. Los ejemplos de la model card muestran puntuaciones de ~0,72–0,92 para pares correctos y de ~-0,32 a 0,34 para pares no relacionados.
- Control de calidad en memorias de traducción: alinear segmentos nuevos con una base existente multilingüe para detectar traducciones duplicadas o incoherentes antes de publicar.
- Recuperación cross-lingual en buscadores internos: indexar documentos en un idioma y consultar en otro, usando el embedding como espacio compartido para el ranking top-k.
- Deduplicación de catálogos de entidades: los nombres de entidades de Wikipedia en distintos idiomas se agrupan por similitud de embedding, reduciendo duplicados en bases de conocimiento.
- Moderación de contenido multilingüe: comparar mensajes entrantes con una lista de referencia de frases problemáticas traducidas a varios idiomas.
- Construcción de datasets paralelos: filtrar automáticamente pares de Tatoeba o corpus de traducción para quedarse solo con los que superan un umbral de similitud.
- Clustering semántico de tickets de soporte en varios idiomas: agrupar peticiones equivalentes en diferentes lenguas para asignarlas al mismo equipo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MIRACL, MTEB, etc.). Sí publica una evaluación sobre 20.000 pares del split de test con métricas de clasificador (curva ROC, AUC) y distribuciones de puntuación, pero los valores numéricos de AUC no aparecen en el texto proporcionado.

Ejemplos de puntuaciones coseno publicadas en la model card:

| Tipo de par | Ejemplo (resumen) | Puntuación |
|---|---|---|
| Match | "I almost never lie." / "Neredeyse hiç yalan söylemem." | 0,7712 |
| Match | "His parents invited me to dinner." / "Onun ebeveynleri beni yemeğe davet etti." | 0,8568 |
| Match | "Том хлопнул дверью..." / "Tom slammed the door..." | 0,9153 |
| Match | "Milovali svoje deti." / "Они любили своих детей." | 0,8814 |
| Mismatch | "Naruto: Shippuden (musim 13)" / "قوز بيضة" | 0,1967 |
| Mismatch | "דוד איגנטוב" / "Ziarat" | 0,1427 |
| Mismatch | "It was the first of the one thousand cranes..." / "Tom hűséges." | -0,3214 |
| Mismatch | "Где он это слышал?" / "גם אני יודע לרכוב" | 0,0081 |

No se han publicado resultados de benchmarks en la información disponible más allá de estos ejemplos y la figura ROC.

## Requisitos de hardware

- VRAM estimada para inferencia: con 140,5 M de parámetros en safetensors (0,6 GB de repo), la inferencia en fp32 ocupa en torno a 0,6–0,8 GB de VRAM; en fp16/bf16, aproximadamente 0,3–0,4 GB. No se documentan versiones cuantizadas GGUF/ONNX, por lo que la estimación es sobre los pesos en safetensors.
- GPU recomendadas: cualquier GPU con >= 1 GB de VRAM libre; RTX 3060, RTX 4090, A100 y H100 son suficientes y sobradas. También cabe en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: `sentence-transformers` (biblioteca nativa del modelo), Text Embeddings Inference (TIE) y endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `agentlans/mmBERT-small-aligned` | 140,5 M | no disponible | sentence-similarity multilingüe alineada | MIT | Hugging Face, TIE, endpoints |
| `jhu-clsp/mmBERT-small` (base) | no disponible en la info | no disponible | encoder multilingüe ModernBERT | no disponible | Hugging Face |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | ~118 M (referencia externa no incluida en la búsqueda) | 128 tokens (referencia externa) | sentence-similarity multilingüe | Apache 2.0 (referencia externa) | Hugging Face |
| `intfloat/multilingual-e5-small` | ~118 M (referencia externa) | 512 tokens (referencia externa) | sentence-similarity multilingüe | MIT (referencia externa) | Hugging Face |

Nota: las filas de modelos alternativos no provienen de la información proporcionada en la búsqueda; se incluyen solo como referencia de categoría y deben verificarse antes de citarlas. Los datos no disponibles de esta ficha se indican explícitamente en las secciones anteriores.

## Limitaciones y advertencias

- Sesgos: al estar entrenado con Tatoeba, Wikipedia y FineTranslations, hereda la distribución y sesgos de esos corpus; no se documenta un análisis de sesgos.
- Riesgo de alucinación: no aplica de la misma forma que en modelos generativos, pero el umbral de similitud debe calibrarse por idioma y dominio; los ejemplos muestran solapamiento entre la puntuación más baja de un match (0,7200) y la más alta de un mismatch (0,3435), por lo que un umbral fijo es arriesgado.
- Limitaciones de contexto o idioma: la lista de idiomas no está publicada; la model card solo indica `multilingual`. La longitud máxima de secuencia no se documenta, aunque los ejemplos incluyen pasajes largos.
- Restricciones de licencia: licencia MIT, uso comercial permitido; debe conservarse el aviso de copyright original de `jhu-clsp/mmBERT-small` y de `agentlans/mmBERT-small-aligned`.
- Caveats para producción: el modelo es muy reciente (0 likes, 53 descargas) y no tiene validación comunitaria extensa; no se publican benchmarks MTEB ni un umbral recomendado de similitud, por lo que es necesario evaluar localmente antes de desplegar.
- No es un modelo generativo: no puede usarse para chat ni para responder preguntas; solo produce embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentlans/mmBERT-small-aligned
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento: https://huggingface.co/datasets/agentlans/multilingual-triplets
- Figura de estadísticas (referenciada en la model card): `Figures.svg` en el repositorio del modelo.

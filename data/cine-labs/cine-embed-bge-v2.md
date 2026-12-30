# cine-labs/cine-embed-bge-v2

## Resumen

cine-embed-bge-v2 es un modelo de embeddings de frases desarrollado por cine-labs, publicado en diciembre de 2026 como versión preview. Se trata de un fine-tune de BAAI/bge-m3 (licencia MIT) especializado en similitud entre consultas en lenguaje natural y fichas de catálogo de cine y televisión, con soporte bilingüe hebreo-inglés. Es el sucesor de cine-embed-bge-v1 y eleva la dimensionalidad del vector de salida de 768 a 1024.

El modelo resuelve el problema de recuperación semántica en catálogos audiovisuales: dada una consulta como "una película de acción con un fuerte componente dramático", devuelve las fichas más afines de un pool de títulos. Con 567,7 millones de parámetros y una arquitectura XLM-RoBERTa subyacente (heredada de bge-m3), se integra en el ecosistema sentence-transformers y es compatible con Text Embeddings Inference y con los endpoints de Hugging Face.

Su relevancia actual es limitada pero específica: cubre un nicho de búsqueda semántica multilingüe (hebreo e inglés) para plataformas de streaming o catálogos editoriales, con una licencia permisiva (MIT) que facilita su uso comercial. No obstante, se trata de una versión preview con métricas únicamente de conjunto de desarrollo y sin comparación en held-out frente a v1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, base de BAAI/bge-m3) |
| Parámetros totales | 567.754.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8194 posiciones en configuración; entrenado con longitud máxima 384 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (he), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimensión del embedding | 1024 |
| Librería | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction |
| Tamaño del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder basado en XLM-RoBERTa con 567,7 millones de parámetros. El fine-tune congela los embeddings de palabras y ajusta el resto de la red para la tarea de similitud consulta-ficha. La dimensión de salida se amplía a 1024 (frente a 768 en v1). El checkpoint publicado es `v8-w0.85`, resultado de una interpolación de pesos con alpha 0,85; los vectores del catálogo de las cabezas coinciden con estos pesos (coseno ≥ 0,9999 en fichas muestreadas).

Los datos de entrenamiento consisten en 2356 fichas bilingües de películas y series, 2073 consultas ancla y un pool de 8181 títulos. Se entrenó durante 800 pasos con batch de 128, learning rate 2e-5 y semilla 42. La longitud máxima de secuencia durante el entrenamiento fue de 384 tokens, aunque la configuración admite 8194 posiciones. La model card indica como pendiente confirmar los detalles de la función de pérdida y la plantilla de texto usada en el lado del catálogo (v1 utilizaba líneas `Title:` y `Overview:`). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de embeddings de 1024 dimensiones para similitud entre consultas y fichas de catálogo.
- Recuperación semántica bilingüe hebreo-inglés.
- Búsqueda por lenguaje natural sobre catálogos de películas y series.
- Ranking de títulos frente a un pool de candidatos.
- Integración con sentence-transformers mediante `encode` y `similarity`.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Sin prompts obligatorios: tanto consultas como fichas se codifican como texto plano.
- No soporta tool calling, agentes, visión ni audio según la información disponible.
- No es un modelo generativo: no produce texto, solo vectores.

## Casos de uso

- Buscador semántico en plataforma de streaming: dada una descripción libre ("una película de acción con fuerte drama"), el modelo rankea fichas de catálogo mediante similitud coseno sobre embeddings de 1024 dimensiones, apto para hebreo e inglés.
- Recomendación de títulos por similitud de fichas: codificar el catálogo completo y localizar los vecinos más cercanos a un título de referencia, útil para secciones "títulos similares".
- Búsqueda multilingüe en catálogos israelíes: con soporte nativo de hebreo e inglés, permite consultas en un idioma y recuperación de fichas en otro.
- Enriquecimiento de metadatos editoriales: agrupar fichas por temática o género mediante clustering sobre los embeddings generados.
- Deduplicación de entradas de catálogo: detectar fichas duplicadas o casi duplicadas por alta similitud coseno.
- Integración en pipelines de búsqueda existentes: compatible con sentence-transformers y TEI, se despliega detrás de un endpoint HTTP para consultas de similitud en producción.
- Filtrado previo en sistemas de recomendación: usar las puntuaciones de similitud como señal de entrada para un ranker posterior más costoso.

## Benchmarks y rendimiento

Evaluación en conjunto de desarrollo: 2073 anclas frente a un pool de 8181 títulos.

| Métrica | Valor |
|---|---|
| NDCG@10 | 0,168 |
| Hit@1 | 0,092 |
| Recall@10 | 0,273 |
| Ask-recall@10 | 0,862 |
| Hardneg AUC | 0,765 |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores. La model card indica que la métrica held-out genre-Jaccard@5 con intervalo de confianza bootstrap y la sonda en hebreo están pendientes de medición. No hay comparación directa con v1 ni con otros encoders.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 2,3 GB de pesos; en fp16/bf16 alrededor de 1,2 GB; cuantización no documentada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o L4 para despliegues con alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o RTX 4090 con holgura en fp16.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face; llama.cpp y Ollama no aplican al no haber pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: la longitud de contexto efectiva de entrenamiento es 384 tokens, por lo que entradas más largas quedan fuera de la distribución de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cine-embed-bge-v2 | 567,7 M | 8194 config / 384 entrenado | he, en | MIT | Hugging Face (preview) |
| BAAI/bge-m3 (base) | 567,7 M | 8192 | multilingüe | MIT | Hugging Face |
| cine-embed-bge-v1 | no disponible | no disponible | he, en | no disponible | Hugging Face |
| Otros encoders de cine | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos en held-out entre cine-embed-bge-v2 y sus alternativas. La model card advierte explícitamente de que las métricas de v2 (dev set) no son comparables con las de v1 (genre-Jaccard@5 en held-out).

## Limitaciones y advertencias

- Versión preview: todas las métricas proceden únicamente del conjunto de desarrollo, sin validación en held-out.
- Longitud de entrenamiento limitada a 384 tokens; entradas más largas quedan fuera de la distribución de entrenamiento pese a que la configuración admite 8194 posiciones.
- Sin comparación en held-out frente a v1 ni frente a otros encoders, por lo que no se puede afirmar mejora sobre el predecesor.
- Cobertura lingüística restringida a hebreo e inglés; otros idiomas no están garantizados.
- Detalles de la función de pérdida y de la plantilla de texto del catálogo sin confirmar en la model card.
- Riesgo de que la recuperación dependa de la plantilla de entrada: la propia card marca como TODO confirmar el formato usado en entrenamiento.
- Sin datos publicados de sesgos; al tratarse de un fine-tune sobre un pool pequeño (8181 títulos) es probable un sesgo hacia el dominio y la distribución de ese catálogo.
- Licencia MIT permisiva: permite uso comercial, modificación y redistribución con atribución.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia de uso en producción.
- No es un modelo generativo: no debe usarse para generar texto ni para tareas fuera de la similitud semántica.

## Enlaces

- Hugging Face: https://huggingface.co/cine-labs/cine-embed-bge-v2
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Predecesor cine-embed-bge-v1: https://huggingface.co/cine-labs/cine-embed-bge-v1
- Resultados de búsqueda web no relacionados con el modelo (sitios de cine: allocine.fr, cinemastpaul.fr, cinepolesud.fr, cineville.fr); no se han encontrado papers, blogs ni repositorios adicionales sobre cine-embed-bge-v2.

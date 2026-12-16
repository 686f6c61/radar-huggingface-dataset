# altslate/indic-rerank-small-GGUF

## Resumen

`indic-rerank-small-GGUF` es la versión cuantizada en formato GGUF del modelo `altslate/indic-rerank-small`, un reranker (cross-encoder) de 140 millones de parámetros desarrollado por altslate para búsqueda en hindi, bengalí, telugu e inglés. Su función es puntuar pares consulta-pasaje y reordenar candidatos devueltos por un sistema de recuperación (por ejemplo, BM25 o un retriever denso), una pieza habitual en pipelines RAG y motores de búsqueda.

La peculiaridad del modelo es que también funciona cuando la consulta se escribe en alfabeto latino (romanizada) y los pasajes están en escritura nativa, un caso frecuente en la India con consultas tipo "bharat mein kitne rajya hain". La versión GGUF se distribuye en cuantización Q8_0 (164 MB) y está pensada para ejecutarse con llama.cpp y las herramientas construidas sobre él, con resultados prácticamente idénticos al modelo original en PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder (reranker) basada en transformer; arquitectura interna exacta no disponible |
| Parámetros totales | 140.641.921 (140 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; en las evaluaciones los pasajes se truncaron a ~380 tokens |
| Tipos de cuantización | Q8_0 (única publicada; un F16 fue descartado por degradación) |
| Idiomas soportados | Hindi (hi), bengalí (bn), telugu (te), inglés (en); también consultas romanizadas en alfabeto latino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder: recibe conjuntamente la consulta y un pasaje y produce una puntuación de relevancia (un logit que, aplicando sigmoid, se convierte en una probabilidad 0-1 equivalente a la de sentence-transformers). Es un modelo de 140 M de parámetros, lo que lo sitúa en la gama pequeña de rerankers, adecuado para reordenar decenas de candidatos con baja latencia.

Los datos de entrenamiento, composición del dataset y detalles de alineación no están disponibles en la información proporcionada; el autor remite a la model card del modelo original (`altslate/indic-rerank-small`). La evaluación se realizó sobre MIRACL con consultas de desarrollo y 100 candidatos por consulta, incluyendo variantes romanizadas generadas con un romanizador basado en reglas. El archivo GGUF se convirtió con `convert_hf_to_gguf.py` de llama.cpp (commit `ef7927c`, revisión base `63ddfcc`) y se validó con la imagen `ghcr.io/ggml-org/llama.cpp:server-cuda13` (build 13326).

## Capacidades

- Reranking de pasajes para búsqueda: puntúa pares consulta-pasaje y devuelve un score de relevancia.
- Soporte de consultas romanizadas: acepta la consulta en alfabeto latino con pasajes en escritura nativa.
- Multilingüe en cuatro idiomas: hindi, bengalí, telugu e inglés.
- Integración con llama.cpp mediante `llama-server --rerank` y endpoint `/v1/rerank` compatible con la API de rerank.
- Salida de logit crudo; aplicando sigmoid se obtiene una puntuación 0-1 comparable a sentence-transformers.
- No dispone de generación de texto, tool calling, capacidades de agente ni visión: es exclusivamente un modelo de extracción de features / ranking.

## Casos de uso

- RAG en hindi, bengalí o telugu: reordenar los top-100 candidatos devueltos por un retriever (BM25 o denso) antes de pasarlos al LLM generador, mejorando la precisión del contexto inyectado gracias a la evaluación MIRACL con nDCG@10 de 0,69-0,92 según idioma.
- Búsqueda con consultas romanizadas: usuarios que escriben "bharat mein kitne rajya hain" en lugar de "भारत में कितने राज्य हैं" obtienen pasajes relevantes en escritura nativa, un caso muy común en teclados latinos en la India.
- Atención al cliente en mercados indios: reordenar artículos de base de conocimiento en hindi, bengalí o telugu antes de que un chatbot formule la respuesta, con 220 ms para 20 pasajes en CPU.
- Búsqueda interna empresarial multilingüe: en organizaciones con documentación en inglés y lenguas índicas, el cross-encoder puntúa resultados de forma uniforme en los cuatro idiomas soportados.
- Pipelines de CI/CD de bajo coste: al ser un modelo de 140 M en Q8_0 (164 MB), puede ejecutarse en CPU sin GPU dedicada, lo que permite desplegar reranking en entornos con recursos limitados.
- Filtrado de candidatos en motores de búsqueda vertical: puntuar y descartar pasajes irrelevantes antes de etapas más costosas (LLM, agentes), reduciendo el coste computacional del pipeline.
- Evaluación de calidad de recuperación: usar el reranker como juez de relevancia en experimentos offline para comparar retrievers sobre corpus índicos.

## Benchmarks y rendimiento

MIRACL reranking (consultas de desarrollo, 100 candidatos por consulta), nDCG@10. "Romanizado" indica consulta en alfabeto latino:

| Modelo | Hindi | Bengalí | Telugu | Inglés | Hindi rom. | Bengalí rom. | Telugu rom. |
|---|---|---|---|---|---|---|---|
| Original (PyTorch) | 0,696 | 0,819 | 0,924 | 0,693 | 0,624 | 0,777 | 0,914 |
| Este archivo (Q8_0) | 0,694 | 0,818 | 0,925 | 0,693 | 0,623 | 0,776 | 0,913 |

Todas las columnas quedan dentro de 0,002 del original. La comparación con otros rerankers de la model card principal se realizó con el modelo original, no con esta cuantización. Velocidad: 220 ms para puntuar 20 pasajes con 4 hilos de CPU Arm en un NVIDIA GB10 (mediana de 30 ejecuciones, incluyendo la llamada HTTP).

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, el archivo Q8_0 ocupa 164 MB, por lo que cabe en cualquier GPU con más de ~0,5 GB libres.
- GPU recomendadas: no se especifican; cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada. El modelo está pensado para CPU.
- Cabe en consumer GPU: sí, con margen amplio; también en CPU sin GPU.
- Opciones de despliegue: `llama-server` de llama.cpp con flag `--rerank` (endpoint `/v1/rerank`); cualquier herramienta construida sobre llama.cpp.
- Latencia y throughput: 220 ms para 20 pasajes en 4 hilos CPU Arm (NVIDIA GB10), mediana de 30 ejecuciones incluyendo la llamada HTTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| indic-rerank-small-GGUF | 140 M | No disponible (~380 tokens en evaluación) | hi, bn, te, en | Apache 2.0 | GGUF |
| indic-rerank-small (original) | 140 M | No disponible | hi, bn, te, en | Apache 2.0 | PyTorch |
| BGE-reranker-base | ~278 M | 512 tokens | multilingüe (incluye inglés) | MIT | PyTorch / GGUF |
| mmarco-mMiniLMv2 | ~118 M | 512 tokens | multilingüe | Apache 2.0 | PyTorch |

No se dispone de comparativas publicadas de este modelo frente a alternativas en la información proporcionada; la model card original indica que contiene comparaciones con otros rerankers, pero no se incluyen en los datos disponibles.

## Limitaciones y advertencias

- La consulta y los pasajes deben estar en el mismo idioma.
- Entrenado y evaluado solo en hindi, bengalí, telugu e inglés; no se garantiza su comportamiento en otras lenguas.
- Las consultas romanizadas de la evaluación se generaron con un romanizador basado en reglas, lo que puede favorecer al modelo frente a romanizaciones humanas reales.
- Los pasajes de más de ~380 tokens se truncaron en las pruebas; los pasajes más largos funcionan, pero su calidad no se midió.
- El F16 se descartó porque en telugu romanizado era 0,005 inferior al original, por debajo del umbral de calidad del autor; solo se publica Q8_0.
- Solo se validó con las consultas de desarrollo de MIRACL; no hay evaluación en test.
- La salida de llama-server es un logit crudo; si se necesita una probabilidad 0-1 hay que aplicar sigmoid manualmente.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/altslate/indic-rerank-small-GGUF
- Modelo base (PyTorch): https://huggingface.co/altslate/indic-rerank-small
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Conjunto de evaluación MIRACL: https://project-miracl.github.io/

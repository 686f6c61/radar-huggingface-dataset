# APLUX-Pandora/Qwen3-Reranker-0.6B

## Resumen

Qwen3-Reranker-0.6B es una adaptación del modelo de reranking Qwen/Qwen3-Reranker-0.6B, publicada por el usuario APLUX-Pandora. El modelo original es un reranker de la familia Qwen3, diseñado para puntuar la relevancia de documentos respecto a una consulta y reordenarlos en pipelines de recuperación de información (RAG). Esta versión concreta no modifica el modelo en sí, sino que lo empaqueta en el formato AIDEM y lo distribuye con un SDK propio para ejecutarlo sobre NPUs de Qualcomm (SoCs QCS8550, QCS9075, QCS8625 y QCS8275).

El objetivo de esta adaptación es habilitar la inferencia del reranker en hardware de borde con aceleración NPU, algo relevante para despliegues de RAG en dispositivos sin GPU dedicada. El repositorio incluye los pesos compartidos y una carpeta de destino por SoC con los binarios QNN compilados (QNN 2.48).

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes, la licencia es una licencia propia de APLUX-Pandora (no la Apache-2.0 del modelo original) y no se publican datos de entrenamiento, benchmarks ni idiomas soportados. Debe tratarse como una distribución de inferencia para NPU, no como un modelo nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen3-Reranker-0.6B); empaquetada en formato AIDEM con binarios QNN para NPU |
| Parámetros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los binarios QNN para NPU suelen implicar cuantización, pero no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | aplux-pandora-model-adaptations (con Apache-2.0 retenida para el modelo y tokenizador originales) |
| Formato de pesos | AIDEM (cargado por el SDK de Pandora); binarios QNN por SoC en subcarpetas `targets/` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen3-Reranker-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros especializado en reranking (pipeline `text-ranking`). No se dispone de información sobre el proceso de entrenamiento del modelo base en la información proporcionada, ni sobre si esta adaptación incluye ajuste fino adicional: la model card indica que se trata de una distribución del modelo base para NPU, no de un reentrenamiento.

La innovación técnica de esta publicación no está en el modelo, sino en el empaquetado: los pesos se distribuyen en formato AIDEM y se ejecutan mediante el SDK `pandora_qwen3_reranker_0_6b`, que requiere Aidlux LMS en el dispositivo (`sudo lms check` debe devolver true). Los binarios QNN están compilados por separado para cada SoC (QCS8550, QCS9075, QCS8625, QCS8275), lo que implica que la compatibilidad está restringida a esas plataformas.

## Capacidades

- Reranking de documentos: puntúa la relevancia de cada documento respecto a una consulta y devuelve los `top_n` ordenados con su `relevance_score`.
- Integración en pipelines RAG: pensado como segunda etapa de recuperación tras un retriever inicial.
- Ejecución en NPU de Qualcomm: inferencia acelerada en SoCs de borde compatibles.
- API Python: clase `RerankerModel` con métodos `from_pretrained` y `rerank`.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- RAG en dispositivos de borde: el modelo puede reordenar los documentos recuperados por un retriever ligero directamente en un SoC Qualcomm, evitando enviar la consulta a un servidor y reduciendo la latencia de red en asistentes locales.
- Búsqueda semántica en kioscos o terminales industriales: con un QCS8550 o similar, se puede integrar el reranker en un sistema de consulta documental offline, ya que los binarios QNN están precompilados para ese SoC.
- Filtrado de resultados en asistentes de voz embebidos: tras la transcripción y la recuperación inicial, el reranker puntúa las respuestas candidatas antes de la generación, todo dentro del dispositivo.
- Prototipado de pipelines de recuperación: el SDK Python permite validar el comportamiento del reranker en el hardware objetivo antes de integrarlo en producción.
- Evaluación de la calidad de un retriever: usar `relevance_score` para comparar configuraciones de recuperación en un banco de pruebas local.
- Despliegue en flotas de dispositivos con Qualcomm: al existir carpetas de destino por SoC, se puede distribuir el mismo modelo a distintos modelos de hardware de una flota (QCS8550, QCS9075, QCS8625, QCS8275).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo se ejecuta en NPU de Qualcomm, no en GPU. El tamaño del repositorio es de 1,7 GB, lo que da una idea del espacio en disco necesario.
- GPU recomendadas: no aplica; la distribución está orientada a NPU.
- ¿Cabe en GPU de consumo? No es el objetivo de esta distribución; no se documenta soporte para GPU.
- SoCs compatibles: QCS8550 (`qcs8550_qnn248`), QCS9075/IQ9 (`qcs9075_qnn248`), QCS8625 (`qcs8625_qnn248`), QCS8275/IQ8 (`qcs8275_qnn248`).
- Requisito de software: Aidlux LMS instalado en el dispositivo (`sudo lms check` debe devolver true); no requiere instalación separada de QNN.
- Opciones de despliegue: SDK `pandora_qwen3_reranker_0_6b` (Python) y los binarios QNN incluidos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-Reranker-0.6B | 0,6 B | no disponible | AIDEM + QNN para NPU Qualcomm | aplux-pandora-model-adaptations | Hugging Face, 0 descargas |
| Qwen/Qwen3-Reranker-0.6B (base) | 0,6 B | no disponible | safetensors (formato estándar) | Apache-2.0 | Hugging Face |
| Otros rerankers de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base original, que conserva la licencia Apache-2.0 y el formato estándar de pesos, mientras que esta adaptación añade el empaquetado para NPU pero cambia la licencia a una propia de APLUX-Pandora.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `aplux-pandora-model-adaptations` sustituye a la Apache-2.0 del modelo base para las contribuciones de APLUX; es necesario revisar el texto de la licencia antes de un uso comercial.
- Restricción de hardware: solo se ejecuta en los SoCs Qualcomm listados; no hay soporte documentado para GPU ni CPU convencional.
- Dependencia de software propietario: requiere Aidlux LMS y el SDK de Pandora, lo que introduce dependencia de un proveedor.
- Sin datos de rendimiento: no se publican benchmarks, idiomas ni contexto, por lo que no se puede evaluar la calidad del reranking frente a alternativas.
- Riesgo de alucinación: no aplica directamente a un reranker, pero los `relevance_score` pueden ser poco calibrados sin datos de validación publicados.
- Madurez: cero descargas y cero likes; el repositorio se creó y actualizó el mismo día (4 de diciembre de 2026), lo que sugiere una publicación reciente sin validación comunitaria.
- Idiomas: no declarados; se desconoce si el modelo base mantiene su cobertura multilingüe en esta distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-Reranker-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/qwen3-reranker-0.6b-demo
- API Python del SDK: https://github.com/APLUX-Pandora/qwen3-reranker-0.6b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-reranker-0.6b-demo/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-Reranker-0.6B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0 del modelo base: https://huggingface.co/APLUX-Pandora/Qwen3-Reranker-0.6B/blob/main/LICENSES/Apache-2.0.txt

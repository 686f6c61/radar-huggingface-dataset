# mradermacher/Gemma-4-31B-JP-VanillaChan-v3-GGUF

## Resumen

Gemma-4-31B-JP-VanillaChan-v3-GGUF es una colección de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo base musashi2026/Gemma-4-31B-JP-VanillaChan-v3, una variante afinada de Gemma 4 de 31B orientada al japonés, el roleplay y la escritura creativa. El modelo original ha sido sometido a un proceso de abliteration (eliminación de la dirección de rechazo) y se distribuye como modelo sin censura ("uncensored"), además de contar con un vocabulario podado ("vocab-pruned") para reducir el tamaño del embedding.

El paquete GGUF incluye 12 cuantizaciones (desde Q2_K de 11,5 GB hasta Q8_0 de 32,0 GB) más dos ficheros mmproj (Q8_0 y f16) que indican soporte multimodal, probablemente visión. Con 30.044.828.220 parámetros en los metadatos del Hub, el modelo está pensado para ejecutarse en local con llama.cpp, Ollama o cualquier runtime compatible con GGUF, lo que lo hace relevante para quienes necesitan un LLM japonés de gran tamaño sin depender de APIs externas.

La licencia declarada es Apache 2.0, aunque conviene señalar que el modelo deriva de la familia Gemma de Google, cuyos términos originales pueden imponer restricciones adicionales que el autor de la cuantización no detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), detalles exactos no disponibles |
| Parametros totales | 30.044.828.220 (≈31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | japonés (ja) e inglés (en) según la model card |
| Licencia | apache-2.0 (declarada; ver advertencias sobre la licencia Gemma subyacente) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en safetensors/bf16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de pertenecer a la familia Gemma 4 y de los tags que indican una variante de 31B. Los tags "abliterated" y "uncensored" sugieren que el modelo base fue modificado mediante técnicas de abliteration para eliminar la dirección de representación asociada al rechazo de peticiones, un procedimiento habitual en modelos de roleplay sin filtros. El tag "vocab-pruned" indica que se recortó el vocabulario del tokenizador, lo que reduce el tamaño de la matriz de embeddings y acelera la inferencia a costa de cubrir menos caracteres raros.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo original. La cuantización realizada por mradermacher es estática (no imatrix), y el autor remite a su repositorio i1-GGUF para versiones con cuantización ponderada por importancia.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con énfasis en roleplay y escritura creativa según los tags del modelo.
- Capacidad multimodal probable: la presencia de ficheros mmproj (Q8_0 y f16) indica soporte de entrada de imágenes, aunque no se detalla el alcance.
- Modo sin censura: el proceso de abliteration reduce los rechazos del modelo ante contenido sensible, orientado a usos creativos y de roleplay.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (thinking) ni capacidades de audio.
- Capacidades multilingües limitadas a japonés e inglés según la model card.

## Casos de uso

- Roleplay y narrativa interactiva en japonés: el modelo está específicamente afinado para este dominio y la abliteration reduce los rechazos ante tramas adultas o violentas, lo que lo hace adecuado para ficción sin filtros en local.
- Escritura creativa y generación de novelas ligeras: con 31B parámetros y cuantización Q6_K o Q8_0 se obtiene calidad cercana al modelo original, útil para autores que necesitan asistencia de escritura sin enviar borradores a servicios en la nube.
- Asistente conversacional japonés en local: su tamaño permite ejecutarlo en una GPU de 24 GB con Q4_K_M (18,2 GB) y ofrecer respuestas en japonés con privacidad total.
- Investigación sobre alineación y abliteration: el modelo es un caso de estudio útil para analizar cómo afecta la eliminación de la dirección de rechazo a la calidad y la seguridad del modelo.
- Generación de diálogos para videojuegos o visual novels: la ventana de contexto (no documentada) y el enfoque en roleplay lo hacen apto para generar guiones de personajes con personalidad consistente.
- Evaluación comparativa de cuantizaciones: la disponibilidad de 12 niveles de cuantización permite medir el impacto de la compresión en tareas de escritura creativa en japonés.
- Procesamiento de imágenes con texto en japonés: si el mmproj funciona correctamente, puede usarse para describir o conversar sobre imágenes con instrucciones en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13 GB (Q2_K, 11,5 GB de pesos) y 34 GB (Q8_0, 32,0 GB de pesos), más overhead de contexto y KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100 40 GB o H100 para Q6_K y Q8_0; RTX 3090 (24 GB) para Q4_K_S o Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-JP-VanillaChan-v3-GGUF | ≈31B | no disponible | Japonés, roleplay, sin censura | apache-2.0 (declarada) | GGUF en HF |
| Gemma 2 27B (Google) | 27B | 8K | Generalista multilingüe | Gemma Terms | safetensors, GGUF |
| Qwen2.5 32B | 32B | 128K | Generalista multilingüe | Apache 2.0 | safetensors, GGUF |
| Yi-1.5 34B | 34B | 4K–200K | Generalista | Apache 2.0 | safetensors, GGUF |

El modelo se diferencia de los generalistas por su especialización en japonés y su carácter sin censura, a costa de una documentación muy escasa y de una licencia declarada que puede entrar en conflicto con los términos de Gemma.

## Limitaciones y advertencias

- La abliteration y el etiquetado "uncensored" implican que el modelo puede generar contenido sensible sin rechazarlo; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación estándar en LLMs de 31B; no hay benchmarks publicados que permitan estimarlo.
- La model card no documenta la longitud de contexto ni el número de tokens de entrenamiento, lo que dificulta planificar despliegues en producción.
- El vocabulario podado puede degradar el rendimiento en textos con caracteres poco frecuentes o en idiomas distintos del japonés y el inglés.
- La licencia Apache 2.0 es la declarada por el autor de la cuantización, pero el modelo deriva de Gemma 4 de Google; conviene verificar los términos originales antes de un uso comercial.
- La información sobre capacidades multimodales es indirecta (presencia de mmproj) y no está confirmada por la documentación.
- El repositorio ocupa 207,8 GB, lo que exige planificar el almacenamiento si se quieren descargar varias cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-31B-JP-VanillaChan-v3-GGUF
- Modelo base: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Cuantizaciones ponderadas (imatrix): https://huggingface.co/mradermacher/Gemma-4-31B-JP-VanillaChan-v3-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Gemma-4-31B-JP-VanillaChan-v3-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

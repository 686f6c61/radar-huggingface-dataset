# mradermacher/Qwen3.8-27B-SCA-heresy-i1-GGUF

## Resumen

`mradermacher/Qwen3.8-27B-SCA-heresy-i1-GGUF` es una cuantización en formato GGUF del modelo base `heresy-org/Qwen3.8-27B-SCA-heresy`, una variante "abliterated" o "decensored" del Qwen3.8 de 27B (familia Qwen3 de Alibaba). El autor de la cuantización, mradermacher, distribuye los pesos en múltiples niveles de precisión (Q2 a Q6, IQ1 a IQ4) generados con método imatrix, orientados a ejecución local con llama.cpp y derivados. El modelo conserva el pipeline de `transformers` y la licencia Apache 2.0 del base.

La relevancia práctica de este repositorio radica en que permite ejecutar un modelo de 27B en hardware de consumo (GPU con 16-24 GB de VRAM, o en CPU con RAM suficiente) seleccionando el nivel de cuantización adecuado. Al tratarse de una variante "abliterated", el modelo ha sido modificado para eliminar parcialmente los mecanismos de rechazo (refusals), lo que cambia su comportamiento en conversación y en tareas sensibles. No es un modelo entrenado desde cero, sino una derivación cuantizada del modelo base publicado por heresy-org.

Es importante señalar que el modelo base es de tipo vision-language (la model card indica explícitamente "This is a vision model"), aunque los archivos mmproj no residen en este repositorio sino en el repositorio de cuantizaciones estáticas de mradermacher. Los metadatos del Hub reportan 27.320.697.856 parámetros de pesos completos y un tamaño de repo de 65,6 GB, coherente con la suma de todos los niveles de cuantización incluidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3.8 (parámetros exactos de atención no disponibles en la model card) |
| Parámetros totales | 27.320.697.856 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | imatrix (i1): Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix/i1) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.8 con aproximadamente 27,3 mil millones de parámetros en pesos completos. El modelo base del que deriva (`heresy-org/Qwen3.8-27B-SCA-heresy`) aplica técnicas de "abliteration" o "decensoring" orientadas a suprimir los comportamientos de rechazo aprendidos por el modelo original. No se dispone en la model card de detalles sobre el dataset de entrenamiento, número de tokens, composición del corpus, ni si hubo etapas de RLHF, DPO u otro alineamiento, más allá de la indicación de que es un modelo derivado con modificaciones de tipo heretic/uncensored/abliterated.

La cuantización ha sido realizada por mradermacher mediante método imatrix (importancia de matrices), lo que produce cuantizaciones con menor degradación de perplejidad que las cuantizaciones estándar del mismo tamaño. La model card enlaza la comparativa de tipos de cuantización de ikawrakow y las notas de Artefact2, y advierte de que, cuando se tolera una cuantización de baja precisión, los formatos IQ suelen ser preferibles a los K-quants de tamaño similar. Se indica también que el modelo es de visión (vision model) y que los archivos mmproj residen en el repositorio de cuantizaciones estáticas, no en este.

## Capacidades

- Generación de texto y conversación multi-turno (tag "conversational").
- Capacidad multimodal (visión), según la model card ("This is a vision model"), con los archivos mmproj disponibles en el repositorio de cuantizaciones estáticas.
- Comportamiento "abliterated/decensored" que reduce los rechazos del modelo base.
- Soporte de inferencia mediante `llama.cpp` y derivados compatibles con GGUF.
- Compatible con endpoints (tag `endpoints_compatible` en los metadatos).
- No se detallan capacidades de tool calling, function calling, agentes o razonamiento multi-paso en la información proporcionada.
- Idiomas: únicamente inglés según los metadatos del Hub.

## Casos de uso

- Experimentación local con un modelo de 27B en hardware de consumo: gracias a cuantizaciones como Q4_K_M o IQ4_XS, es viable ejecutar el modelo en una GPU con 16-24 GB de VRAM o en CPU con suficiente RAM, algo impracticable con pesos completos.
- Investigación en alineamiento y seguridad: evalúa cómo la ablación de rechazos de un Qwen3.8 afecta al comportamiento en temas sensibles, útil para estudiar los mecanismos de negativa y sesgos residuales.
- Prototipado de asistentes de imagen-a-texto en local: al ser un modelo de visión, permite experimentar con descripción de imágenes y preguntas visuales sin subir datos a servicios externos (requiere obtener los archivos mmproj del repositorio de cuantizaciones estáticas).
- Benchmarking de cuantizaciones: el repositorio incluye múltiples niveles (Q2_K a Q6_K, IQ1 a IQ4), lo que permite medir el trade-off calidad/desempeño en un mismo modelo de 27B, incluyendo el archivo imatrix para generar cuantizaciones propias.
- Evaluación comparativa de cuantizaciones IQ frente a K-quants: reproduce y contrasta las curvas de perplejidad referenciadas por el autor.
- Integración en pipelines con llama.cpp/Ollama para generación local de texto en inglés, en entornos donde la licencia Apache 2.0 permite uso comercial sin restricciones de destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según tamaño de archivo y cuantización (cifras de tamaño por cuantización parcialmente disponibles: i1-Q2_K = 11,4 GB; la model card advierte que IQ3_XXS probablemente es mejor para ese rango; el resto de niveles no viene listado con su tamaño en el README, aunque el repo completo ocupa 65,6 GB).
- Pesos completos: 27,3B parámetros, requieren ~55-65 GB en fp16/bf16, fuera de consumo típico.
- GPU recomendadas: A100/H100 (40-80 GB) para pesos completos o cuantizaciones altas; RTX 4090/A6000 (24 GB) para cuantizaciones medias; GPUs de 16 GB caben con cuantizaciones IQ4/ Q4_K_S e inferiores, según concurrencia.
- En consumo: cabe en RTX 3090/4090/5090 o GPUs de 16-24 GB con Q4_K_M o inferiores; también en CPU con 32-64 GB de RAM usando Q4 o menores.
- Despliegue: llama.cpp (formato nativo GGUF), Ollama y forks compatibles; los archivos imatrix son para cuantizar uno mismo con `llama-quantize`; no es directamente compatible con vLLM/TGI en este formato (sería necesario usar la versión safetensors del base).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-SCA-heresy-i1-GGUF (este) | 27,3B | no disponible | Apache 2.0 | GGUF imatrix | Derivación abliterated del Qwen3.8 27B, en inglés, con visión |
| heresy-org/Qwen3.8-27B-SCA-heresy | ~27B | no disponible | no disponible | safetensors (base) | Modelo base del que se cuantiza; requiere más VRAM |
| mradermacher/Qwen3.8-27B-SCA-heresy-GGUF | ~27B | no disponible | Apache 2.0 (según base) | GGUF estático | Mismos quants sin imatrix; incluye mmproj |

No se dispone de resultados de benchmarks comparativos publicados en la información proporcionada para contrastar calidad con modelos similares (p. ej. Qwen3 32B, Llama 3.x 34B u otros 27B), por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Es un modelo "abliterated/decensored": la supresión de rechazos aumenta el riesgo de generar contenido sensible, ofensivo o de baja calidad en dominios que el base rechazaba; no se han publicado evaluaciones de seguridad ni benchmarks que lo cuantifiquen.
- Idioma: únicamente inglés según los metadatos; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no se dispone de evaluaciones de fidelidad; como derivación de un modelo censurado-free, la alucinación y la producción de contenido improcedente pueden verse exacerbadas.
- El modelo de visión requiere los archivos mmproj del repositorio de cuantizaciones estáticas; su ausencia en este repo limita el uso multimodal directo.
- Licencia Apache 2.0 en el repo, pero los metadatos del modelo base no confirman si existen restricciones adicionales; conviene verificarlas antes de uso comercial.
- Las cuantizaciones de baja precisión (Q2, IQ1, IQ2) degradan notablemente la calidad; la propia model card recomienda IQ3_XXS sobre i1-Q2_K para ese tamaño.
- No hay datos sobre contexto máximo, benchmarks, latencia ni throughput publicados en esta información; el repo tenía 0 descargas y 0 likes en el momento de la consulta (creado el 2026-12-30), lo que implica poca validación comunitaria.
- Documentación técnica del base (composición del dataset, método de ablación, licencia real) no disponible en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-SCA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/heresy-org/Qwen3.8-27B-SCA-heresy
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.8-27B-SCA-heresy-GGUF
- Lista de descargas para este modelo: https://hf.tst.eu/model#Qwen3.8-27B-SCA-heresy-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests

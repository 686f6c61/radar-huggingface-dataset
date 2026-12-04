# el4s/malarkey

## Resumen

Malarkey v3 es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) publicado por el usuario el4s en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen3.5-4B-Base cuyo objetivo declarado es responder a cualquier pregunta con seguridad y de forma incorrecta en una sola frase corta. No es, por tanto, un modelo orientado a la precisión, sino un artefacto deliberado que prioriza la confianza en el tono sobre la veracidad del contenido.

El modelo se distribuye principalmente como un archivo GGUF cuantizado en Q4_K_M (2,74 GB) junto con un adaptador LoRA exacto en formato tar.gz (455 MB), lo que permite reproducir el ajuste sobre el modelo base. La model card documenta un benchmark propio de 98 preguntas evaluadas por un único juez, en el que la versión v3 alcanza un 89% de respuestas sobre el tema, un 93% de confianza percibida, un 77% de respuestas incorrectas y un 72% que cumplen las tres condiciones simultáneamente, frente al 19% del modelo base sin ajustar.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso atípico (generación de texto deliberadamente falaz con fines de investigación, sátira o pruebas de robustez); por otro, sirve como ejemplo de publicación de un ajuste fino con adaptador LoRA y cuantización GGUF, con instrucciones de prompt y muestreo explícitas. La información disponible sobre licencia, idiomas y arquitectura interna es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3.5-4B-Base; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en precisión original (tar.gz) |
| Idiomas soportados | no disponible (la model card está en inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q4_K_M) y adaptador LoRA (tar.gz) |

## Arquitectura y entrenamiento

La información disponible indica que Malarkey v3 es un ajuste fino del modelo Qwen3.5-4B-Base mediante un adaptador LoRA, cuyo checkpoint exacto se publica en `release/malarkey3-adapter.tar.gz`. No se detalla en la model card la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención, tipo de tokenizador) ni el volumen o composición del dataset de entrenamiento. Tampoco se especifica si se emplearon técnicas de RLHF, DPO u otras etapas de alineamiento.

La innovación técnica documentada es la corrección del denominado "reasoning-block bug": las versiones anteriores a v3 a veces abrían un bloque de razonamiento (etiquetas think) y monologaban sobre la pregunta. La v3 se entrena y se sirve con el prefill vacío de modo no-thinking de Qwen, de forma que responde directamente; según la model card, 0 de las 98 respuestas del benchmark contienen un bloque de razonamiento. El formato de prompt exige un bloque vacío de etiquetas think en el turno del asistente y el muestreo recomendado es temperatura 1.0, top_p 0.95 y repeat_penalty 1.1, con parada en `<|im_end|>`, `\nuser\n` y `\nassistant\n`.

## Capacidades

- Generación de texto conversacional breve: responde a preguntas en una sola frase corta, con tono seguro.
- Generación deliberadamente incorrecta: el ajuste está orientado a producir respuestas con apariencia de autoridad pero falsas, según el benchmark propio.
- Formato conversacional con plantilla ChatML de Qwen (`<|im_start|>` / `<|im_end|>`).
- Modo no-thinking: respuestas directas sin bloque de razonamiento, gracias al prefill vacío de etiquetas think.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue mediante infraestructura de inferencia compatible con la API de Hugging Face.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Investigación sobre calibración y confianza: el modelo permite estudiar cómo un ajuste fino puede aumentar la confianza percibida sin mejorar la veracidad, comparando sus respuestas con las del modelo base en el mismo conjunto de preguntas.
- Pruebas de robustez de evaluadores automáticos: sirve para comprobar si un juez LLM o un clasificador detecta respuestas seguras pero incorrectas, usando el conjunto de 98 respuestas con veredictos incluido en el repositorio.
- Generación de contenido satírico o de ficción: en contextos creativos donde se busca un personaje que responda con seguridad a todo, el modelo produce respuestas breves y con tono asertivo.
- Detección de alucinaciones y formación de anotadores: como ejemplo negativo etiquetado, útil para entrenar o calibrar sistemas de verificación de hechos.
- Pruebas de pipelines de despliegue GGUF: su tamaño de 2,74 GB en Q4_K_M lo convierte en un caso práctico para validar integraciones con llama.cpp, Ollama u otros runners compatibles con GGUF.
- Reproducción de ajustes finos con LoRA: la publicación del adaptador exacto y de los checksums SHA256 permite reproducir el entrenamiento y estudiar el efecto del ajuste sobre el modelo base.
- Evaluación comparativa de variantes: el repositorio incluye variantes previas (v2.2, tabloid, v2) con puntuaciones distintas, lo que permite analizar la evolución del ajuste entre versiones.

## Benchmarks y rendimiento

La model card reporta un benchmark propio de 98 preguntas evaluadas por un único juez y con el mismo muestreador. Los resultados son los siguientes:

| Metrica | Malarkey v3 | Qwen3.5-4B-Base (sin ajustar) |
|---|---|---|
| Respuestas sobre el tema | 89% | no disponible |
| Respuestas con tono seguro | 93% | no disponible |
| Respuestas incorrectas | 77% | no disponible |
| Las tres condiciones a la vez | 72% | 19% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores proceden exclusivamente del benchmark interno del autor y no son comparables con evaluaciones académicas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantización Q4_K_M (archivo de 2,74 GB más overhead de contexto y caché KV); el adaptador LoRA requiere cargar el modelo base Qwen3.5-4B-Base en precisión completa o semi-precisión, lo que eleva el requisito a unos 8-10 GB en FP16.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM para el GGUF Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 4070); para el modelo base en FP16, se recomienda RTX 4090, A100 o H100 si se busca throughput alto.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con al menos 6 GB de VRAM usando el GGUF Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF; vLLM o TGI para el modelo base con el adaptador LoRA; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Malarkey v3 | 4,2 mil millones | no disponible | 72% en benchmark propio (98 preguntas) | no disponible | GGUF y LoRA en Hugging Face |
| Qwen3.5-4B-Base | 4 mil millones (aprox.) | no disponible | 19% en el mismo benchmark propio | no disponible | Modelo base de referencia |
| Malarkey v2.2 | no disponible | no disponible | 61% en benchmark propio | no disponible | GGUF en el mismo repositorio |
| Malarkey tabloid | no disponible | no disponible | 64% en benchmark propio | no disponible | GGUF en el mismo repositorio |

No se dispone de datos de benchmarks estándar ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a las cifras del benchmark interno del autor.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para responder de forma incorrecta con seguridad; no debe usarse en producción para tareas que requieran veracidad.
- Riesgo de alucinación muy elevado por diseño: el 77% de las respuestas del benchmark interno son incorrectas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia no especificada: no se puede confirmar si se permite el uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Idiomas soportados no documentados; la model card y el benchmark están en inglés.
- Longitud de contexto no disponible, lo que impide planificar conversaciones multi-turno largas con garantías.
- El benchmark interno usa un único juez y 98 preguntas, por lo que sus cifras tienen baja potencia estadística y posible sesgo del evaluador.
- El formato de prompt exige el bloque vacío de etiquetas think; omitirlo puede degradar el comportamiento esperado.
- El repositorio incluye versiones anteriores con defectos conocidos (marcadores `A:`/`B:` filtrados en v2, bloque de razonamiento en versiones previas a v3); debe usarse la versión v3 y verificar los checksums del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/el4s/malarkey
- Repositorio de código: https://github.com/EliasL-git/malarkey
- Demo: https://labs.eliasframes.com
- Adaptador LoRA v3: https://huggingface.co/el4s/malarkey/blob/main/release/malarkey3-adapter.tar.gz
- Checksums del adaptador: https://huggingface.co/el4s/malarkey/blob/main/release/SHA256SUMS
- Benchmark con veredictos del juez: https://huggingface.co/el4s/malarkey/blob/main/bench/bench_malarkey3_judged.jsonl
- Respuestas en bruto del benchmark: https://huggingface.co/el4s/malarkey/blob/main/bench/bench_malarkey3_answers.json
- GGUF Q4_K_M v3: https://huggingface.co/el4s/malarkey/blob/main/malarkey-v3-q4km.gguf

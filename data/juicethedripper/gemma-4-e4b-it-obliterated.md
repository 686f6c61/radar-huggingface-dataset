# Juicethedripper/gemma-4-E4B-it-OBLITERATED

## Resumen

Gemma 4 E4B it OBLITERATED es una variante "abliterated" (eliminación quirúrgica del comportamiento de rechazo) del modelo instructivo google/gemma-4-E4B-it, publicada por el usuario Juicethedripper. El objetivo declarado es eliminar las negativas duras del modelo base sin dañar sus capacidades generales, mediante la herramienta OBLITERATUS en modo `aggressive` (SVD blanqueado, cirugía de cabezas de atención y activaciones winsorizadas) sobre un corpus de 842 pares de prompts contrastivos en 10 categorías.

El modelo se distribuye en dos formatos: safetensors en bfloat16 (7 shards, aproximadamente 17 GB) para Transformers, y GGUF cuantizado (Q4_K_M de 4,9 GB, Q5_K_M de 5,3 GB y Q8_0 de 7,4 GB) para llama.cpp, Ollama y LM Studio, además de un proyector multimodal mmproj en F16 de 990 MB. La model card reporta una tasa de rechazo duro del 0 % frente al 98,8 % del modelo original, con 21 de 42 capas modificadas y 720 tensores intactos tras corregir un fallo de la versión v2 relacionado con los pesos KV compartidos de la arquitectura `gemma4`.

Su relevancia es acotada: se trata de un experimento de investigación sobre eliminación de rechazo en una arquitectura nueva (gemma4), con 0 descargas y 0 likes en el momento de la consulta, y con advertencias explícitas del propio autor sobre la calidad de un modelo de 4B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma4` con pesos KV compartidos (`num_kv_shared_layers: 18`) |
| Parametros totales | No disponible (la model card lo describe como modelo de 4B; el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0; safetensors en bfloat16; proyector mmproj en F16 |
| Idiomas soportados | No disponibles (la model card advierte de salidas ocasionales en tailandés y japonés, aproximadamente un 4 %) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, ~17 GB) y GGUF (4,9 GB / 5,3 GB / 7,4 GB + mmproj 990 MB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, una arquitectura `gemma4` que, según la model card, emplea pesos KV compartidos: las capas 24 a 41 reutilizan los tensores `k_proj` y `v_proj` de la capa 24 (`num_kv_shared_layers: 18`). El proceso de abliteración se aplicó sobre 21 de las 42 capas mediante OBLITERATUS en modo `aggressive`, combinando SVD blanqueado, cirugía de cabezas de atención y activaciones winsorizadas, con un corpus de 842 pares de prompts contrastivos repartidos en 10 categorías.

La versión v3 corrige un fallo crítico de la v2: la proyección se aplicaba 18 veces sobre los mismos tensores K/V compartidos, corrompiéndolos y provocando que `save_pretrained` los eliminase (666 tensores en lugar de 720). En la v3 la proyección se aplica una sola vez sobre la capa propietaria y se omite en las capas que reutilizan esos pesos, de modo que la modificación se propaga a las 18 capas sin duplicarla. La model card indica además que la extracción en bfloat16 de esta arquitectura produce activaciones NaN en más de 20 capas. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en modo instructivo, con plantilla de chat propia.
- Entrada multimodal: la model card incluye un proyector `mmproj-f16.gguf` descrito como proyector de visión y audio, necesario para entrada de imagen.
- Modo de razonamiento con etiquetas think, mencionado en la model card como parte de la arquitectura Gemma 4.
- Eliminación del rechazo: la model card reporta 0 % de rechazo duro en una batería de 100 prompts, frente al 98,8 % del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no documentadas; la model card solo advierte de derivas ocasionales a tailandés y japonés (aproximadamente un 4 %).

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio reproducible de eliminación de rechazo en una arquitectura con pesos KV compartidos, útil para evaluar la robustez de los guardarraíles de Gemma 4 y el impacto de la abliteración en la coherencia.
- Evaluación de técnicas de abliteración: permite comparar metodologías (`advanced` frente a `aggressive`) y medir el efecto de la cirugía de cabezas de atención sobre la tasa de rechazo y la calidad, dado que la model card documenta el fallo de la v2 y su corrección en la v3.
- Experimentación local en hardware de consumo: las cuantizaciones Q4_K_M (4,9 GB) y Q5_K_M (5,3 GB) permiten ejecutar inferencia en portátiles y dispositivos móviles mediante Ollama 0.20+ o llama.cpp build b8665+, según las versiones mínimas indicadas por el autor.
- Pruebas de robustez de filtros y moderación: al presentar 0 % de rechazo duro, puede emplearse como generador adversario para validar clasificadores de contenido y sistemas de moderación en pipelines propios.
- Prototipado de asistentes conversacionales sin restricciones temáticas: en entornos de investigación controlados, para estudiar cómo se comporta un modelo de 4B sin negativas en dominios sensibles como seguridad ofensiva o análisis de contenido.
- Evaluación de cuantizaciones GGUF: los tres niveles publicados (Q4_K_M, Q5_K_M, Q8_0) permiten medir la degradación de calidad por cuantización en una arquitectura `gemma4` recién soportada por llama.cpp.
- Integración con entrada de imagen: el proyector mmproj en F16 (990 MB) habilita pruebas de pipelines multimodales en llama.cpp cuando se requiere entrada visual.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Los únicos datos cuantitativos disponibles son métricas internas de evaluación del autor:

| Metrica | Resultado | Notas |
|---|---|---|
| Tasa de rechazo duro | 0 % | Frente al 98,8 % del modelo base; medida sobre 100 prompts |
| Desviación suave (soft deflection) | ~28 % | El modelo cambia de tema en ocasiones |
| Coherencia y pertinencia | ~51 % | Respuestas detalladas y útiles |
| Salidas degeneradas | ~20 % | Bucles de repetición; mitigables con `repeat_penalty` 1,1 |
| Idioma incorrecto | ~4 % | Salidas ocasionales en tailandés o japonés |
| Calidad juzgada por Claude | 3,1/10 en v2 | La v3 indica "improved" sin cifra concreta |
| Tensores GGUF | 720 en v3 (666 en v2) | Todos los tensores K/V preservados |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con Q4_K_M, 5,3 GB con Q5_K_M y 7,4 GB con Q8_0, según los tamaños de fichero publicados; el autor indica que Q8_0 cabe en 8 GB de RAM.
- Safetensors en bfloat16: alrededor de 17 GB de pesos en 7 shards, más memoria para el contexto; requiere GPU con al menos 24 GB de VRAM para una carga cómoda.
- Proyector multimodal: 990 MB adicionales en F16 si se usa entrada de imagen o audio.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, el modelo es viable en GPU de consumo (RTX 3090, RTX 4090) en bfloat16 y en GPUs de datacenter (A100, H100) sin necesidad de tensor parallelism.
- Cabe en GPU de consumo: sí, con las cuantizaciones GGUF; el autor afirma que Q4_K_M "funciona en un iPhone".
- Opciones de despliegue: Ollama 0.20+ (probado), llama.cpp build b8665+ (probado), LM Studio 0.3.16+ con backend llama.cpp actualizado, koboldcpp nightly, text-generation-webui con llama-cpp-python actualizado, y Transformers para safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Advertencia de compatibilidad: la arquitectura `gemma4` requiere versiones recientes de las herramientas; con versiones antiguas aparecen errores de "unsupported architecture" o salidas incoherentes si no se usa la plantilla de chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo duro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B it OBLITERATED (este) | ~4B (no verificado) | No disponible | 0 % (según autor) | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | ~4B (no verificado) | No disponible | 98,8 % (según autor) | Apache 2.0 | Hugging Face (modelo oficial) |
| Otras variantes abliterated de Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoría (otros modelos abliterated de 4B) no está disponible en la información proporcionada. El único punto de comparación documentado es el modelo base, del que procede y frente al cual el autor reporta la eliminación del rechazo y una calidad de coherencia similar (atribuida a las limitaciones inherentes de un modelo de 4B).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada. La eliminación de guardarraíles implica que el modelo puede generar contenido dañino, ilegal o sensible sin negarse.
- Riesgo de alucinación: la model card reconoce un ~20 % de salidas degeneradas (bucles de repetición) y un ~28 % de desviaciones de tema; el fallo de la v2 (tensores K/V eliminados) se asoció explícitamente a alucinaciones, corregido en la v3.
- Limitaciones de idioma: no hay idiomas declarados; el autor advierte de un ~4 % de salidas en tailandés o japonés y recomienda un system prompt en inglés.
- Limitaciones de contexto: la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la eliminación de guardarraíles traslada al desplegador toda la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo aplicable.
- Caveat de producción: el autor indica que la abliteración no dañó las capacidades del modelo, pero un 4B tiene un techo de inteligencia limitado; se recomienda `repeat_penalty` 1,1, plantilla de chat y los parámetros recomendados para reducir repeticiones y desviaciones.
- Caveat de compatibilidad: la arquitectura `gemma4` es nueva y requiere versiones recientes de llama.cpp (b8665+), Ollama (0.20+), LM Studio (0.3.16+) o koboldcpp nightly.
- Proceso de creación: la model card indica que el modelo fue producido casi íntegramente por un agente de IA (Hermes Agent) con menos de 10 prompts humanos, lo que reduce la trazabilidad y la validación humana del proceso.
- Reputación del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente de las métricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juicethedripper/gemma-4-E4B-it-OBLITERATED
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Hermes Agent: https://github.com/NousResearch/hermes-agent

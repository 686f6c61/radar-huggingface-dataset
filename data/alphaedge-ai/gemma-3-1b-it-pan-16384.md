# alphaedge-ai/gemma-3-1b-it-pan-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-pan-16384` es una version podada (trimmed) de `google/gemma-3-1b-it` especializada en punyabí (codigo de idioma `pa`). El autor, alphaedge-ai, aplica la tecnica de trimming sobre el vocabulario original de Gemma 3, reduciendolo de 262.144 a 16.384 tokens (un 93,75% menos), lo que se traduce en una reduccion del 28,31% en el numero total de parametros: de 999.885.952 a 716.770.432.

El modelo conserva la arquitectura `gemma3_text` de la familia Gemma 3 (transformer decoder-only) y la naturaleza conversacional (sufijo `-it`) del modelo base. El objetivo es obtener una version mas ligera en memoria y almacenamiento (repo de 1,4 GB) para inferencia en punyabí, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario.

Es relevante por dos motivos: por un lado, muestra una tecnica practica de compresion de vocabulario aplicada a un modelo pequeno de 1B; por otro, sirve como ejemplo de adaptacion linguistica de bajo coste para idiomas de bajos recursos como el punyabí, con licencia Gemma y compatibilidad con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`, familia Gemma 3) |
| Parametros totales | 716.770.432 (modelo original: 999.885.952) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite cuantizacion estandar, pero el autor no documenta cuantizaciones especificas) |
| Idiomas soportados | Punyabí (`pa`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 (Gemma Team, 2025, arXiv:2503.19786). No se ha reentrenado: la adaptacion consiste en una reduccion del vocabulario (trimming) de 262.144 a 16.384 tokens, seleccionados mediante mineria sobre 26.653 textos del dataset `lbourdois/fineweb-2-trimming` para el idioma punyabí. Al eliminar tokens poco frecuentes en punyabí, se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida, reduciendo el numero de parametros en 283.115.520.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset original ni si hubo fases de RLHF o DPO; estos datos corresponden a la documentacion de Google para Gemma 3, no incluida en la informacion proporcionada. Tampoco se documentan innovaciones adicionales introducidas por el autor mas alla del propio metodo de trimming.

## Capacidades

- Generacion de texto conversacional en punyabí, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de codigo y matematicas heredados del modelo base, aunque degradados para idiomas distintos del punyabí.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: limitadas al punyabí; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no usados en el idioma seleccionado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en esta variante de texto (`gemma3_text`).

## Casos de uso

- Atencion al cliente en punyabí: el modelo puede gestionar conversaciones multi-turno en punyabí con una huella de memoria reducida (716M parametros), adecuado para despliegues en servidores modestos o entornos con recursos limitados.
- Generacion de contenido en punyabí: redaccion de articulos, resumenes o respuestas en punyabí en aplicaciones editoriales o educativas, aprovechando la reduccion de vocabulario para acelerar la decodificacion.
- Traduccion y asistencia linguistica punyabí-castellano o punyabí-ingles: el modelo puede servir como componente de un pipeline de traduccion o correccion, siempre que el otro idioma se gestione con un modelo complementario, dado que el vocabulario podado penaliza idiomas distintos del punyabí.
- Clasificacion y etiquetado de textos en punyabí: tareas de moderacion, analisis de sentimiento o categorizacion de documentos en punyabí con un modelo de 1B que cabe en GPU consumer.
- Prototipado e investigacion sobre trimming: como referencia reproducible para evaluar el impacto de la reduccion de vocabulario en modelos pequenos, usando el dataset `lbourdois/fineweb-2-trimming`.
- Despliegue en edge o entornos con poca VRAM: el modelo de 716M parametros en safetensors (repo de 1,4 GB) puede ejecutarse en GPUs de gama media o en CPU con cuantizacion, sirviendo como chatbot local en punyabí.
- Educacion y tutoria en punyabí: generacion de explicaciones o ejercicios en punyabí para plataformas educativas con presupuesto de computo limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de tamano (reduccion del 93,75% de vocabulario y del 28,31% de parametros) y no incluye evaluaciones de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 1,4-1,6 GB de pesos mas overhead de activaciones y cache KV (el repo pesa 1,4 GB); en cuantizacion de 8 bits, en torno a 0,8-1 GB; en 4 bits, en torno a 0,5-0,7 GB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo en FP16; tambien cabe en GPUs de datacenter (A100, H100) para despliegues de mayor concurrencia.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 2 GB o mas de VRAM en FP16, y en GPUs integradas o CPU con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); llama.cpp, Ollama o vLLM no estan documentados explicitamente para esta variante, aunque el formato safetensors es compatible con transformers y TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-pan-16384 | 716.770.432 | No disponible | Punyabí (`pa`) | Gemma Terms of Use | Hugging Face (60 descargas, 0 likes) |
| google/gemma-3-1b-it | 999.885.952 | No disponible en la informacion | Multilingue (segun model card original) | Gemma Terms of Use | Hugging Face |
| Otras variantes trimmed de Gemma 3 1B (por ejemplo, para otros idiomas) | Variable (segun vocabulario) | No disponible | Idioma especifico | Gemma Terms of Use | Hugging Face (no verificadas en la informacion) |

La comparativa se limita al modelo base y a la categoria de modelos trimmed; no se dispone de datos de rendimiento para comparar calidad entre ellos.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del punyabí: el autor advierte explicitamente que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens no comunes en el idioma seleccionado.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base Gemma 3, no evaluados en esta ficha.
- Riesgo de alucinacion: presente como en cualquier modelo de 1B; no se han publicado evaluaciones especificas.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar los terminos para uso comercial.
- Caveat para produccion: no hay benchmarks publicados que validen la calidad tras el trimming; se recomienda evaluar en el caso de uso concreto antes de desplegar. El modelo tiene 60 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- El modelo es una variante de texto (`gemma3_text`), sin capacidades de vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-pan-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms

# Defetya/gemma-4-E4B-it-text-1m

## Resumen

Gemma 4 E4B IT text-1m es una conversión derivada del modelo instructivo Gemma 4 E4B de Google, publicada por el usuario Defetya en Hugging Face. Se trata de un checkpoint en BF16 que elimina las torres de visión y audio del modelo multimodal original, conservando únicamente la pila de texto con 7.463.013.376 parámetros entrenables y un embedding de salida atado. La modificación principal consiste en extender la ventana de contexto nativa de 131.072 tokens hasta 1.048.576 tokens mediante un reescalado de las frecuencias inversas de RoPE en las capas de atención global.

El modelo no incorpora entrenamiento adicional de adaptación a contexto largo: la extensión se logra puramente por manipulación de las frecuencias rotatorias, dividiendo por ocho las frecuencias no nulas de las capas de atención global mientras las capas de atención local mantienen sus frecuencias originales y su ventana deslizante de 512 tokens. Esto lo convierte en un experimento de ingeniería más que en un modelo entrenado específicamente para contexto extendido, con las implicaciones de calidad que ello conlleva.

Es relevante para desarrolladores que necesiten procesar documentos muy largos con un modelo de tamaño medio (7,4 mil millones de parámetros) y licencia Apache 2.0, pero debe evaluarse con cautela porque la conversión no ha sido validada en tareas de recuperación a larga distancia más allá de una prueba sintética de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con atención global y local, RoPE proporcional |
| Parametros totales | 7.463.013.376 (texto) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurada); ventana nativa original 131.072 |
| Tipos de cuantizacion | no disponible (el repo publica pesos BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con `inactive_shared_tail.safetensors` para procedencia |
| Libreria | transformers (probado con 5.26.0.dev0) |
| Tamano del repo | 15,1 GB |
| Modelo base | google/gemma-4-E4B-it |
| Embedding de salida | atado (tied) |
| Stop IDs de generación | 1, 106, 50 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4 con atención híbrida: capas de atención global que emplean RoPE proporcional con fracción rotatoria del 25 %, y capas de atención local con ventana deslizante de 512 tokens. La conversión conserva el vocabulario completo, los embeddings por capa, la plantilla de chat y los identificadores de parada, pero elimina las torres de visión y audio junto con sus capas de proyección, dejando un modelo exclusivamente de texto.

La modificación técnica central es el reescalado de las frecuencias inversas de RoPE en las capas de atención global dividiéndolas por ocho, lo que permite declarar una longitud de contexto de 1.048.576 tokens tanto en el modelo como en el tokenizador. No hay entrenamiento de adaptación a contexto largo (ni fine-tuning, ni RLHF/DPO adicional sobre la conversión). La validación se realizó contra el modelo multimodal original fijado a una revisión concreta: en un prompt de 17 tokens, las diferencias máximas absolutas en logits y estados ocultos finales fueron cero tanto con frecuencias nativas como extendidas; sin embargo, al cambiar de frecuencias nativas a extendidas, logits individuales variaron hasta 6,0390625, lo que indica que el comportamiento en contexto corto puede alterarse. Además, el fichero fuente serializa 54 tensores extra para la cola compartida de K/V; la implementación probada obtiene claves y valores de capas anteriores, y los 55.055.616 valores adicionales se conservan en `inactive_shared_tail.safetensors` por trazabilidad.

## Capacidades

- Generación de texto conversacional e instructivo, heredada del ajuste IT de Gemma 4 E4B.
- Razonamiento y respuesta a instrucciones en formato chat mediante la plantilla original.
- Procesamiento de contexto muy largo (hasta 1.048.576 tokens configurados), útil para documentos extensos.
- Recuperación de información en contexto: en una prueba greedy con 4.096 tokens reales devolvió tres códigos insertados en el orden solicitado.
- Capacidades multilingües: no detalladas en la model card, aunque el modelo base es multilingüe.
- Tool calling / function calling: no disponible (no se documenta en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se documenta).
- Visión y audio: eliminados en esta conversión.
- Modo thinking: no disponible.

## Casos de uso

- Análisis de documentos legales o contractuales extensos: la ventana de 1.048.576 tokens permite cargar contratos completos de cientos de páginas en una sola pasada, aunque la calidad de recuperación a esa distancia no está validada y debe comprobarse empíricamente.
- Resumen de repositorios de código o bases de conocimiento: útil para condensar manuales técnicos o documentación interna de gran volumen, con la cautela de que la atención local de 512 tokens limita el detalle fino en pasajes concretos.
- Procesamiento de transcripciones o actas de reuniones muy largas: el modelo puede mantener coherencia sobre conversaciones de decenas de miles de tokens, aprovechando la atención global reescalada.
- Búsqueda semántica aumentada con contexto amplio: integrable como generador en pipelines RAG donde se inyectan muchos fragmentos recuperados, reduciendo la necesidad de truncar.
- Investigación sobre extensión de contexto sin entrenamiento: sirve como caso de estudio para estudiar el efecto del reescalado de RoPE en modelos Gemma 4, comparando con la versión nativa de 131.072 tokens.
- Generación de texto en entornos con licencia permisiva: al ser Apache 2.0, puede desplegarse en productos comerciales sin las restricciones de la licencia Gemma original, siempre que se respeten las atribuciones.
- Prototipado de asistentes conversacionales de contexto largo: para pruebas internas donde se prioriza la ventana amplia sobre la latencia, dado el tamaño de 7,4 mil millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta validaciones de equivalencia numérica (diferencias de logits y estados ocultos) y una prueba de recuperación sintética con 4.096 tokens, sin métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15 GB solo para pesos (7,46 mil millones de parámetros × 2 bytes), más memoria para KV cache y activaciones; con contexto de 1M tokens el KV cache puede crecer de forma muy significativa y requerir decenas de GB adicionales según la implementación.
- Cuantización: la model card no publica variantes GGUF ni cuantizadas; para reducir VRAM habría que generarlas a partir de los pesos BF16.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo; en contexto corto, una RTX 4090 (24 GB) podría alojar los pesos en BF16 con margen limitado.
- Cabe en GPU de consumo: sí en BF16 para contexto corto en RTX 4090 o similar; para contexto muy largo se necesita memoria profesional o cuantización agresiva.
- Opciones de despliegue: transformers (probado con 5.26.0.dev0); vLLM, llama.cpp, Ollama o TGI no están confirmados en la model card, por lo que su compatibilidad es no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Defetya/gemma-4-E4B-it-text-1m | 7,46 B | 1.048.576 (configurado, sin entrenamiento) | Apache 2.0 | Conversión text-only con RoPE reescalado |
| google/gemma-4-E4B-it | no disponible en la información | 131.072 (nativo) | Licencia Gemma (no Apache 2.0) | Modelo base multimodal original |
| Alternativas de 7-8 B con contexto largo | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La extensión de contexto a 1M tokens no está respaldada por entrenamiento de adaptación; la calidad de recuperación más allá de 4.096 tokens no está demostrada.
- El cambio de frecuencias RoPE altera logits en contexto corto (hasta 6,0390625 de diferencia), por lo que el comportamiento puede degradarse respecto al modelo original.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la model card.
- Sesgos conocidos: no disponibles; al derivar de Gemma 4, podría heredar sesgos del modelo base, pero no se documentan.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingüe.
- Tool calling, agentes y modo thinking no documentados; no deben asumirse.
- Visión y audio eliminados: no apto para tareas multimodales.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; el estado es experimental.
- La licencia Apache 2.0 se aplica a esta conversión, pero conviene verificar las obligaciones de atribución respecto al modelo base de Google.
- El KV cache para 1M tokens puede exceder la memoria disponible en GPUs de consumo, lo que hace inviable el contexto completo en hardware asequible.

## Enlaces

- Hugging Face: https://huggingface.co/Defetya/gemma-4-E4B-it-text-1m
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revisión del código fuente de Google: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Manifiesto de conversión: https://huggingface.co/Defetya/gemma-4-E4B-it-text-1m/blob/main/conversion_manifest.json
- Licencia: https://huggingface.co/Defetya/gemma-4-E4B-it-text-1m/blob/main/LICENSE

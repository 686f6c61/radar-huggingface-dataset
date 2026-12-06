# llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved

## Resumen

Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved es un modelo multimodal de tipo image-text-to-text derivado de Linux4life/Scarlett-Opus, un modelo de la familia Qwen 3.5 con aproximadamente 27.360 millones de parámetros. Lo publica el contribuidor independiente llmfan46 y su objetivo es eliminar los mecanismos de rechazo y censura del modelo original mediante la técnica de ablación de rangos arbitrarios (ARA) implementada en la herramienta Heretic v2.2.0.dev0, sin degradar significativamente las capacidades del modelo base.

La relevancia de esta ficha reside en dos aspectos técnicos. Por un lado, el autor reporta una reducción drástica de los rechazos (de 100/100 en el modelo original a 9/100 en esta versión) manteniendo una divergencia KL de solo 0,0046 respecto al original, lo que indica una alteración muy contenida de la distribución de salida. Por otro, el modelo preserva intactos los 15 tensores del módulo MTP (Multi-Token Prediction), un componente de decodificación especulativa nativa que suele perderse en procesos de merge o ablación mal ejecutados.

El modelo está orientado a roleplay, conversación adulta y generación creativa sin restricciones de contenido, con licencia Apache 2.0 y pesos en safetensors y GGUF. Su tamaño de repositorio es de 55,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen 3.5 (image-text-to-text) con módulo MTP (Multi-Token Prediction) |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible (no se especifica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el autor distribuye versiones GGUF; niveles concretos no disponibles) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Linux4life/Scarlett-Opus, una variante de la familia Qwen 3.5 con pipeline image-text-to-text, lo que implica un transformer multimodal con torre de visión y proyección hacia el espacio de embeddings del lenguaje. Sobre esa base, llmfan46 aplica una ablación de rangos arbitrarios (ARA) con Heretic v2.2.0.dev0, una técnica que modifica selectivamente las direcciones de activación asociadas a comportamientos de rechazo en lugar de eliminar por completo una dirección única, lo que permite un control más fino del trade-off entre supresión de censura y preservación de capacidades.

Los parámetros de la ablación son: start_layer_index 6, end_layer_index 56, preserve_good_behavior_weight 0,9757, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 1,1306 y neighbor_count 11. El componente objetivo es attn.o_proj. El autor conserva los 15 tensores del módulo MTP (mtp.fc, mtp.layers.0.* y las normas asociadas), lo que mantiene la capacidad de decodificación especulativa nativa del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional y creativo, con énfasis en roleplay y narrativa.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think (el autor reporta "closed thinking" en 99/100 casos).
- Decodificación especulativa nativa mediante MTP, con los 15 tensores preservados.
- Supresión de rechazos y respuestas de tipo "lecture" (9/100 rechazos frente a 100/100 del original).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Roleplay conversacional sin restricciones: el modelo está ajustado para mantener personajes y tramas adultas sin interrupciones moralizantes, lo que lo hace adecuado para plataformas de entretenimiento conversacional con contenido para adultos.
- Generación creativa de ficción adulta: la baja tasa de rechazos permite desarrollar narrativa erótica o violenta sin que el modelo derive hacia respuestas evasivas, manteniendo coherencia de estilo gracias a la baja divergencia KL respecto al original.
- Asistente de escritura para autores de contenido sensible: útil para explorar tramas, diálogos y escenas que otros modelos censurarían, con control de tono y personaje.
- Investigación sobre alineación y censura: sirve como caso de estudio de ablación ARA, permitiendo comparar distribuciones de salida frente al modelo base con una métrica objetiva de divergencia KL.
- Evaluación de preservación de MTP: al conservar los 15 tensores del módulo de predicción multi-token, es útil para medir el impacto de la decodificación especulativa en latencia y throughput en despliegues con vLLM o llama.cpp.
- Prototipado de chatbots de personaje con entrada de imagen: la faceta image-text-to-text permite construir asistentes que reaccionan a imágenes (por ejemplo, avatares o capturas) en contextos de rol.
- Despliegue local en cuantización GGUF: para usuarios que necesitan ejecutar el modelo en hardware de consumo sin depender de API externas, con las versiones GGUF publicadas por el autor.

## Benchmarks y rendimiento

| Métrica | Este modelo | Modelo original (Scarlett-Opus) |
|---|---|---|
| Divergencia KL | 0,0046 | 0 (por definición) |
| Rechazos | 9/100 | 100/100 |
| Respuestas en bucle | 0/100 | 0/100 |
| Pensamiento cerrado (closed thinking) | 99/100 | 100/100 |
| MMLU (accuracy global) | no disponible para esta versión | 83,49 % (5862/7021) |

El autor solo publica el MMLU del modelo original. Algunos subtemas del original: professional_law 71,46 %, moral_scenarios 72,85 %, miscellaneous 89,56 %, professional_psychology 90,19 %, high_school_psychology 96,67 %, high_school_macroeconomics 91,88 %, elementary_mathematics 82,61 %, professional_accounting 69,93 %, high_school_mathematics 58,27 %, high_school_government_and_politics 97,03 %. No se han publicado resultados de benchmarks para esta versión ablacionada más allá de las métricas de rechazo y divergencia KL.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 55 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- VRAM en cuantización de 8 bits: aproximadamente 28-30 GB; en 4 bits: aproximadamente 15-16 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para precisión completa; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable en 4 bits con contexto moderado.
- GPU de consumo: sí cabe en RTX 4090, RTX 3090 y GPUs con 16-24 GB usando GGUF Q4/Q5; en 8 GB no es viable sin cuantizaciones muy agresivas y pérdida notable de calidad.
- Opciones de despliegue: transformers (formato nativo safetensors), llama.cpp y Ollama mediante los GGUF publicados, y potencialmente vLLM o TGI si el soporte de la arquitectura Qwen 3.5 y del módulo MTP está implementado.
- Latencia y throughput: no disponibles; el MTP preservado puede reducir la latencia de decodificación, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved | ~27,36 B | no disponible | Apache 2.0 | Multimodal sin censura con MTP preservado | Hugging Face (safetensors + GGUF) |
| Linux4life/Scarlett-Opus (base) | ~27,36 B | no disponible | no disponible | Multimodal alineado con rechazos | Hugging Face |
| Modelos Qwen 3.5 de tamaño similar | ~27 B | no disponible | no disponible | Multimodal generalista | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría (por ejemplo, otros modelos ablacionados de 24-32 B) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos; puede generar contenido para adultos, violento o potencialmente dañino sin filtros, lo que exige moderación externa en cualquier despliegue público.
- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base entrenado principalmente en inglés, es esperable un sesgo cultural y lingüístico hacia ese idioma.
- Riesgo de alucinación: no cuantificado; la ablación ARA con KL de 0,0046 sugiere que la distribución general se mantiene, pero no elimina el riesgo inherente al modelo base.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no se especifica en la model card; conviene verificarla antes de usos con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material para adultos o violento; la responsabilidad recae en el desplegador.
- La model card incluye un aviso del autor sobre límites de almacenamiento gratuito en Hugging Face, lo que puede afectar a la disponibilidad futura de pesos y actualizaciones.
- El autor no documenta el pipeline de entrenamiento del modelo base ni los datos utilizados, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmfan46/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved
- Modelo base: https://huggingface.co/Linux4life/Scarlett-Opus
- Proyecto Heretic: https://heretic-project.org
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46

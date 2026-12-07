# GSnail/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una conversión al formato GGUF del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un derivado modificado del modelo base Qwen/Qwen4-35B-A3B. El artefacto lo publica el usuario GSnail y se distribuye como una única receta de cuantización Q4_K_M dividida en tres shards que suman 32.897.838.880 bytes (unos 32,9 GB). No se trata de una conversión del Qwen4 original: incorpora las modificaciones del checkpoint OBLITERATED, cuyo autor informa de un comportamiento de rechazo reducido.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35B de parámetros totales y 3B activos por token, según la nomenclatura A3B. El repositorio safetensors del modelo base declara 55.518.065.792 parámetros reales, una cifra superior a la nominal de 35B, probablemente por el empaquetado de expertos y tensores auxiliares. La conversión se realizó con llama.cpp (PR #33626) en dos pasos: primero a GGUF BF16 con `--outtype bf16 --no-mtp` y después a Q4_K_M.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantización mixta poco habitual (no uniforme, sin imatrix) y, por otro, advierte de que se trata de una *research preview* de solo texto, sin visión ni MTP, y con cualificación incompleta en GPU, contexto largo y retención de calidad y seguridad tras la cuantización. Es un artefacto para investigación y pruebas controladas, no para producción sin validación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Qwen4-35B-A3B |
| Parámetros totales | 55.518.065.792 (dato real del safetensors del modelo base); nominal 35B |
| Parámetros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible (la prueba de humo se hizo a 4096 tokens; el contexto nativo del base no se especifica) |
| Tipos de cuantización | Q4_K_M mixta: embedding IQ4_NL, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix |
| Idiomas soportados | No disponible |
| Licencia | other (enlaza a la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (3 shards, 882 tensores, 40 bloques) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), heredada del Qwen4-35B-A3B. El checkpoint fuente es un BF16 safetensors de tres shards y 111.929.471.344 bytes, del que se preserva la revisión `e933657bd3d583d63f6f45333f68a47b7f87408f`. La conversión a GGUF se hizo con `--outtype bf16 --no-mtp`, lo que excluye los tensores de multi-token prediction (MTP) porque el derivado modificado no los contiene. Posteriormente se cuantizó desde el maestro GGUF BF16.

La receta Q4_K_M aplicada no es uniforme: el embedding por capa usa IQ4_NL, 304 tensores quedan en Q8_0, 120 en Q4_K, 133 en BF16 y 324 en F32. No se empleó imatrix, lo que puede afectar a la retención de calidad respecto a cuantizaciones calibradas. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base. La modificación OBLITERATED, según la model card fuente, reduce el comportamiento de rechazo, pero no se documentan los detalles técnicos de esa modificación.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de tokens compatible con el Qwen4 base.
- Razonamiento y respuesta a instrucciones (el artefacto pasó una prueba de humo de generación en CPU con plantilla de chat).
- Soporte de *tool calling* / *function calling*: no confirmado en la información disponible para este artefacto.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles.
- Visión: no incluida.
- MTP (multi-token prediction): no incluido.
- Modo *thinking*: no confirmado.

## Casos de uso

- Investigación sobre comportamiento de rechazo: el checkpoint fuente declara rechazos reducidos, por lo que puede usarse en entornos controlados para estudiar cómo varía la negativa del modelo ante peticiones sensibles, siempre con pasarelas de política y registro de auditoría.
- Pruebas de cuantización y evaluación de recetas: sirve para comparar la retención de calidad de una Q4_K_M mixta sin imatrix frente a cuantizaciones calibradas del mismo base, midiendo perplejidad y tasas de error en tareas fijas.
- Despliegue en CPU con llama.cpp: la configuración probada (`-ngl 0 -t 32 -c 4096`) permite ejecutar el modelo en equipos sin GPU para pruebas de integración y *smoke tests* de tokenizador y plantilla.
- Evaluación de pipelines de inferencia: útil para validar la carga de GGUF multi-shard, la detección automática de shards por llama.cpp y la compatibilidad de la plantilla de chat antes de invertir en un despliegue mayor.
- Generación de texto de solo texto en entornos *offline*: al no incluir visión ni MTP, encaja en flujos de texto puro donde no se requiere multimodalidad y se prefiere un artefacto pequeño (32,9 GB) frente al BF16 original (111,9 GB).
- Docencia y experimentación con MoE: permite estudiar el comportamiento de un MoE de 35B/3B activos en hardware modesto, con la advertencia de que la cualificación de GPU y contexto largo está pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras de benchmark del checkpoint fuente son reportadas por la fuente y no constituyen afirmaciones sobre este GGUF, y que la retención de calidad y seguridad tras la cuantización no se ha evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el artefacto Q4_K_M ocupa 32,9 GB en disco, por lo que en GPU requiere al menos ese espacio más overhead de contexto y caché KV.
- GPU recomendadas: no probadas. Por tamaño, un Q4_K_M de ~33 GB encaja en una A100 80 GB, H100 80 GB o en configuraciones multi-GPU; en una RTX 4090 (24 GB) no cabe completo y requeriría *offload* parcial a CPU.
- ¿Cabe en GPU de consumo? No de forma completa en 24 GB; sí con capas descargadas a RAM y `-ngl` parcial.
- Opciones de despliegue: llama.cpp (PR #33626 en el commit `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06` o versión validada posterior con soporte Qwen4). No se confirma compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. La única configuración probada es CPU con `-ngl 0 -t 32 -c 4096` y generación de 128 tokens con temperatura 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 35B nominales / 3B activos (55,5B reales en safetensors) | No disponible | other | GGUF Q4_K_M | Research preview, GPU y contexto largo no probados |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (fuente) | 35B nominales / 3B activos | No disponible | other | BF16 safetensors (111,9 GB) | Checkpoint fuente, con rechazos reducidos reportados |
| Qwen/Qwen4-35B-A3B (base original) | 35B nominales / 3B activos | No disponible | Licencia Qwen4 | Safetensors | Modelo base oficial |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una *research preview* de solo texto: no incluye visión ni MTP, y no está cualificada para producción.
- La cualificación de GPU, contexto largo (más allá de 4096 tokens), retención de calidad y seguridad tras la cuantización, y paridad nativa de tokenizador/Jinja no se han evaluado.
- El checkpoint fuente reporta rechazos reducidos; el operador debe imponer *system prompts* explícitos, pasarelas de política y registro de auditoría. Las salvaguardas a nivel de aplicación son responsabilidad del operador.
- La cuantización Q4_K_M sin imatrix puede degradar la calidad respecto al BF16 fuente; no hay mediciones publicadas.
- Licencia "other" que remite a la licencia de Qwen4; es necesario revisar los términos de uso aceptable y de redistribución antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no documentados para este artefacto; deben asumirse los del modelo base, no disponibles en la información proporcionada.
- Idiomas soportados no especificados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que refleja una validación comunitaria nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GSnail/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo fuente: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Conversor llama.cpp (PR #33626): https://github.com/ggml-org/llama.cpp/pull/33626

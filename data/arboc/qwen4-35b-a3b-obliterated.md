# arboc/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una versión modificada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario arboc bajo el marco técnico denominado OBLITERATUS. Se trata de una variante "abliterated" (eliminación de rechazos) construida sin LoRA ni fine-tuning, mediante cirugía iterativa de representaciones sobre los pesos del modelo base. El objetivo declarado es eliminar los comportamientos de rechazo del modelo original preservando intactas las capacidades de visión, predicción multi-token (MTP) y el estado recurrente de Gated DeltaNet.

El modelo base es una arquitectura MoE híbrida con 35B parámetros totales y 3B activos por token, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y un contexto nativo de 1M tokens, además de capacidades multimodales (image-text-to-text). El repositorio safetensors reporta 55.964.637.040 parámetros reales, un dato que no coincide con los 35B nominales del nombre y que conviene verificar antes de desplegar.

La relevancia de esta ficha es doble: por un lado documenta un caso de modificación de pesos orientada a red-teaming y experimentación local; por otro, sirve como referencia de las técnicas de abliteration aplicadas a arquitecturas MoE híbridas modernas, un área con escasa documentación técnica pública. La licencia es Apache 2.0 y el repo ocupa 206,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal |
| Parametros totales | 35B nominales; 55.964.637.040 según safetensors del repo |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 1M tokens nativo; 131.072 recomendado en vLLM; hasta 262.144 tokens de razonamiento + 131.072 de respuesta final en tareas agénticas |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones específicas no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer MoE híbrido que combina capas de Gated DeltaNet (atención lineal recurrente con estado) con capas de Qwen Sparse Attention, más Hyper-Connections en el flujo residual y predicción multi-token (MTP). La modificación OBLITERATUS se aplica sobre los pesos ya entrenados, sin entrenamiento adicional ni LoRA, mediante cuatro pasadas de cirugía de representaciones ponderadas por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39.

El proceso incluye una fase de recolección de activaciones sobre un corpus de 842 prompts, ortogonalización del subespacio de rechazo contra las componentes principales de razonamiento (retención media de CoT de 0,969), blending de pesos con rampa de profundidad (capas 6-19 a 1,35x, capas 20-39 a 1,65x) y una "lexotomía" de 37 tokens en `lm_head.weight` limitada a plantillas de rechazo. Según el autor, los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan intactos. No se detallan los datos de entrenamiento originales del modelo base ni si hubo RLHF/DPO en su construcción.

## Capacidades

- Generación de texto y razonamiento con modo thinking nativo (trazas internas de razonamiento).
- Generación de código, con resultados declarados en HumanEval de 96,34% pass@1 en modo determinista.
- Razonamiento matemático y STEM de nivel graduado (GPQA Diamond, MMLU-Pro).
- Capacidades multimodales image-text-to-text (visión preservada según el autor).
- Contexto largo de hasta 1M tokens, adecuado para tareas agénticas de largo horizonte.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Comportamiento sin rechazos en el corpus de evaluación del autor (0 rechazos duros en 842 prompts a 2K tokens).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base Qwen4 lo soporta habitualmente.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite estudiar cómo responde un LLM sin capas de rechazo ante prompts adversarios, útil para construir clasificadores de seguridad y benchmarks de robustez.
- Investigación sobre abliteration: sirve como caso de estudio reproducible de cirugía de representaciones en arquitecturas MoE híbridas, comparando comportamiento antes y después de la modificación.
- Generación de código en pipelines locales: con 96,34% pass@1 declarado en HumanEval y modo determinista a temperatura 0, puede integrarse en flujos de autocompletado o generación de tests en entornos controlados.
- Análisis de documentos largos con visión: su contexto de 1M tokens y capacidad image-text-to-text permiten procesar informes extensos con figuras y tablas en una sola pasada.
- Experimentación creativa sin restricciones: escritura de ficción, guiones o contenido exploratorio donde el modelo original aplicaría rechazos, en entornos de investigación y uso personal.
- Evaluación comparativa de cuantizaciones: el repo incluye GGUF, lo que permite medir degradación de calidad y latencia entre bfloat16 y cuantizaciones en hardware consumer.
- Investigación en razonamiento de largo horizonte: con hasta 262.144 tokens de razonamiento, adecuado para estudiar cadenas de pensamiento extensas en problemas STEM.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition según la model card.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198, 71,2% cobertura) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes en la información disponible; todos los datos proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parámetros x 2 bytes), más overhead de activaciones y KV cache; requiere múltiples GPU de 80 GB o nodos con memoria unificada.
- GPU recomendadas para bfloat16: 2x H100 80GB, 2x A100 80GB o configuraciones equivalentes con NVLink.
- Cuantizaciones GGUF: disponibles en el repo; una cuantización Q4 permitiría teóricamente encajar en 1-2 GPU consumer de 24 GB, aunque no se especifican los tamaños exactos por cuantización.
- Despliegue: transformers (requiere versión reciente con soporte `qwen4_moe`), vLLM con `--trust-remote-code` y `--max-model-len 131072`. llama.cpp y Ollama son viables vía los ficheros GGUF del repo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Contexto completo de 1M tokens: requiere infraestructura de memoria muy superior a la indicada para bfloat16; no viable en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B nominales (55,96B safetensors) | 3B | 1M | Apache 2.0 | Sin rechazos, multimodal, MoE híbrida |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | Modelo original con rechazos |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos abliterated o MoE de tamaño similar de forma rigurosa.

## Limitaciones y advertencias

- La eliminación de rechazos es intencionada: el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; el uso en producción requiere capas de moderación externas.
- Los benchmarks son autoinformados por el autor y calificados por un LLM juez (Dolphin-Mistral-24B-Venice), no por evaluadores independientes; deben tratarse con cautela.
- Discrepancia entre parámetros nominales (35B) y reales en safetensors (55,96B): verificar antes de planificar infraestructura.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo thinking con presupuestos altos puede aumentar la verbosidad sin garantizar corrección.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- La modificación de pesos puede degradar capacidades no evaluadas (visión, tool calling, instrucciones de seguridad del sistema) pese a las afirmaciones del autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad por el contenido generado; el despliegue comercial de un modelo sin rechazos exige revisión legal y de cumplimiento propia.
- Requiere `trust_remote_code=True` en transformers y vLLM, lo que implica ejecutar código del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arboc/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

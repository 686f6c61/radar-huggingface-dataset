# Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF

## Resumen

Gemma 4 26B-A4B Heretic v2 QAT-aligned es una cuantización GGUF del modelo Gemma 4 26B-A4B-it, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por Google DeepMind y posteriormente modificado por OS-Software para eliminar o reducir sus mecanismos de rechazo y alineación de seguridad (proceso conocido como "abliteration", aquí bajo el nombre Heretic v2). Esta versión concreta la publica el usuario Mxx5 en Hugging Face y su principal aportación técnica es una recuperación de la retícula de cuantización QAT original de Google, evitando la pérdida de precisión que produce una cuantización Q4_0 estándar sobre un checkpoint entrenado con Quantization-Aware Training.

El modelo tiene 25.233.142.046 parámetros totales (unos 25,2 mil millones) con una arquitectura MoE que activa aproximadamente 4 mil millones de parámetros por token (de ahí el sufijo A4B). El repositorio ocupa 15,9 GB e incluye pesos en formato GGUF listos para inferencia con llama.cpp y LM Studio, además de un proyector multimodal (mmproj) en F16 que habilita entrada de imagen junto con texto. La licencia declarada es Apache 2.0, aunque el modelo base deriva de Gemma y por tanto arrastra las condiciones de uso de Google.

Es relevante ahora porque combina tres tendencias recientes: modelos MoE eficientes en inferencia, cuantización QAT nativa de 4 bits y variantes "uncensored" para investigación. La ficha describe tanto las capacidades heredadas de Gemma 4 como las particularidades de esta cuantización, incluyendo la protección selectiva de tensores alterados por la ablación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con atención híbrida de ventana deslizante (Sliding Window Attention) |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B por token (sufijo A4B) |
| Longitud de contexto | Hasta 32.768 tokens recomendado en llama.cpp (el modelo base soporta ventanas mayores; no disponible el máximo exacto) |
| Tipos de cuantizacion | Q4_0 (249 tensores), Q8_0 (17 tensores), F32 (392 tensores); mmproj en F16 |
| Idiomas soportados | no disponible (heredados de Gemma 4; la model card no los enumera) |
| Licencia | Apache 2.0 (con sujeción a los Términos de Uso de Gemma de Google) |
| Formato de pesos | GGUF (más mmproj F16 para visión) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con atención híbrida de ventana deslizante, tal como indica la model card al recomendar `--ctx-checkpoints 1` para evitar el crecimiento de RAM derivado de las snapshots de dicha atención. El modelo activa aproximadamente 4 mil millones de parámetros por token sobre un total de 25,2 mil millones, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El checkpoint original de Google fue entrenado con Quantization-Aware Training (QAT) específicamente para la rejilla simétrica Q4_0 (tamaño de bloque 32, offset cero).

El proceso de esta cuantización es la innovación técnica central. En lugar de usar `llama-quantize Q4_0` estándar (que aplica escalado absmax/-8 y rompe la rejilla QAT), el autor aplica una recuperación de retícula: para cada tensor cuantizable estima las escalas de bloque (bloque de 32, escala FP16) mediante un barrido de k entre 1 y 8 seguido de refinamiento por mínimos cuadrados, logrando un `rel_RMSE` de 0,0013–0,0014 en los tensores intactos. Los 16 tensores modificados por la ablación Heretic v2 (capas `blk.12`–`blk.19`, concretamente `attn_output.weight` y `ffn_down.weight`, con `rel_RMSE` de 0,0261–0,0524) se detectan automáticamente por superar 0,01 y se preservan en Q8_0. Los embeddings atados (`token_embd.weight`) también van en Q8_0, mientras que normas, escalas de capa, `rope_freqs` y el router MoE (`ffn_gate_inp.weight`) permanecen en F32. No se dispone de información sobre el número exacto de tokens de entrenamiento ni la composición del dataset original de Gemma 4.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantillas de chat (`conversational`).
- Entrada multimodal imagen-texto (`image-text-to-text`) gracias al proyector mmproj incluido.
- Razonamiento y matemáticas heredados de Gemma 4 (no se detallan métricas en la información disponible).
- Generación de código y tareas de instrucción general.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card, aunque probablemente heredado del modelo base (no disponible).
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información proporcionada.
- Capacidades multilingües: no disponibles en la model card.
- Modo "uncensored": los mecanismos de rechazo y guardarraíles de seguridad han sido reducidos o eliminados mediante ablación, lo que cambia el comportamiento en consultas sensibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación sobre el comportamiento de rechazo, comparando respuestas con el Gemma 4 original en conjuntos de prompts controlados.
- Evaluación de técnicas de cuantización QAT: sirve como caso de estudio reproducible para medir el impacto de la recuperación de retícula frente a Q4_0 estándar y Q4_K_M, con métricas de perplejidad y coherencia.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que requiera contenido que los modelos alineados rechazarían, en un entorno de investigación o creación controlada.
- Procesamiento de documentos con imagen: gracias al mmproj F16, puede extraer y describir información de capturas, diagramas o páginas escaneadas junto con texto.
- Asistente local en hardware de consumo: con 15,9 GB de pesos y ~4 B de parámetros activos, es viable en equipos con 16–24 GB de VRAM o memoria unificada, usando llama.cpp o LM Studio.
- Prototipado de pipelines conversacionales con contexto largo: los 32.768 tokens de contexto permiten mantener conversaciones extensas o analizar documentos largos en local.
- Red teaming y pruebas de robustez: útil para que equipos de seguridad generen ataques adversarios y evalúen defensas sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas de fidelidad de cuantización (`rel_RMSE` de 0,0013–0,0014 en tensores QAT intactos y 0,0261–0,0524 en los tensores ablacionados preservados en Q8_0), no resultados de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: los pesos GGUF ocupan 15,9 GB; con contexto de 32.768 tokens y caché KV se recomienda al menos 18–20 GB de VRAM o memoria unificada. El autor menciona explícitamente escenarios de 24 GB de memoria unificada y 16 GB o más de VRAM.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB, con contexto reducido), A100 y H100 para despliegues de mayor concurrencia.
- Consumer GPU: sí, cabe en GPUs de 16 GB o más con cuantización Q4_0/Q8_0 mixta; en 16 GB conviene limitar el contexto y activar Flash Attention.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio; también es posible usar otros runners compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Ajustes recomendados por el autor: `temperature 1.0`, `top_p 0.95`, `top_k 64`, `repeat_penalty 1.0`, `min_p 0.0`, Flash Attention activada (`-fa on`), `-ngl 99` y `--ctx-checkpoints 1` para evitar el crecimiento de RAM por la atención de ventana deslizante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Gemma 4 26B-A4B Heretic v2 QAT GGUF) | ~25,2 B | ~4 B | 32.768 recomendado | Apache 2.0 (+ términos Gemma) | GGUF | Cuantización QAT recuperada, uncensored, visión |
| Gemma 4 26B-A4B-it (original de Google) | ~25,2 B | ~4 B | no disponible | Términos Gemma | safetensors/GGUF | Alineado, con rechazos de seguridad |
| OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 | ~25,2 B | ~4 B | no disponible | Apache 2.0 | safetensors (bf16/Q4_0 sin cuantizar) | Modelo base de esta ficha, sin GGUF |
| Alternativas MoE de tamaño similar (p. ej. Mixtral 8x7B) | ~46,7 B | ~12,9 B | 32.768 | Apache 2.0 | safetensors/GGUF | Mayor coste de inferencia por más parámetros activos |

La comparativa con Mixtral se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativos publicados para este modelo concreto.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: los guardarraíles de seguridad han sido reducidos o eliminados, por lo que puede generar contenido dañino, ilegal o engañoso. El autor declara que se ofrece estrictamente para investigación, educación y creación, sin garantías.
- Responsabilidad del usuario: todo el contenido generado es responsabilidad exclusiva de quien lo usa, que debe cumplir la legislación local y los Términos de Uso de Gemma de Google.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad para esta variante.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe homogéneo.
- La ablación modifica 16 tensores en las capas 12–19, lo que puede degradar la coherencia en dominios sensibles o en tareas que dependían de esos circuitos.
- Restricciones de licencia: aunque se declara Apache 2.0, el modelo deriva de Gemma y está sujeto a los términos de Google; conviene revisar su aplicabilidad al uso comercial.
- La cuantización Q8_0 selectiva de los tensores ablacionados implica que no todos los pesos están en 4 bits, con el consiguiente aumento de tamaño frente a un Q4_0 puro.
- El contexto recomendado de 32.768 tokens requiere ajustes específicos (`--ctx-checkpoints 1`, Flash Attention) para no agotar la memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF
- Modelo base: https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- llama.cpp (repositorio de referencia para GGUF): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai

# applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-FP8

## Resumen

Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-FP8 es una cuantización FP8 blockwise de un fine-tune de rol y escritura creativa sobre una base Qwen3.8 de 27B. El modelo lo publica el usuario independiente applesauce33 en Hugging Face y deriva de su propia versión BF16, que a su vez parte de un checkpoint Qwen3.8 de 27 000 millones de parámetros. La variante "Heretic" indica que se ha aplicado un proceso de desalineación de rechazos (abliteration) para eliminar las negativas del modelo a contenido adulto, y "Vore" señala el corpus específico de escritura de fantasía con el que se ha afinado.

El problema que resuelve es concreto: ofrecer un modelo de 27B con ventana de contexto de 128K tokens ejecutable en una sola GPU de 48-96 GB (o dos RTX 5090 en tensor parallel), manteniendo una calidad cercana al BF16 gracias a la cuantización E4M3 de 128×128 con escalas por bloque y activaciones dinámicas. Frente al BF16 (~55,6 GB), esta versión ocupa ~30,9 GB y promete aproximadamente el doble de velocidad de decodificación, lo que la hace viable para servir con vLLM o SGLang en entornos de rol conversacional con SillyTavern.

Es relevante ahora porque combina tres tendencias: la cuantización FP8 nativa en vLLM, los fine-tunes sin censura para escritura creativa adulta y las arquitecturas híbridas con DeltaNet que reducen el coste de atención en contextos largos. No obstante, se trata de un modelo de nicho, sin descargas ni validación comunitaria en el momento de redactar esta ficha, y con contenido estrictamente para adultos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención global y capas DeltaNet (Gated DeltaNet, familia Qwen3.5/3.8), más módulos MTP |
| Parámetros totales | 27 781 427 952 (~27,8B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131 072 tokens (configuración recomendada en vLLM) |
| Tipos de cuantización | FP8 E4M3 blockwise 128×128 con activaciones dinámicas; disponibles también BF16, GGUF Q6_K y Q4_K_M en repos hermanos |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), con variantes GGUF en repos separados |

## Arquitectura y entrenamiento

La base es un transformer híbrido de la familia Qwen3.8: combina capas de atención global (con `num_kv_heads = 4`, lo que condiciona el tensor parallel a TP=1, 2 o 4) con capas DeltaNet de estado recurrente, e incluye proyecciones MTP (multi-token prediction) para decodificación especulativa. El fine-tune se construye mediante la fusión de un adaptador LoRA a fuerza 0,80 sobre el checkpoint base, seguido de un proceso de abliteration ("Heretic") que elimina la dirección de rechazo en el espacio de activaciones.

El corpus de afinado es escritura creativa y rol adulto de temática vore, en inglés. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La cuantización FP8 sigue el esquema oficial de `Qwen/Qwen3.8-27B-FP8`: se cuantizan las 400 proyecciones lineales principales del LM más 7 proyecciones MTP, mientras se mantienen en BF16 los embeddings, el `lm_head`, las puertas de decaimiento DeltaNet de 48 dimensiones (`in_proj_a`/`in_proj_b`), `conv1d`, `A_log`, `dt_bias`, las normas y los bloques visuales.

## Capacidades

- Generación de texto conversacional multi-turno orientada a rol e interpretación de personajes.
- Escritura creativa de ficción adulta sin restricciones de contenido (modelo desalineado/abliterado).
- Modo thinking activable mediante `enable_thinking` en la plantilla de chat, con parser de razonamiento `qwen3` en vLLM.
- Razonamiento multi-paso y agentes: la arquitectura incluye MTP y soporta decodificación especulativa.
- Procesamiento de imagen y texto según el pipeline declarado (`image-text-to-text`), aunque los bloques visuales se conservan en BF16 y no se detalla su entrenamiento.
- Soporte de function calling heredado de la familia Qwen3, no verificado específicamente en este fine-tune.
- Capacidades multilingües limitadas al inglés según la model card.
- Compatibilidad con SillyTavern, LM Studio, KoboldCpp y endpoints OpenAI-compatibles.

## Casos de uso

- Rol conversacional de larga duración: con 131K tokens de contexto y prefix caching en vLLM, el modelo mantiene coherencia de personaje y memoria de escena en sesiones extensas sin truncar el historial.
- Escritura creativa adulta asistida: el corpus de afinado y la abliteration permiten generar ficción sin rechazos, adecuado para autores que trabajan temáticas de fantasía explícita.
- Servicio local en una sola GPU de 48 GB: la versión FP8 de ~30,9 GB deja margen para KV cache y permite desplegar con vLLM o SGLang sin clúster.
- Despliegue en dos RTX 5090 con TP=2: alternativa de consumo para estudios pequeños que necesitan el modelo completo a velocidad cercana a la de un servidor.
- Backend de SillyTavern: integración vía API OpenAI-compatible en LM Studio (`localhost:1234`) o KoboldCpp (`puerto 5001`) para interfaces de rol.
- Generación de guiones y diálogos para proyectos de ficción interactiva: el modo thinking permite planificar tramas y el modo instruct sin thinking responde con latencia baja.
- Investigación sobre abliteration y alineación: útil como caso de estudio de cómo un proceso de eliminación de rechazos afecta a la utilidad general del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para FP8: ~30,9 GB de pesos; con contexto de 32K y KV cache Q8_0 se recomienda un mínimo de 40-48 GB.
- VRAM para BF16: ~55,6 GB de pesos; requiere GPUs de 80 GB o más.
- GPUs recomendadas para FP8: RTX PRO 6000, A100 80GB, H100, H200, B200 en single-GPU; o 2× RTX 5090 con `--tensor-parallel-size 2`.
- GPUs para BF16: H100/H200/B200 y RTX PRO 6000 de 96 GB.
- Consumer GPU: sí, con las variantes GGUF. Q4_K_M (~17,1 GB) cabe en RTX 3090/4090 de 24 GB; Q6_K (~22,6 GB) requiere 32 GB (RTX 5090) o Mac con 48-64 GB unificados.
- Opciones de despliegue: vLLM y SGLang (FP8 nativo sin flags extra), Hugging Face Transformers, LM Studio, KoboldCpp, llama.cpp y Ollama mediante los GGUF.
- Tensor parallel: solo TP=1, 2 o 4 por la restricción de `num_kv_heads = 4`.
- Latencia y throughput: la model card afirma aproximadamente el doble de velocidad de decodificación que BF16; no se aportan tokens por segundo medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-FP8 | 27,8B | 131 072 | FP8 blockwise 128×128 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1 (BF16) | 27,8B | 131 072 | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF | 27,8B | 131 072 | Q6_K, Q4_K_M | Apache 2.0 | Hugging Face |
| Gemma-4-31B-Heretic-RP-Vore-v1 (mismo autor) | ~31B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Contenido estrictamente adulto (18+): el modelo está entrenado para temáticas NSFW y no es apto para uso general ni para menores.
- Modelo abliterado: la eliminación de rechazos puede degradar la coherencia, la precisión factual y la seguridad en tareas generales fuera del dominio de rol.
- Riesgo elevado de alucinación: es un fine-tune de rol sin validación en tareas de conocimiento.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está verificado.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia externa de calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y el contexto de despliegue deben cumplir la normativa aplicable sobre material adulto.
- La cuantización FP8 puede introducir degradaciones en contextos muy largos o en tareas sensibles a precisión numérica.
- Requiere versiones recientes de vLLM, LM Studio o KoboldCpp con soporte para Qwen3.5/3.8 DeltaNet; versiones antiguas fallarán al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-FP8
- Modelo base BF16: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1
- Variantes GGUF: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- Modelo hermano Gemma 4 31B: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Cuantización oficial de referencia Qwen3.8-27B-FP8: https://huggingface.co/Qwen/Qwen3.8-27B-FP8

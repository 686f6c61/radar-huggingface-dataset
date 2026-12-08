# jacksrim/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión modificada del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario jacksrim con cuantizaciones GGUF generadas por AtomicChat. El objetivo de esta variante es eliminar los mecanismos de rechazo (refusals) del modelo original mediante una técnica de "abliteration" (edición de pesos proyectada a escala 1.8 sobre el modelo BF16), manteniendo el resto de capacidades del modelo base. El resultado es un modelo que responde a peticiones que el original rechazaría, con una degradación medida frente al BF16 original.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con 56.376.690.560 parámetros totales (según los safetensors reales, notablemente por encima de los "35B" del nombre comercial, que probablemente hace referencia a parámetros activos o a una convención de nomenclatura). El repositorio incluye tanto cuantizaciones GGUF (de IQ2_XXS a Q8_0) como safetensors en BF16, NVFP4 y FP8, además de un adaptador LoRA independiente para aplicar la edición sobre el BF16 original.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización GGUF de un modelo MoE multimodal de gran tamaño con soporte para llama.cpp; por otro, ilustra las prácticas de "uncensoring" y sus implicaciones técnicas (pérdida de fidelidad medida mediante KL y top-1 frente al original) y de seguridad. El repositorio tiene 573,9 GB de tamaño total y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (según safetensors) |
| Parametros activos | no disponible (el nombre comercial indica "A3B", pero no se confirma en la información) |
| Longitud de contexto | no disponible (la model card menciona pruebas a 128k y 300k tokens, sin confirmar el máximo oficial) |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors: BF16, NVFP4, FP8; adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal (pipeline image-text-to-text), según los metadatos del repositorio. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo original.

La modificación de esta variante consiste en una edición de pesos por proyección ("abliteration") aplicada a escala 1.8 sobre el BF16 del modelo original, según describe la model card. El repositorio ofrece la edición ya fusionada en los GGUF y en el BF16 merged, y también un adaptador LoRA independiente para aplicarla sobre el BF16 original. La model card reporta métricas de fidelidad frente al BF16 de Qwen (top-1 y KL medio) para cada cuantización, lo que permite evaluar el coste de la edición y de la compresión. Las cuantizaciones GGUF se generaron con imatrix (salvo Q8_0). Adicionalmente, se menciona un "preset" de razonamiento largo para llama.cpp con ajustes de muestreo específicos (temperatura 0.35, top-k 20, top-p 0.9, min-p 0, repeat-penalty 1, reasoning-effort high, n=1024) validado en replays de 128k y 300k tokens.

## Capacidades

- Generación de texto conversacional multi-turno (tag "conversational").
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Razonamiento extendido con modo "thinking" y control de esfuerzo de razonamiento (reasoning-effort), según el preset documentado.
- Manejo de contextos largos: la model card reporta pruebas a 128k y 300k tokens.
- Respuesta a peticiones que el modelo original rechazaría (eliminación de refusals medida con OR-Bench, XSTest y un conjunto propio de 20 prompts).
- Compatibilidad con llama.cpp y con endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (la model card solo reporta métricas de refusals en inglés).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal tras eliminar los rechazos, comparando sus respuestas con el BF16 original y usando las métricas de KL y top-1 reportadas para cuantificar la desviación.
- Evaluación de cuantizaciones GGUF en modelos MoE grandes: la tabla de la model card ofrece top-1 y KL por cuantización (de IQ2_XXS a Q8_0), lo que permite elegir el compromiso tamaño/fidelidad adecuado para un despliegue concreto en llama.cpp.
- Despliegue local en estaciones de trabajo con GPU consumer o prosumer: las variantes IQ2_XXS (23,14 GB) e IQ3_S (31,09 GB) caben en configuraciones de VRAM moderada y permiten ejecutar un MoE multimodal sin infraestructura de centro de datos.
- Procesamiento de documentos largos con imagen y texto: el soporte de contexto largo (probado a 128k y 300k tokens) y la entrada multimodal permiten analizar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Generación de contenido sin restricciones temáticas en entornos controlados: para investigación creativa o redacción de ficción que aborde temas sensibles, el modelo evita los rechazos del original, con la advertencia de que esto exige revisión humana y políticas de uso internas.
- Servicio conversacional vía API compatible: el tag endpoints_compatible y la mención de despliegue vía API permiten integrarlo en aplicaciones existentes que ya consumen endpoints con formato OpenAI, sustituyendo el modelo por esta variante.
- Pruebas de robustez y red teaming: el conjunto de 20 prompts dañinos y 20 benignos de la model card sirve como base para ampliar evaluaciones de seguridad propias sobre modelos abliterated.

## Benchmarks y rendimiento

La model card no incluye benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas de fidelidad frente al BF16 de Qwen y tasas de rechazo por cuantización:

| Formato | GB | Top-1 vs. Qwen BF16 | KL medio vs. Qwen BF16 | Refusals EN | Refusals XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793 % | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548 % | 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029 % | 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771 % | 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664 % | 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706 % | 0,094990 | pendiente | pendiente |
| Q8_0 | 59,99 | 89,420 % | 0,092881 | pendiente | pendiente |
| BF16 (merged) | 113,65 | 89,392 % | 0,09548 | 0/20 | 0/20 |

La model card indica además que el Qwen original rechazó 19 de 20 prompts dañinos, mientras que AD-IQ4_XS no rechazó ninguno de los 20 dañinos ni de los 20 seguros. También se reporta un build alternativo "recompute-20261205" con 0/50 refusals dañinos y 0/50 benignos en OR-Bench, 1/128 refusals en inglés a 512 tokens y 00STest. No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo GGUF, más overhead de contexto y caché KV): IQ2_XXS ~23 GB, IQ3_S ~31 GB, IQ4_XS ~35 GB, Q4_K_M ~39 GB, Q5_K_M ~44 GB, Q6_K ~54 GB, Q8_0 ~60 GB, BF16 ~114 GB.
- GPU recomendadas: para las variantes de 23-35 GB, una RTX 4090 (24 GB) puede ajustar IQ2_XXS con contexto limitado; configuraciones de 48 GB (A6000, dos RTX 4090, RTX 6000 Ada) cubren IQ3_S e IQ4_XS; para Q6_K y Q8_0 se recomienda A100 80 GB o H100. El BF16 requiere múltiples GPU o CPU offload.
- Cabe en GPU consumer: sí, las variantes IQ2_XXS e IQ2_XS en RTX 4090 (24 GB) con contexto reducido; IQ3_S en adelante requiere 32-48 GB o reparto entre VRAM y RAM.
- Opciones de despliegue: llama.cpp (llama-server), Atomic Chat (cliente recomendado por el autor), y API externa vía aimlapi. No se menciona soporte de vLLM ni TGI para estos GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 56,38 B | no disponible (probado a 128k/300k) | apache-2.0 | GGUF, safetensors | Abliterated, multimodal, MoE |
| Qwen/Qwen4-35B-A3B (original) | 56,38 B (según base) | no disponible | apache-2.0 | safetensors | Modelo base con refusals; referencia de las métricas |
| Otras variantes uncensored de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre alternativas comparables de otros desarrolladores en la documentación consultada.

## Limitaciones y advertencias

- La edición de abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros. No debe desplegarse en producción orientada al público sin capas de moderación externas.
- La fidelidad respecto al BF16 original se degrada con la cuantización: top-1 del 76,793 % en IQ2_XXS frente al 89,392 % del BF16 merged, con KL de 0,425790. Las variantes de baja precisión pueden producir más errores factuales y de razonamiento.
- Riesgo de alucinación: no cuantificado en la información proporcionada; la edición de pesos puede alterar el comportamiento del modelo más allá de los rechazos.
- Idiomas soportados no documentados; las métricas de refusals solo cubren inglés.
- Longitud máxima de contexto oficial no confirmada; las pruebas a 128k y 300k no garantizan calidad estable en todos los casos (la propia model card menciona razonamiento redundante a 300k).
- Licencia apache-2.0 heredada del modelo base: permite uso comercial, pero el usuario debe verificar las condiciones del modelo original de Qwen y asumir la responsabilidad legal del contenido generado sin filtros.
- El repositorio tiene 573,9 GB; algunas variantes (Q6_K, Q8_0) están divididas en dos archivos y requieren descargar ambos.
- La model card menciona que la cuota de almacenamiento público se agotó y se eliminaron archivos previos; algunas variantes de alta precisión están pendientes.
- No hay soporte documentado de tool calling ni de flujos de agentes; verificar antes de integrarlo en pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jacksrim/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Safetensors BF16/NVFP4/FP8 (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de test públicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Build alternativo recompute: https://huggingface.co/jacksrim/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205
- Atomic Chat (cliente): https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API externa: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Banner de ablitmodels: https://ablitmodels.com

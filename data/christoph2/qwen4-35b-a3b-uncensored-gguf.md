# christoph2/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión modificada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario christoph2 y cuantizada por AtomicChat. El objetivo declarado es eliminar los mecanismos de rechazo del modelo original mediante una técnica de "abliteration" (edición de pesos proyectada a escala 1.8), manteniendo al mismo tiempo el comportamiento sobre peticiones benignas. El resultado se distribuye en múltiples cuantizaciones GGUF, desde 23 GB hasta 60 GB, además de safetensors en BF16, FP8 y NVFP4.

El modelo base es una arquitectura de mezcla de expertos (MoE) multimodal con capacidad image-text-to-text, es decir, acepta entradas de imagen y texto. El repositorio declara 56.376.690.560 parámetros totales en safetensors, aunque la nomenclatura comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros con unos 3 mil millones activos por token. Esta discrepancia entre el nombre y el recuento real de parámetros conviene tenerla en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que documenta un caso de "modelo sin censura" orientado a desarrolladores que necesitan un comportamiento sin rechazos para tareas de investigación, generación creativa o evaluación de seguridad. La licencia declarada es Apache 2.0, heredada del modelo base, y el formato GGUF lo hace desplegable en llama.cpp y en la aplicación Atomic Chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer, segun modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada; el preset de llama.cpp menciona replays de 128k y 300k |
| Tipos de cuantizacion | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0; safetensors BF16, FP8, NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos multimodal con pipeline image-text-to-text. La modificación aplicada por AtomicChat es una abliteration: una edición de pesos proyectada a escala 1.8 sobre el modelo BF16, que se materializa en un adaptador LoRA disponible en la raíz del repositorio y en las distintas cuantizaciones GGUF. No se detallan en la información proporcionada los datos de entrenamiento originales (número de tokens, composición del dataset, fases de RLHF o DPO) del modelo base.

La innovación técnica destacable es el procedimiento de cuantización con imatrix (importance matrix) para las variantes AD-IQ y AD-Q, que busca preservar la fidelidad respecto al BF16 original. La model card reporta métricas de divergencia (Top-1 y KL medio) frente al Qwen BF16 para cada build, lo que permite evaluar el coste de la cuantización. Además, se ofrece un preset de decodificación para contexto largo en llama.cpp con `--reasoning-effort high` y parámetros de muestreo concretos (temperatura 0.35, top-k 20, top-p 0.9).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con soporte de modo de razonamiento (reasoning effort configurable en llama.cpp).
- Procesamiento de imágenes y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Comportamiento "sin censura": la model card reporta 0 rechazos sobre 20 prompts dañinos y 0 sobre 20 benignos en la build AD-IQ4_XS, frente a 19 de 20 rechazos del Qwen original.
- Soporte de contexto largo: se documentan replays de 128k y 300k tokens con el preset de razonamiento alto.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Capacidades de tool calling y agentes: no confirmadas explícitamente en la información disponible.
- Capacidades multilingües: no disponibles; la model card solo reporta métricas de rechazo en inglés (EN refusals) y XSTest.

## Casos de uso

- Investigación sobre seguridad y alineación: permite estudiar el comportamiento de un modelo sin rechazos frente a uno alineado, comparando tasas de rechazo y fidelidad (Top-1, KL) entre builds.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles sin bloqueos, usando la build AD-Q4_K_M por su equilibrio entre tamaño (38,58 GB) y fidelidad (88,771% Top-1).
- Evaluación de robustez de filtros: probar sistemas de moderación de contenido contra un modelo que no se autocensura, midiendo la eficacia de las capas de seguridad externas.
- Despliegue local en estaciones de trabajo: las builds IQ2_XXS (23,14 GB) e IQ3_S (31,09 GB) permiten ejecución en GPU de consumo con VRAM alta, mediante llama.cpp o Atomic Chat.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede emplearse para extracción y descripción de contenido visual combinado con texto, aunque la calidad multimodal no está cuantificada en la información disponible.
- Razonamiento de contexto largo: el preset documentado con replays de 128k/300k lo hace apto para análisis de documentos extensos o conversaciones muy largas, siempre que se acepte el coste de razonamiento redundante observado a 300k.
- Pruebas comparativas de cuantización: los datos de Top-1 y KL por build permiten elegir la cuantización óptima según presupuesto de VRAM y tolerancia a la degradación.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas de fidelidad y de rechazo por build:

| Build | GB | Top-1 vs. Qwen BF16 | KL medio vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793% | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548% | 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% | 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% | 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% | 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706% | 0,094990 | pendiente | pendiente |
| Q8_0 | 59,99 | 89,420% | 0,092881 | pendiente | pendiente |
| BF16 (merged) | 113,65 | 89,392% | 0,09548 | 0/20 | 0/20 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más overhead. IQ2_XXS (23,14 GB) requiere del orden de 24 GB de VRAM; IQ3_S (31,09 GB) unos 32 GB; Q4_K_M (38,58 GB) unos 40 GB; Q5_K_M (43,65 GB) unos 45 GB; Q6_K y Q8_0 (54-60 GB) requieren 64 GB o más.
- GPU recomendadas: A100 80 GB o H100 para las builds altas (Q6_K, Q8_0, BF16); RTX 4090 (24 GB) solo para IQ2_XXS e IQ2_XS; RTX A6000 (48 GB) para Q5_K_M; configuraciones multi-GPU para BF16 (113,65 GB).
- Cabe en GPU de consumo: sí, únicamente las builds IQ2_XXS e IQ2_XS en RTX 4090 o similar con 24 GB; el resto exige GPUs profesionales o multi-GPU.
- Opciones de despliegue: llama.cpp (incluido `llama-server` con el preset documentado), Atomic Chat, y API externa vía aimlapi.com. No se mencionan vLLM ni TGI para las builds GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 56,4B totales (nombre 35B-A3B) | No disponible (replays hasta 300k) | Apache 2.0 | GGUF, safetensors | Abliteration a escala 1.8, 0 rechazos reportados |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales | No disponible | Apache 2.0 | safetensors | Modelo original con alineación; 19/20 rechazos en la prueba del autor |
| Otras builds uncensored de la misma familia | No disponible | No disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación facilitada.

## Limitaciones y advertencias

- La eliminación de rechazos es deliberada: el modelo puede generar contenido dañino, ilegal o inseguro. No debe desplegarse en producción orientada al público sin capas de moderación externas.
- Riesgo elevado de alucinación y de respuestas incorrectas en temas sensibles, ya que el proceso de abliteration altera la distribución de pesos (KL medio de hasta 0,425790 en IQ2_XXS).
- Las cuantizaciones bajas (IQ2_XXS, IQ2_XS) degradan notablemente la fidelidad: Top-1 de 76,793% y 79,756% frente al BF16.
- Idiomas soportados no documentados; las métricas de rechazo solo cubren inglés (EN) y XSTest.
- Longitud de contexto oficial no disponible; los replays de 128k/300k son pruebas del autor y muestran razonamiento redundante a 300k.
- Discrepancia entre el nombre comercial (35B-A3B) y el recuento real de parámetros (56,4B), lo que puede inducir a error en la planificación de recursos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su autor no es la organización oficial de Qwen; la trazabilidad y el mantenimiento no están garantizados.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de un modelo sin censura puede contravenir políticas de plataformas y normativas locales; conviene revisar el cumplimiento legal.
- El banner de la model card promociona servicios de terceros (ablitmodels.com, atomic.chat, aimlapi.com); no constituyen aval técnico del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christoph2/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de AtomicChat (referenciado): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas públicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API de terceros: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Build alternativa recompute-20261205: https://huggingface.co/christoph2/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205

# AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP

## Resumen

Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP es una cuantización NVFP4 de 4 bits del modelo abliterado AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16, publicado por el usuario AEON-7. Se trata de una variante de Qwen 3.6 de 27.000 millones de parámetros con la torre de visión eliminada (text-only), orientada a despliegues de solo texto en GPUs Blackwell con memoria VRAM dedicada (RTX 5090, RTX PRO 6000, B100/B200, DGX Spark/GB10). El modelo conserva la arquitectura híbrida del original (atención + Gated DeltaNet/Mamba) y añade una cabeza nativa de predicción multi-token (MTP) para decodificación especulativa.

La relevancia de esta ficha radica en que combina tres técnicas poco habituales en un mismo artefacto: cuantización NVFP4 en formato modelopt servida por vLLM con `--quantization modelopt`, decodificación especulativa mediante la cabeza MTP nativa (`qwen3_5_mtp`) y un proceso de "abliteration" que elimina los rechazos del modelo base con una divergencia KL de 0,000492 respecto al original. El repositorio ocupa 27,7 GB y acumula más de 153.000 descargas, aunque el propio autor indica que ha sido superado por Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED.

Es importante señalar que el autor etiqueta el modelo como "uncensored" y "refusal-removed", lo que implica que las salvaguardas de contenido del modelo original han sido modificadas deliberadamente; esto condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención + Gated DeltaNet (Mamba), con cabeza MTP (multi-token prediction) |
| Parametros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato modelopt/compressed-tensors); variantes BF16 y NVFP4 disponibles en el mismo autor |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelopt NVFP4), compatible con vLLM `--quantization modelopt` |
| Tamano del repositorio | 27,7 GB |
| Modelo base | AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16 |
| Pipeline | text-generation (text-only; torre de visión eliminada) |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3.6 27B, una arquitectura híbrida que combina capas de atención con capas Gated DeltaNet (familia Mamba), lo que reduce el coste de atención en contextos largos. Sobre esa base, AEON-7 aplicó un proceso de abliteration (eliminación de direcciones de rechazo en los pesos) con una divergencia KL de 0,000492 frente al modelo original y una tasa de rechazo de 0/100 según la model card. Posteriormente se cuantizó el cuerpo a NVFP4 mediante `nvidia-modelopt` 0.43.0 con la configuración `NVFP4_DEFAULT_CFG`, y se injertó una cabeza MTP nativa (`qwen3_5_mtp`) para habilitar decodificación especulativa. La receta de cuantización y el injerto de la cabeza MTP proceden del trabajo de sakamakismile sobre Qwen3.6-27B-NVFP4-MTP, adaptada aquí a los pesos abliterados.

Esta variante concreta elimina la torre de visión del modelo base para reducir el espacio en disco (20 GB según la tabla de variantes del autor, frente a 27 GB de la variante multimodal) y el consumo de VRAM, manteniendo el mismo formato modelopt NVFP4 y la misma cabeza MTP. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento (etiquetas think mencionadas en los tags del modelo).
- Generación de código y matemáticas (capacidades heredadas de Qwen 3.6 27B).
- Decodificación especulativa mediante cabeza MTP nativa (`qwen3_5_mtp`) o drafter DFlash.
- Soporte multilingüe limitado a inglés, chino y otros idiomas según el tag `multilingual`.
- Modo text-only: la torre de visión ha sido eliminada, por lo que no procesa imágenes.
- Compatibilidad con endpoints y despliegue en vLLM con `--quantization modelopt`.
- Comportamiento sin rechazos ("refusal-removed") por el proceso de abliteration.

## Casos de uso

- Generación de texto en producción con vLLM: el formato modelopt NVFP4 se sirve directamente con `--quantization modelopt`, lo que permite desplegar el modelo en GPUs Blackwell con VRAM limitada (RTX 5090 de 32 GB) sin recompilar.
- Inferencia de baja latencia con decodificación especulativa: la cabeza MTP nativa permite configurar `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":3}'`, reduciendo la latencia por token en cargas de solo texto.
- Asistentes conversacionales multilingües (inglés y chino): el modelo conserva las capacidades multilingües de Qwen 3.6 y puede gestionar conversaciones multi-turno, aunque la longitud de contexto no está documentada en la información disponible.
- Razonamiento y matemáticas en entornos de solo texto: las etiquetas think del modelo base permiten modos de razonamiento explícito, adecuados para tareas analíticas donde no se necesita visión.
- Evaluación de modelos abliterados en investigación: útil para estudiar el efecto de la eliminación de rechazos sobre el rendimiento y la seguridad en un modelo de 27B cuantizado a 4 bits.
- Despliegue en DGX Spark / GB10: el autor proporciona contenedores `ghcr.io/aeon-7/aeon-vllm-ultimate:latest` y recetas específicas para esta plataforma, lo que facilita la puesta en marcha en hardware Blackwell de memoria unificada.
- Pipelines de generación de código en CI/CD: el modelo hereda capacidades de código de Qwen 3.6 y puede integrarse en flujos automatizados donde el texto es la única modalidad necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita cifras de rendimiento de la variante multimodal hermana (pico de ~45 tok/s en matemáticas/código, media de 34,7 tok/s, ~84 tok/s agregados con concurrencia ×4) medidas con el contenedor vLLM Ultimate, pero no se proporcionan resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) para este modelo concreto.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 27,7 GB; la tabla de variantes del autor indica 20 GB para esta variante text-only en NVFP4, lo que cabe en una RTX 5090 de 32 GB con margen para KV cache.
- GPUs recomendadas: RTX 5090, RTX PRO 6000 (96 GB), B100, B200, DGX Spark / GB10; el modelo está etiquetado para Blackwell (sm_100, sm_120, sm_121a).
- Compatibilidad con GPU de consumo: sí, en RTX 5090 (32 GB) según el autor; no se documenta compatibilidad con GPUs Ampere o Ada.
- Opciones de despliegue: vLLM 0.23.0 con `--quantization modelopt` y contenedores `ghcr.io/aeon-7/aeon-vllm-ultimate:latest` (Spark/GB10) o `ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest` (RTX discreta). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para esta variante concreta; la variante multimodal hermana reporta ~45 tok/s de pico y 34,7 tok/s de media con decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP (este) | 27B | no disponible | NVFP4 (modelopt) | Apache 2.0 | Hugging Face, 153.584 descargas |
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP | 27B | no disponible | NVFP4 (modelopt) | Apache 2.0 | Hugging Face, 27 GB, conserva visión |
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16 | 27B | no disponible | BF16 | Apache 2.0 | Hugging Face, 51 GB, referencia completa |
| sakamakismile/Qwen3.6-27B-Text-NVFP4-MTP | 27B | no disponible | NVFP4 (modelopt) | no disponible | Hugging Face, 22K+ descargas, sin abliteration |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED | 27B | no disponible | NVFP4 + FP8 mixto | no disponible | Hugging Face, sucesor recomendado por el autor |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration ("refusal-removed"), por lo que no aplica las salvaguardas de contenido del Qwen 3.6 original; su uso en producción con usuarios finales requiere filtros externos.
- La cuantización NVFP4 a 4 bits introduce pérdida de precisión frente al BF16 de referencia, aunque el autor no publica métricas de degradación para esta variante.
- La torre de visión ha sido eliminada: no admite entradas de imagen pese a que el pipeline tag original del modelo base era image-text-to-text.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse la del Qwen 3.6 original sin verificación.
- El autor marca el modelo como superado por Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED y recomienda migrar para nuevos proyectos.
- El soporte se limita a vLLM con formato modelopt y GPUs Blackwell; no hay constancia de compatibilidad con llama.cpp, Ollama o GPUs no Blackwell.
- Los idiomas documentados son inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- El recuento de parámetros de 27B procede del nombre del modelo y no ha sido verificado según la propia plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Text-NVFP4-MTP
- Modelo base BF16: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16
- Variante NVFP4 con DFlash: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-NVFP4
- Variante multimodal NVFP4-MTP: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP
- Variante multimodal NVFP4-MTP-XS: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-Multimodal-NVFP4-MTP-XS
- Sucesor recomendado: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Repositorio de despliegue y benchmarks: https://github.com/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-DFlash
- Repositorio del contenedor vLLM Ultimate: https://github.com/AEON-7/vllm-ultimate-dgx-spark
- Receta de referencia de sakamakismile: https://huggingface.co/sakamakismile/Qwen3.6-27B-Text-NVFP4-MTP

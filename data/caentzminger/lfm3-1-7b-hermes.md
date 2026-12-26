# caentzminger/LFM3-1.7B-hermes

## Resumen
LFM3-1.7B-hermes es un modelo de lenguaje de 1.728.801.536 parámetros publicado por el usuario caentzminger en Hugging Face, que consiste en el modelo base LiquidAI/LFM3-1.7B con el adaptador LoRA harness-hub/LFM3-1.7B-hermes fusionado directamente en los pesos y almacenado en FP32. No es, por tanto, un entrenamiento nuevo, sino una fusión verificada de un adapter Hermes sobre el modelo original de LiquidAI, orientada a uso conversacional.

La relevancia de esta publicación es doble: por un lado, ofrece una variante lista para inferencia sin necesidad de cargar el LoRA por separado; por otro, incluye un registro de procedencia (MERGE_PROVENANCE.json) y una verificación numérica frente a PEFT merge_and_unload en float32 que confirma una coincidencia del 100 % en el token principal, una diferencia máxima de pesos de 3.0e-08 y una diferencia máxima de logits de 2.8e-04 en tres prompts cortos. El repo ocupa 6.9 GB porque los pesos se guardan en FP32 y el modelo requiere el código personalizado del base (trust_remote_code=True).

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Heredada de LiquidAI/LFM3-1.7B (no detallada en la información disponible) |
| Parámetros totales | 1.728.801.536 (1.728.801.536 según metadatos del Hub) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-1.7B ni su composición de dataset. Lo que sí se documenta es el proceso de construcción de esta variante: se parte de la revisión f72dfe953f534820b0cbbbff63b003fd2d43ced5 del modelo base y se fusiona el adaptador LoRA de la revisión 8d5c16bb28ef7aa630ac1f2981e4f72bb9399d43 aplicando la fórmula W + (alpha / r) * B @ A, con los pesos resultantes persistidos en FP32.

No se indica en la información proporcionada qué métodos de ajuste (RLHF, DPO u otros) se emplearon para entrenar el adaptador Hermes, ni el número de tokens, ni la composición de los datos de entrenamiento. Tampoco se describe ninguna innovación técnica adicional del base más allá de la mención a LFM3 como familia. La verificación de la fusión, detallada en MERGE_PROVENANCE.json y VERIFY.json, comprueba únicamente la fidelidad numérica de la fusión, no el rendimiento de la tarea.

## Capacidades
- Generación de texto y uso conversacional, según su clasificación en el Hub como text-generation y conversacional.
- Los tags del repositorio lo asocian a un adaptador Hermes, lo que sugiere formato de chat, aunque no se detallan capacidades específicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de razonamiento multi-paso o agentes.
- No se documentan capacidades multilingües concretas (el campo de idiomas está vacío).
- No se documentan capacidades de visión ni audio.

## Casos de uso
- Inferencia conversacional directa: al estar el LoRA fusionado en FP32 y cargarse con transformers y trust_remote_code=True, el modelo puede desplegarse en un endpoint de text-generation sin gestionar adaptadores adicionales.
- Pruebas de ajuste de modelo en investigación: resulta útil como punto de partida reproducible para comparar el comportamiento del base frente a la variante Hermes con pesos fusionados y procedencia verificable.
- Integración en pipelines de generación de texto con la librería transformers, siempre que se use una versión compatible (el autor reportó 5.27.1 como funcional frente a 5.12.1, que falló al importar).
- Experimentación con cuantización posterior: al partir de pesos FP32 se puede aplicar cuantización a GGUF o safetensors de menor precisión para desplegar el modelo en entornos con menos memoria, aunque no se proporcionan recetas concretas.
- Evaluación de la fidelidad de fusiones LoRA: el par MERGE_PROVENANCE.json / VERIFY.json sirve como ejemplo reproducible de verificación de fusiones en float32.
- Uso en entornos de desarrollo con requisitos de licencia restrictivos: al heredar la LFM Open License v1.0, resulta adecuado para proyectos cuyo uso comercial esté por debajo del umbral que define la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única verificación numérica reportada es la fidelidad de la fusión frente a PEFT merge_and_unload en float32:

| Métrica | Valor |
|---|---|
| Coincidencia en token principal | 100.0 % |
| Mayor diferencia de pesos | 3.0e-08 |
| Mayor diferencia de logits | 2.8e-04 |

El autor indica explícitamente que el rendimiento de la tarea no se ha reevaluado y remite a la tarjeta del adaptador para sus resultados y limitaciones.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada; con 1.728.801.536 parámetros y pesos FP32, el modelo ocupa aproximadamente 6.9 GB en disco, por lo que la inferencia completa en FP32 exige memoria en ese orden de magnitud.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; con ~1.7B de parámetros y pesos FP32 sería necesario cuantizar para uso en GPUs de consumo, pero no se ofrecen datos.
- Opciones de despliegue: transformers con trust_remote_code=True (versión 5.27.1 verificada por el autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones de contexto de los modelos comparables en la información proporcionada, por lo que no es posible comparar con rigor.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| LFM3-1.7B-hermes (caentzminger) | 1.728.801.536 | No disponible | No disponible | LFM Open License v1.0 |
| LiquidAI/LFM3-1.7B (base) | No expuesto en la información | No disponible | No disponible | LFM Open License v1.0 (según modelo base) |
| harness-hub/LFM3-1.7B-hermes (adaptador) | No aplica (LoRA) | No disponible | Remitirse al adaptador | No disponible |

## Limitaciones y advertencias
- Es un merge de un LoRA sobre un base existente; el autor no reevaluó el rendimiento de la tarea tras la fusión.
- Los pesos se almacenan en FP32, lo que duplica o cuadruplica el tamaño respecto a pesos BF16/FP16 y encarece la inferencia.
- Requiere código personalizado del base: es obligatorio trust_remote_code=True, con los riesgos de seguridad asociados.
- Incompatibilidad de versiones de transformers: se reportó fallo al importar con la versión 5.12.1 y funcionamiento con 5.27.1.
- Licencia LFM Open License v1.0: el uso comercial está limitado por el umbral que define la licencia; revisar antes de producción.
- No hay información sobre sesgos, idiomas soportados, alucinación ni longitud de contexto.
- Los datos de descargas (0) y likes (0) indican una publicación reciente sin adopción verificada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/caentzminger/LFM3-1.7B-hermes
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador Hermes: https://huggingface.co/harness-hub/LFM3-1.7B-hermes

# LemonTea03/Qwen3.6-35B-A3B-int-yoro

## Resumen

Qwen3.6-35B-A3B-int-yoro es una variante publicada por el usuario LemonTea03 sobre los pesos del modelo base Qwen/Qwen3.6-35B-A3B, el primer modelo open-weight de la familia Qwen3.6 desarrollada por Alibaba Qwen. Se trata de un modelo de lenguaje causal con codificador de visión, de arquitectura híbrida Mixture-of-Experts, con 35.951.822.704 parámetros totales y 3B parámetros activos por token, lo que permite inferencia con coste computacional de un modelo de ~3B pese a almacenar pesos de 35B.

El modelo está orientado a tareas de imagen-texto-a-texto y conversación, con especial énfasis en coding agéntico y razonamiento a nivel de repositorio. Su relevancia actual radica en la combinación de una ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000), un diseño de atención híbrida con Gated DeltaNet y Gated Attention, y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

El repositorio ocupa 71,9 GB en formato safetensors, está etiquetado como `qwen3_5_moe` y es compatible con Transformers, vLLM, SGLang y KTransformers. No se han publicado resultados de benchmarks específicos para esta variante concreta; los datos de rendimiento disponibles corresponden al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention con Mixture-of-Experts |
| Parametros totales | 35.951.822.704 (35B) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos safetensors; no se detallan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang, KTransformers |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con un layout de 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)`. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128; la Gated Attention usa 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256 y RoPE de dimensión 64. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. La dimensión oculta es 2048 y el embedding de tokens (padded) es de 248.320.

El entrenamiento combina pre-entrenamiento y post-entrenamiento, e incluye MTP (multi-token prediction) entrenado con múltiples pasos, lo que habilita decodificación especulativa. La model card menciona mejoras en coding agéntico (flujos de frontend y razonamiento a nivel de repositorio) y una opción de "Thinking Preservation" para retener contexto de razonamiento de mensajes históricos. No se detallan el número de tokens de entrenamiento ni la composición del dataset, y no se especifica si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y opción de preservar el razonamiento entre turnos.
- Generación y edición de código con soporte para flujos agénticos de frontend y razonamiento a nivel de repositorio.
- Capacidades de visión: el pipeline es `image-text-to-text`, con codificador de visión integrado.
- Soporte de tool calling y function calling, orientado a agentes.
- Procesamiento de contexto largo: 262.144 tokens nativos, extensible a ~1M.
- Capacidades multilingües: no se detallan los idiomas soportados en la información disponible.
- Decodificación especulativa mediante MTP.

## Casos de uso

- Coding agéntico en repositorios: el modelo puede resolver issues y tareas de SWE-bench con 73,4 en SWE-bench Verified, integrándose en pipelines de CI/CD para generar parches y razonar sobre el árbol de ficheros gracias a su contexto de 262K tokens.
- Asistentes de desarrollo con memoria de razonamiento: la opción de Thinking Preservation permite mantener el hilo de razonamiento entre iteraciones, reduciendo el coste de repetir contexto en ciclos de depuración.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno con capturas o documentos adjuntos y ventanas de contexto muy largas.
- Análisis de documentación técnica extensa: con contexto extensible a ~1M tokens, es adecuado para resumir y consultar manuales, especificaciones o bases de código completas.
- Automatización de tareas de terminal: con Terminal-Bench 2.0 en el conjunto de benchmarks del modelo base, puede emplearse en agentes que ejecutan comandos y verifican resultados.
- Generación de código frontend: la model card destaca mejoras específicas en flujos de frontend, útil para scaffolding de componentes y refactorización asistida.
- Procesamiento de imágenes con salida textual: descripción, extracción de información y respuesta a preguntas sobre imágenes en pipelines de visión-lenguaje.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Qwen3.6-35B-A3B (no a esta variante concreta):

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75.0 | 52.0 | 70.0 | 17.4 | 73.4 |
| SWE-bench Multilingual | 69.3 | 51.7 | 60.3 | 17.3 | 67.2 |
| SWE-bench Pro | 51.2 | 35.7 | 44.6 | 13.8 | 49.5 |
| Terminal-Bench 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks específicos de la variante int-yoro en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~72 GB en BF16/FP16 (coincide con el tamaño del repo, 71,9 GB); ~36 GB en cuantización de 8 bits; ~18-20 GB en cuantización de 4 bits.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16; A100 40GB o L40S 48GB para 8 bits; GPUs consumer de 24 GB (RTX 4090, RTX 3090) solo con cuantización de 4 bits y contexto reducido.
- Cabe en consumer GPU: sí, en RTX 4090/3090 con cuantización agresiva (4 bits), con limitaciones de contexto y velocidad.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers (según la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | SWE-bench Verified |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B | 3B | 262K (ext. 1M) | Apache 2.0 | 73.4 |
| Qwen3.5-35BA3B | 35B | 3B | no disponible | no disponible | 70.0 |
| Qwen3.5-27B | 27B | 27B (denso) | no disponible | no disponible | 75.0 |
| Gemma4-31B | 31B | 31B (denso) | no disponible | no disponible | 52.0 |
| Gemma4-26BA4B | 26B | 4B | no disponible | no disponible | 17.4 |

## Limitaciones y advertencias

- La variante int-yoro es una publicación de terceros (LemonTea03) sin descargas ni likes registrados; no hay validación comunitaria ni benchmarks propios. Se recomienda verificar la integridad de los pesos frente al modelo base.
- No se detallan los idiomas soportados, por lo que el rendimiento multilingüe no está garantizado fuera de los idiomas del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad para esta variante.
- Aunque la licencia es Apache 2.0, el uso comercial debe atenerse a los términos del modelo base Qwen/Qwen3.6-35B-A3B.
- El tamaño del repositorio (71,9 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- No se especifican sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El contexto extensible a ~1M tokens no está garantizado en cuantizaciones agresivas ni en todas las configuraciones de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LemonTea03/Qwen3.6-35B-A3B-int-yoro
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE

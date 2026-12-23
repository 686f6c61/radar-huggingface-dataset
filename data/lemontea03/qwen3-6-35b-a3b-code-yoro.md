# LemonTea03/Qwen3.6-35B-A3B-code-yoro

## Resumen

Qwen3.6-35B-A3B-code-yoro es un fine-tune del modelo Qwen3.6-35B-A3B publicado por el usuario LemonTea03 en Hugging Face. Se trata de una variante orientada a tareas de codigo (el sufijo "code" del nombre lo indica) construida sobre el checkpoint base de Qwen, que es un modelo de lenguaje causal con encoder de vision y arquitectura MoE (Mixture of Experts). El modelo base fue desarrollado por el equipo Qwen (Alibaba) y esta disenado para cargas de trabajo de codigo agente, razonamiento a nivel de repositorio y flujos de trabajo frontend.

El modelo combina una arquitectura hibrida con capas Gated DeltaNet (atencion lineal) y capas Gated Attention clasicas, con 256 expertos de los cuales se activan 8 enrutados mas 1 compartido, lo que resulta en 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Su longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000 tokens, lo que lo hace adecuado para tareas que requieren manejar repositorios completos o conversaciones muy largas.

La relevancia de esta ficha radica en que se trata de un fine-tune comunitario con cero descargas y cero likes en el momento de la consulta, sin model card propia que documente el proceso de ajuste, los datos utilizados ni los hiperparametros. La informacion disponible proviene casi integramente de la model card del modelo base Qwen3.6-35B-A3B, por lo que las especificaciones tecnicas y benchmarks corresponden al modelo original y no necesariamente al fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention con MoE |
| Parametros totales | 35.951.822.704 (aproximadamente 35B) |
| Parametros activos | Aproximadamente 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura hibrida de transformer con dos tipos de capas intercaladas: Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) y Gated Attention clasica (16 cabezas para Q, 2 para KV, dimension de cabeza 256, RoPE de dimension 64). El layout de 40 capas sigue el patron 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)). La componente MoE tiene 256 expertos con dimension intermedia de 512, activando 8 expertos enrutados mas 1 compartido por token. La dimension oculta es 2048 y el embedding de tokens es 248.320 (padded).

El modelo incluye un encoder de vision y fue entrenado en dos fases: pre-entrenamiento y post-entrenamiento. Incorpora MTP (Multi-Token Prediction) entrenado con multi-steps. La model card del modelo base menciona mejoras en "Agentic Coding" (razonamiento a nivel de repositorio y flujos frontend) y una funcionalidad de "Thinking Preservation" que permite retener contexto de razonamiento de mensajes historicos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se utilizaron tecnicas de RLHF o DPO. Tampoco se documenta el proceso de fine-tune que dio lugar a esta variante "code-yoro".

## Capacidades

- Generacion de texto y razonamiento general.
- Generacion y comprension de codigo, con enfasis en flujos de trabajo agente y razonamiento a nivel de repositorio.
- Capacidades de vision (image-text-to-text) gracias al encoder de vision.
- Soporte de tool calling / function calling (heredado del modelo base, aunque no documentado explicitamente en la informacion disponible).
- Soporte de agentes y razonamiento multi-paso, orientado a tareas de codigo agente.
- Modo de pensamiento con preservacion de contexto de razonamiento entre mensajes historicos (etiquetas think).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Prediccion multi-token (MTP) entrenada con multi-steps.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede integrarse en extensiones tipo Copilot para autocompletado y generacion de funciones, aprovechando su contexto de 262.144 tokens para incluir archivos relacionados del repositorio.
- Razonamiento a nivel de repositorio: con contexto extensible hasta 1.010.000 tokens, puede analizar repositorios completos para localizar bugs, proponer refactorizaciones o responder preguntas sobre la arquitectura del proyecto.
- Agentes de codigo autonomos: su soporte para tool calling y razonamiento multi-paso permite construir agentes que ejecuten tareas como abrir PRs, ejecutar tests o modificar multiples archivos de forma iterativa.
- Generacion de codigo frontend: la model card destaca mejoras en flujos de trabajo frontend, por lo que es adecuado para generar componentes, hojas de estilo y logica de interfaz.
- Revision de codigo automatizada: puede analizar diffs y sugerir mejoras o detectar problemas, integrándose en pipelines de CI/CD.
- Procesamiento de documentacion tecnica con imagenes: al ser image-text-to-text, puede extraer informacion de diagramas, capturas de pantalla o esquemas tecnicos combinados con texto.
- Chat multi-turno con contexto largo: su ventana de contexto permite mantener conversaciones extensas con historial completo sin truncamiento agresivo.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base Qwen3.6-35B-A3B segun la model card del mismo. No hay datos especificos del fine-tune "code-yoro".

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75.0 | 52.0 | 70.0 | 17.4 | 73.4 |
| SWE-bench Multilingual | 69.3 | 51.7 | 60.3 | 17.3 | 67.2 |
| SWE-bench Pro | 51.2 | 35.7 | 44.6 | 13.8 | 49.5 |
| Terminal-Bench 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la tabla original de la model card estaba truncada en el momento de la consulta, por lo que no se dispone de mas resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo MoE de 35B parametros totales en precision completa (bf16) requiere aproximadamente 70 GB de VRAM solo para pesos, mas overhead de KV cache para contexto largo.
- GPU recomendadas: no disponible. Por tamano, seria necesario al menos una GPU con 80 GB (A100, H100) en bf16, o configuraciones multi-GPU.
- Cabe en consumer GPU: no en precision completa. Con cuantizacion agresiva (no documentada para este modelo) podria ser posible en GPUs de 24 GB, pero no hay datos confirmados.
- Opciones de despliegue: la model card del modelo base indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262K (ext. 1M) | 73.4 | Apache 2.0 | Hugging Face |
| Qwen3.5-27B | 27B | no disponible | 75.0 | no disponible | Hugging Face |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | 70.0 | no disponible | Hugging Face |
| Gemma4-31B | 31B | no disponible | 52.0 | no disponible | no disponible |
| Gemma4-26BA4B | 26B totales / 4B activos | no disponible | 17.4 | no disponible | no disponible |

## Limitaciones y advertencias

- El fine-tune "code-yoro" no tiene model card propia: se desconoce el dataset de ajuste, los hiperparametros, la intencion del autor y si el ajuste mejora o degrada las capacidades del modelo base.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede generar APIs o funciones inexistentes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: no se especifican los idiomas soportados; el modelo base es de Qwen, con fuerte enfasis en ingles y chino, pero no hay confirmacion para este fine-tune.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un fine-tune comunitario conviene verificar que el autor no haya anadido restricciones adicionales (la metadata del Hub indica apache-2.0).
- Caveat para produccion: al no haber benchmarks del fine-tune, no se recomienda su uso en produccion sin una evaluacion propia previa.
- La model card del modelo base menciona "Thinking Preservation" y etiquetas think; el comportamiento de estas funcionalidades en el fine-tune no esta documentado.

## Enlaces

- Hugging Face (fine-tune): https://huggingface.co/LemonTea03/Qwen3.6-35B-A3B-code-yoro
- Hugging Face (modelo base): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE

# Jackrong/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una compilación cuantizada en NVFP4 (formato de 4 bits de NVIDIA, empaquetado como 8-bit en los tags de Hugging Face) del modelo Qwen4-35B-A3B, publicado por el usuario Jackrong. El modelo original pertenece a la familia Qwen4 de Alibaba y combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con un mezclador de expertos (MoE) de 256 expertos. Según la model card, el checkpoint base activa 3.000 millones de parámetros por token sobre un total de 35.000 millones, y añade 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en una cabeza MTP (multi-token prediction).

La relevancia de esta ficha radica en dos factores. Primero, el contexto nativo declarado de 1.048.576 tokens, que sitúa al modelo en la liga de los modelos de contexto ultralargo orientados a agentes de horizonte extendido. Segundo, la cuantización NVFP4, pensada para reducir el coste de memoria y acelerar la inferencia en hardware Blackwell de NVIDIA, lo que permite desplegar un MoE de 35B en entornos con VRAM limitada.

Conviene señalar que los datos de descargas y likes del repositorio son cero en el momento de la consulta, y que el autor del artefacto (Jackrong) no es el desarrollador original del modelo. La model card reproduce material de la familia Qwen4 oficial, pero la información sobre el proceso concreto de cuantización NVFP4 aplicado a este checkpoint es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de visión; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 56.823.261.843 (safetensors); 35B en el LM + 20B embeddings n-gram + 2B MTP según model card |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 (checkpoint publicado); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, modelopt, 8-bit en tags) |

## Arquitectura y entrenamiento

El modelo sigue el diseño Qwen4: 40 capas organizadas en un patrón de 10 bloques, cada uno con tres subcapas de Gated DeltaNet seguidas de una de Qwen Sparse Attention, todas intercaladas con capas MoE. La dimensión oculta es 2048, el vocabulario de 248.320 tokens (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas inyectados en la capa 2. Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 de key compartida, dimensión 128) con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimensión intermedia 512, y el residual con compuerta usa 4 ramas con rango de cuello de botella 256.

La model card indica que el checkpoint ha pasado por preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del corpus ni si se aplicaron RLHF o DPO. La innovación técnica principal es la combinación de atención lineal y dispersa, que reduce el footprint de caché KV y acelera secuencias largas, junto con los embeddings n-gram (que mejoran la calidad sin coste adicional de cómputo) y una capa MTP entrenada con múltiples pasos, útil para decodificación especulativa. La versión NVFP4 fue cuantizada directamente desde el checkpoint original, sin fine-tuning ni cambios arquitectónicos, según el autor.

## Capacidades

- Generación de texto y razonamiento de propósito general, con modos de "thinking" y niveles de esfuerzo configurables según la model card.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al encoder de visión.
- Codificación de software, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: la model card destaca tareas sostenidas de varios pasos y menor número de rondas de interacción.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Multilingüismo: no se especifican los idiomas cubiertos en la información disponible.
- Contexto ultralargo de hasta 1.048.576 tokens para documentos y conversaciones extensas.
- Compatibilidad con vLLM, SGLang, TokenSpeed y Transformers para despliegue.

## Casos de uso

- Análisis de repositorios completos: con un millón de tokens de contexto, el modelo puede ingerir bases de código enteras y responder preguntas de arquitectura o refactorización sin trocear el código.
- Agentes autónomos de larga duración: tareas de automatización que requieren decenas de pasos (navegación, ejecución de herramientas, verificación) se benefician del contexto nativo y de la eficiencia de caché del diseño híbrido.
- Asistencia en desarrollo frontend y 3D: generación de componentes, shaders o scripts para software de modelado, aprovechando la capacidad de visión para interpretar capturas y diagramas.
- Atención al cliente con historial extenso: conversaciones multi-turno con documentación de producto adjunta y memoria de interacciones previas dentro de la misma ventana.
- Procesamiento de documentación técnica y legal: resumen y extracción de cláusulas sobre contratos o manuales de cientos de miles de tokens, con salida estructurada.
- Despliegue self-hosted en hardware Blackwell: la cuantización NVFP4 reduce la huella de memoria y permite servir el MoE en nodos con menos VRAM que el checkpoint en BF16.
- Automatización de flujos de trabajo profesionales (Work360 en la model card): tareas de conocimiento sostenidas con herramientas y verificación intermedia.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) pero no reproduce los valores numéricos en texto. Las referencias mencionan Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (Artificial Analysis), APEX-Agents v1.1 (Mercor) y Work360, además de ChartoGraphy, pero no se proporcionan cifras en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB en NVFP4; para inferencia se necesita al menos esa cantidad más overhead de caché KV y activaciones. Con contexto de un millón de tokens, la caché KV crece de forma significativa pese a la eficiencia del diseño híbrido.
- GPU recomendadas: hardware NVIDIA Blackwell (B200, GB200) para aprovechar NVFP4 de forma nativa; A100 y H100 pueden ejecutar el checkpoint con conversión o kernels compatibles, con menor ventaja de rendimiento.
- GPU de consumo: un MoE de 35B en 4 bits podría caber en RTX 4090 (24 GB) solo con cuantizaciones más agresivas y offloading; el checkpoint NVFP4 de 46,9 GB no cabe en una sola GPU de consumo.
- Despliegue: vLLM, SGLang, TokenSpeed y Transformers, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 | 56,8B (safetensors) | 3B | 1.048.576 | Apache 2.0 | Cuantización NVFP4 de la familia Qwen4 |
| Qwen4-35B-A3B (original) | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Checkpoint base sin cuantizar; referencia directa |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; el modelo hereda los del corpus de entrenamiento de Qwen4.
- Alucinación: no hay datos específicos de tasas de alucinación; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas de código y datos factuales.
- Contexto e idioma: el contexto nativo es de 1.048.576 tokens, pero el rendimiento efectivo en ventanas tan largas no está verificado en la información disponible; los idiomas soportados no se detallan.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de las herramientas asociadas (Qwen Cloud) antes de producción.
- Cuantización: NVFP4 puede degradar la calidad frente al checkpoint BF16; no se publican evaluaciones comparativas de precisión para esta build.
- Repositorio: cero descargas y likes, autor no oficial; la trazabilidad del proceso de cuantización es limitada y conviene validar el checkpoint antes de usarlo en producción.
- Hardware: el formato NVFP4 está optimizado para Blackwell; en otras GPU el rendimiento puede no ser representativo.

## Enlaces

- Hugging Face: https://huggingface.co/Jackrong/Qwen4-35B-A3B-NVFP4
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png

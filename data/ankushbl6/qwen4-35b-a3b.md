# Ankushbl6/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con encoder de visión publicado bajo el identificador Ankushbl6/Qwen4-35B-A3B en Hugging Face. Según la model card, forma parte de la familia Qwen4 y utiliza una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE). El modelo está diseñado para inferencia eficiente en secuencias largas, con una ventana de contexto nativa de 1.048.576 tokens.

La arquitectura declara 35B de parámetros con 3B activados, más 20B de embeddings n-gram y 2B de MTP (multi-token prediction). El repositorio contiene pesos en formato safetensors con un total real de 56.823.261.843 parámetros según los metadatos, y un tamaño de repositorio de 113,7 GB. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada.

El modelo es relevante por su enfoque en eficiencia computacional: la combinación de atención lineal y dispersa reduce el coste de caché en contextos largos, y el uso de embeddings n-gram busca mejorar la calidad sin incrementar el coste de cómputo o memoria del acelerador. La model card menciona compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE y Gated Residual |
| Parametros totales | 35B declarados (56.823.261.843 reales en safetensors, incluyendo embeddings n-gram y MTP) |
| Parametros activos | 3B activados (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal con encoder de visión. El layout de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total. La dimensión oculta es 2048 y el embedding de tokens tiene 248.320 entradas (padded). Incorpora un embedding n-gram de 10.000.000 de bigramas/trigramas en la capa 2, y una capa MTP entrenada con múltiples pasos.

La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64 y una estructura de indexer MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido. El Gated Residual tiene 4 ramas con rango de cuello de botella 256.

La model card indica que el modelo ha pasado por pre-training y post-training, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa más allá de la mención del MTP.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de visión integrado.
- Capacidades de agente de largo horizonte, según la model card, orientadas a tareas sostenidas de productividad.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, mencionado en la model card a través de la API de Qwen Cloud con herramientas integradas oficiales.
- Razonamiento multi-paso y modos de esfuerzo de pensamiento (thinking effort levels) con separación clara entre niveles.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de la conversación sin truncar historiales extensos.
- Generación de código en producción: su soporte de tool calling y su capacidad para desarrollo frontend y herramientas profesionales permiten integrarlo en pipelines de CI/CD para generar, revisar y corregir código.
- Análisis de documentos extensos con imágenes: al combinar encoder de visión y contexto de un millón de tokens, puede procesar informes, contratos o manuales con figuras y tablas en una sola pasada.
- Agentes autónomos de largo horizonte: la model card destaca mejoras en tareas que requieren entrega sostenida, lo que lo hace adecuado para automatización de flujos de trabajo de conocimiento con múltiples pasos e interacciones.
- Asistencia en desarrollo de videojuegos y modelado 3D: puede generar y razonar sobre código y activos en herramientas profesionales, según las capacidades declaradas para entregables visuales y creativos.
- Despliegue autoalojado eficiente: su arquitectura MoE con 3B parámetros activos y atención híbrida reduce el coste de inferencia, lo que lo hace viable para servir en infraestructura propia con vLLM, SGLang o TokenSpeed.
- Procesamiento de imágenes y texto en aplicaciones multimodales: el pipeline image-text-to-text permite construir asistentes que interpretan capturas, diagramas o documentación visual junto con instrucciones textuales.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numéricos en texto. Las referencias mencionadas son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. No se han publicado los valores numéricos de estos benchmarks en la información disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 56.823.261.843 parámetros reales en safetensors y un repositorio de 113,7 GB, la inferencia en precisión completa requeriría múltiples aceleradores de alta memoria; las cuantizaciones no están documentadas.
- GPU recomendadas: no disponible. La model card no especifica GPUs concretas.
- Compatibilidad con GPU de consumo: no disponible. El tamaño del repositorio (113,7 GB) sugiere que no cabe en una única GPU de consumo sin cuantización, pero no se confirma.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. También se menciona la API gestionada de Qwen Cloud.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma familia y Qwen3.8-Flash-Next como predecesor arquitectónico, pero no ofrece tablas comparativas con parámetros, contexto o rendimiento de alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo generativo, es previsible que pueda producir contenido incorrecto, pero no hay datos específicos.
- Limitaciones de contexto o idioma: la ventana de contexto es de 1.048.576 tokens nativos, pero no se especifican los idiomas soportados ni posibles degradaciones en contextos extremos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos exactos del repositorio y de los componentes de terceros.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor del repositorio (Ankushbl6) no coincide con el organizador oficial Qwen; se recomienda verificar la procedencia de los pesos antes de usarlos en producción.
- La model card referencia una API de Qwen Cloud que aún no está disponible ("will be available soon"), por lo que el acceso gestionado no es inmediato.
- No se documentan tipos de cuantización ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Ankushbl6/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Recipe de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/

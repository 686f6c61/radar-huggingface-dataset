# jedi-95/GLM-5.3-Flash-FP4-Local

## Resumen

GLM-5.3-Flash-FP4-Local es un híbrido no oficial publicado por el usuario jedi-95 que combina dos checkpoints públicos de Z.ai y NVIDIA. El decodificador de lenguaje es la versión cuantizada en NVFP4/MXFP8 de NVIDIA, sin modificar bit a bit, mientras que la torre de visión se sustituye por la torre BF16 de precisión completa del modelo original de Z.ai. El resultado es un modelo multimodal de 341.965.141.662 parámetros totales (arquitectura Mixture-of-Experts con 18B activos) que conserva la eficiencia de memoria de la cuantización de 4 bits en el decodificador y recupera la calidad visual del checkpoint sin cuantizar.

El modelo base, GLM-5.3-Flash de Z.ai, es un MoE nativamente multimodal con atención híbrida (sparse + linear), Manifold-Constrained Hyper-Connections (mHC) y hasta 1M tokens de contexto. Acepta entrada de texto, imagen y vídeo, y emite texto. NVIDIA lo comprimió mediante destilación con conciencia de cuantización (QAD) usando NVIDIA Model Optimizer v0.47.0, dejando los expertos enrutados en NVFP4 y la mayoría de proyecciones de atención en MXFP8 o FP8 blockwise.

La relevancia de este repo concreto es que corrige la principal pérdida de calidad de la versión FP4 de NVIDIA: la torre de visión, cuantizada en su release original, se restaura aquí en BF16. El coste en disco es de solo 0,74 GB adicionales (178,16 GB frente a 177,42 GB), lo que lo convierte en una opción atractiva para despliegues que necesiten comprensión de imagen y vídeo de alta fidelidad sin renunciar al rendimiento del decodificador en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida sparse + linear y Manifold-Constrained Hyper-Connections (mHC) |
| Parametros totales | 341.965.141.662 |
| Parametros activos | 18B (según model card del modelo base) |
| Longitud de contexto | hasta 1M tokens |
| Tipos de cuantizacion | Decodificador: NVFP4 (expertos enrutados), MXFP8 y FP8 blockwise (proyecciones de atención); torre de visión: BF16 sin cuantizar |
| Idiomas soportados | en, zh (según metadatos); el modelo base declara en, zh |
| Licencia | nvidia-open-model-agreement (other) |
| Formato de pesos | safetensors (40 shards), librería vllm, config ModelOpt |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura MoE con atención híbrida que combina mecanismos sparse y linear, junto con Manifold-Constrained Hyper-Connections (mHC), una innovación que estabiliza el flujo de información entre capas. Con 320B parámetros totales y 18B activos por token, el modelo está diseñado para ser nativamente multimodal: procesa texto, imagen y vídeo y genera texto. La ventana de contexto alcanza 1M tokens.

El proceso de cuantización de NVIDIA se realizó con NVIDIA Model Optimizer v0.47.0 mediante destilación con conciencia de cuantización (QAD), que recupera parte de la calidad perdida por la compresión. Según la model card, los expertos enrutados quedan en NVFP4 y la mayoría de proyecciones de atención en MXFP8 o FP8 blockwise, reduciendo el peso de ~328 GB a ~166 GiB. NVIDIA reporta 91,3% en GPQA Diamond y 92,4% en ToolEvalBench frente a 92,1% y 91,9% del base BF16. Este repo no reentrena ni recuantiza: copia bit a bit el decodificador de NVIDIA y los 347 tensores BF16 de la torre de visión de Z.ai (1,127 GB), eliminando los 547 tensores cuantizados de visión y regenerando el índice de safetensors (294.841 tensores, 178.158.216.344 bytes).

## Capacidades

- Generación de texto y razonamiento multistep con hasta 1M tokens de contexto.
- Comprensión de imagen y vídeo (pipeline image-text-to-text) con torre de visión BF16 de precisión completa.
- Razonamiento matemático y generación de código (capacidades heredadas del modelo base).
- Soporte de tool calling y function calling (ToolEvalBench reportado por NVIDIA).
- Capacidades de agente y razonamiento multi-step.
- Multilingüe limitado a inglés y chino según metadatos.
- Modo de razonamiento extendido (thinking) heredado del modelo base.
- Cuantización FP4 del decodificador para despliegue eficiente en memoria.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede procesar PDFs escaneados, gráficos y tablas combinando la torre de visión BF16 con el contexto largo de 1M tokens para razonar sobre documentos extensos.
- Atención al cliente multimodal: gestiona conversaciones multi-turno con adjuntos de imagen (capturas, fotos de producto) manteniendo contexto prolongado gracias a la ventana de 1M tokens.
- Generación de código en producción: el soporte de tool calling y el rendimiento en ToolEvalBench (92,4%) lo hacen adecuado para integrarse en pipelines de CI/CD y asistentes de código.
- Análisis de vídeo para monitorización: la entrada de vídeo junto con la torre de visión sin cuantizar permite tareas de descripción y detección de eventos en secuencias.
- Agentes autónomos con razonamiento multi-step: la combinación de contexto largo, tool calling y modo thinking permite construir agentes que planifican y ejecutan tareas complejas.
- Investigación en visión-lenguaje: al mantener la torre BF16 original de Z.ai, es útil para experimentos que requieran fidelidad visual máxima sin renunciar a un decodificador eficiente en 4 bits.
- Despliegue en clústeres con VRAM limitada: el decodificador NVFP4 reduce el peso a ~166 GiB, permitiendo servir el modelo en configuraciones multi-GPU más asequibles que el BF16 completo.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de NVIDIA para su release FP4 (decodificador cuantizado, torre de visión cuantizada). No se han publicado resultados específicos de este híbrido con torre BF16.

| Benchmark | NVIDIA FP4 | Base BF16 (Z.ai) |
|---|---|---|
| GPQA Diamond | 91,3% | 92,1% |
| ToolEvalBench | 92,4% | 91,9% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible para este repo concreto.

## Requisitos de hardware

- VRAM estimada: ~166 GiB de pesos en el decodificador FP4 más la torre de visión BF16 (1,127 GB), más overhead de activaciones y KV cache para contexto largo.
- GPU recomendadas: clústeres multi-GPU con H100 (80 GB) o H200; se necesitan al menos 3 GPU de 80 GB solo para pesos, más margen para contexto y activaciones.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) ni en configuraciones de una sola GPU consumer.
- Opciones de despliegue: vLLM (librería declarada), con soporte ModelOpt/NVFP4; llama.cpp y Ollama no soportan NVFP4 de forma nativa para este tamaño.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-FP4-Local (este repo) | 342B | 18B | 1M | nvidia-open-model-agreement | Hugging Face |
| nvidia/GLM-5.3-Flash-FP4-Local | 342B | 18B | 1M | nvidia-open-model-agreement | Hugging Face |
| zai-org/GLM-5.3-Flash (BF16) | ~320B | 18B | 1M | no disponible | Hugging Face |

La diferencia principal frente al release de NVIDIA es la torre de visión en BF16 (mayor fidelidad visual, +0,74 GB en disco). Frente al base BF16 de Z.ai, este repo ofrece un decodificador en 4 bits con menor huella de memoria a costa de una ligera pérdida de precisión en el decodificador (según los benchmarks de NVIDIA).

## Limitaciones y advertencias

- Es un híbrido no oficial: no está validado por NVIDIA ni por Z.ai, y la licencia nvidia-open-model-agreement puede imponer restricciones al uso comercial que deben revisarse.
- Los benchmarks reportados corresponden al release FP4 de NVIDIA, no a este híbrido con torre BF16; el rendimiento real puede diferir.
- Idiomas limitados a inglés y chino según metadatos; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos de gran escala, especialmente en contextos largos.
- La cuantización NVFP4 del decodificador puede degradar tareas sensibles a precisión numérica (matemáticas finas, código de baja tolerancia).
- Requiere hardware de gama alta (múltiples GPU de 80 GB); no es desplegable en consumer.
- El contexto de 1M tokens implica coste elevado de KV cache y posible degradación en el extremo de la ventana.
- Solo 44 descargas y 0 likes en el momento de la ficha: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/jedi-95/GLM-5.3-Flash-FP4-Local
- Modelo base NVIDIA: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Modelo base Z.ai: https://huggingface.co/zai-org/GLM-5.3-Flash
- Blog de Z.ai: https://z.ai/blog/glm-5.3-flash
- Informe técnico: https://arxiv.org/abs/2602.15763
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/

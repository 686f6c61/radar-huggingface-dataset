# jedi-95/GLM-5.3-Flash-FP4-Local

## Resumen

GLM-5.3-Flash-FP4-Local es una mezcla no oficial de dos checkpoints públicos construida por el usuario jedi-95. El decodificador de lenguaje procede íntegro de `nvidia/GLM-5.3-Flash-FP4-Local`, cuantizado con NVIDIA Model Optimizer, y la torre de visión se sustituye por la versión BF16 completa de `zai-org/GLM-5.3-Flash`. El resultado es un modelo multimodal de imagen, vídeo y texto que conserva la compresión FP4 en el decodificador, donde reside la ganancia de tamaño y rendimiento, y recupera precisión plena en la parte visual.

El modelo base, GLM-5.3-Flash de Z.ai, es un Mixture-of-Experts nativamente multimodal con 320B parámetros totales y 18B activos, arquitectura híbrida de atención dispersa y lineal con Manifold-Constrained Hyper-Connections (mHC) y hasta 1M tokens de contexto. Admite entrada de texto, imagen y vídeo, y genera texto.

La relevancia de esta ficha radica en que documenta una intervención quirúrgica sobre un checkpoint cuantizado: se reemplazan 547 tensores de visión cuantizados por 347 tensores BF16, sin tocar ningún tensor del decodificador. El resultado ocupa 178,3 GB en disco frente a los 177,42 GB de la versión de NVIDIA, con un incremento de 0,74 GB a cambio de una torre visual a plena precisión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención dispersa + lineal) con mHC; torre de visión BF16 |
| Parametros totales | 341.965.141.662 (~342B según safetensors; 320B declarados en la model card del base) |
| Parametros activos | 18B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | Decodificador: NVFP4 (expertos enrutados), MXFP8 y FP8 blockwise (proyecciones de atención); visión: BF16 sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | nvidia-open-model-agreement (etiquetada como "other") |
| Formato de pesos | safetensors (40 shards), más `tensors/native-QB.safetensors` y `model-inputscales.safetensors` |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura Mixture-of-Experts con atención híbrida que combina mecanismos dispersos y lineales, e incorpora Manifold-Constrained Hyper-Connections (mHC). La torre de visión procesa imágenes y vídeo y se fusiona con el decodificador de texto para producir salida textual. El checkpoint de NVIDIA aplica quantización-aware distillation (QAD) con `nvidia-modelopt` v0.47.0: los expertos enrutados pasan a NVFP4, la mayoría de proyecciones de atención a MXFP8 o FP8 blockwise, y los pesos resultantes suman aproximadamente 166 GiB frente a los ~328 GB del modelo BF16.

Esta variante concreta no entrena ni re-cuantiza nada: copia byte a byte el decodificador de NVIDIA y la torre visual BF16 de Z.ai, y regenera el índice de safetensors (294.841 tensores, `total_size` de 178.158.216.344 bytes). Según la model card, NVIDIA "actualizó durante la destilación" las lineales MLP y merger de visión en lugar de entrenarlas con el objetivo QAD, y las proyecciones de atención visual fueron "una selección de la fuente fijada"; de ahí que esta mezcla restaure la torre original. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de texto, imagen y vídeo.
- Comprensión de imágenes y vídeo con torre visual a plena precisión BF16.
- Razonamiento matemático y generación de código (capacidades heredadas del base GLM-5.3-Flash).
- Soporte de tool calling y function calling, con ToolEvalBench reportado por NVIDIA.
- Capacidades multilingües limitadas a inglés y chino.
- Contexto largo de hasta 1M tokens para conversaciones y documentos extensos.
- Despliegue optimizado para vLLM con pesos cuantizados NVFP4/MXFP8/FP8.

## Casos de uso

- Análisis de documentos técnicos con imágenes: el modelo procesa diagramas, tablas y texto en una sola pasada gracias a su ventana de 1M tokens, adecuado para manuales e informes extensos.
- Inspección visual de calidad en pipelines industriales: la torre BF16 preserva detalle fino en imágenes, útil para detectar defectos donde la cuantización visual degradaría la precisión.
- Asistentes de atención al cliente multimodal: gestiona conversaciones multi-turno con contexto largo e incorpora capturas o fotos enviadas por el usuario.
- Generación de código asistida con contexto de repositorio: el soporte de tool calling permite integrarlo en pipelines de CI/CD para revisión y autocompletado.
- Procesamiento de vídeo para resumen y descripción: admite entrada de vídeo y genera descripciones textuales, aplicable a indexación de archivos audiovisuales.
- Investigación en visión-lenguaje: al mantener la torre visual sin cuantizar, sirve como referencia para estudiar el impacto de la cuantización en tareas visuales frente a la versión de NVIDIA.
- Despliegue en clústeres con GPU Blackwell: los pesos NVFP4 aprovechan el hardware de cuarta generación para inferencia de bajo coste con contexto largo.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card y corresponden al checkpoint de NVIDIA (decodificador FP4), no a esta mezcla con torre BF16:

| Benchmark | NVIDIA FP4 | Base BF16 |
|---|---|---|
| GPQA Diamond | 91,3% | 92,1% |
| ToolEvalBench | 92,4% | 91,9% |

No se han publicado resultados de benchmarks específicos para esta mezcla ni métricas de visión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 178,3 GB en disco; en FP4 se requiere del orden de 180 GB de VRAM para cargar los pesos completos, más overhead de KV cache para contexto largo.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) por el soporte nativo de NVFP4; H100/H200 para variantes MXFP8/FP8.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) en su configuración completa; requeriría sharding multi-GPU o cuantización adicional no incluida.
- Opciones de despliegue: vLLM (librería declarada), con soporte de `modelopt`; no se documenta compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-FP4-Local (esta mezcla) | ~342B totales, 18B activos | 1M | nvidia-open-model-agreement | Hugging Face |
| nvidia/GLM-5.3-Flash-FP4-Local | ~342B totales, 18B activos | 1M | nvidia-open-model-agreement | Hugging Face |
| zai-org/GLM-5.3-Flash (BF16) | 320B totales, 18B activos | 1M | no disponible | Hugging Face |

La diferencia clave frente a la versión de NVIDIA es la torre visual BF16 (347 tensores, 1,127 GB frente a 547 tensores, 0,391 GB) y un incremento de 0,74 GB en disco. Frente al base BF16 de Z.ai, esta mezcla mantiene el decodificador comprimido a ~166 GiB, reduciendo sustancialmente los requisitos de memoria.

## Limitaciones y advertencias

- Modelo no oficial: es una mezcla de dos checkpoints, no una publicación de Z.ai ni de NVIDIA; no hay garantía de soporte ni de estabilidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin datos específicos de mitigación en esta variante.
- Licencia `nvidia-open-model-agreement`: verificar las condiciones de uso comercial antes de desplegar en producción, ya que la etiqueta "other" exige revisar el acuerdo completo.
- La cuantización FP4 del decodificador puede degradar tareas sensibles a precisión numérica; los benchmarks disponibles muestran una ligera caída en GPQA Diamond frente al BF16.
- Requiere hardware Blackwell para aprovechar NVFP4; en GPUs sin soporte nativo el rendimiento puede degradarse.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/jedi-95/GLM-5.3-Flash-FP4-Local
- Modelo base cuantizado: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Blog de Z.ai: https://z.ai/blog/glm-5.3-flash
- Informe técnico: https://arxiv.org/abs/2602.15763
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer

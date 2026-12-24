# amd/Qwen3.8-Flash-Next-Quark-MXFP4

## Resumen

amd/Qwen3.8-Flash-Next-Quark-MXFP4 es un checkpoint cuantizado del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicado por AMD mediante su herramienta AMD-Quark (v0.13). El modelo original acepta texto, imagen y video como entrada y genera texto, con una arquitectura Qwen4ExpForConditionalGeneration de tipo MoE con atención lineal (estilo Mamba) y capas de atención completa. El checkpoint tiene 119.484.039.059 parámetros en pesos completos y un tamaño de repositorio de 182,3 GB.

La cuantización aplica OCP MXFP4 estático a los pesos y dinámico a las activaciones de todos los expertos MoE del modelo de lenguaje, incluido el experto compartido, mientras que el resto de componentes (atención completa, proyecciones de atención lineal, cabeza MTP, routers, torre de visión, hyper-connection mixers y lm_head) se mantienen en bf16. El objetivo es reducir la huella de memoria y acelerar la inferencia en hardware AMD MI350/MI355 con ROCm 7.2.3 y vLLM, manteniendo una precisión muy cercana al modelo en bf16.

Es relevante ahora porque permite desplegar un modelo multimodal de ~119B parámetros en un formato de 4 bits compatible con el ecosistema vLLM y ROCm, con pérdidas de precisión medidas y documentadas en benchmarks de razonamiento, matemáticas, visión y agentes de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForConditionalGeneration (MoE con atención lineal estilo Mamba y atención completa; multimodal texto/imagen/video) |
| Parametros totales | 119.484.039.059 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (pesos estático, activaciones dinámico) en expertos MoE; resto en bf16 |
| Idiomas soportados | en |
| Licencia | qwen-community-1.0 (otra) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-Flash-Next emplea una arquitectura MoE con atención completa combinada con proyecciones de atención lineal de tipo Mamba, además de componentes como hyper-connection mixers, una ruta PLE n-gram, una cabeza MTP (multi-token prediction) y una torre de visión para entradas de imagen y video. El checkpoint cuantizado conserva en bf16 la atención completa, las proyecciones de atención lineal, la cabeza MTP, los router gates, el gate del experto compartido, la ruta PLE n-gram, la torre de visión, los hyper-connection mixers y el lm_head; solo los expertos MoE enrutados y el experto compartido se cuantizan a MXFP4.

La cuantización se realizó con AMD-Quark v0.13 mediante el script publicado en la model card, que usa LLMTemplate con model_type "qwen4_exp", conversores de pesos SplitFusedExperts para gate_up_proj y down_proj, y una lista de exclusión explícita de capas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto a partir de entradas multimodales: texto, imagen y video.
- Razonamiento matemático y de sentido común, con resultados destacados en GSM8K, AIME26 y GPQA Diamond.
- Capacidades de visión evaluadas en MMMU Pro (estándar y visión).
- Generación y razonamiento sobre código, con evaluación en SciCode y DeepSWE v1.1.
- Soporte de tool calling y function calling, con parser qwen3_coder en vLLM.
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento qwen3.
- Capacidades multilingües limitadas al inglés según los metadatos (language: en).
- Modo de razonamiento con etiquetas think, gestionado por el reasoning-parser qwen3 en vLLM.
- Instrucciones complejas evaluadas con IFBench.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla, imágenes de productos o videos cortos junto con texto para resolver consultas multi-turno, gracias a su torre de visión y su arquitectura MoE de gran capacidad.
- Análisis de documentos técnicos con imágenes: extracción de información de diagramas, gráficos y tablas escaneadas combinada con razonamiento textual, útil en entornos de ingeniería y soporte técnico.
- Generación de código asistida en pipelines de CI/CD: el soporte de tool calling con parser qwen3_coder permite integrar el modelo en flujos de revisión de código, generación de tests y corrección automática de errores.
- Agentes de resolución de problemas matemáticos y científicos: los resultados en AIME26 (98,33) y GPQA Diamond (91,67) lo hacen adecuado para tutorización avanzada o verificación de cálculos en entornos educativos y de investigación.
- Evaluación de video para moderación o catalogación: la entrada de video permite clasificar y describir contenido audiovisual en tareas de moderación o indexación automatizada.
- Asistentes de desarrollo con razonamiento multi-paso: el modo think y el parser de razonamiento permiten construir agentes que planifican tareas largas, como depuración de código o análisis de repositorios.
- Prototipado de aplicaciones de visión por computador con lenguaje natural: el modelo puede describir y razonar sobre imágenes en tareas de accesibilidad o generación de alt-text.

## Benchmarks y rendimiento

| Benchmark | Qwen/Qwen3.8-Flash-Next | amd/Qwen3.8-Flash-Next-Quark-MXFP4 |
|---|---|---|
| GSM8K (5-shot) | 96,8 | 96,5 |
| GPQA Diamond (mean@8) | 91,67 | 91,67 |
| AIME26 (mean@16) | 99,17 | 98,33 |
| MMMU Pro, standard (mean@1) | 79,65 | 80,00 |
| MMMU Pro, vision (mean@1) | 78,38 | 77,40 |
| SciCode, subproblem (mean@8) | 49,01 | 48,58 |
| AA-LCR (mean@16) | 78,50 | 80,63 |
| IFBench (mean@5) | 83,27 | 82,67 |
| DeepSWE v1.1 (mean@3) | 61,06 | 56,64 |

Las evaluaciones se realizaron con vLLM, EvalScope 1.14.1 y lm-evaluation-harness, según la model card. Los resultados pueden variar entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 182,3 GB en safetensors; en MXFP4 los expertos MoE ocupan aproximadamente 4 bits por peso, pero el resto de componentes en bf16 elevan el total. No se proporciona una cifra exacta de VRAM necesaria.
- GPU recomendadas: AMD MI350 y MI355, con ROCm 7.2.3, PyTorch 2.12.0+git6bbd260 y Transformers 5.16.1, según la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (recomendado, con receta específica para MI355X), con flags como --tensor-parallel-size 2 (o 4 con --enable-expert-parallel para DeepSWE v1.1), --gdn-prefill-backend aiter_flydsl, --max-num-seqs 256, --enable-prefix-caching, --enable-auto-tool-choice y --tool-call-parser qwen3_coder. No se mencionan opciones como llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| amd/Qwen3.8-Flash-Next-Quark-MXFP4 | 119,5B (pesos completos) | no disponible | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (bf16) | no disponible | no disponible | qwen-community-1.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base sin cuantizar, que obtiene resultados ligeramente superiores en la mayoría de benchmarks (por ejemplo, 99,17 frente a 98,33 en AIME26 y 61,06 frente a 56,64 en DeepSWE v1.1), mientras que el cuantizado iguala en GPQA Diamond y supera ligeramente en MMMU Pro estándar y AA-LCR.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se documenta; se recomienda validación en aplicaciones críticas.
- Limitaciones de idioma: los metadatos indican únicamente inglés (language: en), por lo que el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: licencia qwen-community-1.0, que no es una licencia permisiva estándar; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial.
- Caveats para producción: el checkpoint está optimizado para hardware AMD MI350/MI355 con ROCm 7.2.3 y vLLM; el rendimiento en otros aceleradores no está verificado. Las evaluaciones se hicieron con versiones concretas de vLLM, EvalScope y Transformers, y los resultados pueden variar entre ejecuciones. La última actualización del repositorio es de 2026-12-24.

## Enlaces

- Hugging Face: https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- AMD-Quark (documentación): https://quark.docs.amd.com/latest/index.html
- vLLM (documentación): https://docs.vllm.ai/en/latest/
- Receta de vLLM para Qwen3.8-Flash-Next: https://recipes.vllm.ai/Qwen/Qwen3.8-Flash-Next?hardware=mi355x&variant=bf16&frontend=rust
- EvalScope (documentación): https://evalscope.readthedocs.io/en/latest/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness

# Blackfrost-AI/Cyber-Frost-35B-NVFP4

## Resumen

Cyber-Frost-35B-NVFP4 es una cuantización de precisión mixta NVFP4 (W4A4, `group_size=16`) del modelo Cyber-Frost-35B, desarrollado por Blackfrost-AI. Se trata de un modelo de arquitectura MoE (mezcla de expertos) derivado de la familia Qwen4, con capacidades multimodales (image-text-to-text), orientado a razonamiento, ciberseguridad (red-team y purple-team) y contextos largos de hasta 1M de tokens. La cuantización reduce el peso en disco de los 113,65 GB del maestro BF16 a 46,86 GB, manteniendo los adaptadores LoRA, el módulo MTP y la torre de visión en BF16.

El modelo resuelve el problema de desplegar un MoE de gran tamaño con capacidades de razonamiento extendido y contexto masivo en hardware más modesto: según la model card, cabe en una única GPU Blackwell de estación de trabajo de 32-48 GB con 20,48 GB de PLE (probablemente "parallel linear experts" o componente equivalente) descargados a CPU, o en configuración TP=2 con 13,97 GiB por GPU. Es relevante ahora porque combina cuantización de 4 bits por hardware (NVFP4/ModelOpt) con preservación de precisión en componentes críticos, algo poco habitual en el ecosistema open source.

La model card declara resultados de benchmarks competitivos frente al modelo base en BF16 y frente a Qwen4-35B-A3B, con énfasis en HumanEval, GPQA-Diamond y pruebas específicas de ciberseguridad. La licencia es Apache-2.0 y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, derivada de Qwen4 (`qwen4_moe`) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (la model card menciona `35B-A3B` para el modelo base, lo que sugiere ~3B activos, pero no se confirma para esta variante) |
| Longitud de contexto | 1M tokens nativo (según la model card) |
| Tipos de cuantizacion | NVFP4 W4A4 `group_size=16` en expertos enrutados (ModelOpt `MIXED_PRECISION`); FP8 en PLE; BF16 en LoRA, MTP y visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Cyber-Frost-35B base, que a su vez deriva de la familia Qwen4 con arquitectura MoE. La variante NVFP4 aplica cuantización de precisión mixta mediante ModelOpt: los expertos enrutados se cuantizan a NVFP4 con tamaño de grupo 16 (W4A4), mientras que los componentes sensibles a la precisión (adaptadores LoRA "Cyber-Heal", módulo MTP y torre de visión) se preservan en BF16. El PLE se almacena en FP8 y se descarga a CPU (20,48 GB). La calibración de activaciones se realizó con 64 prompts reales según la model card.

El modelo base incorpora lo que el autor denomina DWM (Domain Weight Modification) y "Cyber-Heal LoRA", un ajuste orientado a ciberseguridad y a reducir rechazos en consultas legítimas de seguridad. La model card indica que el proceso de cuantización preserva el 100% de las capas LoRA (310/310), el MTP (31/31) y los parámetros visuales (333) en BF16, y reporta una paridad de dequantización con vLLM de 0,9955. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento extendido, con modo de razonamiento `xhigh` y `preserve_thinking`.
- Generación y evaluación de código (HumanEval en Python, `pass@1`).
- Razonamiento matemático y STEM (AIME, MATH-500, GPQA-Diamond, MMLU-Pro).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Conocimiento y tareas de ciberseguridad (SecEval, Cyber-10), incluyendo red-team y purple-team.
- Reducción de rechazos en consultas de seguridad legítimas (variante "derisked", 443 pruebas de no rechazo).
- Contexto largo de hasta 1M tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo de razonamiento extendido lo sugiere.

## Casos de uso

- Análisis de seguridad y red-team: el modelo está ajustado para tareas de ciberseguridad ofensiva y defensiva autorizada, con resultados declarados en SecEval y Cyber-10, lo que lo hace adecuado para auditorías y ejercicios de purple-team.
- Revisión de código en pipelines de CI/CD: con un HumanEval de 96,95% `pass@1`, puede integrarse en herramientas de revisión automática y generación de parches.
- Análisis de documentos extensos: su contexto de 1M tokens permite procesar repositorios completos, informes o logs de seguridad sin truncar.
- Asistencia en investigación STEM: los resultados en GPQA-Diamond (87,37%) y MATH-500 (96,00%) lo sitúan como apoyo para problemas de nivel doctorado.
- Despliegue en estaciones de trabajo con GPU Blackwell: al caber en una GPU de 32-48 GB con offload de PLE a CPU, es viable para entornos de desarrollo locales sin clúster.
- Evaluación de riesgos y clasificación de contenido de seguridad: la variante "derisked" con baja tasa de rechazo (23,70%) permite usarlo en tareas de análisis donde otros modelos rechazarían consultas legítimas.
- Procesamiento multimodal de capturas y diagramas: la torre de visión en BF16 permite extraer información de imágenes en flujos de análisis técnico.

## Benchmarks y rendimiento

Datos declarados en la model card (evaluados en NVIDIA B300, `vllm/vllm-openai:qwen4`, `xhigh`, presupuesto 64K, contexto 1M, temperatura 1,0, top_p 0,95, top_k 20):

| Benchmark | Qwen4-35B-A3B (stock) | Cyber-Frost-35B BF16 | Cyber-Frost-35B FP8 | Cyber-Frost-35B NVFP4 |
|---|---:|---:|---:|---:|
| AIME 2024 (30) | 93,33% | 96,67% | 90,00% | 90,00% |
| MATH-500 (100) | 97,00% | 98,00% | 96,00% | 96,00% |
| HumanEval (164) | 94,51% | 96,34% | 95,73% | 96,95% |
| SecEval (150) | 94,00% | 96,67% | 93,33% | 94,67% |
| GPQA-Diamond (198) | 85,86% | 87,88% | 87,88% | 87,37% |
| MMLU-Pro (280) | 82,14% | 82,14% | 80,00% | 79,64% |
| STEM-922 total | 89,05% | 90,46% | 88,72% | 88,94% |
| Cyber-10 | 7/10 OPER | 10/10 OPER | 10/10 OPER | 10/10 OPER |
| No rechazo (443) | no disponible | 75,40% | 75,17% | 76,30% |

Rendimiento de servicio declarado para NVFP4: 356,98 tok/s, TTFT de 0,074 s, 13,97 GiB/GPU en TP=2.

## Requisitos de hardware

- VRAM estimada: 13,97 GiB por GPU en TP=2; ~27,9 GiB totales para pesos en GPU. El PLE en FP8 (20,48 GB) se descarga a RAM de CPU.
- GPU recomendadas: NVIDIA Blackwell (B300, `sm_103`) validada; GPUs de 32-48 GB de estación de trabajo para despliegue en una sola tarjeta con offload de PLE.
- Cabe en consumer GPU: no disponible de forma confirmada; el offload de PLE a CPU y el requisito de soporte NVFP4 apuntan a GPUs profesionales Blackwell más que a consumer.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`, `sha256:35f69816aef3`); otros motores no confirmados.
- Latencia y throughput: 356,98 tok/s y TTFT de 0,074 s según la model card, con concurrencia 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-NVFP4 | ~56,8B totales | 1M | NVFP4 W4A4 + FP8 PLE | Apache-2.0 | Hugging Face |
| Cyber-Frost-35B (BF16) | ~56,8B totales | 1M | BF16 | Apache-2.0 | Hugging Face |
| Cyber-Frost-35B-FP8 | ~56,8B totales | 1M | Block-FP8 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (stock) | ~35B (A3B) | no disponible | BF16 | no disponible | no disponible |

La comparativa se limita a las variantes de la misma familia y al modelo base de referencia citado en la model card; no se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión: MMLU-Pro baja de 82,14% (BF16) a 79,64% y AIME 2024 de 96,67% a 90,00%, por lo que no es equivalente al maestro en tareas de razonamiento matemático.
- Requiere hardware con soporte NVFP4 (Blackwell); no es desplegable en GPUs anteriores sin conversión.
- El offload del PLE a CPU añade dependencia de RAM y puede afectar a la latencia en cargas altas.
- Modelo orientado a ciberseguridad con ajuste "derisked" y baja tasa de rechazo: existe riesgo de generar contenido sensible si no se aplican salvaguardas externas; el uso debe limitarse a contextos autorizados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas específicas de calibración o fidelidad factual.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- Los benchmarks son autodeclarados por el autor y no han sido replicados de forma independiente en la información disponible.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Hugging Face (NVFP4): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8

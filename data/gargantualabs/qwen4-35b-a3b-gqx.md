# GargantuaLabs/Qwen4-35B-A3B-GQX

## Resumen
GargantuaLabs/Qwen4-35B-A3B-GQX es una cuantización de precisión mixta (`NVFP4 + FP8`) del modelo Qwen/Qwen4-35B-A3B, desarrollada por Gargantua Labs mediante su pipeline GQX. El modelo base es un transformer Mixture-of-Experts (MoE) de 35B de parámetros totales y 3B activos, con capacidades de imagen-texto a texto (pipeline `image-text-to-text`).

La relevancia de esta versión radica en su estrategia de cuantización sensible a la sensibilidad de cada capa: asigna NVFP4 (W4A4, grupo 16) a 26 de las 40 capas de expertos MoE y mantiene las 14 capas de mayor sensibilidad en FP8 (E4M3), calibrado sobre 10.49M de tokens. El checkpoint resultante ocupa 51.81 GB, lo que permite desplegar el modelo con contexto nativo de 1M de tokens en una única GPU Blackwell de 96 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 40 capas de expertos |
| Parámetros totales | 35B (según nombre del modelo; no verificado) |
| Parámetros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | 1,048,576 tokens (1M nativo) |
| Tipos de cuantización | ModelOpt MIXED_PRECISION: NVFP4 (W4A4, group size 16) en 26 capas MoE + FP8 (E4M3) en 14 capas MoE sensibles |
| Idiomas soportados | no disponible (evaluado en inglés y tailandés, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards, 51.81 GB total) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts con 40 capas de expertos, del cual se desconocen los detalles exactos de entrenamiento en la información proporcionada. La versión GQX es una cuantización post-entrenamiento (PTQ) exportada en formato estándar ModelOpt `MIXED_PRECISION` para compatibilidad directa con vLLM sin kernels personalizados ni flags especiales.

La innovación técnica del pipeline GQX es la asignación de precisión sensible a la sensibilidad: en lugar de aplicar PTQ uniforme a todas las capas, se seleccionan las 14 capas MoE de mayor sensibilidad para mantenerlas en FP8 (E4M3), mientras que las 26 restantes se cuantizan en NVFP4. La calibración se realizó sobre 10.49M de tokens diversos (código, razonamiento, tool use, contexto largo y multilingüe, con 99.96% de cobertura de expertos). El resultado es un checkpoint de 51.81 GB distribuido en 4 safetensors shards.

## Capacidades
- Generación de texto e inferencia multimodal (pipeline `image-text-to-text`)
- Razonamiento complejo y razonamiento multi-paso
- Generación de código (evaluado en DeepSWE)
- Uso de herramientas / herramienta de terminal (evaluado en Terminal-Bench 2.1)
- Soporte de tool calling y function calling (evaluado en dominio Tool/JSON)
- Contexto largo nativo de 1M de tokens
- Capacidades multilingües (evaluado en tailandés y multilingual)
- Compatibilidad con vLLM stock sin flags de cuantización personalizados
- Despliegue en GPUs Blackwell (SM100/SM103)

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo coherencia en hilos extensos.
- Generación de código en producción: soporta tool calling y muestra 58.93% en DeepSWE (66/112 tareas), adecuándose a pipelines de agentes de código y CI/CD.
- Agentes autónomos de terminal: 75.00% en Terminal-Bench 2.1 (66/88 tareas) lo hace apto para tareas de ejecución de comandos y automatización de sistemas.
- Análisis de documentos extensos: con 1M de tokens de contexto, puede procesar manuales técnicos, expedientes legales o repositorios completos en una sola pasada.
- Inferencia multimodal: al ser un modelo image-text-to-text, sirve para descripción de imágenes, extracción de información de capturas y análisis visual asistido.
- Despliegue en una sola GPU: su tamaño de 51.81 GB permite servir el modelo con contexto completo en una GPU Blackwell de 96 GB (RTX PRO 6000, B200, B300), reduciendo costes de infraestructura.
- Razonamiento con estricto control de formato: el dominio Tool/JSON tiene un KL de 0.03497, lo que lo hace adecuado para pipelines que exigen salidas estructuradas.

## Benchmarks y rendimiento

OpenEvals Local AI Intelligence Index v0.1 (evaluación propia, pendiente de verificación oficial):

| Modelo | Motor | Precisión / Formato | Tamaño | DeepSWE (113 tareas) | Terminal-Bench 2.1 (88 tareas) | Index v0.1 |
|---|---|---|---:|---:|---:|---:|
| GargantuaLabs/Qwen4-35B-A3B-GQX (pre-eval) | vLLM | ModelOpt NVFP4 + FP8 | 51.81 GB | 58.93% (66/112) | 75.00% (66/88) | 66.96 |
| nvidia/Qwen4-35B-NVFP4 | vLLM | ModelOpt NVFP4 | 46.92 GB | 57.6% | 72.7% | 65.15 |
| Qwen4 ThinkingCap NVFP4 | vLLM | ModelOpt NVFP4 | ~47 GB | 53.2% | 73.9% | 63.55 |
| Qwen4 FP8 (API oficial, high) | API | FP8 | — | 53.8% | 68.2% | 61.00 |

Fidelidad de logits frente a referencia BF16 (7,725 tokens evaluados, KL en FP64):

| Modelo | KL global | Coding | Tool/JSON | Reasoning | Long Context | Thai | Multilingual | Top-1 Agree | UTF-8 U+FFFD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GargantuaLabs/Qwen4-35B-A3B-GQX | 0.08265 | 0.04285 | 0.03497 | 0.02680 | 0.06765 | 0.11607 | 0.12805 | 87.81% | 0 |
| nvidia/Qwen4-35B-NVFP4 | 0.10397 | 0.06266 | 0.04405 | 0.04583 | 0.08485 | 0.16830 | 0.13082 | 86.17% | 0 |

Metodología: evaluado con el arnés Pi 1.10.0, contexto de 262,144 tokens, `timeout_multiplier=2.5` y la imagen stock `vllm/vllm-openai:qwen4` sobre Blackwell. Los resultados son autodeclarados por Gargantua Labs (Repeat 1, 201 tareas) antes de verificación oficial; las puntuaciones de competidores provienen del leaderboard oficial de OpenEvals a 2026-12-25.

## Requisitos de hardware
- VRAM estimada: el checkpoint ocupa 51.81 GB, por lo que requiere al menos ~52 GB de VRAM para cargar los pesos, más la caché KV para el contexto deseado.
- GPU recomendadas: NVIDIA Blackwell (SM100/SM103) de 96 GB, como RTX PRO 6000 96 GB, B200 o B300, permitiendo el contexto nativo completo de 1M tokens.
- No cabe en GPUs consumer convencionales (RTX 4090 de 24 GB u similares) por el tamaño del checkpoint.
- Opciones de despliegue: vLLM stock (`vllm/vllm-openai:qwen4`) sin flags de cuantización personalizados; requiere hardware Blackwell para NVFP4.
- Latencia y throughput: no disponible en la información proporcionada.
- El arnés de evaluación usó `cpus=8 / 32 GiB` en tareas `torch-*`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Index v0.1 | Tamaño | Formato | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|---|
| GargantuaLabs/Qwen4-35B-A3B-GQX | 35B (3B activos) | 1M | 66.96 (pre-eval) | 51.81 GB | NVFP4 + FP8 | Apache 2.0 | Hugging Face |
| nvidia/Qwen4-35B-NVFP4 | 35B (3B activos) | 1M | 65.15 | 46.92 GB | NVFP4 | no disponible | vLLM / HF |
| Qwen4 ThinkingCap NVFP4 | 35B (3B activos) | no disponible | 63.55 | ~47 GB | NVFP4 | no disponible | vLLM / HF |
| Qwen4 FP8 (API oficial) | no disponible | no disponible | 61.00 | — | FP8 | no disponible | API |

## Limitaciones y advertencias
- Los resultados de benchmark son autodeclarados (pre-evaluación) y no han sido verificados oficialmente por OpenEvals.
- Riesgo de alucinación inherente a modelos cuantizados: aunque la fidelidad de logits frente a BF16 es alta (Top-1 Agree de 87.81%), existe degradación residual en dominios como tailandés (KL 0.11607) y multilingüe (KL 0.12805).
- Requiere hardware Blackwell (SM100/SM103) para la parte NVFP4; no es desplegable en GPUs anteriores sin conversión.
- La ventana de 1M tokens exige gestionar memoria de caché KV; el throughput real con contexto completo no está documentado.
- Esta release es solo PTQ v1; el pipeline QAT/QAD y el motor de inferencia de bajo bit de Gargantua no están incluidos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen tiene sus propios términos que deben revisarse.
- Idiomas oficialmente soportados no disponibles; la evaluación multilingüe se limita a los dominios citados.

## Enlaces
- Hugging Face: https://huggingface.co/GargantuaLabs/Qwen4-35B-A3B-GQX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Gargantua Labs: https://huggingface.co/GargantuaLabs
- Repositorio vLLM: https://github.com/vllm-project/vllm
- NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Leaderboard OpenEvals: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

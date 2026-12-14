# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-bf16 es una conversión en precisión bf16 al formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edición con ablación de rechazos (refusal-ablated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y está orientado exclusivamente a Apple Silicon, ya que MLX es el framework de inferencia de Apple para sus chips M-series. El modelo es de tipo MoE con 35B parámetros totales y 3B activos por token, con una ventana de contexto de 1.048.576 tokens, y es text-only (sin visión).

Su relevancia radica en tres factores: ofrece una alternativa sin censura sobre una arquitectura Qwen4 MoE de última generación, incluye una receta de cuantización medida empíricamente (con datos de perplejidad por precisión) y añade soporte para decodificación especulativa mediante la cabeza de predicción multi-token (MTP) de Qwen. Es, además, uno de los pocos builds MLX publicados con métricas de rendimiento y retención de rechazos documentadas.

El modelo requiere una versión parcheada de mlx-lm (rama `qwen4-moe`, PR ml-explore/mlx-lm#2140) porque la arquitectura `qwen4_moe` no está soportada en la versión estable 0.32.2. Está licenciado bajo Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con hyper-connection mixers y cabeza MTP |
| Parámetros totales | 35B (56.376.690.595 según metadatos del Hub) |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | bf16 (este repo); también 4-bit, 6-bit y 8-bit en repos hermanos |
| Idiomas soportados | no disponible (la model card no lista idiomas; se han probado prompts en turco y ruso en sanity checks) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 16 bits por peso, 111,1 GB en disco |

## Arquitectura y entrenamiento

Se trata de un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, derivado de Qwen/Qwen4-35B-A3B. La arquitectura `qwen4_moe` incorpora cuatro flujos residuales combinados mediante hyper-connection mixers, un detalle relevante porque estos módulos son los más sensibles a la cuantización según las mediciones del autor. El modelo incluye además una cabeza de predicción multi-token (MTP) de una capa MoE con 31 tensores, publicada por Qwen el 2026-12-07, que permite decodificación especulativa: la cabeza propone tokens y el modelo completo los verifica en una sola pasada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La edición "uncensored" consiste en una ablación de rechazos (refusal ablation) sobre el modelo Qwen original; el autor de esta conversión MLX mide la tasa de retención de rechazos en cada precisión, un dato que los editores originales no habían publicado. La receta de cuantización 4-bit mantiene los hyper-connection mixers en bf16, embeddings y `lm_head` en 8-bit, y el resto en grupo de tamaño 32, logrando una perplejidad de 8,926 frente a 8,913 del modelo original en bf16.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens.
- Razonamiento con modo "thinking" activado por defecto en la plantilla de chat (etiquetas think); se puede desactivar con `enable_thinking=False`.
- Generación de código, matemáticas y respuestas estructuradas (JSON) verificadas en los sanity checks del autor.
- Soporte multilingüe parcial: se han validado prompts en turco y ruso, aunque no hay lista oficial de idiomas.
- Decodificación especulativa mediante cabeza MTP, que acelera la generación (hasta 126,3 tok/s con MTP frente a 63,7 tok/s sin él en M3 Ultra).
- Sin capacidades de visión (existe un modelo hermano VL para imágenes).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes o multi-step reasoning más allá del modo thinking.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en un Mac Studio con 512 GB de memoria unificada y ofrece 47 tok/s en bf16, lo que permite desplegar un chatbot privado sin conexión a servicios externos.
- Procesamiento de documentos largos: con 1M tokens de contexto se pueden analizar contratos, informes o bases de código completas en una sola pasada, algo inviable en modelos con ventanas de 8K o 32K.
- Generación de código en local: los sanity checks incluyen prompts de código y JSON, y el modelo puede integrarse en flujos de desarrollo en Apple Silicon sin enviar código a la nube.
- Investigación sobre alineación y censura: al ser una edición con ablación de rechazos, sirve para estudiar el comportamiento del modelo ante prompts sensibles y comparar tasas de rechazo entre precisiones.
- Evaluación de cuantización: los repos hermanos 4-bit, 6-bit y 8-bit permiten comparar perplejidad y velocidad en el mismo hardware, útil para decidir el equilibrio calidad/rendimiento en producción.
- Prototipado de aplicaciones MLX: sirve como referencia para desarrolladores que quieran construir sobre la arquitectura qwen4_moe con el stack de Apple.
- Traducción y generación multilingüe: aunque no hay lista oficial de idiomas, los sanity checks en turco y ruso sugieren capacidad para lenguas distintas del inglés.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad, memoria y perplejidad en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5). La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens.

| Build | Tamaño | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6-bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8-bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

El bf16 de referencia de esta familia es 9,035 ± 0,153, por lo que las diferencias inferiores a un error estándar se consideran ruido. Con MTP activado en oMLX, la velocidad de decodificación sube a 126,3 tok/s (frente a 63,7 tok/s sin MTP) en M3 Ultra con prompt de 4K y thinking desactivado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 113,6 GB de pico en bf16 con contexto de 16K; 38,3 GB en 4-bit; 47,8 GB en 6-bit; 61,6 GB en 8-bit.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). El autor mide en M3 Ultra con 512 GB; no hay datos para M1, M2, M3 Pro/Max ni M4.
- ¿Cabe en GPU consumer? No en GPUs NVIDIA/AMD convencionales: MLX solo funciona en Apple Silicon. En un Mac con 128 GB o más de memoria unificada cabría la versión 4-bit (38,3 GB) y probablemente la 6-bit (47,8 GB); bf16 requiere al menos 128 GB y en la práctica 192 GB o más.
- Opciones de despliegue: `mlx_lm` (rama parcheada `qwen4-moe` del PR ml-explore/mlx-lm#2140) y oMLX. No hay soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 47 tok/s en bf16 y 61,6 tok/s en 4-bit en M3 Ultra; prefill de ~2.550 tok/s a 16K de contexto. Con MTP hasta 126,3 tok/s.
- Requiere `trust_remote_code` porque el tokenizer es código remoto, y `tiktoken` y `xgrammar` como dependencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-bf16 (este) | 35B | 3B | 1.048.576 | Apache 2.0 | MLX, Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B | 3B | no disponible | no disponible | safetensors (formato original) |
| Qwen/Qwen4-35B-A3B | 35B | 3B | 1.048.576 | no disponible | safetensors, múltiples frameworks |
| Versiones 4-bit/6-bit/8-bit del mismo autor | 35B | 3B | 1.048.576 | Apache 2.0 | MLX, Apple Silicon |

La comparación principal es con el modelo base sin editar (Qwen/Qwen4-35B-A3B), que conserva los rechazos y probablemente tiene mejor calibración en temas sensibles, y con las versiones cuantizadas del mismo autor, que sacrifican algo de perplejidad a cambio de menor uso de memoria. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo "uncensored" con ablación de rechazos: puede generar contenido dañino, sesgado o inapropiado que el modelo base rechazaría. No es apto para aplicaciones de cara al público sin filtros adicionales.
- La ablación de rechazos puede degradar la calidad general en tareas benignas; el autor no publica comparativas de calidad frente al modelo original más allá de la perplejidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- La lista de idiomas soportados no está publicada; el soporte multilingüe se infiere de sanity checks limitados (turco, ruso).
- El modo thinking está activado por defecto: con `max_tokens` bajo se puede obtener solo razonamiento y ninguna respuesta final. Hay que pasar `enable_thinking=False` para respuestas directas.
- Requiere una rama no fusionada de mlx-lm (PR #2140); la versión estable 0.32.2 no carga la arquitectura. Esto implica riesgo de rotura en actualizaciones y falta de soporte oficial.
- Solo funciona en Apple Silicon; no hay pesos GGUF ni compatibilidad con CUDA.
- El tokenizer es código remoto, lo que requiere `trust_remote_code` y añade superficie de riesgo de seguridad.
- El repo ocupa 223,8 GB según el Hub (aunque el autor indica 111,1 GB en disco para los pesos); conviene verificar el espacio antes de descargar.
- La cabeza MTP fue entrenada sobre el modelo original, no sobre la edición uncensored; su aceptación se ha medido en este build pero podría no ser óptima.

## Enlaces

- Repo Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama parcheada de mlx-lm: https://github.com/jundot/mlx-lm (rama `qwen4-moe`, commit 7b35ab57159442082a64f0a8282ea61b4940cd17)
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- oMLX: https://github.com/jundot/omlx

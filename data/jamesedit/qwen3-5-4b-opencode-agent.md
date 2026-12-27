# jamesedit/qwen3.5-4b-opencode-agent

## Resumen
Qwen3.5-4B OpenCode Agent es un ajuste fino (fine-tune) de tipo LoRA Plus / LoRA Soup sobre el modelo base Qwen3.5-4B, publicado por el usuario jamesedit. Está orientado a tareas de agente de programación (coding agent) con soporte explícito de tool calling y del flujo de trabajo de OpenCode, además de generación de componentes en Remotion/TSX.

El modelo es multimodal (image-text-to-text), conserva la torre de visión y la cabeza MTP (multi-token prediction) del Qwen3.5-4B original, y se distribuye en precisión completa bfloat16 con safetensors, lo que permite convertirlo a MLX, GGUF, AWQ, EXL2 o FP8 según necesidades. Cuenta aproximadamente 4.660 millones de parámetros totales y está alineado bilingüemente en inglés y tailandés.

Es relevante ahora porque su autor reporta mejoras medibles frente al Qwen3.5-4B base en pruebas de agentes de código (Hard-12 OpenCode) y en generación de código TSX para Remotion, con reducción de latencia y eliminación de bucles degenerados en modo greedy, manteniendo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B (transformer multimodal image-text-to-text con torre de vision y cabeza MTP multi-token prediction) |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 publicado; el autor menciona conversion a MLX 4-bit, GGUF (Q4_K_M), AWQ, EXL2 y FP8 |
| Idiomas soportados | en, th |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16); existe variante GGUF publicada por el autor |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura completa de Qwen/Qwen3.5-4B, incluyendo la torre de visión y la cabeza MTP (15 tensores `mtp.*`), según la model card con paridad de tensores del 100% respecto al modelo base. Está entrenado mediante una técnica que el autor denomina "On-Policy Error Correction" combinada con LoRA+, destilada desde `meta-models/Muse-Glimmer-1.5-30B`, y fusionada mediante LoRA soup (`r8-soup50`, ronda 8).

La model card menciona adicionalmente las etiquetas "lora-soup", "muse-glimmer-distill" y "on-policy", confirmando que el ajuste se realizada con corrección de errores on-policy y fusión de adaptadores. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades
- Generación de texto y código en inglés y tailandés.
- Tool calling / function calling, específicamente orientado a flujos de agentes de programación como OpenCode.
- Generación de componentes en TSX para Remotion (biblioteca de generación de vídeo en React).
- Capacidad multimodal image-text-to-text (entrada de imagen y texto) gracias a la torre de visión preservada.
- Soporte de MTP (multi-token prediction), útil para decodificación especulativa y aceleración de inferencia.
- Alineación específica para corrección de bucles degenerados en decodificación greedy (reportado 0/5 bucles en la ronda 8 frente a 1/5 en ronda 7).
- Multi-step reasoning y uso en agentes conversacionales.

## Casos de uso
- Asistente de programación en editor/IDE: integrado con OpenCode para resolver tareas multi-paso (edición, ejecución, verificación) aprovechando su entrenamiento específico en herramientas.
- Generación de vídeo programático con Remotion: producción de componentes TSX para escenas de vídeo, con métricas reportadas de 0.867 en la métrica del autor y tiempos de 43-46 s, lo que reduce iteraciones.
- Atención al cliente en tailandés/inglés: conversaciones multi-turno bilingües en los dos idiomas soportados, con tool calling para integración en backends.
- Automatización de CI/CD: generación de parches o scripts en pipelines, aprovechando el soporte de function calling.
- Agentes de bajo coste en GPU de consumo: al ser un modelo de ~4,7 B en bf16, puede cuantizarse a Q4_K_M y ejecutarse en una RTX 4050 de 6 GB según los benchmarks del autor.
- Procesamiento de capturas/documentos con componentes de texto combinado: aprovecha la torre de visión para tareas image-text-to-text.
- Prototipado en Apple Silicon: la variante MLX 4-bit permite inferencia local en Macs con `mlx-vlm`.

## Benchmarks y rendimiento
Resultados reportados por el autor en Q4_K_M sobre RTX 4050 6 GB (`--gpu 1.0`):

| Modelo | Hard-12 OpenCode | Tiempo Hard-12 | Remotion TSX (Greedy) | Bucles Greedy | Remotion TSX (Preset B) |
|---|---|---|---|---|---|
| Stock Qwen3.5-4B | 11/12 | 298.3 s | 0.667 (248.9 s) | truncado | 0.733 (214.1 s) |
| Round 7 (`r7-soup35`) | 12/12 | 176.4 s | 0.667 (82.4 s) | 1/5 | 0.867 (58.4 s) |
| **Round 8 (`r8-soup50`, este modelo)** | **12/12 (100%)** | **171.0 s (-43%)** | **0.867 (43.8 s, 5.7x)** | **0/5** | **0.867 (46.0 s)** |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM estimada: ~9,3 GB en bf16 (tamaño del repo), ~3 GB para Q4_K_M (variante GGUF publicada por el autor).
- GPU de consumo: cabe en RTX 4050 6 GB con GGUF Q4_K_M (el autor aporta benchmarks en ese hardware); en RTX 4090/3090 con holgura para Q4/Q8.
- GPU profesional: A100 40/80 GB, H100, L40S sobran para bf16.
- Opciones de despliegue: vLLM, SGLang, Transformers (bf16); llama.cpp, Ollama (GGUF); MLX/MLX-VLM en Apple Silicon; además soporte directo de conversión a AWQ/EXL2/FP8.
- Latencia y throughput: en el benchmark Hard-12 el autor reporta 171 s totales en RTX 4050 con Q4_K_M, pero no publica throughput (tokens/s) desagregado.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (stock) | ~4,7 B | no disponible | Hard-12: 11/12, 298,3 s; TSX greedy: 0,667 | Apache 2.0 (heredada) | Hugging Face (Qwen/Qwen3.5-4B) |
| Round 7 `r7-soup35` | ~4,7 B | no disponible | Hard-12: 12/12, 176,4 s; TSX: 0,667-0,867 | Apache 2.0 | no disponible (referencia del autor) |
| **Este modelo (`r8-soup50`)** | ~4,7 B | no disponible | Hard-12: 12/12, 171,0 s; TSX: 0,867 | Apache 2.0 | Hugging Face (jamesedit/qwen3.5-4b-opencode-agent) |

No se dispone de datos en la búsqueda para comparar con alternativas de la misma categoría de otros autores (p. ej. Qwen2.5-Coder-3B/7B, Llama 3.2 3B, Gemma 3 4B).

## Limitaciones y advertencias
- Los benchmarks están medidos solo sobre Q4_K_M en una única GPU (RTX 4050 6 GB); no hay validación publicada en bf16 ni en otros backends.
- El contexto máximo no está documentado en la model card; fiar a la ficha del modelo base Qwen3.5-4B.
- Riesgo de alucinación en generación de código y en tool calling multi-paso; no hay evidencia de evaluación de seguridad o robustez frente a prompts adversarios.
- Soporte de idiomas limitado explícitamente a inglés y tailandés; el resto de idiomas no está evaluado.
- El modelo está orientado a OpenCode y Remotion; en otras tareas de agente o generación puede degradarse respecto al base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo procede de Qwen3.5-4B y del destilado de Muse-Glimmer-1.5-30B; conviene verificar la licencia de la fuente de destilado en producción.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente (publicado 2026-12-26), sin comunidad que lo valide.

## Enlaces
- Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent
- Variante GGUF: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Variante MLX 4-bit: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

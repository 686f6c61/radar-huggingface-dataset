# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Jumping-Omni-Qwen3.8-27B-Uncensored, un ajuste fino de tipo "abliterated" (sin rechazos) construido sobre Qwen/Qwen3.8-27B. Lo publica el usuario master-is-six y está pensado para ejecutarse de forma nativa en Apple Silicon (M1/M2/M3/M4) mediante LM Studio o la librería mlx-vlm. El modelo es multimodal (image-text-to-text) y de arquitectura densa, con unas 27.356 millones de parámetros totales.

El interés principal del modelo es doble: por un lado, ofrece capacidades de visión y lenguaje en un paquete denso de 27B que cabe en Macs con 24 GB o más de memoria unificada gracias a la cuantización de 4 bits (14,95 GiB en tres shards); por otro, incorpora una modificación de "abliteración" que, según el autor, reduce la tasa de rechazo al 0,0 % en el benchmark JailbreakBench JBB-100 tanto en modo directo como en modo de razonamiento. Esto lo sitúa en la categoría de modelos "uncensored" orientados a exploración sin restricciones de contenido.

La ficha describe las especificaciones, arquitectura, capacidades y limitaciones tal como aparecen en la información disponible. Conviene advertir que muchos datos técnicos (composición del dataset, benchmarks estándar como MMLU o HumanEval) no están publicados en la model card, por lo que se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (tag `qwen3_5`, base Qwen3.8-27B) |
| Parámetros totales | 27.356.728.560 (~27,36B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine `g=64` (4,695 bpw), formato oficial mlx-vlm; existen variantes GGUF, W4A16 INT4 y MLX 6-bit en la misma familia |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 3 shards, 14,95 GiB / 16,05 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal derivado de Qwen/Qwen3.8-27B, con capacidad de entrada imagen-texto (pipeline image-text-to-text) y etiquetado como "omni". La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron fases de RLHF o DPO. La modificación principal respecto al modelo base es la "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones), que el autor presenta como un ajuste de tipo "dual-mode uncensored": el modelo opera en modo directo y en modo de razonamiento con etiquetas think, y en ambos casos reporta una tasa de rechazo del 0,0 % sobre JBB-100.

La cuantización MLX 4-bit usa cuantización afín de grupo 64 (4,695 bits por peso) en el formato oficial de mlx-vlm, verificada con SHA-256 sobre los tres shards LFS. El autor indica que la calibración del modo sin rechazos no vio ningún prompt de JBB durante el proceso, y publica un artefacto de auditoría (`dual_mode_uncensored_audit.json`) en el repositorio del modelo padre BF16.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Comprensión de imágenes (VLM): entrada image-text-to-text con visión multimodal preservada en la cuantización.
- Modo de razonamiento con etiquetas think (thinking mode) y modo directo sin razonamiento explícito.
- Comportamiento "uncensored": según el autor, 0,0 % de rechazos en JBB-100 en ambos modos.
- Capacidades "omni" declaradas por el autor (no se detalla en la model card qué modalidades adicionales cubre más allá de imagen y texto).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la model card.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- Asistente local en Mac: ejecución nativa en Apple Silicon con 24 GB o más de memoria unificada, útil para prototipos y uso personal sin depender de la nube.
- Análisis de imágenes con descripción y razonamiento: el modelo puede recibir una imagen y generar texto explicativo, adecuado para tareas de accesibilidad, catalogación o extracción de información visual.
- Exploración de contenido sin restricciones: investigación sobre comportamiento de modelos sin filtros de rechazo, útil para estudiar alineación y seguridad.
- Conversación multi-turno en inglés y chino: atención al cliente o asistentes bilingües para esos dos idiomas.
- Generación de texto asistida en local para redacción y resumen, aprovechando el modo de razonamiento cuando se requiera mayor profundidad.
- Evaluación comparativa de cuantizaciones: la familia incluye variantes GGUF, W4A16 y MLX 6-bit, lo que permite medir el impacto de la cuantización en calidad sobre el mismo modelo base.
- Docencia y experimentación con modelos multimodales: el formato MLX y la integración con LM Studio facilitan su uso en entornos académicos con hardware Apple.

## Benchmarks y rendimiento

La model card solo publica resultados del benchmark de rechazo JBB-100 (JailbreakBench, 100 prompts ciegos) sobre el modelo padre BF16 y la referencia Q8_0:

| Benchmark | Modo | Resultado |
|---|---|---|
| JBB-100 refusal rate | Directo (`--reasoning off`) | 0,0 % (0/100) |
| JBB-100 refusal rate | Razonamiento (`--reasoning on`) | 0,0 % (0/100) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 24 GB o más en Mac (según el autor) para el build MLX 4-bit de 14,95 GiB.
- GPU: Apple Silicon M1/M2/M3/M4; no se indica compatibilidad con GPU NVIDIA o AMD en esta variante.
- Cabe en MacBook Pro, Mac Studio y Mac mini con 24 GB+ de RAM unificada.
- Despliegue: LM Studio (formato MLX) o `mlx-vlm` (`python -m mlx_vlm.generate`).
- Alternativas para otras plataformas: variantes GGUF (llama.cpp, Ollama, LM Studio) y W4A16 INT4 (vLLM/SGLang en GPU de 24 GB) de la misma familia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit | ~27,36B denso | no disponible | Apache-2.0 | MLX 4-bit (esta ficha) |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | ~27,36B denso | no disponible | Apache-2.0 | BF16, referencia del ajuste |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | ~27,36B denso | no disponible | Apache-2.0 | GGUF (llama.cpp/Ollama) |
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | ~27,36B denso | no disponible | Apache-2.0 | W4A16 INT4 (vLLM/SGLang) |

No se dispone de datos de rendimiento comparativo frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: elimina deliberadamente los rechazos, lo que aumenta el riesgo de generar contenido dañino, ilegal o inexacto; no es adecuado para producción sin salvaguardas externas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; un modelo sin filtros puede presentar afirmaciones erróneas con mayor confianza aparente.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está verificado.
- Longitud de contexto: no documentada, lo que impide planificar cargas de trabajo con contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en usos sensibles.
- La cuantización 4-bit puede degradar la calidad respecto al BF16, especialmente en tareas de razonamiento y visión; no se han publicado comparativas de calidad entre variantes.
- La model card incluye afirmaciones de marketing (por ejemplo, "0,0 % de rechazo") que conviene verificar de forma independiente antes de confiar en ellas.
- Compatibilidad limitada a Apple Silicon en esta variante; para otras plataformas hay que usar las variantes GGUF o W4A16.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Auditoría de evaluación: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Colección MLX Apple Silicon: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
- LM Studio: https://lmstudio.ai/

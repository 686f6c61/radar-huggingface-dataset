# mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.6-35B-A3B desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko (tenet-lab). El modelo aplica lo que su autor denomina "cirugía de de-refusal y de-slop" mediante el motor Lancet, un procedimiento de modificación de subespacios en los pesos que busca eliminar comportamientos de rechazo y reducir la verbosidad excesiva, finalizado con un entrenamiento GRPO ("unslop GRPO") y exportado como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

La arquitectura subyacente es un transformer MoE (mezcla de expertos) con 35.951.822.704 parámetros totales, identificado en los tags como `qwen3_5_moe`, lo que implica un cómputo activo reducido por token (el sufijo A3B sugiere aproximadamente 3.000 millones de parámetros activos, aunque este dato no se confirma explícitamente en la información disponible). El modelo está orientado a generación de texto conversacional, uso de herramientas (tool-use), razonamiento agéntico y codificación, e incluye soporte declarado para decodificación especulativa mediante MTP (multi-token prediction).

Su relevancia actual radica en su enfoque de despliegue práctico: el repositorio no requiere código personalizado ni `trust_remote_code`, y se integra directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. Con 2.954 descargas y licencia Apache-2.0, se posiciona como una alternativa de pesos abiertos para tareas agénticas y de instrucción estricta, aunque con benchmarks no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), fine-tune de Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (sufijo A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0); MLX 4-bit (mixed precision) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.951.822.704 parámetros totales. Sobre esa base, el autor aplica el motor Lancet, descrito como "cirugía de subespacios bi-proyectada que preserva la norma": identifica la dirección de rechazo tanto en la entrada (residual stream) como en otras proyecciones y la elimina preservando la ortogonalidad del subespacio, en lugar de una abliteración ingenua. Posteriormente se realiza un ajuste con GRPO ("gated unslop GRPO") para reducir la verbosidad y el estilo redundante, y se exporta a FP8 (E4M3).

El entrenamiento utiliza tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR (este último orientado a tareas de SQL e incidentes). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset. El modelo incluye soporte para MTP (multi-token prediction) y decodificación especulativa, lo que puede acelerar la inferencia en vLLM. El autor advierte que los cuantizadores automáticos de terceros degradan la ortogonalidad del subespacio Lancet al comprimir uniformemente las compuertas del router MoE, y recomienda usar los GGUF oficiales protegidos con CKA.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas (declarado en benchmarks GSM8K, MATH-500).
- Codificación y tareas de ingeniería de software, con soporte de tool calling / function calling.
- Razonamiento agéntico multi-paso (tag `agentic`).
- Seguimiento estricto de instrucciones (IFEval evaluado).
- Capacidades de visión: el pipeline es `image-text-to-text`, lo que indica entrada de imagen y texto (modelo multimodal).
- Decodificación especulativa mediante MTP para acelerar la generación.
- Modo de razonamiento con etiquetas think (según los tags y la naturaleza del modelo base Qwen3.6).
- Integración directa con vLLM, OpenRouter, GGUF (llama.cpp/Ollama/LM Studio) y MLX.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, y su ajuste de de-slop reduce respuestas redundantes en producción.
- Generación de código en pipelines de CI/CD: con soporte de function calling y orientación a codificación, puede integrarse en flujos de revisión automática, generación de tests o corrección de errores.
- Agentes autónomos multi-paso: el tag `agentic` y el soporte de tool-use lo hacen adecuado para orquestación de tareas con llamadas a APIs y razonamiento encadenado.
- Análisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere especialización en consultas SQL y diagnóstico de incidentes, útil en herramientas de observabilidad y SRE.
- Procesamiento de documentos con imagen y texto: su pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas o formularios combinados con instrucciones textuales.
- Asistencia matemática y educativa: con resultados declarados de 94,3 % en GSM8K y 82,4 % en MATH-500, puede emplearse en tutores automáticos o verificación de cálculos.
- Despliegue en hardware de consumo: gracias a los GGUF oficiales (Q4_K_M, Q5_K_M) y MLX 4-bit, puede ejecutarse en equipos con VRAM limitada o Apple Silicon para prototipado local.
- Investigación sobre alineación y rechazo: el enfoque Lancet y el inspector de abliteración FP8 permiten estudiar el comportamiento de rechazo en modelos abiertos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), evaluados con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,828096 |
| IFEval | Instruction-level Strict Accuracy | 0,882494 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict Match | 0,943897 |
| GSM8K | Accuracy | 0,943139 |
| GSM8K | Flexible Extract | 0,943139 |
| GPQA Diamond | Accuracy (zero-shot) | 0,434343 |
| MMLU-Pro | Accuracy | 0,746032 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 36 GB para los pesos (35.951.822.704 parámetros a 1 byte), más overhead de KV cache y activaciones; se recomienda al menos 48 GB.
- GGUF Q4_K_M: aproximadamente 20-22 GB, adecuado para GPUs de 24 GB (RTX 3090/4090) o Apple Silicon con 32 GB unificados.
- GGUF Q5_K_M: aproximadamente 25-27 GB; requiere 32 GB de VRAM o memoria unificada.
- MLX 4-bit: pensado para memoria unificada de Mac y LM Studio.
- GPU recomendadas: A100 80 GB, H100 80 GB para FP8 en producción; RTX 4090 (24 GB) para cuantizaciones Q4; GPUs de 48 GB (L40S, A6000) para FP8 ajustado.
- Opciones de despliegue: vLLM (recomendado, con decodificación especulativa MTP), llama.cpp, Ollama, LM Studio, MLX, OpenRouter como proveedor.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35,95B (MoE) | no disponible | Apache-2.0 | Fine-tune con de-refusal y de-slop, FP8 nativo, multimodal |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B (MoE) | no disponible | Apache-2.0 | Modelo original sin modificar; comportamiento de rechazo estándar |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | ~16B (MoE) | no disponible | Apache-2.0 | Variante más pequeña del mismo laboratorio, ~9,7 GiB en GGUF |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | ~14B (MoE) | no disponible | Apache-2.0 | Alternativa basada en Gemma, ~9,7 GiB en GGUF |

No se dispone de datos de benchmarks comparativos con modelos de otros laboratorios en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El proceso de de-refusal (Lancet) puede aumentar el riesgo de generar contenido que el modelo base rechazaría; requiere evaluación de seguridad antes de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; los resultados en GPQA Diamond (43,4 %) indican un rendimiento moderado en razonamiento científico de alto nivel.
- Idiomas soportados limitados a inglés, chino y ruso; el castellano no está declarado oficialmente.
- Los cuantizadores automáticos de terceros pueden degradar el modelo; el autor recomienda usar los GGUF oficiales protegidos con CKA.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de contexto largo con precisión.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento tras la cirugía de subespacios.
- Modelo mantenido por un laboratorio unipersonal; el soporte y la longevidad del proyecto no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GitHub (código y reporte técnico): https://github.com/mrAndreyIsachenko/tenet-lab
- Inspector FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- MLX 4-bit oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Variante Qwen3.6-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Variante Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085

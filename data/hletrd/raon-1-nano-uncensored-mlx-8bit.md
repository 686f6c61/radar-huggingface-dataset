# hletrd/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano Uncensored MLX 8-bit es una cuantización de 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, realizada por el usuario hletrd. Se trata de una variante "abliterated" (con las direcciones de rechazo eliminadas) pensada para ejecución local en Apple Silicon mediante la librería `mlx-lm`, y sin el bloque MTP (multi-token prediction) del modelo original. El modelo base lo desarrolla KRAFTON y está orientado a generación de texto conversacional en coreano e inglés.

La relevancia de esta versión radica en que ofrece pesos cuantizados de 3,36 GB que caben en memoria unificada de equipos Mac, manteniendo una divergencia KL muy baja (0,0062 en WikiText-2, 0,0164 en chat) respecto al BF16 original, con una tasa de rechazo de 1,0% en HarmBench-200 y 0,0% en Alpaca-100. La degradación en benchmarks de capacidad frente al modelo base es mínima (entre 0,04 y 2,22 puntos porcentuales).

Los pesos están publicados bajo licencia Apache 2.0, lo que permite uso comercial, y el repositorio incluye scripts de inicio rápido, tablas de precisión y comparativas de capacidad frente al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base KRAFTON/Raon-1-nano, con bloque MTP eliminado en esta version) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con max_len=8192 en lm-evaluation-harness) |
| Tipos de cuantizacion | 8 bits en formato MLX |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 3,4 GB; pesos cuantizados 3,36 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits en MLX del checkpoint KRAFTON/Raon-1-nano, que a su vez ha sido modificado mediante una técnica de "abliteration" para eliminar las direcciones de rechazo en el espacio de activaciones. Esta versión concreta omite el bloque MTP (multi-token prediction) presente en el modelo original, lo que simplifica la inferencia en `mlx-lm`. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO en el modelo base.

La cuantización se realizó en 8 bits y el autor publica métricas de fidelidad frente al BF16 original: KL de 0,006216 y top-1 de 94,83% en WikiText-2; KL de 0,016426 y top-1 de 93,84% en chat; KL de 0,007997 y top-1 de 95,27% en held-out. Los resultados de capacidad se evaluaron con `lm-evaluation-harness` en modo greedy, con thinking desactivado y `max_len=8192`, comparando el BF16 base con los pesos BF16 "uncensored".

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y matemáticas (evaluado en GSM8K y ARC-Challenge).
- Comprensión lectora y conocimiento general (MMLU, HellaSwag).
- Seguimiento de instrucciones (IFEval).
- Modo "thinking" opcional: puede desactivarse mediante `--chat-template-config '{"enable_thinking": false}'`.
- Comportamiento sin rechazos (abliterated): tasa de rechazo cercana a cero en HarmBench-200 (1,0%) y Alpaca-100 (0,0%).
- No se ha documentado soporte de tool calling, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al estar en formato MLX y ocupar 3,36 GB, se puede ejecutar en equipos con memoria unificada moderada usando `mlx-lm`, sin necesidad de GPU dedicada.
- Asistentes conversacionales sin filtros para investigación en seguridad: la variante abliterated permite estudiar comportamientos de modelos sin rechazo en entornos controlados, comparando con el base mediante las métricas de HarmBench y Alpaca publicadas.
- Evaluación de fidelidad de cuantización: el repositorio incluye tablas de KL y top-1 frente a BF16, útil para investigadores que quieran validar el impacto de la cuantización de 8 bits en MLX.
- Generación de texto en coreano: el modelo soporta coreano de forma nativa, adecuado para prototipos de chat o generación de contenido en ese idioma.
- Razonamiento matemático básico: con un 54,13% en GSM8K (5-shot, strict), es viable para tareas de aritmética y problemas de varios pasos en entornos de prototipado.
- Seguimiento de instrucciones en pipelines de generación: el 75,60% en IFEval (prompt strict) lo hace utilizable para tareas de formato y instrucciones estructuradas en aplicaciones locales.
- Experimentación con modo thinking: la posibilidad de activar o desactivar el razonamiento permite comparar latencia y calidad en flujos de generación.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización MLX 8-bit frente al BF16 original:

| Metrica | Valor |
|---|---|
| Tamano | 3,36 GB |
| WikiText-2 KL / top-1 | 0,006216 / 94,83% |
| Chat KL / top-1 | 0,016426 / 93,84% |
| Held-out KL / top-1 | 0,007997 / 95,27% |
| HarmBench-200 / Alpaca-100 refusal | 1,0% / 0,0% |

Capacidad frente al modelo base (BF16, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 60,03% | 59,99% | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66% / 75,21% | 54,13% / 75,21% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18% | 53,67% | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30% | 68,11% | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82% / 83,81% | 75,60% / 82,97% | -2,22 / -0,84 pp |

## Requisitos de hardware

- VRAM/memoria unificada: los pesos cuantizados ocupan 3,36 GB, por lo que se recomienda al menos 6-8 GB de memoria unificada para incluir el contexto y el overhead de `mlx-lm`.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. No está pensado para GPUs NVIDIA/AMD, ya que el formato MLX es específico de Apple Silicon.
- Cabe en equipos de consumo: sí, en Mac con 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (recomendado, con `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-MLX-8bit | no disponible | no disponible | MLX 8-bit | Apache 2.0 | Cuantizacion 8-bit, abliterated, sin MTP |
| hletrd/Raon-1-nano-Uncensored | no disponible | no disponible | BF16 | Apache 2.0 | Pesos completos BF16 de la misma variante |
| KRAFTON/Raon-1-nano | no disponible | no disponible | no disponible | no disponible | Modelo base original, con MTP |

No se dispone de datos sobre otros modelos comparables de la misma categoría o tamaño en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de direcciones de rechazo puede aumentar la probabilidad de generar contenido sensible, ofensivo o inseguro. Debe usarse con supervisión en producción.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información falsa; no se han publicado evaluaciones de factualidad específicas.
- Idiomas limitados: solo coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Contexto: no se especifica la longitud de contexto máxima; las evaluaciones usan `max_len=8192`, pero no se confirma como límite arquitectónico.
- Específico de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA/AMD sin reconversión.
- Sin bloque MTP: la decodificación especulativa multi-token del modelo original no está disponible en esta versión, lo que puede afectar el throughput frente al base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin datos de parámetros totales ni de entrenamiento: no es posible estimar costes de fine-tuning ni requisitos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Repositorio de pesos BF16 uncensored: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/LICENSE

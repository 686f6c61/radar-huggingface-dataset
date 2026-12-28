# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd. El modelo base es un transformer híbrido de tipo Mezcla de Expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, diseñado para inferencia eficiente en entornos locales y autoalojados. Esta variante aplica una "abliteración agresiva" (eliminación de mecanismos de rechazo en los pesos) y está optimizada para ejecutarse con `mlx-lm` en hardware de Apple.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de última generación con atención lineal y contexto nativo de 1.000.000 de tokens, una cuantización de 6 bits que reduce el peso del repositorio a 47,1 GB, y una modificación de pesos orientada a eliminar restricciones de contenido. Incluye además un drafter MTP opcional de 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificación especulativa.

El modelo se publica bajo licencia Apache 2.0 y está pensado para desarrolladores que despliegan modelos de lenguaje en Mac con Apple Silicon, tanto en flujos de generación de texto como en pipelines agénticos de múltiples pasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal y atención dispersa (sparse attention) |
| Parámetros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | ~3B (según nombre del modelo A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card del base) |
| Tipos de cuantización | 6 bits MLX (disponibles también 8 bits y 4 bits en repos separados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `model-mtp.safetensors` para el drafter MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, lo que reduce de forma drástica la huella de caché KV y acelera la inferencia en secuencias largas. Incorpora además n-gram embeddings para mejorar la calidad sin coste adicional de cómputo ni memoria de acelerador. El contexto nativo alcanza 1.000.000 de tokens, lo que lo sitúa en la categoría de modelos de contexto largo orientados a tareas agénticas de largo horizonte.

Sobre el entrenamiento del modelo base no se proporcionan en la información disponible detalles sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. La variante publicada por hletrd aplica una abliteración agresiva (v4) que modifica los pesos para reducir los rechazos del modelo; el autor remite a su informe de benchmarks en BF16 para consultar las comprobaciones de rechazo y la deriva de capacidades. La cuantización a 6 bits se ha evaluado de forma nativa en MLX comparando logits frente a la referencia BF16 del modelo original.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y matemáticas (evaluado en GSM8K, ARC-Challenge y MMLU en el modelo BF16).
- Generación de código, con especial énfasis en desarrollo frontend, modelado 3D y desarrollo de videojuegos según la model card del base.
- Capacidades agénticas de largo horizonte: la model card del base destaca mejoras en tareas sostenidas de entrega a largo plazo.
- Soporte de tool calling y function calling (el modelo base se sirve en Qwen Cloud con herramientas integradas oficiales).
- Modo de razonamiento ("thinking") con etiquetas think, desactivable; los benchmarks se midieron con thinking off.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa mediante drafter MTP opcional de 8 bits (`model-mtp.safetensors`, 912,9 MB).

## Casos de uso

- Asistente de código en local para Mac con Apple Silicon: el modelo puede ejecutarse con `mlx-lm` y generar código en pipelines de desarrollo, aprovechando su contexto de 1.000.000 de tokens para incluir repositorios completos en la ventana.
- Agentes de múltiples pasos en flujos de trabajo de conocimiento: la arquitectura MoE con ~3B activos permite ejecutar bucles agénticos largos con coste de cómputo reducido por token, adecuado para tareas de entrega sostenida.
- Procesamiento de documentos extensos: con contexto nativo de 1.000.000 de tokens y atención lineal, es viable analizar contratos, informes o bases de código completas en una sola pasada sin truncar.
- Generación de contenido creativo sin restricciones de rechazo: la abliteración agresiva lo hace adecuado para investigación sobre comportamiento de modelos y para aplicaciones donde se requiere baja tasa de rechazo, siempre con las advertencias de seguridad oportunas.
- Servicio de inferencia local con `omlx serve`: el repositorio incluye instrucciones para servir el modelo con MTP habilitado y offload SSD de embeddings PLE cuando los pesos superan el 70 % de la RAM.
- Evaluación comparativa de cuantizaciones: el autor publica tablas de divergencia KL y acuerdo top-1 por tamaño de cuantización, útil para equipos que deciden entre 4, 6 y 8 bits según su presupuesto de memoria.

## Benchmarks y rendimiento

Los benchmarks de capacidad se midieron sobre el modelo BF16, no sobre los ficheros de este repositorio, con thinking desactivado:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45 % | 96,21 % | 72,53 % | 85,25 % | 80,41 % |
| Uncensored | 80,35 % | 94,92 % | 70,99 % | 84,48 % | 74,68 % |

Evaluación de precisión de la cuantización MLX frente a logits BF16 de referencia (WikiText-2, chat y texto reservado, contexto 512):

| Quant | Tamaño | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,143210 | 0,136594 / 84,67 % | 0,125821 / 87,71 % | 0,167216 / 85,55 % |
| MLX 6-bit | 47,086 GB | 0,145094 | 0,138235 / 84,56 % | 0,127093 / 87,44 % | 0,169955 / 85,42 % |
| MLX 4-bit | 35,255 GB | 0,163262 | 0,152978 / 83,71 % | 0,138643 / 87,09 % | 0,198165 / 84,90 % |

## Requisitos de hardware

- Tamaño del repositorio: 47,1 GB (pesos en 6 bits MLX); el drafter MTP añade 912,9 MB.
- VRAM/RAM estimada para inferencia: alrededor de 47 GB de pesos más caché KV; el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70 % de la RAM disponible.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPU NVIDIA en este formato; para esas plataformas habría que usar el modelo base en formato Transformers.
- Cabe en equipos Mac con memoria unificada de 64 GB o superior; en configuraciones de 32 GB requeriría offload SSD.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 no incluye el modelo; se necesita la PR #2140) y `omlx >= 0.8.6rc1` para servir con MTP.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1.000.000 | Apache 2.0 | Transformers (BF16) | Hugging Face, Qwen Cloud |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 35B totales / ~3B activos | 1.000.000 | Apache 2.0 | safetensors BF16 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit | 35B totales / ~3B activos | 1.000.000 | Apache 2.0 | safetensors MLX 8 bits | Hugging Face |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 35B totales / ~3B activos | 1.000.000 | Apache 2.0 | safetensors MLX 4 bits | Hugging Face |

## Limitaciones y advertencias

- La abliteración agresiva reduce la tasa de rechazo pero introduce deriva de capacidades: IFEval cae de 80,41 % a 74,68 % y MMLU de 82,45 % a 80,35 % respecto al modelo original.
- Riesgo de alucinación presente, como en cualquier modelo de lenguaje; la eliminación de mecanismos de rechazo puede aumentar la generación de contenido inseguro o incorrecto sin advertencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo modificado debe conservar los avisos de licencia y notificación del autor original.
- Compatibilidad limitada: requiere `mlx-lm` con la PR #2140 o `omlx >= 0.8.6rc1`; no funciona con versiones estándar de `mlx-lm` 0.32.2.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos o VRAM a partir de él.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Los benchmarks de capacidad corresponden al modelo BF16, no a los pesos cuantizados de este repositorio; la evaluación de la cuantización se limita a divergencia KL y acuerdo top-1.
- El uso de un modelo abliterado en producción exige controles de seguridad adicionales y revisión de contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Benchmarks: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive/blob/main/BENCHMARKS.md
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max

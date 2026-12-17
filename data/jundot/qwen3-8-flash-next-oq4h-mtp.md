# Jundot/Qwen3.8-Flash-Next-oQ4h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ4h-mtp es una cuantización mixta en formato oQh trellis del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Jundot. El modelo base es una vista previa experimental de la arquitectura que Qwen empleará en Qwen4: un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) con 125.744B parámetros en el modelo de lenguaje y 6B activados, acompañado de una tabla de embeddings n-gram de 51.2B parámetros y un módulo de predicción multi-token (MTP) de 2.607B. La arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams).

La relevancia de esta ficha radica en que el checkpoint aplica una cuantización mixta de precisión variable (4-bit, 5-bit, 6-bit y 8-bit según el tensor) en formato trellis, con un promedio efectivo de 4.694 bits/peso excluyendo la tabla n-gram y 4.781 bits/peso para el checkpoint completo. El repo ocupa 107.578 GB (100.189 GiB) e incluye el modelo de lenguaje, el encoder de visión, la tabla n-gram y la cabeza MTP. Está pensado para ejecutarse en oMLX 0.8.6rc2 o posterior, con soporte opcional de descarga de la tabla n-gram a SSD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE vision-language con Gated DeltaNet + Qwen Sparse Attention (QSA) y Gated Residual streams |
| Parámetros totales | 180.000B (125.744B LM + 51.200B n-gram + 0.449B visión + 2.607B MTP) |
| Parámetros activos | 6B (modelo de lenguaje) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: affine 4-bit (grupo 64), trellis 4-bit (row scale), trellis 5-bit (row scale), trellis 6-bit (row scale), affine 8-bit (grupo 128 y 64), BF16, I64; tabla n-gram affine 4-bit (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0, siguiendo el modelo base) |
| Formato de pesos | MLX safetensors (formato oQh trellis v2) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es una arquitectura experimental de mezcla de expertos con capacidades de visión y lenguaje. Integra Gated DeltaNet (una variante de atención lineal con estado recurrente) junto con Qwen Sparse Attention (QSA) y flujos residuales con compuertas. El checkpoint incluye cuatro componentes: el modelo de lenguaje (125.744B parámetros lógicos), una tabla de embeddings n-gram (51.200B), el encoder de visión (0.449B) y la cabeza de predicción multi-token (MTP, 2.607B). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización oQh trellis v2 almacena la mayoría de los pesos como códigos trellis en lugar de niveles uniformemente espaciados, lo que conserva más calidad por bit. El planificador oQ elige la precisión por tensor. Según la model card, la decodificación es "unos pocos por ciento más lenta" que el formato oQe equivalente. La distribución de bits incluye trellis 4-bit (57.881B, 32.156%), trellis 5-bit (62.915B, 34.953%), trellis 6-bit (2.590B), affine 4-bit (2.517B), affine 8-bit (2.377B) y BF16 (0.516B), además de la tabla n-gram en affine 4-bit (51.200B).

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline image-text-to-text).
- Comprensión y generación multimodal imagen-texto gracias al encoder de visión incluido (0.449B parámetros).
- Predicción multi-token (MTP): la cabeza MTP de 2.607B permite decodificación especulativa o generación acelerada.
- Decodificación con tabla n-gram: la tabla de 51.200B parámetros actúa como memoria de n-gramas; en oMLX puede mantenerse en SSD mediante la opción de descarga SSD N-gram Offload.
- Modo de razonamiento: la model card menciona evaluaciones con "thinking off", lo que implica soporte de etiquetas think en el modelo base.
- Capacidades multilingües: la evaluación Aya cubre 7 idiomas, aunque la lista oficial de idiomas no está disponible.
- Soporte de tool calling / function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales multimodales en macOS: el formato MLX y la librería mlx permiten ejecutar el modelo en Apple Silicon mediante oMLX 0.8.6rc2 o posterior, gestionando conversaciones imagen-texto en local.
- Generación de código asistida con memoria n-gram: la evaluación de KL en código Python (64 documentos) sugiere uso en autocompletado y generación de código; la tabla n-gram puede acelerar la predicción de secuencias frecuentes.
- Aplicaciones de visión-lenguaje: descripción de imágenes, respuesta a preguntas sobre imágenes y extracción de información visual, aprovechando el pipeline image-text-to-text y el encoder de visión.
- Despliegue local con offload a SSD: en equipos con memoria unificada limitada, activar SSD N-gram Offload reduce el peso en memoria a 75.6 GB / 70.4 GiB (más caché KV y búferes de ejecución).
- Investigación sobre arquitecturas híbridas: el modelo combina Gated DeltaNet, QSA y Gated Residual, lo que lo hace útil para estudiar atención lineal y dispersa en modelos MoE de gran escala.
- Evaluación de cuantización trellis: sirve como referencia para comparar calidad (KL frente a BF16) entre formatos oQe y oQh en niveles oQ2, oQ3 y oQ4.
- Generación acelerada con MTP: la cabeza de predicción multi-token permite decodificación especulativa en escenarios de generación de texto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí proporciona divergencia KL frente al modelo BF16 en oMLX (menor es mejor), con Aya (304 documentos en 7 idiomas) y código (64 documentos Python), con etiquetas think desactivadas:

| Nivel | Tamaño oQe / oQh | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 48.93 GB (oQ2.5e) / 42.97 GB | 0.153 -> 0.0718 (-53%) | 0.0069 -> 0.0034 (-51%) |
| oQ3 | 58.16 GB (oQ3e) / 58.07 GB | 0.06 -> 0.0242 (-60%) | 0.0021 -> 0.001 (-52%) |
| oQ4 | 73.26 GB (oQ4e) / 73.17 GB | 0.0178 -> 0.0159 (-11%) | 0.0007 -> 0.0004 (-43%) |

Los tamaños excluyen la tabla n-gram y la cabeza MTP. No hay build oQ2e publicado, por lo que la fila oQ2 compara con oQ2.5e.

## Requisitos de hardware

- Peso en memoria con SSD N-gram Offload activado: 75.6 GB / 70.4 GiB, más caché KV y búferes de ejecución.
- Peso completo del checkpoint en disco: 107.578 GB / 100.189 GiB (modelo de lenguaje 73.167 GB, tabla n-gram 32.000 GB, visión 0.898 GB, cabeza MTP 1.513 GB).
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon con memoria unificada; no se especifican modelos de GPU concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: no disponible. Con 75.6 GB de pesos en memoria, requiere equipos de memoria unificada alta o servidores; no se indica compatibilidad con GPUs de consumo.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior (obligatorio; versiones anteriores no pueden cargar el formato oQh trellis v2). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card indica que la decodificación es "unos pocos por ciento más lenta" que el formato oQe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ4h-mtp (este) | 180.000B totales / 6B activos | no disponible | KL Aya 0.0159, Code 0.0004 (oQ4) | qwen-community-1.0 | Hugging Face, formato MLX oQh |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180.000B totales / 6B activos | no disponible | Referencia BF16 | qwen-community-1.0 | Hugging Face |
| Build oQ4e del mismo modelo base | 180.000B totales / 6B activos | no disponible | KL Aya 0.0178, Code 0.0007 | qwen-community-1.0 | oMLX (formato MLX estándar) |
| Build oQ2.5e del mismo modelo base | 180.000B totales / 6B activos | no disponible | KL Aya 0.153, Code 0.0069 | qwen-community-1.0 | oMLX |

No se dispone de información sobre otros modelos comparables de la misma categoría fuera del ecosistema Qwen3.8-Flash-Next.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o posterior; versiones anteriores no pueden cargar el formato oQh trellis v2.
- El checkpoint se re-cuantizó el 2026-12-14 en formato oQh trellis; las copias anteriores (oQh v1) deben descargarse de nuevo.
- El formato oQh está diseñado específicamente para oMLX y no es compatible con otros motores MLX genéricos; para portabilidad se recomienda el formato oQe.
- La decodificación es unos pocos por ciento más lenta que oQe.
- El modelo base es una "vista previa experimental" de la arquitectura de Qwen4, por lo que su estabilidad en producción no está garantizada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible (la evaluación Aya cubre 7 idiomas, pero no se lista cuáles).
- Longitud de contexto: no disponible.
- Licencia Qwen Community License 1.0: pueden existir restricciones para uso comercial; debe revisarse el archivo LICENSE del repositorio.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211

# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd para su uso con `mlx-lm` en Apple Silicon. Se trata de una variante "abliterated" (censura eliminada de forma agresiva, versión v4) del modelo base de Qwen, en la que se han modificado 108 tensores de las capas 4 a 39 para reducir las tasas de rechazo en las respuestas.

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención lineal y atención dispersa, con una ventana de contexto nativa de 1.000.000 de tokens, y está orientado a tareas agénticas de largo alcance. Esta cuantización concreta ocupa 35,255 GB en disco e incluye un drafter MTP opcional en 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificación especulativa con `oMLX`.

El interés de esta ficha radica en que permite ejecutar un modelo de 35B parámetros (MoE) en equipos Apple Silicon con memoria unificada moderada, a costa de una pérdida de precisión medible (KL medio de 0,163 frente a 0,143 en la versión de 8 bits) y de la eliminación de los mecanismos de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de atención lineal y atención dispersa (Qwen4 MoE), con n-gram embeddings |
| Parametros totales | 35B (según el nombre del modelo; no verificado en la ficha) |
| Parametros activos | A3B (3B activos, según el nombre del modelo; no verificado) |
| Longitud de contexto | 1.000.000 de tokens (nativa en la arquitectura Qwen4) |
| Tipos de cuantizacion | 4 bits (MLX); versiones hermanas en 6 y 8 bits disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model-mtp.safetensors` opcional en 8 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre la arquitectura Qwen4, que combina atención lineal y atención dispersa para reducir el coste computacional y la huella de caché en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. Incorpora además n-gram embeddings para mejorar la calidad del modelo sin incrementar el coste de cómputo ni la memoria del acelerador. El modelo es de tipo MoE con 35B parámetros totales y 3B activos.

La variante publicada por hletrd aplica una abliteración agresiva (v4) sobre los pesos BF16 originales, modificando 108 tensores en las capas 4 a 39. Posteriormente se cuantiza a 4 bits en formato MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y matemáticas (GSM8K: 94,92% en la versión BF16 sin censura).
- Generación de código y tareas de desarrollo (incluye soporte para frontend, modelado 3D y desarrollo de videojuegos según la documentación del modelo base).
- Capacidades agénticas de largo alcance, orientadas a tareas de productividad sostenidas.
- Modo de razonamiento con etiquetas think (desactivado en los benchmarks reportados).
- Decodificación especulativa mediante drafter MTP opcional en 8 bits.
- Cuantización MLX optimizada para Apple Silicon.
- Eliminación de mecanismos de rechazo (abliteration) para respuestas sin censura.

## Casos de uso

- Asistente de programación local en Apple Silicon: el modelo puede integrarse en `mlx-lm` o `oMLX` para autocompletar y generar código en un Mac con memoria unificada suficiente, aprovechando el drafter MTP para reducir la latencia.
- Procesamiento de documentos extensos: la ventana de 1.000.000 de tokens permite analizar libros completos, bases de código o expedientes legales en una sola pasada sin fragmentación.
- Agentes autónomos de múltiples pasos: el diseño orientado a tareas agénticas de largo alcance lo hace adecuado para flujos de trabajo que requieren mantener contexto y estado durante muchas iteraciones.
- Investigación sobre alineación y censura: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, útil para investigación en seguridad de IA y evaluación de sesgos.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material editorial donde los filtros de seguridad del modelo original resultan limitantes.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten medir el impacto de la cuantización en un entorno MLX real.
- Desarrollo de videojuegos y modelado 3D asistido: el modelo base declara capacidades específicas en estas áreas, aprovechables en pipelines locales.

## Benchmarks y rendimiento

Los benchmarks de capacidad se midieron sobre el modelo BF16 sin censura, no sobre los archivos de este repositorio, con el modo de razonamiento desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45% | 96,21% | 72,53% | 85,25% | 80,41% |
| Uncensored | 80,35% | 94,92% | 70,99% | 84,48% | 74,68% |

Evaluación de precisión de la cuantización MLX frente a los logits BF16 de referencia (contexto 512):

| Cuantización | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,143210 | 0,136594 / 84,67% | 0,125821 / 87,71% | 0,167216 / 85,55% |
| MLX 6-bit | 47,086 GB | 0,145094 | 0,138235 / 84,56% | 0,127093 / 87,44% | 0,169955 / 85,42% |
| MLX 4-bit | 35,255 GB | 0,163262 | 0,152978 / 83,71% | 0,138643 / 87,09% | 0,198165 / 84,90% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,255 GB de pesos en 4 bits; el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM disponible.
- Hardware objetivo: Apple Silicon (MLX). No es compatible con CUDA de forma nativa.
- GPU recomendadas: equipos Mac con memoria unificada de al menos 48-64 GB para margen operativo; el drafter MTP añade 912,9 MB.
- Opciones de despliegue: `mlx-lm` (requiere la PR #2140, aún no fusionada en la versión 0.32.2) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 35B (3B activos) | 1.000.000 | Apache 2.0 | MLX 4-bit | Este modelo; 35,255 GB |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit | 35B (3B activos) | 1.000.000 | Apache 2.0 | MLX 8-bit | 60,259 GB; KL medio 0,143 |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 35B (3B activos) | 1.000.000 | Apache 2.0 | MLX 6-bit | 47,086 GB; KL medio 0,145 |
| Qwen/Qwen4-35B-A3B (original) | 35B (3B activos) | 1.000.000 | Apache 2.0 | Transformers BF16 | Sin abliteración; MMLU 82,45% |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo, lo que puede producir respuestas inapropiadas, peligrosas o no alineadas en producción.
- La cuantización a 4 bits degrada la precisión: KL medio de 0,163 frente a 0,143 en 8 bits, con mayor divergencia en texto fuera de dominio (held-out KL 0,198).
- Los benchmarks de capacidad se midieron sobre el modelo BF16 sin censura, no sobre los pesos de este repositorio; el rendimiento real en 4 bits será inferior.
- El modelo base declara capacidades agénticas y de contexto muy largo, pero no se han publicado evaluaciones específicas para esta cuantización.
- `mlx-lm` 0.32.2 no soporta todavía el modelo; es necesaria la PR #2140, lo que implica inestabilidad potencial.
- El tamaño de parámetros (35B / 3B activos) proviene del nombre del modelo y no está verificado en la ficha; no debe inferirse VRAM a partir de él.
- No se dispone de información sobre idiomas soportados ni sobre sesgos específicos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante sin censura puede incumplir políticas de contenido de plataformas o normativas sectoriales.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 completos: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Cuantización 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Cuantización 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Benchmarks del BF16: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive/blob/main/BENCHMARKS.md
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Overview Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b

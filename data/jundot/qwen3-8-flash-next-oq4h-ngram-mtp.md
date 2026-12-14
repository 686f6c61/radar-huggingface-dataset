# Jundot/Qwen3.8-Flash-Next-oQ4h-ngram-mtp

## Resumen

Qwen3.8-Flash-Next-oQ4h-ngram-mtp es un checkpoint cuantizado en formato oQh trellis (oQh v2) del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario Jundot. El modelo base es una vista previa experimental de la arquitectura que Qwen empleará en Qwen4: un modelo de lenguaje y visión de tipo mixture-of-experts con 125B parámetros totales y 6B activos, acompañado de una tabla de embeddings n-gram de 51B parámetros y un módulo de predicción multi-token (MTP) de 4B. Combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual).

La relevancia de esta ficha radica en que muestra una técnica de cuantización mixta (oQh) orientada a motores MLX sobre Apple Silicon, con una distribución de bits por tensor planificada (trellis de 4, 5 y 6 bits, affine de 4 y 8 bits y BF16 para la tabla n-gram) que reduce la divergencia KL frente al modelo BF16 respecto al formato oQe estándar. El checkpoint incluye el modelo de lenguaje, el codificador de visión, la tabla n-gram y la cabeza MTP, y requiere oMLX 0.8.6rc2 o superior para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts vision-language con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual y cabeza MTP; checkpoint cuantizado en formato oQh trellis v2 |
| Parametros totales | 180.000B en el checkpoint (125.744B LM + 51.200B n-gram + 0.449B vision + 2.607B MTP); el modelo base declara 125B totales y 6B activos |
| Parametros activos | 6B (según la model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: trellis 4/5/6 bits con row scale, affine 4 bits (grupo 64), affine 8 bits (grupos 64 y 128), BF16 para la tabla n-gram y la mayoría de pesos no cuantizados; media efectiva de 4.694 bits/peso sin la tabla n-gram y 7.910 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0, etiqueta license: other) |
| Formato de pesos | MLX safetensors (librería mlx), formato oQh trellis v2; tamaño del repo 178.0 GB |

## Arquitectura y entrenamiento

El modelo base es una vista previa experimental de la arquitectura de Qwen4: un MoE vision-language con 125B parámetros totales y 6B activos que combina Gated DeltaNet (atención con estado recurrente de tipo delta) con Qwen Sparse Attention (QSA), más flujos residuales con compuerta. A esto se añade una tabla de embeddings n-gram de 51B parámetros, un codificador de visión de 0.449B y una cabeza de predicción multi-token (MTP) de 2.607B parámetros. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

El checkpoint de Jundot aplica cuantización mixta oQ con el planificador de bits de oMLX en formato oQh trellis. A diferencia de oQe, que usa niveles uniformes en formato MLX estándar, oQh almacena la mayoría de los pesos como códigos trellis, lo que conserva más calidad por bit a costa de una decodificación unos pocos por ciento más lenta. La distribución resultante es: trellis 4 bits (57.881B pesos lógicos, 32.156% del total), trellis 5 bits (62.915B, 34.953%), trellis 6 bits (2.590B, 1.439%), affine 4 bits grupo 64 (2.517B, 1.398%), affine 8 bits grupos 64 y 128 (2.382B, 1.323%) y BF16 (51.716B, 28.731%, correspondiente a la tabla n-gram). El autor indica que la tabla n-gram se mantiene en BF16 en lugar de affine 4 bits, lo que aumenta el tamaño en disco pero no la memoria residente cuando se activa SSD N-gram Offload.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline image-text-to-text, etiqueta conversational).
- Procesamiento de imagen y texto de forma conjunta mediante el codificador de visión incluido (0.449B parámetros).
- Predicción multi-token (MTP) como cabeza auxiliar para decodificación especulativa.
- Embeddings n-gram de gran tamaño (51.200B parámetros) orientados a mejorar la modelización de secuencias; la tabla puede residir en SSD mediante SSD N-gram Offload en oMLX.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la evaluación Aya del autor cubre 304 documentos en 7 idiomas, pero la model card no declara un listado de idiomas soportados.
- Modo thinking: la evaluación del autor se realizó con thinking desactivado; no se detalla el comportamiento con thinking activado.

## Casos de uso

- Inferencia local en Apple Silicon con MLX: el checkpoint está pensado para oMLX 0.8.6rc2 o superior y aprovecha el formato oQh trellis para reducir el peso en memoria (75.6 GB / 70.4 GiB con SSD N-gram Offload activado), lo que permite ejecutar un MoE de 125B en estaciones de trabajo con memoria unificada amplia.
- Asistentes multimodales de escritorio: al incluir codificador de visión y pipeline image-text-to-text, puede integrarse en aplicaciones de escritorio que describan imágenes, respondan preguntas sobre capturas o resuman documentos visuales sin salir del equipo local.
- Evaluación de arquitecturas Qwen4 en investigación: investigadores que quieran estudiar Gated DeltaNet, QSA, Gated Residual y MTP en un checkpoint cuantizado de 4 bits pueden usar este build como referencia reproducible con métricas KL publicadas frente al BF16.
- Servicio de generación de texto con decodificación especulativa: la cabeza MTP incluida permite acelerar la generación mediante predicción multi-token, adecuada para cargas interactivas donde la latencia por token es crítica.
- Procesamiento de código en pipelines locales: la evaluación de código del autor (64 documentos Python) muestra KL de 0.00039 en este build, lo que respalda su uso en tareas de asistencia a la programación en entornos sin acceso a la nube.
- Experimentación con cuantización mixta: el checkpoint sirve como caso de estudio de la planificación de bits por tensor de oQ y de la comparación entre oQe y oQh en términos de KL y tamaño en disco.
- Despliegue con offload de la tabla n-gram: entornos con SSD rápido y memoria unificada limitada pueden mantener la tabla de 102.4 GB en disco y cargar solo las filas necesarias por token, reduciendo la huella residente a 75.6 GB.

## Benchmarks y rendimiento

La model card publica divergencia KL frente al modelo BF16 en oMLX (menor es mejor), medida sobre Aya (304 documentos en 7 idiomas) y código (64 documentos Python), con thinking desactivado y excluyendo la tabla n-gram y la cabeza MTP.

| Nivel | Tamano oQe / oQh | Aya KL, oQe -> oQh | Code KL, oQe -> oQh |
|---|---|---|---|
| oQ2 | 48.93 GB (oQ2.5e) / 42.97 GB | 0.153 -> 0.0718 (-53%) | 0.0069 -> 0.0034 (-51%) |
| oQ3 | 58.16 GB (oQ3e) / 58.07 GB | 0.06 -> 0.0242 (-60%) | 0.0021 -> 0.001 (-52%) |
| oQ4 | 73.26 GB (oQ4e) / 73.17 GB | 0.0178 -> 0.0159 (-11%) | 0.0007 -> 0.0004 (-43%) |

El build oQ4h-ngram-mtp (con tabla n-gram en BF16) mide Aya KL 0.0134 y code KL 0.00039, frente a 0.0159 y 0.0004 del build oQ4h-mtp con tabla n-gram en 4 bits. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria residente: 75.6 GB / 70.4 GiB de pesos en memoria con SSD N-gram Offload activado; el KV cache y los buffers de ejecución se suman a esa cifra.
- La tabla n-gram de 102.4 GB puede permanecer en SSD con la opción SSD N-gram Offload de oMLX, que lee solo las filas necesarias por token.
- Sin offload, el checkpoint completo ocupa 177.978 GB / 165.755 GiB en disco.
- GPU recomendadas: no disponible; el checkpoint es específico de MLX y está orientado a Apple Silicon con memoria unificada amplia. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible en la información proporcionada; el tamaño de pesos residentes (70.4 GiB) excede la VRAM de tarjetas consumer habituales.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (requisito obligatorio del formato oQh v2). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card solo señala que la decodificación en oQh es unos pocos por ciento más lenta que en oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ4h-ngram-mtp | 180.000B en checkpoint (125B base, 6B activos) | no disponible | Aya KL 0.0134, code KL 0.00039 frente a BF16 | Qwen Community License 1.0 | Hugging Face, formato MLX oQh v2 |
| Qwen3.8-Flash-Next-oQ4h-mtp | 125B base + n-gram en 4 bits | no disponible | Aya KL 0.0159, code KL 0.0004 | Qwen Community License 1.0 | Hugging Face, formato MLX oQh v2 |
| Qwen/Qwen3.8-Flash-Next (BF16) | 125B (6B activos) | no disponible | Referencia BF16 | Qwen Community License 1.0 | Hugging Face, safetensors |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el formato oQh v2.
- El checkpoint está ligado a MLX y a Apple Silicon; no se documenta soporte en otros motores de inferencia.
- La licencia Qwen Community License 1.0 impone restricciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en producción.
- El modelo base es una vista previa experimental de la arquitectura de Qwen4; su estabilidad y comportamiento en producción no están garantizados.
- La decodificación en oQh es unos pocos por ciento más lenta que en oQe.
- La tabla n-gram en BF16 incrementa el tamaño en disco (102.4 GB) y exige SSD N-gram Offload para no consumir memoria residente.
- La evaluación KL se realizó con thinking desactivado y excluyendo la tabla n-gram y la cabeza MTP; no hay datos de benchmarks estándar ni de comportamiento con thinking activado.
- No se declara listado de idiomas soportados ni datos de sesgo o alucinación en la información disponible.
- Los parámetros activos (6B) provienen de la descripción del modelo base y no de una verificación independiente del checkpoint cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ4h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211

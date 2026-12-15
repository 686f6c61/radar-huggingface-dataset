# mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ8e-mtp es una cuantización de precisión mixta del modelo Qwen4-35B-A3B, realizada por el equipo mlx-community mediante la herramienta oQ de oMLX (v0.8.6rc2). El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.038B parámetros lógicos en el modelo de lenguaje y aproximadamente 3B parámetros activos por token, según indica el sufijo A3B. Esta versión emplea una cuantización mixta con un promedio efectivo de 8.588 bits por peso (excluyendo la tabla de embeddings N-gram) o 8.736 bits por peso para el checkpoint completo.

La relevancia de esta ficha radica en que se trata de una distribución optimizada para el framework MLX de Apple, lo que permite ejecutar un modelo MoE de gran tamaño en hardware Apple Silicon con cuantización de 8 bits. El checkpoint incluye componentes adicionales más allá del modelo de lenguaje: una tabla de embeddings N-gram de 20.480B parámetros lógicos (36% del total), un módulo de visión de 0.447B parámetros y una cabeza MTP (multi-token prediction) de 0.859B parámetros. El repositorio ocupa 73.2 GB en disco y acumula 3.100 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con módulo de visión y cabeza MTP |
| Parámetros totales | 56.823B lógicos (35.038B LM + 20.480B embeddings N-gram + 0.447B visión + 0.859B MTP) |
| Parámetros activos | No disponible (el sufijo A3B sugiere ~3B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Afín 8-bit grupo 128, afín 8-bit grupo 64, BF16, N-gram afín 8-bit grupo 32; promedio 8.736 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer de tipo mixture-of-experts (etiqueta `qwen4_moe`), con 35.038B parámetros lógicos en el modelo de lenguaje. La cuantización se ha realizado con oQ de oMLX v0.8.6rc2 en precisión mixta: 60.779% de los pesos lógicos (34.537B) usan cuantización afín de 8 bits con grupo 64 (8.50 bits/peso efectivos), 36.042% (20.480B) corresponden a la tabla de embeddings N-gram en afín 8-bit grupo 32 (9.00 bits/peso), 2.351% (1.336B) usan afín 8-bit grupo 128 (8.25 bits/peso) y 0.827% (0.470B) se mantienen en BF16 (16.00 bits/peso).

El checkpoint incorpora una cabeza MTP (multi-token prediction) de 0.859B parámetros, que habilita decodificación especulativa o predicción de múltiples tokens por paso, y un módulo de visión de 0.447B parámetros que dota al modelo de capacidades multimodales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el modelo de lenguaje base.
- Capacidades de visión gracias al módulo de visión integrado (0.447B parámetros).
- Predicción multi-token (MTP) para acelerar la inferencia mediante decodificación especulativa.
- Ejecución nativa en el framework MLX de Apple.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización de 8 bits permiten ejecutar un MoE de 35B parámetros en equipos con memoria unificada de Apple, sin necesidad de GPUs dedicadas.
- Procesamiento de documentos con imágenes: el módulo de visión permite extraer información de capturas, diagramas o documentos escaneados combinando entrada visual y texto.
- Aceleración de inferencia mediante MTP: la cabeza de predicción multi-token puede reducir la latencia en generación autoregresiva al proponer varios tokens por paso.
- Prototipado de aplicaciones de razonamiento: el modelo MoE ofrece capacidad de razonamiento con un coste computacional reducido por token al activar solo una fracción de los parámetros.
- Investigación sobre cuantización mixta: el checkpoint sirve como referencia para estudiar el impacto de distintas precisiones por componente (8-bit grupo 64, grupo 32, BF16) en calidad y tamaño.
- Despliegue en entornos con memoria limitada: la distribución de bits permite ajustar el uso de memoria según el componente, manteniendo los embeddings N-gram en 9 bits/peso y el LM en 8.50 bits/peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint completo ocupa 57.792 GiB (62.053 GB) en almacenamiento; la inferencia requiere cargar al menos el modelo de lenguaje (34.652 GiB) más los componentes activos.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (el formato MLX está orientado a chips M-series); no se especifican GPUs NVIDIA.
- Cabe en consumer GPU: no disponible; el tamaño del checkpoint (57.792 GiB) excede la VRAM de GPUs de consumo habituales.
- Opciones de despliegue: MLX (librería nativa del checkpoint); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ8e-mtp | 56.823B lógicos (35.038B LM) | No disponible | No disponible | safetensors (MLX) | Hugging Face, 3.100 descargas |
| Qwen4-35B-A3B (base) | 35B LM | No disponible | No disponible | No disponible | No disponible en la información |
| Alternativas MoE de ~35B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible: limita la planificación de aplicaciones con contexto largo.
- Formato MLX: la inferencia está restringida al ecosistema Apple; no hay conversión documentada a GGUF ni a otros formatos.
- Tamaño del checkpoint (57.792 GiB): requiere hardware con memoria unificada elevada; no cabe en GPUs de consumo estándar.
- Parámetros activos sin verificar: el sufijo A3B sugiere ~3B activos, pero no está confirmado en la model card.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Versión re-cuantizada: la model card advierte de que se re-cuantizó con oMLX v0.8.6rc2 y recomienda volver a descargar copias anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Repositorio oMLX/oQ: https://github.com/jundot/omlx

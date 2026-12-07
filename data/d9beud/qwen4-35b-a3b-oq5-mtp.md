# d9beuD/Qwen4-35B-A3B-oQ5-mtp

## Resumen

Qwen4-35B-A3B-oQ5-mtp es una cuantización de precisión mixta en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5). El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de entrada de imagen y texto, orientado a tareas de razonamiento, generación y comprensión multimodal. Esta versión cuantizada reduce el peso del checkpoint original a aproximadamente 42 GB con un tamaño efectivo de 5,89 bits por peso, preservando la cabeza de predicción multi-token (MTP) y el codificador de visión.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware Apple Silicon con memoria unificada de 64 GB o superior, algo inviable con el checkpoint bf16 completo. La cuantización emplea una asignación de bits por capas basada en un mapa de sensibilidad medido sobre otra cuantización (oQ4e), con el 94,9 % de los parámetros a 5 bits, el 3,8 % a 8 bits y el 1,2 % a 6 bits.

El modelo conserva la licencia Apache 2.0 del modelo base y requiere oMLX v0.8.5 o superior para su ejecución, ya que las librerías estándar mlx-lm y mlx-vlm aún no soportan la arquitectura qwen4_moe. No se dispone de información sobre los idiomas soportados ni sobre resultados de benchmarks publicados por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal con encoder de visión y cabeza MTP) |
| Parametros totales | 56.823.261.843 (según safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmación en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 5, precisión mixta: 94,9 % a 5 bits, 3,8 % a 8 bits, 1,2 % a 6 bits; tamaño efectivo ~5,89 bits por peso; group size 64 (algunos módulos 32 o 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto. La cuantización preserva componentes clave de la arquitectura original: el codificador de visión, la tabla de embeddings N-gram y la cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers: 1`, que habilita decodificación especulativa. El tokenizador es la codificación de chat oficial de Qwen4 (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Respecto al proceso de cuantización, oQ aplicó un mapa de sensibilidad por capas medido sobre la cuantización d9beuD/Qwen4-35B-A3B-oQ4e-mtp (128 muestras de 256 tokens, conjunto de calibración `code_multilingual`) en lugar del checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. Existe una variante con rotación de Hadamard al mismo tamaño (d9beuD/Qwen4-35B-A3B-oQ5h-mtp).

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text, encoder de visión incluido).
- Predicción multi-token (MTP) para decodificación especulativa, que acelera la inferencia.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible (el conjunto de calibración se denomina `code_multilingual`, lo que sugiere cobertura de código en varios idiomas, sin datos confirmados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está diseñado para ejecutarse en Macs con memoria unificada de 64 GB o más mediante oMLX v0.8.5, lo que permite disponer de un MoE multimodal de gran tamaño sin GPU dedicada.
- Análisis de documentos con imágenes: gracias al encoder de visión incluido, puede procesar capturas, diagramas o páginas escaneadas junto con texto para extraer y resumir información.
- Asistentes de código en local: el conjunto de calibración `code_multilingual` y la preservación de la cabeza MTP lo hacen adecuado para autocompletado y generación de código en entornos de desarrollo sin conexión.
- Prototipado de agentes multimodales: la decodificación especulativa MTP reduce la latencia en bucles de razonamiento multi-paso, útil para experimentar con agentes que alternan texto e imagen.
- Investigación sobre cuantización: sirve como referencia para estudiar el impacto de la precisión mixta (5/6/8 bits) y la rotación de Hadamard (variante oQ5h) en la calidad de modelos MoE multimodales.
- Despliegue de bajo consumo energético: al ejecutarse en memoria unificada de Apple Silicon, encaja en estaciones de trabajo compactas para tareas de generación y comprensión sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 42 GB de pesos; se recomienda un Mac con más de 42 GB de memoria unificada (por ejemplo, 64 GB).
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está orientado a Apple Silicon (series M). No hay datos de compatibilidad con A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible para GPU NVIDIA/AMD; en Apple Silicon requiere 64 GB de memoria unificada o más.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y decodificación especulativa MTP). mlx-lm y mlx-vlm estándar no soportan esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5-mtp (este) | 56,8 B totales | no disponible | oQ5 mixta (~5,89 bits) | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales | no disponible | bf16 | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | oQ4 | Apache 2.0 | Hugging Face, MLX |
| d9beuD/Qwen4-35B-A3B-oQ5h-mtp | no disponible | no disponible | oQ5 con rotación Hadamard | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El mapa de sensibilidad de la cuantización se midió sobre otra cuantización (oQ4e) y no sobre el checkpoint bf16 completo, lo que puede introducir desviaciones respecto a una calibración ideal.
- La cuantización a 5 bits puede degradar la calidad en tareas sensibles a la precisión numérica (matemáticas, código complejo) frente al modelo base en bf16.
- Requiere oMLX v0.8.5 o superior; no funciona con mlx-lm ni mlx-vlm estándar, lo que limita la portabilidad.
- El tokenizador exige `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar código remoto.
- No hay información publicada sobre sesgos, tasas de alucinación ni cobertura idiomática.
- El uso comercial está permitido por la licencia Apache 2.0, pero se heredan las condiciones y posibles avisos del modelo base.
- El tamaño de 42 GB exige hardware con memoria unificada superior a esa cifra, lo que restringe su despliegue a equipos Apple de gama alta.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con rotación Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5h-mtp
- Variante oQ4e usada para calibración: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- README del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp/blob/main/README-tokenizer.md
- Directorio de compatibilidad de tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp/tree/main/tokenizer-compat
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp/blob/main/LICENSE

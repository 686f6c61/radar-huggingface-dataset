# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-fp16-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-fp16-ngram-mtp es una cuantización mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario chimpanzeetaxidriver. Se trata de una conversión al formato MLX (Apple Silicon) realizada con la herramienta oQ (oMLX v0.8.6rc1), que combina precisión de 6 bits en la mayor parte de los pesos del transformer con FP16 en componentes sensibles como la tabla de embeddings n-gram y las cabezas MTP. El resultado es un checkpoint de 56.823 millones de parámetros lógicos que ocupa 72,7 GB en disco, con un promedio efectivo de 6,976 bits por peso si se excluye la tabla n-gram, o 10,228 bits por peso contando el checkpoint completo.

El modelo base es un MoE multimodal con arquitectura qwen4_moe, diseñado para tareas image-text-to-text, con 35.038B de parámetros en el modelo de lenguaje y 20.480B adicionales en la tabla de embeddings n-gram. La cuantización conserva las cabezas MTP actualizadas del modelo original y mantiene la tabla n-gram PLE en su precisión original, lo que la hace adecuada para escenarios donde el offload del n-gram a SSD es viable. La licencia es Apache 2.0.

Este checkpoint es relevante para desarrolladores que trabajan en el ecosistema Apple MLX y necesitan ejecutar un modelo multimodal de gran tamaño en hardware de memoria unificada, sacrificando parte de la precisión del transformer a cambio de una reducción significativa del espacio en disco y de los requisitos de memoria respecto al modelo original en FP16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Mixture of Experts, multimodal image-text-to-text) |
| Parámetros totales | 56.823.261.843 (56,823B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, FP16, FP32, I64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 72,7 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (Mixture of Experts) con capacidades multimodales image-text-to-text. La información disponible no detalla el número de expertos, la estrategia de enrutamiento ni la composición del dataset de entrenamiento. El checkpoint cuantizado conserva la estructura del transformer con 35.038B de parámetros en el modelo de lenguaje, 0.447B en el codificador visual, 0.859B en las cabezas MTP (Multi-Token Prediction) y 20.480B en la tabla de embeddings n-gram.

La innovación técnica principal de esta publicación es la cuantización mixta con oQ, que aplica 6 bits con grupo 64 al 58,1% de los pesos lógicos, 8 bits a un 5,0%, y mantiene en FP16 el 36,1% restante, que incluye la tabla n-gram PLE y componentes críticos para la calidad. Las cabezas MTP incorporan la actualización publicada por Qwen en el repositorio base. El checkpoint requiere Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, según el pipeline declarado.
- Procesamiento de imágenes junto con texto de entrada (visión integrada con 0.447B de parámetros en el componente visual).
- Predicción multi-token (MTP) mediante cabezas dedicadas, lo que puede acelerar la decodificación.
- Soporte de embeddings n-gram de gran tamaño (20.480B de parámetros) para recuperación léxica o contextual.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización mixta permiten cargar el modelo en equipos con memoria unificada grande, aprovechando la tabla n-gram en FP16 para mantener la calidad de recuperación léxica.
- Aplicaciones multimodales de escritorio: al ser image-text-to-text, puede integrarse en herramientas locales que describan imágenes, respondan preguntas sobre capturas o procesen documentos escaneados sin depender de la nube.
- Prototipado e investigación en MLX: sirve como banco de pruebas para estudiar el impacto de la cuantización mixta (6/8/16 bits) en la calidad de un MoE multimodal, comparando contra el modelo base en FP16.
- Decodificación especulativa con MTP: las cabezas MTP conservadas y actualizadas permiten experimentar con generación multi-token en pipelines de MLX para reducir la latencia por token.
- Offload de la tabla n-gram a SSD: el autor indica que, si se descarga el n-gram a disco, esta es la opción de cuantización preferida en la mayoría de casos, lo que habilita despliegues con memoria limitada manteniendo el resto del modelo en memoria unificada.
- Evaluación de calidad de cuantización: útil para investigadores que necesiten medir la degradación de un MoE multimodal al pasar de FP16 a una mezcla de 6 y 8 bits con componentes en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint completo ocupa 67,661 GiB (72,650 GB) en disco; para inferencia se necesita al menos esa cantidad de memoria unificada, más overhead del runtime MLX.
- Desglose de almacenamiento: lenguaje 27,187 GiB, n-gram 38,148 GiB, visión 1,664 GiB, cabeza MTP 0,663 GiB.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 96 GB o superior (M2 Ultra, M3 Ultra, M4 Max con configuración alta); no está pensado para GPUs NVIDIA por el formato MLX.
- Cabe en consumer GPU: no en GPUs de consumo convencionales; requiere equipos Apple con memoria unificada muy alta o el offload del n-gram a SSD.
- Opciones de despliegue: runtime MLX (librería mlx), con Trust Remote Code activado obligatoriamente por el tokenizador y el renderizado de chat.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-fp16-ngram-mtp (este) | 56,823B lógicos (35,038B LM) | no disponible | safetensors MLX, cuantización mixta 6/8/16 bits | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B LM + n-gram | no disponible | safetensors originales | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | no disponible | no disponible | MLX | Apache 2.0 | no disponible |

La comparación con alternativas de la misma categoría (cuantizaciones MLX de MoE multimodales de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica un riesgo de seguridad si no se audita el código antes de cargarlo.
- La cuantización mixta introduce degradación de calidad respecto al modelo base en FP16; el promedio efectivo es de 6,976 bits/peso sin el n-gram, lo que puede afectar a tareas sensibles a la precisión numérica.
- El checkpoint completo ocupa 67,661 GiB, por lo que no cabe en la mayoría de equipos de consumo; el offload del n-gram a SSD es necesario en configuraciones de memoria limitada.
- Solo es utilizable en el ecosistema MLX (Apple Silicon); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no proporciona garantías sobre la calidad del checkpoint cuantizado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento del checkpoint.
- No se han publicado benchmarks que permitan verificar la calidad del modelo cuantizado frente al original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-fp16-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de las cabezas MTP actualizadas: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Herramienta oQ (oMLX): https://github.com/jundot/omlx

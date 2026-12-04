# Chungulus/Qwen4-35B-A3B-MLX-5bit-Group128

## Resumen

Qwen4-35B-A3B-MLX-5bit-Group128 es una conversión cuantizada a 5 bits con agrupación de 128 del modelo multimodal Qwen4-35B-A3B, publicada por el usuario Chungulus. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mezcla de expertos (MoE) con capacidades de entrada imagen-texto y salida de texto, orientado a tareas conversacionales y de razonamiento multimodal. Esta versión mantiene el codificador de visión y el drafter MTP nativo del modelo base, empaquetados en formato MLX para su ejecución eficiente en hardware Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño (55.964.637.075 parámetros totales según los safetensors) en equipos con memoria unificada de Apple, gracias a la cuantización a 5 bits. El repositorio ocupa 39,1 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en flujos de trabajo locales.

No obstante, la información pública disponible es muy limitada: la model card solo documenta el proceso de conversión y el comando de generación, sin detallar arquitectura interna, datos de entrenamiento ni resultados de benchmarks. Esta ficha refleja esa escasez de datos de forma explícita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, según el tag `qwen4_moe` del modelo base |
| Parámetros totales | 55.964.637.075 (según safetensors) |
| Parámetros activos | no disponible (el nombre del modelo sugiere 3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 5 bits con agrupación de 128 (Group128), según el nombre y los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX); incluye codificador de visión y drafter MTP en `mtp-drafter/` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B. El tag `qwen4_moe` indica que se trata de un transformer con mezcla de expertos, y el pipeline `image-text-to-text` confirma que acepta imágenes como entrada además de texto. El nombre del modelo sugiere 35B de parámetros totales y 3B activos, aunque los safetensors reportan 55.964.637.075 parámetros totales, una discrepancia que la model card no aclara.

Esta conversión concreta no aporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación como RLHF o DPO. La model card solo indica que se conserva el codificador de visión y que se incluye el drafter MTP nativo en el directorio `mtp-drafter/`, lo que sugiere decodificación especulativa multi-token como innovación técnica del modelo base. Los ajustes de cuantización de los tensores están registrados en `config.json`.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Procesamiento de imágenes como entrada (pipeline `image-text-to-text`), con codificador de visión incluido en el paquete.
- Razonamiento multimodal imagen-texto, aunque no se detallan tareas concretas.
- Decodificación especulativa mediante el drafter MTP incluido en `mtp-drafter/`.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistencia conversacional local en macOS: el formato MLX y la cuantización a 5 bits permiten ejecutar el modelo en equipos Apple Silicon con memoria unificada suficiente, gestionando diálogos multi-turno sin conexión a servicios externos.
- Análisis de imágenes en local: al conservar el codificador de visión, el modelo puede describir o responder preguntas sobre imágenes en flujos de trabajo de escritorio, útil para prototipos de accesibilidad o catalogación.
- Investigación y experimentación con modelos MoE multimodales: investigadores pueden estudiar el comportamiento de un MoE de gran tamaño cuantizado en hardware de consumo Apple, comparando con la versión completa.
- Desarrollo de prototipos de aplicaciones de visión-lenguaje: la licencia Apache 2.0 permite integrar el modelo en productos comerciales en fase de prueba sin restricciones de redistribución.
- Evaluación de decodificación especulativa: el drafter MTP incluido permite medir la aceleración de la generación en MLX frente a decodificación estándar.
- Despliegue educativo y demos: el comando de generación documentado (`mlx_vlm.generate`) facilita demostraciones reproducibles en entornos docentes con hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 39,1 GB en cuantización de 5 bits; se requiere al menos esa cantidad de memoria unificada para cargar los pesos, más overhead para el codificador de visión, el drafter MTP y el contexto.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (serie M con 64 GB o superior como referencia práctica); no es compatible de forma nativa con GPUs NVIDIA o AMD mediante MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente (por ejemplo, Mac Studio o MacBook Pro con 64 GB o más); no en GPUs de consumo tradicionales con 8-24 GB de VRAM.
- Opciones de despliegue: MLX-VLM con soporte para Qwen4 (rama específica indicada en la model card); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-5bit-Group128 | 55.964.637.075 (safetensors) | no disponible | Apache 2.0 | MLX safetensors 5 bits | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | safetensors originales | Hugging Face |
| Otras conversiones MLX del mismo modelo base | no disponible | no disponible | Apache 2.0 | MLX | no disponible |

No se dispone de datos de rendimiento ni de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 5 bits puede degradar la calidad de las respuestas frente al modelo base en tareas sensibles a precisión, como matemáticas o razonamiento complejo.
- No se documentan sesgos conocidos, pero al no detallarse los datos de entrenamiento del modelo base, no es posible evaluar sesgos de forma rigurosa.
- Riesgo de alucinación inherente a los modelos generativos; no se aportan evaluaciones de fiabilidad.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar el archivo `LICENSE` del repositorio para los términos exactos de redistribución.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-04), por lo que no cuenta con validación de la comunidad.
- Requiere una rama específica de MLX-VLM para Qwen4, lo que limita la compatibilidad con versiones estándar.
- El tokenizer original requiere Python desde el checkpoint fuente fijado, según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-5bit-Group128
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte Qwen4 (rama específica): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1

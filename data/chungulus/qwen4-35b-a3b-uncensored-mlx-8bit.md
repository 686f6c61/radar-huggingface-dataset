# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una variante multimodal (image-text-to-text) de la familia Qwen4 con arquitectura MoE, orientada a ejecución en hardware Apple Silicon mediante el framework MLX. El paquete conserva el codificador de visión y el drafter MTP nativo para decodificación especulativa.

El modelo base es una versión "uncensored" (sin los filtros de alineamiento habituales) del Qwen4-35B-A3B, lo que implica que se ha sometido a algún proceso de fine-tuning para eliminar rechazos y restricciones de contenido. La cuantización a 8 bits reduce el peso del repositorio a 61,6 GB, aunque el recuento real de parámetros en safetensors asciende a 55.964.637.075 (unos 56.000 millones), cifra que no coincide con la nomenclatura "35B-A3B" del nombre, probablemente porque incluye el codificador de visión y otros componentes.

Es relevante para desarrolladores que trabajan en ecosistema Apple y necesitan un modelo multimodal de gran tamaño con capacidades de razonamiento y generación de imágenes a texto, sin restricciones de contenido, ejecutable localmente vía MLX. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" plantea consideraciones éticas y de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe) con codificador de visión y drafter MTP |
| Parámetros totales | 55.964.637.075 (según safetensors) |
| Parámetros activos | no disponible (el nombre sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), incluye directorio mtp-drafter/ |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (Mixture of Experts) denominada qwen4_moe, con un codificador de visión integrado que permite entrada image-text-to-text. Incluye un drafter MTP (Multi-Token Prediction) nativo en el directorio `mtp-drafter/`, lo que habilita decodificación especulativa para acelerar la inferencia. La conversión a MLX 8-bit registra los ajustes de cuantización de tensores en `config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El proceso de "uncensoring" sugiere un fine-tuning adicional para eliminar rechazos, pero no se detallan los datos ni el método. El tokenizer original proviene del checkpoint fuente fijado, y se indica que requiere Python del repositorio original.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imágenes y texto (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales.
- Razonamiento y matemáticas (presumiblemente, aunque no confirmado por benchmarks).
- Generación de código (no confirmado explícitamente).
- Decodificación especulativa mediante drafter MTP para mayor velocidad.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "uncensored": ausencia de filtros de rechazo, lo que permite generar contenido que otros modelos bloquearían.

## Casos de uso

- Análisis de imágenes en local: el modelo puede recibir una imagen y generar descripciones detalladas o responder preguntas sobre su contenido, aprovechando el codificador de visión y la ejecución en Apple Silicon mediante MLX.
- Asistente conversacional sin restricciones: para investigación sobre alineamiento y seguridad, permite explorar respuestas sin filtros en entornos controlados.
- Generación de contenido creativo sin censura: escritura de ficción, guiones o material que requiera temáticas sensibles, con la advertencia de revisión humana.
- Prototipado rápido en macOS: gracias a MLX y la cuantización 8-bit, se puede desplegar en un Mac Studio o MacBook Pro con memoria unificada suficiente para pruebas de concepto multimodales.
- Investigación en decodificación especulativa: el drafter MTP incluido permite experimentar con técnicas de aceleración de inferencia en MLX.
- Evaluación de sesgos y robustez: al ser un modelo "uncensored", sirve como caso de estudio para medir la eficacia de los mecanismos de seguridad en modelos open source.
- Automatización de tareas de visión por computador en local: clasificación, extracción de información de imágenes, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 61,6 GB en 8-bit, por lo que se necesita al menos esa cantidad de memoria unificada en Apple Silicon (o VRAM en GPU, aunque MLX está optimizado para Apple).
- GPU recomendadas: Apple M2 Ultra / M3 Max / M4 Max con 64 GB o más de memoria unificada. Para GPU NVIDIA no es el formato nativo (MLX), pero podría convertirse.
- ¿Cabe en consumer GPU? En Apple Silicon de gama alta sí; en GPUs de consumo NVIDIA con 24 GB no cabría en 8-bit sin offloading.
- Opciones de despliegue: MLX-VLM (con soporte Qwen4), según la model card. No se mencionan vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información.

## Limitaciones y advertencias

- El modelo es "uncensored": puede generar contenido ofensivo, ilegal o dañino sin filtros. No apto para producción sin moderación externa.
- Sesgos conocidos: no documentados, pero al ser un fine-tuning sin alineamiento, es probable que herede y amplifique sesgos del modelo base.
- Riesgo de alucinación: alto en modelos no alineados; no hay evaluaciones disponibles.
- Limitaciones de contexto e idioma: no se especifican; el tokenizer original puede tener limitaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede violar leyes locales; el usuario es responsable.
- Caveat para producción: la cuantización 8-bit puede degradar ligeramente la calidad frente al modelo original; el formato MLX limita el despliegue a ecosistema Apple.
- El nombre "35B-A3B" no coincide con los parámetros reales (56B), lo que puede generar confusión sobre el tamaño y los requisitos.

## Enlaces

- [Hugging Face: Chungulus/Qwen4-35B-A3B-Uncensored-MLX-8bit](https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-8bit)
- [Modelo base: OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [MLX-VLM con soporte Qwen4 (commit)](https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1)

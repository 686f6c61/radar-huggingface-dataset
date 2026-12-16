# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP es un repositorio de pesos auxiliares de predicción multi-token (MTP) para decodificación especulativa, publicado por GCSA-AiLab sobre el modelo base Qwen/Qwen3.8-Flash-Next-FP8. No es un modelo autónomo: contiene únicamente los tensores MTP y requiere el modelo principal correspondiente (versiones MLX 4bit, 6bit u 8bit del mismo autor) para generar respuestas.

El modelo base Qwen3.8-Flash-Next es un modelo multimodal experimental de Qwen que anticipa la arquitectura de Qwen4. Combina una mezcla de expertos (MoE) de 48 capas con atención dispersa por bloques para reducir el coste de entradas largas, y añade componentes separados de embeddings n-gram (51B parámetros) y de predicción multi-token (4B parámetros). La variante "Abliterated" aplica la técnica Abliterix para ajustar el comportamiento de rechazo del modelo original.

Este repositorio es relevante para desarrolladores que ejecutan el modelo principal en Apple Silicon con MLX y quieren acelerar la inferencia mediante decodificación especulativa. El tamaño del repo es de 2,7 GB (2,513 GiB en ficheros de modelo), distribuido en 14 shards e índice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 48 capas con atención dispersa por bloques; componente MTP separado |
| Parametros totales | 125B en el backbone de lenguaje, más 51B en embeddings n-gram y 4B en MTP (especificaciones del modelo base) |
| Parametros activos | 6B por token (backbone de lenguaje) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | FP8 en el modelo base; este repo contiene pesos MTP en su precisión de origen |
| Idiomas soportados | Multilingüe |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | safetensors (MLX), 14 shards más índice |

## Arquitectura y entrenamiento

El backbone del modelo base es un transformer de mezcla de expertos con 48 capas que activa 6B parámetros por token sobre un total de 125B. La innovación principal es la atención dispersa: selecciona pasajes relevantes en bloques pequeños para reducir el coste computacional de entradas largas, lo que permite ventanas de 262.144 tokens nativos y hasta 1.000.000 con escalado YaRN. El modelo es multimodal (texto, imágenes y vídeo como entrada; texto, código o peticiones de tool calling como salida) y permite ajustar el esfuerzo de razonamiento.

El componente MTP (multi-token prediction) añade 4B parámetros y se usa como sidecar para decodificación especulativa: predice varios tokens por paso para acelerar la generación. Según el manifiesto `mtp_manifest.json`, los tensores conservan su precisión de origen y el loader MLX `qwen4_exp` no integraba este componente en el momento de la exportación. La variante Abliterated modifica el comportamiento de rechazo mediante Abliterix; la documentación no reporta tasas de rechazo comparables ni puntuaciones de capacidad general para estas versiones modificadas. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable.
- Análisis de código a través de múltiples documentos.
- Interpretación de gráficos, imágenes y vídeo (capacidades del modelo base).
- Solicitud de llamadas a herramientas (tool calling) como salida.
- Decodificación especulativa mediante el componente MTP incluido en este repo.
- Soporte multilingüe.
- Comportamiento de rechazo ajustado mediante Abliterix (sin métricas publicadas).
- No puede generar respuestas por sí solo: requiere el modelo principal MLX correspondiente.

## Casos de uso

- Aceleración de inferencia en Apple Silicon: cargar este sidecar MTP junto con el modelo principal MLX (4bit, 6bit u 8bit) para reducir la latencia de generación mediante decodificación especulativa en Mac con chip Apple.
- Procesamiento de documentos largos: aprovechar la ventana de 262.144 tokens (hasta 1.000.000 con YaRN) del modelo base para resumir o consultar repositorios de código completos, con el MTP reduciendo el coste de generación.
- Análisis de código multi-documento: el modelo base puede analizar código repartido en varios ficheros; el sidecar MTP acelera las respuestas en pipelines de revisión de código locales.
- Interpretación de gráficos y vídeo: el modelo base acepta imágenes y vídeo como entrada; el MTP acelera la generación de descripciones o extracción de datos en entornos MLX.
- Asistentes con tool calling: el modelo base emite peticiones de llamada a herramientas; el MTP acelera la generación de esas peticiones en flujos agénticos locales.
- Evaluación de comportamiento sin rechazos: la variante Abliterated permite estudiar respuestas en escenarios donde el filtrado de rechazo del modelo original resulta limitante, siempre que se cumpla la licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones oficiales de benchmarks aplican únicamente al modelo sin modificar y que no se reportan tasas de rechazo comparables ni puntuaciones de capacidad general para las versiones con Abliterix.

## Requisitos de hardware

- Este repositorio contiene solo los pesos MTP (2,513 GiB en 14 shards); el consumo de memoria real depende del modelo principal MLX que se cargue junto a él y de la longitud de contexto.
- El modelo base tiene 125B parámetros totales y 6B activos por token; las versiones MLX 4bit, 6bit y 8bit del mismo autor están pensadas para ejecutarse en Apple Silicon.
- No se dispone de estimaciones de VRAM ni de GPU recomendadas para el modelo base en la información proporcionada.
- Opciones de despliegue: runtime MLX con el loader `qwen4_exp`; el componente MTP no estaba integrado en ese loader en el momento de la exportación, por lo que puede requerir carga manual según el manifiesto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP (este repo) | 4B en MTP; backbone base 125B/6B activos | 262.144 (hasta 1.000.000 con YaRN) | qwen-community-license-1.0 | Hugging Face, 14 shards safetensors MLX |
| Qwen3.8-Flash-Next-FP8 (base oficial) | 125B/6B activos + 51B n-gram + 4B MTP | 262.144 (hasta 1.000.000 con YaRN) | qwen-community-license-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit/6bit/8bit (modelo principal del mismo autor) | Backbone completo en MLX cuantizado | 262.144 (hasta 1.000.000 con YaRN) | qwen-community-license-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-FP8-Abliterated-GGUF (mismo autor) | Backbone completo en GGUF | 262.144 (hasta 1.000.000 con YaRN) | qwen-community-license-1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo autónomo: sin el modelo principal correspondiente no puede generar respuestas.
- Los tensores MTP conservan su precisión de origen y el loader MLX `qwen4_exp` no integraba este componente al exportar; puede ser necesaria carga manual.
- Las puntuaciones oficiales de benchmarks solo aplican al modelo sin modificar; no hay métricas publicadas para la variante Abliterated.
- La modificación Abliterix ajusta el comportamiento de rechazo sin métricas comparables publicadas, lo que introduce incertidumbre sobre el comportamiento en producción.
- Licencia qwen-community-license-1.0: hay que revisar sus restricciones antes de uso comercial.
- Las especificaciones de parámetros y contexto son del modelo base; las entradas soportadas y el contexto usable dependen de los ficheros, el runtime y la memoria disponible.
- Riesgo de alucinación y sesgos: no hay información específica publicada para esta variante.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Modelo principal MLX 4bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit
- Modelo principal MLX 6bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit
- Modelo principal MLX 8bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit
- Archivo MLX (notas técnicas): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
- Archivo GGUF (notas técnicas): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP/blob/main/docs/en.md

# jx888jx888/VELD-Qwen3VL-8B-GeoEvidence6K-step210

## Resumen

VELD-Qwen3VL-8B-GeoEvidence6K-step210 es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario jx888jx888 dentro de un experimento denominado `veld_exp1`. El modelo está especializado en teledetección (remote sensing) y se ha entrenado sobre el conjunto de datos GeoEvidence-6K, orientado a tareas de razonamiento visual con evidencia geográfica.

El modelo conserva la arquitectura Qwen3-VL de 8.767.123.696 parámetros totales, con pesos fusionados en BF16 (formato `safetensors`, 750 tensores) tras un entrenamiento distribuido con FSDP sobre 16 GPUs H20 (`world_size=16`). El checkpoint publicado corresponde al paso global 210, que según la model card alcanza una puntuación de evaluación directa de 50,74 en la métrica principal registrada en SwanLab.

Es relevante para desarrolladores e investigadores que trabajan en aplicaciones de análisis de imágenes satelitales o aéreas con modelos de visión-lenguaje, ya que ofrece una alternativa de código abierto (licencia Apache 2.0) construida sobre una base sólida y ampliamente soportada por los principales frameworks de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal visión-lenguaje) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 750 tensores, 17,5 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto. El ajuste fino se realizó en el experimento `veld_exp1` sobre 16 GPUs H20 con `world_size=16` y FSDP (Fully Sharded Data Parallel), con una frecuencia de guardado de 1 paso y un total de 210 pasos de entrenamiento. El checkpoint publicado corresponde al paso global 210 y los pesos se fusionaron en BF16 (`merged-fsdp`) en un único `model.safetensors` de 750 tensores.

El conjunto de datos de entrenamiento es GeoEvidence-6K, orientado a teledetección y razonamiento con evidencia geográfica. El código fuente del entrenamiento está en el repositorio `veydon/rs-opsd-code`, rama `momo`, commit `09ed9eb30e5fc85d3ab7505f04203f83006bd41b`. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en esta fase.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y texto (herencia de Qwen3-VL-8B-Instruct).
- Análisis de imágenes de teledetección (satélite, aérea) y razonamiento con evidencia geográfica, según el dominio de especialización del ajuste.
- Capacidades de visión-lenguaje propias de la familia Qwen3-VL (interpretación de imágenes, respuesta a preguntas visuales).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (se hereda potencialmente de la base, pero no se confirma).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Análisis de imágenes satelitales para detección de cambios: el modelo puede recibir pares de imágenes de una misma zona y generar descripciones o respuestas sobre cambios observados, aprovechando su especialización en teledetección.
- Respuesta a preguntas visuales sobre cartografía y mapas: útil para interpretar figuras geográficas y responder consultas en lenguaje natural sobre elementos visibles.
- Extracción de evidencia geográfica en informes: el ajuste sobre GeoEvidence-6K lo orienta a localizar y justificar evidencias visuales en imágenes, adecuado para pipelines de documentación automática.
- Asistencia en tareas de evaluación de daños: a partir de imágenes aéreas, el modelo puede generar descripciones estructuradas de áreas afectadas, apoyando flujos de triaje.
- Prototipado de asistentes para investigadores en ciencias de la Tierra: integrado en cuadernos o APIs para consultas interactivas sobre imágenes de observación terrestre.
- Generación de descripciones automáticas de imágenes para catálogos: etiquetado y resumen de grandes volúmenes de imágenes de teledetección en bases de datos.
- Integración en pipelines de visión por computador: como módulo de razonamiento de alto nivel que complementa detectores y segmentadores clásicos.

## Benchmarks y rendimiento

La model card incluye una línea de evaluación directa (`scores.csv`) con los valores `210, 50.74, 61.30, 29.47, 47.17` asociados al paso 210. No se especifica en la información proporcionada a qué métricas corresponden esos valores ni con qué modelos se comparan, por lo que no se presentan como tabla de benchmarks comparativos.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica en torno a 20-24 GB para contexto moderado).
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB; en 4 bits: en torno a 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: H20 (usadas en entrenamiento), A100 40/80 GB, H100; en consumer, RTX 4090 24 GB puede ejecutar BF16 con contexto limitado, y GPUs de 16 GB o menos requerirían cuantización.
- Opciones de despliegue: al ser un modelo Qwen3-VL en safetensors, es compatible con frameworks que soporten dicha arquitectura (vLLM, Transformers, TGI); la compatibilidad con llama.cpp/Ollama no está confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELD-Qwen3VL-8B-GeoEvidence6K-step210 | 8,77 B | no disponible | Teledetección / visión-lenguaje | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | ~8 B | no disponible | Visión-lenguaje general | apache-2.0 (según base) | Hugging Face |
| Otros VLMs de ~8 B (p. ej. Llama-3.2-Vision-11B, InternVL) | 8-11 B | no disponible | Visión-lenguaje general | variable | Hugging Face |

La comparativa se limita a la información disponible; no se dispone de datos de rendimiento comparativo entre estos modelos en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con solo 17 descargas y 0 likes en el momento de la consulta; no ha pasado por una validación comunitaria amplia.
- Es un checkpoint intermedio (paso 210 de 210) de un experimento de investigación; puede no estar optimizado para producción.
- Riesgo de alucinación inherente a los modelos visión-lenguaje, especialmente en descripciones de imágenes ambiguas o de baja resolución.
- No se documentan sesgos conocidos ni evaluación de robustez; se desconoce el comportamiento fuera del dominio de teledetección.
- No se especifican idiomas soportados; se asume herencia de la base, pero sin confirmación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones de la base Qwen3-VL-8B-Instruct.
- El repositorio ocupa 17,5 GB; la descarga y el despliegue requieren recursos considerables.
- No hay información sobre cuantizaciones publicadas ni sobre el pipeline de inferencia recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/jx888jx888/VELD-Qwen3VL-8B-GeoEvidence6K-step210
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Evaluación SwanLab: https://swanlab.cn/@Veydon/VELD/runs/u8esiig4
- Entrenamiento SwanLab: https://swanlab.cn/@Veydon/VELD/runs/f48bb9e9f53e747f
- Repositorio de código (referenciado en model card): `veydon/rs-opsd-code`, rama `momo`, commit `09ed9eb30e5fc85d3ab7505f04203f83006bd41b`

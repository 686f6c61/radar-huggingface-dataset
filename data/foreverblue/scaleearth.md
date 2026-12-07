# ForeverBlue/ScaleEarth

## Resumen

ScaleEarth es un modelo de visión-lenguaje (VLM) especializado en teledetección y observación de la Tierra, desarrollado por el grupo ForeverBlue en colaboración con el equipo deep-efficiency-ntu. Se construye sobre el backbone Qwen3-VL-8B, adaptado mediante un esquema de ajuste fino eficiente en parámetros denominado CS-HLoRA (gated low-rank adaptation), descrito en el artículo "One Adapter, Every Resolution: Gated Low-Rank Adaptation for Remote Sensing VLMs". El modelo resuelve el problema de procesar imágenes de satélite y escenas aéreas a resoluciones muy dispares sin necesidad de reentrenar el backbone para cada escala.

El modelo tiene 8.767 millones de parámetros en formato safetensors y se distribuye con licencia MIT, lo que facilita su uso comercial. Su pipeline es image-text-to-text y está orientado a tareas de visual question answering (VQA) sobre imágenes de observación de la Tierra, como conteo de edificios, descripción de escenas o razonamiento geográfico.

La relevancia actual radica en la creciente demanda de modelos abiertos capaces de interpretar imágenes de satélite con contexto largo y adaptabilidad multi-resolución, un nicho tradicionalmente dominado por modelos propietarios. ScaleEarth publica además el dataset GeoScale-VQA y el código de inferencia, lo que permite reproducibilidad y ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-8B + adaptadores CS-HLoRA) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 20,6 GB |
| Rank de adaptadores | 64 (sobre todas las proyecciones de atencion y FFN del LLM) |
| Backbone base | Qwen3-VL-8B (adaptado a teledeteccion) |

## Arquitectura y entrenamiento

ScaleEarth parte del backbone Qwen3-VL-8B, un transformer multimodal que combina una torre de visión con un LLM. Sobre este backbone se aplica CS-HLoRA, un esquema de adaptación de bajo rango con compuerta (gated low-rank adaptation) de rank 64, aplicado a todas las proyecciones de atención y de feed-forward del LLM. El modelo incluye además una cabeza de escala SSE-U y una torre de visión específica (fichero `vit.safetensors`). La innovación principal es la capacidad de manejar resoluciones de entrada arbitrarias con un único adaptador, evitando reentrenar el modelo para cada escala de imagen satelital.

El entrenamiento se realizó en dos etapas: Stage 1 sobre el dataset RS-GPT4V (adaptación al dominio de teledetección) y Stage 2 sobre GeoScale-VQA (ajuste específico para VQA multi-resolución). No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes de satélite y escenas aéreas.
- Visual question answering (VQA) en dominio de teledetección: conteo de objetos, descripción de escenas, razonamiento geográfico.
- Procesamiento de imágenes a múltiples resoluciones mediante un único adaptador (capacidad central del modelo).
- Comprensión de imágenes image-text-to-text con pipeline conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Conteo y detección de edificios en imágenes satelitales: el modelo responde a preguntas como "How many buildings are visible?" directamente sobre la imagen, útil en planificación urbana y catastro.
- Análisis de cambios en el territorio: comparando escenas de distintas fechas, el modelo puede describir diferencias en cobertura vegetal, construcción o infraestructura, gracias a su adaptación al dominio de observación de la Tierra.
- Monitorización agrícola: responder a preguntas sobre estado de cultivos, extensión de parcelas o presencia de anomalías a partir de imágenes multiespectrales o de alta resolución.
- Evaluación de daños tras desastres naturales: descripción rápida de escenas aéreas para priorizar intervenciones de emergencia.
- Generación de informes geoespaciales asistidos: el modelo puede redactar descripciones textuales de escenas a partir de imágenes, integrable en pipelines de documentación cartográfica.
- Investigación en teledetección: servir como base para experimentos de VQA y ajuste fino sobre nuevos datasets, gracias a la publicación del código y del dataset GeoScale-VQA.
- Verificación de cobertura de infraestructuras: comprobar presencia de carreteras, tendidos eléctricos o embalses en imágenes de satélite para auditorías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.767 millones de parámetros en precisión FP16 se requieren aproximadamente 17,5 GB de VRAM; en cuantización de 8 bits, unos 9 GB; en 4 bits, unos 5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización 8 bits o 4 bits; en RTX 3090 con 8 bits.
- Opciones de despliegue: el autor proporciona un paquete Python propio (`scaleearth.infer`) y el repositorio GitHub; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScaleEarth | 8,77 B | no disponible | Teledeteccion / VQA | MIT | Hugging Face |
| Qwen3-VL-8B (base) | ~8 B | no disponible | Vision-lenguaje general | no disponible en esta ficha | Hugging Face |
| Otros VLM de teledeteccion | no disponible | no disponible | Teledeteccion | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets de teledetección (RS-GPT4V y GeoScale-VQA), puede heredar sesgos geográficos de las regiones representadas.
- Riesgo de alucinación: como todo VLM, puede generar descripciones plausibles pero incorrectas sobre objetos no presentes en la imagen; en aplicaciones críticas (catastro, emergencias) requiere verificación humana.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la model card está en inglés y no confirma capacidades multilingües.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación con atribución; conviene revisar las licencias del backbone Qwen3-VL-8B y de los datasets de entrenamiento.
- Caveats para producción: el modelo tiene muy pocas descargas (4) y un solo like, lo que sugiere escasa validación comunitaria; el pipeline de despliegue es propio y no está integrado en frameworks estándar como vLLM o TGI; el tamaño del repo (20,6 GB) implica requisitos de almacenamiento considerables.

## Enlaces

- Hugging Face: https://huggingface.co/ForeverBlue/ScaleEarth
- Paper: https://arxiv.org/abs/2605.07562
- Código: https://github.com/deep-efficiency-ntu/ScaleEarth
- Dataset: https://huggingface.co/datasets/ForeverBlue/GeoScale-VQA
- Logo: https://raw.githubusercontent.com/deep-efficiency-ntu/ScaleEarth/main/assets/logo.png

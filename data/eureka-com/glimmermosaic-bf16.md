# Eureka-COM/GlimmerMosaic-BF16

## Resumen

GlimmerMosaic-BF16 es la redistribución en precisión BF16 de Muse-Glimmer-1.5-30B, un modelo multimodal de entrada imagen-texto y salida texto desarrollado originalmente por Meta Superintelligence Labs. El proyecto GlimmerMosaic, mantenido por Eureka-COM, no aplica entrenamiento adicional: sus 12 shards de pesos y 9 ficheros auxiliares son bit a bit idénticos al release fijado del modelo base y ocupan 59,58 GB en el repositorio.

El modelo está pensado para tareas de conversación multimodal, con capacidad declarada de procesar texto e imagen en la entrada (`image-text-to-text`). Su relevancia actual es doble: por un lado ofrece una copia verificable y de acceso directo de un modelo de casi 30.000 millones de parámetros bajo licencia Apache 2.0, y por otro sirve de base para el estudio de documentos largos que Eureka-COM publica por separado, aunque ese estudio empleó código de inferencia propio que modifica la lectura del contexto previo.

Esta ficha describe únicamente lo que consta en la información disponible: identificación del modelo, pesos, licencia, relación con el modelo base y referencias al estudio asociado. Los datos de contexto, cuantizaciones nativas, idiomas soportados y benchmarks del runtime estándar no están publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline `muse_glimmer`; no se detalla si es transformer denso, MoE o híbrida) |
| Parametros totales | 29.776.626.688 (aproximadamente 29,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 como peso publicado; los derivados cuantizados se ofrecen en el repositorio separado GlimmerMosaic-GGUF con seis opciones |
| Idiomas soportados | no disponible (el campo de idiomas del Hub aparece vacío) |
| Licencia | Apache 2.0, con política de uso adicional en el fichero USAGE_POLICY.md |
| Formato de pesos | safetensors (12 shards), compatible con la librería `transformers` |
| Tamano del repositorio | 59,6 GB (12 shards de pesos y 9 ficheros auxiliares) |
| Tipo de entrada/salida | image-text-to-text (multimodal entrada, texto en salida) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (release fijado 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa) |
| Instalación | `hf download Eureka-COM/GlimmerMosaic-BF16 --local-dir ./glimmer` |

## Arquitectura y entrenamiento

No hay información pública en la model card sobre la arquitectura interna del modelo (más allá de la etiqueta de pipeline `muse_glimmer` y del uso de `transformers`), sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron etapas de RLHF o DPO. El autor lo declara explícitamente: no se ha realizado entrenamiento adicional y los pesos reproducen exactamente el release fijado de Meta.

El único detalle técnico diferencial documentado pertenece al estudio de documentos largos, no al modelo en sí. Ese estudio, publicado en el conjunto de datos GlimmerMosaic-Eval, utilizó los mismos valores BF16 pero con código de inferencia personalizado que modificaba cómo el modelo trataba el contexto anterior y releía extractos antes de responder. El propio autor advierte que las puntuaciones publicadas corresponden a esas ejecuciones y que el runtime estándar no se ha medido en las mismas tareas, por lo que las cifras del estudio no deben atribuirse al modelo descargado sin más.

## Capacidades

- Generación de texto a partir de entradas que combinan imagen y texto (pipeline declarado `image-text-to-text`).
- Conversación multimodal de un solo turno o multiturno, según la etiqueta `conversational` del modelo.
- Compatibilidad con endpoints hospedados o propios (etiqueta `endpoints_compatible`).
- Uso directo desde la librería `transformers` para cargar los pesos en BF16.
- Inferencia con llama.cpp mediante los GGUF derivados del repositorio GlimmerMosaic-GGUF.
- Capacidad de razonamiento sobre documentos largos: documentada únicamente bajo el código de inferencia personalizado del estudio, no en el runtime estándar.
- Soporte de tool calling, agentes, matemáticas, código o modo de razonamiento extendido: no disponible en la información publicada.
- Capacidades multilingües: no disponible; el campo de idiomas está vacío.

## Casos de uso

- Evaluación comparativa de modelos multimodales: al ser una copia bit a bit de Muse-Glimmer-1.5-30B, sirve como referencia reproducible para medir diferencias entre runtimes (transformers frente a llama.cpp con GGUF) sin variación de pesos.
- Análisis de documentos largos con imágenes intercaladas: escenarios de informes técnicos o contratos con figuras, donde el modelo procesa texto e imagen y el estudio de Eureka-COM aporta métricas de recuperación de información en ventanas largas, siempre que se reproduzca su código de inferencia.
- Asistente conversacional multimodal en producto interno: integrable vía `transformers` o endpoints compatibles para consultas sobre capturas, diagramas o fotos acompañadas de texto.
- Despliegue con restricciones de memoria: la versión BF16 requiere hardware de gama alta, pero los seis GGUF derivados permiten ejecutar el mismo modelo en máquinas con GPUs de consumo o incluso CPU, ajustando la cuantización al presupuesto.
- Base para fine-tuning propio: al publicarse bajo Apache 2.0 con pesos completos en safetensors, puede servir de punto de partida para ajustes con LoRA o SFT en dominios verticales (el repo no incluye recetas, pero el formato es estándar).
- Verificación de integridad y auditoría de licencias: equipos que necesiten una copia con shards idénticos a un release fijado de Meta y con licencia y política de uso separadas en el repositorio.
- Prototipado de pipelines RAG multimodales: como generador final en sistemas que recuperan fragmentos de texto e imágenes, con la advertencia de que las métricas de contexto largo del estudio no están replicadas en el runtime estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en el runtime estándar dentro de la información disponible. El autor indica explícitamente que las puntuaciones del estudio de documentos largos se obtuvieron con código de inferencia personalizado y no se han medido en el runtime estándar sobre las mismas tareas, por lo que no se presentan como comparativa de MMLU, HumanEval, GSM8K u otros.

| Benchmark | GlimmerMosaic-BF16 (runtime estándar) | Notas |
|---|---|---|
| MMLU | no disponible | |
| HumanEval | no disponible | |
| GSM8K | no disponible | |
| Estudio de documentos largos | Publicado con código propio | Resultados en GlimmerMosaic-Eval; no aplicables al runtime estándar |

## Requisitos de hardware

- VRAM estimada para inferencia: con 29,78 mil millones de parámetros en BF16 (2 bytes por parámetro), los pesos ocupan unos 59,6 GB. La inferencia requiere al menos ese espacio más la caché KV, cuyo tamaño depende de la longitud de contexto (no publicada).
- GPU recomendadas: hardware con 80 GB de VRAM o más (A100 80 GB, H100 80 GB) para BF16 en una sola tarjeta; configuraciones multi-GPU con particionado de shards para presupuestos menores.
- GPU de consumo: no cabe en GPUs de consumo en BF16 (24 GB en una RTX 4090). Para equipos de consumo hay que recurrir a los seis GGUF de GlimmerMosaic-GGUF con cuantizaciones agresivas.
- Despliegue: `transformers` (soporte oficial según Meta), llama.cpp vía GGUF, y endpoints compatibles. No se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.
- Almacenamiento: 59,6 GB para el repositorio completo en BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlimmerMosaic-BF16 | 29,78 mil millones | no disponible | imagen-texto a texto | Apache 2.0 | Hugging Face, pesos safetensors BF16 |
| Muse-Glimmer-1.5-30B (Meta) | 29,78 mil millones (mismos pesos) | no disponible | imagen-texto a texto | Apache 2.0 | Hugging Face, release fijado con guía de inicio |
| GlimmerMosaic-GGUF | 29,78 mil millones (cuantizados) | no disponible | imagen-texto a texto | Apache 2.0 | Hugging Face, seis opciones GGUF |

No se dispone de datos de otros modelos multimodales comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo proyecto.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son idénticos a Muse-Glimmer-1.5-30B; cualquier mejora atribuida al proyecto procede del código de inferencia del estudio, no del modelo descargado.
- Las puntuaciones del estudio de documentos largos no son reproducibles con el runtime estándar según el propio autor; no deben citarse como rendimiento del modelo.
- No hay información pública sobre sesgos, datos de entrenamiento, idiomas soportados ni longitud de contexto.
- Riesgo de alucinación y comportamiento en dominios sensibles: no documentado en la model card.
- Requisitos de memoria muy altos en BF16 (unos 59,6 GB solo en pesos), lo que dificulta el despliegue en infraestructura modesta.
- Licencia Apache 2.0 con una política de uso adicional (USAGE_POLICY.md) que conviene revisar antes de uso comercial o de redistribución.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: es una publicación muy reciente (creada el 27 de diciembre de 2026) sin validación comunitaria.
- Compatibilidad con versiones concretas de `transformers` y con runtimes de servicio no está detallada; se remite a la guía de Meta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16
- Model card en japonés: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16/blob/main/README_ja.md
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release fijado del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Guía de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variantes GGUF: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF
- Conjunto de datos del estudio de documentos largos: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval
- Gráfico de resultados: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/resolve/main/reports/recall-en.png
- Resultados en Excel: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/resolve/main/reports/GlimmerMosaic-results-en.xlsx?download=true
- Visor de resultados: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/viewer/summary/test
- Predicciones: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/viewer/predictions/test
- Licencia: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16/blob/main/LICENSE
- Política de uso: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16/blob/main/USAGE_POLICY.md

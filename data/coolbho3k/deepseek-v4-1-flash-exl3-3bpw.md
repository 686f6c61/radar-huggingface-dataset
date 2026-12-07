# coolbho3k/DeepSeek-V4.1-Flash-EXL3-3bpw

## Resumen

DeepSeek-V4.1-Flash-EXL3-3bpw es una cuantización experimental de pesos del modelo multimodal DeepSeek-V4.1-Flash, publicada por el usuario coolbho3k. Se trata de un checkpoint de tipo image-text-to-text en el que los 40 bloques del backbone y los 15.360 expertos enrutados se han recuantizado a 3 bits con EXL3 (MUL1) y calibración, mientras que el vision transformer y el aligner conservan sus bytes originales en BF16. El modelo base lo desarrolla DeepSeek y esta release concreta es un trabajo de terceros orientado a reducir el coste de almacenamiento y de inferencia.

El interés de esta ficha no está en el modelo original, sino en la receta de cuantización y en el ecosistema de serving que la acompaña. El checkpoint no es un drop-in para vLLM estándar ni para ExLlamaV3: requiere una integración específica de vLLM/EXL3, hooks personalizados de DCP y propiedad de caché, integración de engramas en SSD, carga en streaming y kernels acotados para GB10. La model card publica una receta de despliegue sobre dos DGX Spark con decodificación especulativa DSpark, contexto de 1.048.576 tokens y métricas de calidad medidas frente al modelo original.

La relevancia actual es doble: por un lado, muestra hasta dónde se puede comprimir un MoE de más de 100.000 millones de parámetros manteniendo una divergencia KL baja frente al original; por otro, documenta con detalle los requisitos de infraestructura y las limitaciones de una release de pesos de este tipo, algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con vision transformer y aligner; etiqueta de arquitectura deepseek_v41 |
| Parametros totales | 111.047.990.384 |
| Parametros activos | no disponible (la model card no publica el número de parámetros activos del modelo base) |
| Longitud de contexto | 1.048.576 tokens en la receta de serving publicada |
| Tipos de cuantizacion | EXL3 3bpw calibrado en expertos enrutados (MUL1); routers, expertos compartidos y tensores no enrutados copiados del original; vision transformer y aligner en BF16; engramas originales en FP8; draft/MTP retenidos sin cargar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (51 shards del modelo activo, 2 de engramas SSD, 2 de draft/MTP) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek con 40 capas de backbone y 15.360 expertos enrutados, acompañado de un vision transformer y un aligner para entrada de imagen. Esta release no entrena el modelo: parte del checkpoint nativo en precisión mixta/FP4 publicado por DeepSeek y aplica una cuantización EXL3 de 3 bits por peso a los expertos enrutados, con hasta 65.536 filas de calibración por experto extraídas del pool completo. La revisión actual (refit completo del pool, 2026-09-27) reescribió los shards 1 a 50; el shard 51, las tablas de engramas y los pesos draft/MTP son idénticos byte a byte a la subida anterior.

La innovación técnica principal no está en el entrenamiento sino en el empaquetado y el runtime. Los engramas originales en FP8 se conservan bajo `engrams/` para búsqueda respaldada por SSD en lugar de cargarse en GPU, y los pesos draft/MTP originales se retienen bajo `draft/` aunque la receta actual no los carga, usando en su lugar un drafter DSpark separado. La receta de serving combina TP2/DCP2, decodificación especulativa DSpark, KV principal en NVFP4 con escalas buscadas, claves del indexador disperso en NVFP4, KV de ventana deslizante en FP8 y contexto de 1.048.576 tokens.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con vision transformer y aligner intactos en BF16.
- Procesamiento de imágenes: la model card reporta una suite de 24 preguntas sobre imágenes con 19–20 aciertos según la configuración de runtime.
- Razonamiento matemático: la subida anterior obtuvo 63/64 en GSM8K con el modo de pensamiento desactivado; no se ha repetido en los pesos actuales.
- Contexto largo: recuperación sintética superada con prompts de 131.062, 524.279 y 1.039.993 tokens en la receta publicada.
- Decodificación especulativa: integración con un drafter DSpark externo, con aceptación reme­dida sobre los pesos actuales.
- Capacidades de agente y tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento: la model card menciona pruebas con thinking desactivado, pero no detalla el mecanismo.

## Casos de uso

- Investigación sobre cuantización extrema de MoE: el checkpoint permite estudiar el impacto de 3 bits por peso en expertos enrutados con métricas de divergencia KL y acuerdo top-1 frente al original, útil para grupos que trabajan en compresión de modelos.
- Despliegue de contexto muy largo en hardware limitado: con 1.048.576 tokens de ventana y engramas en SSD, encaja en escenarios de análisis de documentación extensa o corpus legales donde no se dispone de un clúster de GPUs de gama alta.
- Serving multimodal en dos nodos DGX Spark: la receta publicada permite montar un endpoint image-text-to-text con 28–46 tokens/s en decodificación serial y 60–65 tokens/s agregados con seis peticiones concurrentes.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir el coste de integraciones personalizadas de vLLM/EXL3 frente a alternativas estándar, dado que la model card documenta revisiones exactas de vLLM y ExLlamaV3.
- Prototipado de asistentes sobre imágenes con contexto largo: la suite de 24 imágenes y la recuperación a 1M de tokens permiten validar pipelines de pregunta-respuesta visual antes de invertir en el modelo sin cuantizar.
- Reproducibilidad y auditoría de releases: los ficheros `release-manifest.json`, `verify-release.py` y `upload-status.json` facilitan la verificación de integridad en entornos donde la cadena de suministro de pesos es crítica.
- Docencia e investigación académica: al ser una release experimental con licencia MIT y métricas detalladas, es adecuada para estudiar el compromiso entre tamaño, calidad y latencia en modelos de más de 100.000 millones de parámetros.

## Benchmarks y rendimiento

Calidad medida frente al modelo original nativo en FP4, con 64 registros reservados y evaluación teacher-forced (no es una comparación contra BF16 ni una medida de precisión en tareas downstream):

| Métrica de texto (81.880 objetivos) | Original | Subida anterior | Pesos actuales |
|---|---:|---:|---:|
| Divergencia KL media respecto al original | — | 0,04475 | 0,04137 |
| Acuerdo top-1 con el original | — | 93,243 % | 93,633 % |
| Log-verosimilitud negativa media | 1,33439 | 1,34028 | 1,33957 |
| Perplejidad | 3,79768 | 3,82012 | 3,81740 |
| Predicción correcta del siguiente token | 70,717 % | 70,608 % | 70,707 % |

Métricas de imagen (430 objetivos, 84 respuestas): la KL de imagen bajó de 0,253 a 0,226 y el acuerdo top-1 subió del 84,7 % al 86,7 %, mientras que la perplejidad de imagen frente a las respuestas de referencia subió de 586 a 608. La model card advierte que la muestra es demasiado pequeña para extraer conclusiones amplias sobre visión.

Comprobaciones de respuesta generada (subida anterior, thinking desactivado): 123/128 en ARC-Challenge y 63/64 en GSM8K. La suite de 24 imágenes obtiene 19–20/24 con los pesos actuales y 18/24 con la subida anterior en un runtime previo.

Rendimiento de serving medido en dos DGX Spark con la receta publicada: decodificación serial de 28–46 tokens/s según el prompt, 60–65 tokens/s agregados con seis peticiones concurrentes, prefill sin caché de 32K a unos 1.136 tokens/s, y prefill de 1M de tokens en 25,6 minutos (676 tokens/s).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el payload de tensores del modelo activo es de 215.344.840.128 bytes (unos 200,6 GiB) y el total de shards con cabeceras safetensors asciende a 426.055.648.464 bytes (unos 396,8 GiB), incluyendo engramas y draft.
- GPU recomendadas: la receta publicada se ha medido en dos DGX Spark (GB10) con TP2/DCP2; no se documenta funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una GPU de consumo convencional por el tamaño del payload y por los kernels acotados para GB10 que requiere la integración.
- Almacenamiento: los engramas FP8 en SSD suman 202.758.032.400 bytes (unos 188,8 GiB) y se consultan desde disco, no se cargan en GPU.
- Opciones de despliegue: vLLM con integración EXL3 personalizada (revisión `e47aa780bccf59f59dfa2cbb18e17a10b4fe69ba`) y ExLlamaV3 (revisión `6ff3a17ea7f3d0026b273d43239398d57f71b788`), más hooks de DCP/caché, integración de engramas SSD, carga en streaming y kernels GB10. Un `vllm serve` estándar no carga estos pesos.
- Latencia y throughput: decodificación serial de 28–46 tokens/s, agregado de 60–65 tokens/s con seis sesiones, prefill de 32K a 1.136 tokens/s y prefill de 1M en 25,6 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-EXL3-3bpw | 111.047.990.384 | 1.048.576 tokens en la receta publicada | EXL3 3bpw en expertos enrutados | MIT | Hugging Face, requiere runtime personalizado |
| DeepSeek-V4.1-Flash (base) | no disponible en la información proporcionada | no disponible | FP4 nativo / precisión mixta | no disponible en la información proporcionada | Hugging Face, checkpoint de referencia |
| Subida anterior de esta cuantización (revisión `5571a3c9ee09f9495e9118b54e022ac591b85373`) | 111.047.990.384 | 1.048.576 tokens en la receta publicada | EXL3 3bpw con receta previa | MIT | Hugging Face, pesos anteriores |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada, por lo que no se incluye una comparación de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La etiqueta 3bpw se refiere solo a los expertos enrutados, no al coste medio de almacenamiento del checkpoint completo; metadatos y padding de EXL3 añaden bytes adicionales.
- No es un checkpoint drop-in: no funciona con vLLM estándar ni con ExLlamaV3 sin la integración personalizada, los hooks de DCP y los kernels específicos. No se reclama compatibilidad con runtimes limpios ni reconstrucción externa.
- Las métricas de calidad son teacher-forced sobre 64 registros y no constituyen una medida de precisión en tareas downstream ni una comparación contra BF16.
- Las métricas de imagen se basan en 430 objetivos (84 respuestas), una muestra demasiado pequeña para conclusiones amplias sobre visión.
- Las comprobaciones generadas (ARC-Challenge, GSM8K) se midieron en la subida anterior y no se han repetido con los pesos actuales.
- El drafter DSpark se entrenó con los pesos anteriores; su aceptación sobre los pesos actuales se ha remedido solo en las ejecuciones de la receta publicada.
- Las métricas de throughput y contexto largo son medidas puntuales de la receta sobre dos DGX Spark, no garantías de rendimiento sostenido ni de calidad amplia en contexto largo.
- No se incluyen ejemplos de calibración, capturas de activaciones, logs operativos, credenciales ni imágenes de contenedor en el repositorio.
- Antes de cargar el modelo en GPU hay que validar la descarga con `release-manifest.json` y `verify-release.py`, obteniendo el SHA256 del manifiesto por un canal de confianza.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni restricciones adicionales de la licencia MIT más allá de las del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/coolbho3k/DeepSeek-V4.1-Flash-EXL3-3bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/tree/df42c109f1defefcbfcedbe7d905718a12266e40
- Receta de serving en dos DGX Spark: https://github.com/coolbho3k/DeepSeek-v4.1-Flash-2x-DGX-Spark
- Revisión anterior de los pesos: https://huggingface.co/coolbho3k/DeepSeek-V4.1-Flash-EXL3-3bpw/tree/5571a3c9ee09f9495e9118b54e022ac591b85373

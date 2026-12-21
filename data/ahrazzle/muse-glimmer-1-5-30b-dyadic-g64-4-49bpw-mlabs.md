# ahrazzle/Muse-Glimmer-1.5-30B-Dyadic-G64-4.49bpw-mlabs

## Resumen
SiliGlimmer 1.5 Dyadic Cathedral es una cuantización de precisión mixta del modelo multimodal Muse Glimmer 1.5 30B BF16 de Meta Superintelligence Labs (revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), publicada por el usuario ahrazzle. Emplea un formato empaquetado propio denominado `siliglimmer-cathedral-v1` con tamaño de grupo 64, que combina gauges diádicos y retroalimentación de Schur en proyecciones seleccionadas del modelo de lenguaje. El checkpoint ocupa 16,8 GB en disco (17 shards safetensors) con una tasa efectiva de 4,49 bits por parámetro.

El modelo cubre 29.776.626.688 parámetros y está orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`), lo que incluye un tower de visión. Su relevancia radica en que reduce el almacenamiento del modelo base de 30B BF16 a una cuarta parte manteniendo una fidelidad de reconstrucción medida: KL media de 0,0538 nats por token frente al BF16 en un panel de texto de 16.384 tokens.

Conviene subrayar que el loader incluido reconstruye los pesos en BF16 antes de la inferencia, por lo que el tamaño empaquetado no equivale al requisito de memoria en ejecución: el autor indica que hay que reservar al menos 60 GB solo para parámetros, más memoria de runtime y activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de visión + modelo de lenguaje); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta: 25.273.630.720 parámetros a 4 bits, 4.250.664.960 a 5 bits y 252.331.008 en BF16 (16 bits); formato `siliglimmer-cathedral-v1`, grupo 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (17 shards, 16.722.437.408 bytes con overhead) |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de Meta Superintelligence Labs con un tower de visión dedicado y 52 capas en el modelo de lenguaje. La cuantización aplica 4 bits a la mayoría de parámetros, eleva a 5 bits proyecciones seleccionadas del lenguaje en las capas 0, 1, 2, 50 y 51, así como matrices de atención y MLP del tower de visión, y mantiene en BF16 las normas y otros tensores de visión.

El método de compresión utiliza gauges diádicos con retroalimentación de Schur en 312 proyecciones del lenguaje. Según las mediciones del autor, los gauges registrados son no nulos en 241.382 de 2.635.776 slots de canal, repartidos en 246 de 312 proyecciones y las 52 capas. En reconstrucción de activaciones sobre un panel retenido de WikiText-2 (16.384 tokens, separado del panel de calibración), el brazo diádico obtiene menor error que los controles PC, SQ y SQ con búsqueda en las 312 proyecciones, con reducciones totales del 23,3 %, 21,9 % y 16,4 % respectivamente. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades
- Generación de texto conversacional en formato multimodal imagen-texto-a-texto.
- Procesamiento de imágenes mediante el tower de visión (OCR medido en un fixture de 12 casos).
- Razonamiento y generación de lenguaje a partir de entradas de texto e imagen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso
- Extracción de texto en imágenes (OCR): el modelo procesa pares imagen-texto y devuelve transcripciones; en la prueba del autor acertó 11 de 12 casos exactos, lo que lo hace apto para digitalización de documentos y formularios.
- Asistentes conversacionales con entrada visual: al aceptar imágenes y texto en un pipeline `image-text-to-text`, puede gestionar diálogos donde el usuario adjunta capturas o fotografías.
- Evaluación de cuantizaciones y métodos de compresión: el checkpoint incluye manifiesto, hashes SHA-256 y métricas de reconstrucción, útil como referencia reproducible para investigar cuantización de precisión mixta.
- Investigación en eficiencia de memoria: permite estudiar el compromiso entre tamaño empaquetado (16,8 GB) y memoria de ejecución (≥60 GB en BF16 reconstruido) en modelos de 30B.
- Despliegue en entornos con almacenamiento limitado: la reducción a 4,49 bits por parámetro facilita distribuir el checkpoint en repositorios y nodos con cuotas de disco ajustadas.
- Prototipado de pipelines multimodales: al mantener la licencia Apache 2.0 del modelo base, puede integrarse en pruebas de concepto de visión-lenguaje sin restricciones comerciales conocidas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas de reconstrucción y una prueba de humo de OCR:

| Metrica | Valor |
|---|---|
| KL media BF16 a cuantizado (panel de 16.384 tokens, secuencias de 512) | 0,05376765214290248 nats por token |
| Fingerprints tras recarga en frío | `reload_exact: true` (idénticos) |
| Memoria CUDA pico asignada en PyTorch (ejecución medida) | 80.366.088.704 bytes |
| OCR smoke test (12 casos) | BF16: 11/12 exactos; cuantizado: 11/12 exactos; 12/12 respuestas emparejadas idénticas |
| Error total en reconstrucción de activaciones (brazo diádico) | 5365,22 (media 17,20 por proyección) |
| Reducción frente a PC / SQ / Searched SQ | 23,32 % / 21,93 % / 16,42 % |

Telemetría provisional no controlada en NVIDIA H200 (estado `UNCONTROLLED_H200_NOT_CLAIMED`): 446,08 W de media, 18,46 J por token retenido, 84,03 Wh por ejecución, 68 °C de pico. El autor advierte que no es una medida controlada de eficiencia ni energía de decodificación.

## Requisitos de hardware
- VRAM estimada: al menos 60 GB solo para parámetros tras expandir a BF16, más runtime y activaciones; el pico medido en PyTorch CUDA fue de 80,4 GB.
- GPU recomendadas: el autor solo ha validado una NVIDIA H200; no se han establecido otras configuraciones.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090 de 24 GB, etc.) con el loader incluido, que reconstruye BF16.
- Opciones de despliegue: loader propio incluido en el repositorio (librería `custom`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la telemetría de energía es provisional y no controlada.
- Entorno validado: PyTorch 2.12.1, torchvision 0.27.1, Transformers 5.24.0, Pillow 13.0.0, Jinja2 3.1.6, Accelerate 1.11.0, safetensors 0.8.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SiliGlimmer 1.5 Dyadic Cathedral (este) | 29.776.626.688 | No disponible | `siliglimmer-cathedral-v1`, 4,49 bpw | Apache 2.0 | Cuantización de precisión mixta; loader expande a BF16 |
| Muse Glimmer 1.5 30B (base) | 30B (aprox.) | No disponible | BF16 | Apache 2.0 | Modelo original de Meta Superintelligence Labs; referencia de calidad |
| Otras cuantizaciones del base (PC, SQ, Searched SQ) | 30B (aprox.) | No disponible | Precisión mixta | Apache 2.0 | Controles del autor con mayor error de reconstrucción (23,3 %, 21,9 % y 16,4 % más) |

No se dispone de datos de benchmarks de tarea para comparar rendimiento real frente a alternativas; la comparativa se limita a métricas de reconstrucción y tamaño.

## Limitaciones y advertencias
- El loader expande el checkpoint a BF16: el tamaño de 16,8 GB no refleja la memoria necesaria en ejecución (≥60 GB para parámetros).
- La KL de 0,0538 nats por token no es una medida general de calidad de tarea ni un benchmark de contexto largo.
- La prueba de OCR es un fixture pequeño de 12 casos y no establece rendimiento general; el caso 6 falló en ambos modelos.
- La telemetría de energía en H200 es provisional y no controlada; no debe citarse como afirmación de eficiencia.
- Solo se ha validado en una H200; el comportamiento en otras GPUs o configuraciones no está establecido.
- El código incluido debe revisarse antes de ejecutarlo (advertencia explícita del autor).
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 heredada del modelo base; no se indican restricciones adicionales para uso comercial, pero conviene verificar el enlace de licencia del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ahrazzle/Muse-Glimmer-1.5-30B-Dyadic-G64-4.49bpw-mlabs
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Código de investigación (PR): https://github.com/Moissanite-Labs/glimmer/pull/1
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa/LICENSE

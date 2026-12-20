# ahrazzle/SiliGlimmer-1.5-Dyadic-Cathedral

## Resumen

SiliGlimmer 1.5 Dyadic Cathedral es una cuantización de precisión mixta derivada del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs (revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), publicado por el usuario ahrazzle. El modelo base es un transformer multimodal de tipo image-text-to-text con 29.776.626.688 parámetros, y esta variante lo empaqueta en un formato propietario denominado `siliglimmer-cathedral-v1` con tamaño de grupo 64, empleando gauges diádicos y retroalimentación de Schur en proyecciones seleccionadas del lenguaje.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un experimento de compresión: el checkpoint empaquetado ocupa 16,8 GB en disco (4,49 bits por parámetro incluyendo metadatos), pero el loader incluido reconstruye los pesos a BF16 antes de la inferencia, por lo que el requisito real de memoria en ejecución supera los 60 GB solo para parámetros. La model card documenta métricas de reconstrucción de activaciones, divergencia KL respecto al BF16 original y una prueba de humo OCR emparejada, pero no publica benchmarks de calidad de tarea.

La licencia es Apache 2.0, heredada del modelo base, y la librería es `custom`, lo que implica que no es compatible con los pipelines estándar de Transformers sin el código de carga específico incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos de capas no disponibles |
| Parametros totales | 29.776.626.688 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formato propietario `siliglimmer-cathedral-v1` con precision mixta: 4 bits (25.273.630.720 parametros), 5 bits (4.250.664.960 parametros) y BF16 (252.331.008 parametros); grupo de 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (17 shards, 16.722.437.408 bytes); reconstruccion a BF16 en carga |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Muse Glimmer 1.5 30B de Meta Superintelligence Labs, un transformer multimodal de 29,8 mil millones de parámetros con torre de visión y proyecciones de lenguaje. No se dispone de información detallada sobre el número de capas, dimensión de atención, mecanismo de atención ni composición del dataset de entrenamiento del modelo base en la información proporcionada.

La innovación técnica de esta variante es el esquema de cuantización: utiliza gauges diádicos y retroalimentación de Schur para proyecciones seleccionadas del lenguaje, con precisión diferenciada. Las proyecciones de lenguaje en las capas 0, 1, 2, 50 y 51, junto con las matrices de atención y MLP de la torre de visión, se almacenan a 5 bits; el resto de excepciones, incluidas las normas y otros tensores de visión, permanecen en BF16. Los gauges registrados son distintos de cero en 241.382 de 2.635.776 ranuras de canal, repartidas en 246 de 312 proyecciones y las 52 capas. El loader reconstruye los pesos a BF16 antes de la inferencia, de modo que el tamaño empaquetado no refleja la memoria en ejecución. La model card no indica si hubo RLHF, DPO ni fases de ajuste adicionales.

## Capacidades

- Generación de texto y conversación multi-turno en formato image-text-to-text.
- Procesamiento de imágenes: la torre de visión está presente y se mantiene en 5 bits y BF16 en sus matrices de atención y MLP.
- Reconocimiento óptico de caracteres (OCR): la model card incluye una prueba de humo con 12 casos, con 11/12 aciertos exactos tanto en BF16 como en la versión cuantizada.
- Razonamiento multimodal: no se documentan capacidades específicas de razonamiento multi-paso más allá del pipeline image-text-to-text.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; no se listan idiomas soportados.
- Modo de razonamiento extendido (etiquetas think): no se menciona en la model card.

## Casos de uso

- Digitalización de documentos con OCR: el modelo puede extraer cadenas numéricas y alfanuméricas de imágenes, como demuestra la prueba de humo con 12 casos (números de serie, códigos con guiones y secuencias de seis dígitos). Es adecuado para pipelines de captura documental donde la fidelidad de extracción importa más que la generación libre.
- Asistentes conversacionales con entrada de imagen: al ser un modelo image-text-to-text, puede gestionar diálogos en los que el usuario adjunta una imagen y formula preguntas sobre ella, siempre que se reconstruya el checkpoint a BF16.
- Investigación en cuantización de modelos multimodales: el formato `siliglimmer-cathedral-v1` y las métricas de reconstrucción de activaciones (reducción del 23,3 % en error total frente al control PC) lo convierten en un caso de estudio reproducible para técnicas de compresión con gauges diádicos.
- Evaluación de fidelidad de cuantización: la divergencia KL de 0,0538 nats por token frente al BF16 en un panel de 16.384 tokens permite usar el modelo como referencia para medir el impacto de esquemas de cuantización alternativos.
- Prototipado de aplicaciones de visión y lenguaje en entornos con GPU de gama alta: con una H200 y más de 80 GB de memoria CUDA pico medida, es viable para experimentos de investigación que requieran el modelo completo en BF16 reconstruido.
- Análisis de eficiencia energética en inferencia: la model card incluye telemetría de consumo (446 W de media en H200, 18,46 J por token retenido), útil para estudios de perfil de potencia aunque los datos sean provisionales y no controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo documenta métricas de reconstrucción y fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Error total de reconstruccion de activaciones (dyadic) | 5365,22038669046 |
| Reduccion frente a control PC | 23,31633303 % (312/312 victorias) |
| Reduccion frente a control SQ | 21,93355788 % (312/312 victorias) |
| Reduccion frente a control Searched SQ | 16,42170066 % (312/312 victorias) |
| KL media BF16 a cuantizado | 0,05376765214290248 nats por token |
| Fingerprint de recarga exacta | `reload_exact: true` |
| Memoria CUDA pico (PyTorch) | 80.366.088.704 bytes |
| Prueba de humo OCR (BF16) | 11/12 exactos |
| Prueba de humo OCR (cuantizado) | 11/12 exactos; 12/12 respuestas emparejadas identicas |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 60 GB solo para parámetros reconstruidos a BF16, más memoria de runtime y activaciones. La ejecución medida alcanzó 80.366.088.704 bytes de memoria CUDA pico en PyTorch.
- GPU recomendadas: NVIDIA H200 (única configuración validada en la model card); no se han establecido otras GPU.
- Cabe en GPU de consumo: no, con los requisitos documentados de más de 60 GB para parámetros.
- Opciones de despliegue: el repositorio incluye un loader propio (`load_cathedra`) con librería `custom`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta telemetría energética provisional en H200 (446 W de media, 18,46 J por token retenido, 84,03 Wh por ejecución) marcada como `UNCONTROLLED_H200_NOT_CLAIMED`.
- Versiones de referencia del entorno medido: PyTorch 2.12.1, torchvision 0.27.1, Transformers 5.24.0, Pillow 13.0.0, Jinja2 3.1.6, Accelerate 1.11.0 y safetensors 0.8.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGlimmer 1.5 Dyadic Cathedral | 29.776.626.688 | No disponible | safetensors empaquetado (4,49 bits/param) | Apache 2.0 | Hugging Face, loader custom |
| Muse Glimmer 1.5 30B (BF16) | No disponible en la informacion | No disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Modelos comparables de 30B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo base Muse Glimmer 1.5 30B en BF16, con una KL media de 0,0538 nats por token y una reducción de error de reconstrucción de entre el 16,4 % y el 23,3 % según el control. No se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que la KL de 0,0538 nats por token no es un benchmark de contexto largo ni una medida general de calidad de tarea.
- La prueba de humo OCR con 12 casos no establece rendimiento general de OCR; el caso 6 falló en ambas versiones (BF16 y cuantizada).
- El modelo requiere reconstruir los pesos a BF16 antes de la inferencia, por lo que el ahorro de disco (16,8 GB) no se traduce en ahorro de VRAM (más de 60 GB para parámetros).
- La librería es `custom`: no hay integración estándar con Transformers, vLLM, llama.cpp ni Ollama documentada, lo que complica el despliegue en producción.
- La model card recomienda revisar el código incluido antes de ejecutarlo, lo que implica riesgos de seguridad al ejecutar código de terceros.
- No se listan idiomas soportados ni se documentan sesgos conocidos.
- La telemetría energética está marcada como provisional y no controlada (`UNCONTROLLED_H200_NOT_CLAIMED`), con variables no controlables como temperatura ambiente y límites de potencia dinámicos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el código de carga deben verificarse por separado.
- El recuento de parámetros está marcado como no verificado en los metadatos de Hugging Face; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGlimmer-1.5-Dyadic-Cathedral
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Codigo de investigacion (PR): https://github.com/Moissanite-Labs/siliglimmer/pull/1
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa/LICENSE

# MrvBse/EVIDENT-8B

## Resumen

EVIDENT-8B es un modelo de visión-lenguaje especializado en observación de la Tierra, desarrollado por el usuario MrvBse y publicado en Hugging Face. Resuelve una tarea concreta: responder preguntas y generar descripciones sobre los cambios entre dos imágenes de un mismo lugar tomadas en momentos distintos. Acepta imágenes RGB y rasters multiespectrales de seis bandas de Landsat-7 ETM+.

El modelo combina un codificador visual congelado Panopticon ViT-B/14, un proyector de tokens visuales y un Qwen3-8B congelado como decodificador de lenguaje, más una cabeza de detección de cambios entrenada sobre los mismos tokens. Con 8.353.651.203 parámetros totales, el repo ocupa 17,0 GB en safetensors. Su relevancia radica en ofrecer un pipeline completo de detección de cambios, generación de subtítulos y preguntas visuales sobre pares de imágenes de satélite, con tres modos de razonamiento (`none`, `gated`, `region`) que controlan cómo se incorpora la evidencia de cambio a la respuesta.

La licencia es Apache 2.0, aunque los pesos de Panopticon mantienen su licencia MIT y Qwen3-8B su licencia Apache 2.0 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: ViT-B/14 Panopticon congelado + proyector + Qwen3-8B congelado + cabeza de cambio |
| Parametros totales | 8.353.651.203 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion via bitsandbytes; bfloat16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (Panopticon: MIT; Qwen3-8B: Apache 2.0) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B, lewaldm/panopticon, sentence-transformers/all-MiniLM-L6-v2 |
| Pipeline | image-text-to-text |
| Tamano del repo | 17,0 GB |

## Arquitectura y entrenamiento

EVIDENT-8B procesa pares de imágenes (antes y después). Ambas imágenes se codifican con un Panopticon ViT-B/14 congelado; un proyector mapea los tokens de parche de la imagen previa, de la posterior y de su diferencia a 768 tokens visuales que lee un Qwen3-8B congelado antes de la pregunta. Una cabeza de cambio estima, a partir de esos mismos tokens, qué parches han cambiado.

El parámetro `reasoning` selecciona cómo se utiliza la evidencia de cambio: `none` responde solo con los tokens visuales y la pregunta; `gated` usa los tokens visuales de un segundo proyector entrenado con la cabeza de cambio y ponderados por la probabilidad de cambio de cada parche; `region` antepone razonamientos antes de la pregunta, describiendo cada región cambiada en una frase, eliminando descripciones repetidas y resumiendo el resto. Los detalles de datos de entrenamiento, número de tokens y uso de RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y respuesta a preguntas visuales sobre pares de imágenes de satélite.
- Detección de cambios entre dos imágenes de la misma ubicación tomadas en momentos distintos.
- Generación de subtítulos (change captioning) que describen los cambios observados.
- Preguntas de opción múltiple con selección de respuesta y log-probabilidades (`choose`).
- Tres modos de razonamiento (`none`, `gated`, `region`) para controlar el uso de la evidencia de cambio.
- Reutilización de evidencia precalculada por paquete de imágenes (`reason` y `evidence`).
- Lectura de imágenes RGB y rasters multiespectrales de seis bandas Landsat-7 ETM+ (bandas 1 a 5 y 7).
- Soporte de imágenes como rutas, objetos PIL o arrays con forma (bands, height, width).
- Capacidades multilingües: solo inglés.

## Casos de uso

- Monitorización de cambios urbanos: el modelo responde preguntas como "¿apareció un edificio?" comparando dos ortofotos de la misma zona en fechas distintas, usando el modo `region` para obtener evidencia de las regiones que cambiaron.
- Análisis de cobertura forestal: con rasters Landsat-7 ETM+ de seis bandas, detecta deforestación o cambios de uso del suelo y genera subtítulos descriptivos del cambio.
- Respuesta a preguntas de opción múltiple en evaluación de cambios: mediante `choose` con log-probabilidades, se usa para clasificar el tipo de cambio (edificaciones, agua, suelo desnudo, etc.) en flujos de anotación semiautomática.
- Generación de informes automáticos de cambio: la función `caption` produce descripciones en lenguaje natural de los cambios entre dos imágenes, útil para informes de seguimiento de obras o de eventos ambientales.
- Procesamiento por lotes sobre pares de imágenes: la función `reason` calcula la evidencia de un par una sola vez y se reutiliza como `evidence` para múltiples preguntas sobre el mismo par, reduciendo cómputo en flujos de análisis masivo.
- Integración en pipelines de teledetección: el modelo acepta arrays de seis bandas directamente, por lo que puede conectarse a flujos de rasterio sin conversión a RGB, por ejemplo en tareas de control de cambios sobre series temporales de Landsat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB en bfloat16 (según la model card); aproximadamente 7 GB con cuantización 4-bit NF4 y doble cuantización mediante bitsandbytes.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de pesos, tarjetas con 24 GB o más (por ejemplo, RTX 4090, A100, H100) son las candidatas naturales, aunque el autor no lo especifica.
- Cabe en GPU de consumo: sí, en bfloat16 en tarjetas de 24 GB o más; en 4-bit en tarjetas de aproximadamente 8 GB o más, según la estimación de 7 GB de la model card.
- Opciones de despliegue: transformers (versión >= 5.14) con `trust_remote_code=True`, torch, accelerate, scipy, pillow y rasterio; bitsandbytes para cuantización 4-bit. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EVIDENT-8B | 8.353.651.203 | no disponible | Cambio entre pares de imágenes de satélite (RGB y Landsat-7) | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8B aproximados | no disponible en la información | Lenguaje general, decodificador congelado en EVIDENT | Apache 2.0 | Hugging Face |
| Panopticon ViT-B/14 | no disponible | no disponible | Codificador visual congelado en EVIDENT | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de detección de cambios en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo admite inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación en las respuestas y subtítulos generados: no se han publicado evaluaciones cuantitativas que lo acoten.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas o preguntas extensas.
- El modelo está especializado en pares de imágenes de observación de la Tierra; su uso fuera de ese dominio no está validado.
- Los rasters multiespectrales deben seguir el orden de bandas de Landsat-7 ETM+ (bandas 1 a 5 y 7); otras combinaciones de bandas no están soportadas según la documentación.
- Requiere `trust_remote_code=True` y transformers >= 5.14, lo que implica ejecutar código personalizado del repositorio.
- Aunque la licencia es Apache 2.0, los componentes de terceros mantienen sus licencias (Panopticon MIT, Qwen3-8B Apache 2.0); conviene revisar `NOTICE.md` antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MrvBse/EVIDENT-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Panopticon: https://huggingface.co/lewaldm/panopticon
- Modelo base sentence-transformers/all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

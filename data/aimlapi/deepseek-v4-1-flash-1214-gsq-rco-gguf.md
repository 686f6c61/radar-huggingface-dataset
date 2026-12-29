# aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

DeepSeek V4.1 Flash 1214 GSQ-RCO GGUF es una colección de cuantizaciones GGUF del modelo DeepSeek V4.1 Flash 1214, un modelo de mezcla de expertos (MoE) multimodal de DeepSeek, publicada por AI/ML API (aimlapi) para su ejecución local con llama.cpp. El modelo base cuenta con 748.494.643.824 parámetros totales según los metadatos del Hub y acepta entradas de imagen y texto (pipeline image-text-to-text).

La relevancia de esta publicación radica en que ofrece cuatro builds cuantizados de gran tamaño (entre 222,88 GB y 303,70 GB) con métricas de fidelidad frente a la referencia en precisión completa (top-1 de texto y de código), lo que permite elegir el compromiso entre tamaño y calidad. Las builds están validadas en 8 × A100 de 80 GB con llama.cpp y la familia dispone de una versión servida por API con contexto de 1M de tokens.

La ficha cubre la build cuantizada; los datos de arquitectura interna, entrenamiento y benchmarks del modelo base no aparecen en la información proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal; detalles internos no disponibles |
| Parametros totales | 748.494.643.824 (748,49 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens en la API de AI/ML API; en local, ejemplo documentado con `-c 8192` |
| Tipos de cuantizacion | GGUF: IQ2_XXS (con Engram Q3_K), IQ2_XS (con Engram Q2_K), IQ2_XS (con Engram IQ4_NL), Q2_K-Fast (con Engram IQ4_NL); proyector de visión BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build) + mmproj GGUF BF16 para visión |

Otros datos del repositorio:

| Dato | Valor |
|---|---|
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repo | 772,7 GB |
| Descargas | 3.620 |
| Likes | 1 |
| Libreria | gguf |
| Pipeline | image-text-to-text |
| Creado / actualizado | 2026-12-14 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek (etiquetas `moe` y `multimodal` en el repositorio), con 748,49 B de parámetros totales según los metadatos del Hub. La model card de la cuantización no detalla el número de expertos, los parámetros activos, la composición del dataset ni el proceso de entrenamiento (RLHF/DPO), por lo que esos datos se consideran no disponibles.

La publicación de aimlapi es una cuantización del modelo base (relación `quantized`), construida a partir de los layouts publicados por ISTA-DASLab para la variante DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF. Las builds combinan cuantización de los pesos principales con una cuantización específica de la parte "Engram" (Q3_K, Q2_K o IQ4_NL según la build). La model card reporta métricas de top-1 frente a la referencia en precisión completa, que sirven para evaluar la degradación introducida por la cuantización:

| Build | Engram | Tamano | Text top-1 | Code top-1 |
|---|---|---:|---:|---:|
| IQ2_XXS | Q3_K | 222,88 GB | 85,153 % | 90,063 % |
| IQ2_XS | Q2_K | 246,09 GB | 88,536 % | 91,300 % |
| IQ2_XS | IQ4_NL | 292,17 GB | 88,980 % | 93,372 % |
| Q2_K-Fast | IQ4_NL | 303,70 GB | 89,611 % | 93,344 % |

Según la propia model card, el salto de la build más pequeña a la siguiente (+23 GB) es el que más mejora aporta, y recomienda la build de 292,17 GB para uso centrado en código. La versión de API de la familia emplea un contexto de 1M de tokens y endpoint compatible con OpenAI.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Comprensión de imagen y texto combinados (pipeline image-text-to-text), mediante el proyector de visión BF16 `mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf`.
- Generación de código: la model card incluye métricas específicas de top-1 en código y recomienda una build concreta para tareas de programación.
- Ejecución local con llama.cpp y servidor compatible con la API de chat (`llama-server --jinja`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y despliegue vía API de AI/ML API con endpoint compatible con OpenAI.
- Capacidades de razonamiento, tool calling, agentes o modo thinking: no disponibles en la información proporcionada.
- Multilingüismo: solo inglés declarado (`language: en`).

## Casos de uso

- Asistencia de programación en local: la build IQ2_XS con Engram IQ4_NL (292,17 GB) alcanza un 93,372 % de top-1 en código frente a la referencia, por lo que es la opción recomendada por el autor para autocompletado, generación y revisión de código sin salida a servicios externos.
- Análisis de documentos con imágenes: el pipeline image-text-to-text, junto con el proyector BF16, permite describir capturas, diagramas o páginas escaneadas y responder preguntas sobre ellas en un servidor llama.cpp propio.
- Despliegue en infraestructura propia con requisitos de soberanía de datos: al ser pesos GGUF con licencia MIT, se puede servir con `llama-server` en un clúster de 8 × A100 80 GB sin depender de una API de terceros.
- Evaluación comparativa de cuantizaciones: las métricas top-1 de texto y código por build permiten a un equipo de investigación medir el impacto de la cuantización en sus propias tareas antes de elegir el tamaño definitivo.
- Integración en pipelines con interfaz OpenAI: tanto la versión local con `llama-server` como la API de AI/ML API exponen un endpoint de chat compatible con OpenAI, lo que facilita sustituir un proveedor por otro sin reescribir el cliente.
- Prototipado de aplicaciones multimodales con contexto largo: la variante de API ofrece 1M de tokens de contexto, adecuada para resumir corpus extensos o mantener conversaciones multi-turno con mucho historial.
- Servicio conversacional interno: con la build más pequeña (222,88 GB) se puede levantar un asistente de chat en inglés en un nodo con 8 GPU, aceptando una pérdida de fidelidad de aproximadamente 5 puntos de top-1 en texto respecto a la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas reportadas son las de fidelidad de cuantización (top-1 frente a la referencia en precisión completa), recogidas en la tabla de la sección de arquitectura: entre 85,153 % y 89,611 % en texto y entre 90,063 % y 93,372 % en código según la build.

## Requisitos de hardware

- VRAM estimada: los pesos de las builds ocupan entre 222,88 GB y 303,70 GB, a lo que hay que sumar la caché KV y el proyector de visión BF16; con 8 × A100 80 GB (640 GB totales) el autor ha validado la ejecución.
- GPU recomendadas: 8 × A100 80 GB es la configuración probada; no se documentan otras configuraciones.
- GPU de consumo: no cabe en GPU de consumo (ni siquiera en varias RTX 4090 de 24 GB) por el tamaño de los pesos.
- Opciones de despliegue: llama.cpp (versión probada a1029209), con `llama-server -ngl 99 -fa on -c 8192 -np 1 --jinja`; también disponible vía API de AI/ML API con endpoint compatible con OpenAI. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles. La model card solo indica que las pruebas se hicieron en 8 × A100 80 GB y remite a `metrics.json` para cifras completas, sin incluirlas en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 GSQ-RCO GGUF (esta ficha) | 748,49 B totales | 1M en API; 8192 en el ejemplo local | MIT | GGUF en Hugging Face + API de AI/ML API | Cuantizaciones de 222,88 a 303,70 GB; multimodal |
| DeepSeek V4.1 Flash 1017 GSQ-RCO GGUF (ISTA-DASLab) | no disponible | no disponible | no disponible | GGUF en Hugging Face | Layouts de partida citados por el autor de esta publicación |
| DeepSeek V4.1 Flash 1214 Uncensored (AI/ML API) | no disponible | no disponible | no disponible | API de AI/ML API | Variante sin los rechazos habituales, según la model card |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: incluso la mejor build pierde alrededor de un 10 % de coincidencia top-1 en texto (89,611 %) y un 6,6 % en código (93,372 %) frente a la referencia en precisión completa.
- Los pesos son los originales con los rechazos habituales del modelo base; la model card remite a una versión uncensored alojada en la API de AI/ML API si se necesita ese comportamiento.
- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Contexto local: el ejemplo de ejecución usa `-c 8192`; el contexto de 1M de tokens se anuncia para la API, no se documenta su viabilidad en la build GGUF local.
- Requisitos de hardware muy elevados: mínimo 222,88 GB de pesos, validado únicamente en 8 × A100 80 GB; no es desplegable en GPU de consumo.
- Riesgo de alucinación: no se reportan evaluaciones de fiabilidad o tasas de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base de DeepSeek y de los layouts de ISTA-DASLab de los que derivan las builds.
- La build de visión requiere descargar y enlazar el proyector BF16 con `--mmproj`; sin él, las capacidades de imagen no están disponibles.
- El repositorio ocupa 772,7 GB en total; hay que descargar solo la carpeta de la build elegida y verificar su integridad con `SHA256SUMS`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (en Hugging Face)
- Layouts de partida (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Versión uncensored en AI/ML API: https://aimlapi.com/models/aimlapi-deepseek-v4-1-flash-uncensored
- Página del modelo en AI/ML API: https://aimlapi.com/models/deepseek-deepseek-v4-1-flash-1214
- Documentación de AI/ML API: https://docs.aimlapi.com
- Obtener clave de API: https://aimlapi.com/app/
- Discord de AI/ML API: https://discord.gg/pnv9K7D3Dg
- X (Twitter) de AI/ML API: https://x.com/aimlapi
- llama.cpp (versión probada): https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
- Proyector de visión BF16: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/resolve/main/mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf
- Métricas completas: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json

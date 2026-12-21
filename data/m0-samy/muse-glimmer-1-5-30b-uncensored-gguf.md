# M0-Samy/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una edición experimental en formato GGUF del modelo multimodal Muse-Glimmer 1.5 30B de Meta, publicada por el usuario M0-Samy y cuantizada por AtomicChat. La variante incorpora una edición de la dirección de rechazo (abliteration) que elimina los mecanismos de negativa del modelo base, manteniendo la arquitectura y el pipeline image-text-to-text originales. El modelo cuenta con 27.854.794.240 parámetros en los metadatos del Hub y se distribuye en 14 archivos GGUF con cuantizaciones desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), además de un adaptador LoRA rank-1 y un proyector de visión BF16 de 3,85 GB.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal de ~28B parámetros en hardware de consumo mediante llama.cpp, con opciones de cuantización que cubren desde GPUs de gama alta hasta equipos con 8-10 GB de VRAM. La edición de la dirección de rechazo se aplica en la fila residual 32 a intensidad 1,1, y según la model card el modelo reconstruido no rechaza ninguna de las indicaciones de prueba retenidas, ni en esfuerzo de razonamiento `low` ni en `xhigh`, manteniendo el MMLU del modelo original.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la información disponible sobre idiomas, benchmarks y detalles de entrenamiento es limitada: la model card se centra en las instrucciones de ejecución y en la tabla de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, LoRA rank-1, mmproj BF16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión BF16 separado |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (número de capas, atención, tipo de normalización, etc.), solo indica que el pipeline es image-text-to-text y que el modelo base es `meta-models/Muse-Glimmer-1.5-30B` en la revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`. La cuantización se realizó con llama.cpp, usando una importance matrix (imatrix) compartida entre los archivos de baja precisión y el Q2_K.

La innovación técnica destacable es la edición de la dirección de rechazo: se extrae la dirección de rechazo en la fila residual 32 a partir de indicaciones dañinas y benignas en inglés, y se aplica de forma idéntica a cada escritor a intensidad 1,1. La primera versión usaba direcciones por capa a intensidad 1,0 y seguía rechazando en esfuerzo de razonamiento `xhigh`. La versión reconstruida (19 de diciembre de 2026) no rechaza ninguna indicación de prueba retenida ni en `low` ni en `xhigh`, y según la model card iguala el MMLU del modelo original. Se proporciona además un adaptador LoRA rank-1 para aplicar la edición sobre los GGUF estándar.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector de visión BF16 de 3,85 GB; en CUDA es necesario añadirlo para procesar imágenes.
- Razonamiento con niveles de esfuerzo configurables (`low`, `xhigh` en Atomic Chat).
- Edición de dirección de rechazo: el modelo no rechaza indicaciones en las pruebas retenidas, según la model card.
- Ejecución local con llama.cpp y compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local de un modelo multimodal de ~28B en estaciones de trabajo con GPU de consumo: usando Q4_K_M (16,94 GB) o IQ4_XS (15,22 GB) más el proyector BF16, se puede desplegar en una RTX 4090 de 24 GB con llama.cpp para tareas de descripción de imágenes y conversación.
- Investigación sobre abliteration y alineación: el modelo y el adaptador LoRA permiten estudiar el efecto de eliminar la dirección de rechazo en la fila residual 32 y comparar el comportamiento con el modelo base estándar.
- Evaluación de cuantizaciones de baja precisión: la tabla de la model card ofrece top-1 agreement y divergencia KL para 13 cuantizaciones, lo que permite seleccionar el equilibrio tamaño/precisión para un presupuesto de VRAM concreto (por ejemplo, IQ2_M de 9,85 GB para GPUs de 12 GB).
- Generación de contenido sin restricciones de rechazo en entornos controlados: casos de redacción creativa o análisis de contenido sensible donde el modelo base rechazaría, con la advertencia de que la licencia Apache 2.0 no exime de responsabilidad sobre el uso.
- Integración en pipelines de CI/CD o servicios de inferencia compatibles con endpoints: el tag `endpoints_compatible` y el formato GGUF permiten servirlo con llama.cpp o servidores compatibles con la API de OpenAI.
- Procesamiento de documentos con imágenes en local: combinando el modelo de texto con el proyector BF16 se pueden extraer descripciones de capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Prototipado de asistentes conversacionales con razonamiento configurable: los niveles `low` y `xhigh` permiten ajustar el coste computacional según la tarea.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) más allá de la afirmación de que el modelo reconstruido iguala el MMLU del modelo original. Sí incluye métricas de fidelidad de cuantización y rendimiento de inferencia:

| GGUF | GB en disco | Top-1 agreement | KL media | Prompt tok/s | Generación tok/s |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,61 | 96,896% | 0,00821 | 2648,7 | 53,1 |
| Q6_K | 22,87 | 96,848% | 0,00944 | 1961,1 | 57,8 |
| Q5_K_M | 19,81 | 96,084% | 0,01283 | 2167,7 | 60,6 |
| Q4_K_M | 16,94 | 94,752% | 0,02527 | 2256,0 | 69,3 |
| IQ4_XS | 15,22 | 94,911% | 0,02357 | 2693,9 | 81,7 |
| Q3_K_M | 13,68 | 91,147% | 0,06522 | 2025,1 | 76,5 |
| IQ3_S | 12,52 | 92,064% | 0,05725 | 2182,3 | 63,6 |
| IQ3_XXS | 11,14 | 89,974% | 0,08991 | 2224,4 | 71,1 |
| Q2_K | 10,69 | 86,516% | 0,16359 | 1501,3 | 94,6 |
| IQ2_M | 9,85 | 86,064% | 0,17517 | 1791,0 | 70,5 |
| IQ2_S | 9,13 | 82,979% | 0,25937 | 1790,8 | 72,1 |
| IQ2_XS | 8,71 | 81,171% | 0,31001 | 1848,4 | 74,6 |
| IQ2_XXS | 7,96 | 75,721% | 0,49812 | 2394,3 | 81,1 |

Las métricas de throughput no especifican el hardware empleado, por lo que deben tomarse como orientativas.

## Requisitos de hardware

- VRAM estimada: desde ~8 GB para IQ2_XXS (7,96 GB de pesos) hasta ~30 GB para Q8_0 (29,61 GB); Q4_K_M requiere ~17 GB y IQ4_XS ~15,2 GB.
- Proyector de visión: 3,85 GB adicionales en BF16 para procesar imágenes en CUDA.
- GPU recomendadas: A100/H100 para Q8_0 o Q6_K con contexto largo; RTX 4090 (24 GB) para Q5_K_M, Q4_K_M o IQ4_XS con margen para el proyector; GPUs de 12 GB para IQ3_S o IQ2_M; GPUs de 8-10 GB solo con IQ2_XXS o IQ2_XS.
- Cabe en GPU de consumo: sí, desde RTX 3060 12 GB (IQ3_S/IQ2_M) hasta RTX 4090 (Q5_K_M/Q4_K_M).
- Opciones de despliegue: llama.cpp, Atomic Chat (cliente recomendado por el autor), endpoints compatibles con la API; vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: la tabla de la model card reporta entre 1501 y 2694 tok/s de prompt y entre 53 y 95 tok/s de generación según cuantización, sin especificar el hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF | 27,85B | No disponible | Apache 2.0 | GGUF | Edición abliterated, multimodal |
| Muse-Glimmer-1.5-30B-GGUF (estándar) | ~28B | No disponible | Apache 2.0 | GGUF | Mismo modelo base sin edición de rechazo; la model card indica que la versión uncensored iguala su MMLU |
| Muse-Glimmer-1.5-30B (base, meta-models) | ~28B | No disponible | Apache 2.0 | No disponible | Modelo original multimodal de Meta |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- La edición de dirección de rechazo elimina las negativas del modelo; el contenido generado puede ser sensible, ofensivo o inapropiado, y el usuario asume la responsabilidad de su uso.
- La model card advierte de que es una edición experimental; no hay garantía de que el comportamiento sea idéntico al modelo base fuera de las pruebas retenidas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual para esta variante.
- Idiomas soportados no disponibles; la dirección de rechazo se extrajo con indicaciones en inglés, por lo que el efecto en otros idiomas no está verificado.
- Longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas.
- El modelo tiene 0 descargas y 0 likes, y la fecha de creación es del 21 de diciembre de 2026; se trata de una publicación reciente sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` y el cumplimiento de las políticas de uso de Meta.
- Las métricas de throughput de la model card no especifican el hardware, por lo que no son directamente comparables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/M0-Samy/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF estándar (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de la edición uncensored (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API de AI/ML: https://aimlapi.com/lp/muse-glimmer-1-5-30b-uncensored

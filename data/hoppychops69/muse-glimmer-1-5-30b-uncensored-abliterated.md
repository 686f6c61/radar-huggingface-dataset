# Hoppychops69/Muse-Glimmer-1.5-30B-Uncensored-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Abliterated es una compilación experimental en formato GGUF del modelo multimodal Muse-Glimmer 1.5 30B de meta-models, publicada por el usuario Hoppychops69. El artefacto combina dos modificaciones sobre los pesos originales: una edición de la dirección de rechazo (abliteration) que elimina los mecanismos de negativa aprendidos durante el ajuste por alineamiento, y una cuantización posterior a GGUF optimizada con imatrix para su uso en llama.cpp. El resultado es un modelo de 27.854.794.240 parámetros con pipeline image-text-to-text que conserva la capacidad de procesar imágenes mediante un proyector de visión separado.

La relevancia de esta ficha es acotada: se trata de un build de fecha 2026-12-28 con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y con una model card que contiene enlaces de afiliado hacia un servicio de pago ajeno al autor original. El interés técnico reside en la matriz de cuantizaciones disponibles (desde Q8_0 de 29,61 GB hasta IQ2_XXS de 7,96 GB), en las métricas de acuerdo top-1 frente al modelo BF16 original y en las variantes RCO/GSQ-RCO que incorporan una LoRA de corrección de precisión con pesos integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de arquitectura no disponibles |
| Parametros totales | 27.854.794.240 (~27,9 B en los metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, además de variantes RCO y GSQ-RCO; LoRA en GGUF; proyector de visión en BF16 y F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF (8,62 MB); mmproj BF16/F16 (3,85 GB cada uno) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base: se limita a indicar el pipeline `image-text-to-text`, la relación `quantized` con respecto a meta-models/Muse-Glimmer-1.5-30B y el recuento total de parámetros. No se detalla el número de capas, la dimensión de embeddings, el mecanismo de atención ni la naturaleza del codificador de visión. Se desconoce igualmente el volumen y la composición del dataset de entrenamiento, la longitud de contexto nativa y si el modelo base empleó RLHF, DPO u otra técnica de alineamiento.

Lo que sí documenta la model card es el proceso de construcción de este artefacto. Sobre los pesos originales del modelo base se aplicó una edición de la dirección de rechazo, que se distribuye también como LoRA GGUF independiente de 8,62 MB para aplicar sobre un GGUF estándar; los ficheros principales ya la incorporan. Posteriormente se generaron cuantizaciones GGUF con optimización imatrix, y para los tamaños más bajos se añadieron variantes RCO y GSQ-RCO que integran una LoRA 1.1 construida en los propios pesos, medida en términos de acuerdo top-1 y divergencia KL en texto y código frente al modelo BF16 de referencia. El proyector de visión se ofrece aparte, en BF16 para uso sobre CUDA y en F16 para CPU con `--no-mmproj-offload`, lo que implica que la inferencia sobre imágenes requiere cargar dos artefactos distintos.

## Capacidades

- Procesamiento conjunto de imagen y texto (`image-text-to-text`), con proyector de visión separado para el codificador visual.
- Generación conversacional en formato GGUF compatible con llama.cpp y con endpoints compatibles según los tags del repositorio.
- Variante sin rechazo (abliterated), orientada a entornos donde se requiere respuesta directa sin las negativas del modelo alineado.
- Variantes RCO y GSQ-RCO con corrección de precisión integrada para cuantizaciones agresivas de 2 bits, validadas frente al BF16 en texto y código.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponible (no se documentan en la información proporcionada).

## Casos de uso

- **Análisis de documentos con imágenes en local**: el modelo, con su proyector de visión, permite procesar capturas de pantalla o fotografías junto a instrucciones en texto y desplegarse íntegramente en llama.cpp sin dependencias de servicios externos.
- **Extracción de información de formularios y tickets**: la modalidad image-text-to-text encaja con tareas de transcripción estructurada de documentos, ejecutándose sobre hardware de consumo en cuantizaciones Q4_K_M o inferiores.
- **Investigación sobre alineamiento y seguridad**: la edición de dirección de rechazo lo convierte en un objeto de estudio controlado para medir cuánto de la negativa del modelo base persiste tras la abliteración, comparándolo con los pesos originales de meta-models.
- **Evaluación de calidad de cuantización**: la matriz de 18 ficheros GGUF con sus métricas de acuerdo top-1 y KL permite reproducir estudios sobre el compromiso entre tamaño en disco y fidelidad de distribución, especialmente en el rango de 2 a 3 bits.
- **Despliegue en equipos con VRAM limitada**: las variantes de 7 a 10 GB (IQ2_XXS, RCO y GSQ-RCO) habilitan inferencia local de un modelo de cerca de 28 B en GPU de consumo, con los mermas documentados de acuerdo top-1 (75,6 % a 84,8 %).
- **Ajuste fino ligero sobre la versión base**: la LoRA GGUF de 8,62 MB puede aplicarse a un GGUF estándar, facilitando comparativas A/B entre el modelo alineado y el abliterated dentro de un mismo pipeline de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente aporta métricas de fidelidad de cuantización frente al modelo BF16 original (acuerdo top-1 sobre 16 fragmentos de 2.048 tokens) y velocidad con `llama-bench` en una H100 de 80 GB, indicando el autor que son cifras de la compilación y que no se han vuelto a ejecutar.

| Fichero | Tamano | Acuerdo top-1 | tok/s (H100 80 GB) |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7 % | 73,6 |
| Q6_K | 22,87 GB | 95,7 % | 78,2 |
| Q5_K_M | 19,81 GB | 95,2 % | 80,6 |
| Q4_K_M | 16,94 GB | 94,0 % | 91,9 |
| IQ4_XS | 15,22 GB | 93,9 % | 110,1 |
| Q3_K_M | 13,68 GB | 90,3 % | 98,9 |
| IQ3_S | 12,52 GB | 91,6 % | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1 % | 88,8 |
| Q2_K | 10,69 GB | 86,0 % | 119,8 |
| RCO · IQ3_S_RCO | 10,65 GB | 90,0 % | 90,8 |
| IQ2_M | 9,85 GB | 85,6 % | 89,6 |
| RCO · IQ2_XXS_RL | 9,80 GB | 88,5 % | 90,3 |
| IQ2_S | 9,13 GB | 82,6 % | 91,3 |
| IQ2_XS | 8,71 GB | 80,6 % | 94,4 |
| RCO · IQ2_XXS_RM | 8,70 GB | 84,8 % | 94,1 |
| IQ2_XXS | 7,96 GB | 75,6 % | 102,4 |
| GSQ-RCO · IQ2_XXS_S | 7,95 GB | 80,7 % | 96,2 |
| RCO · IQ2_XXS_RXS | 7,46 GB | 76,9 % | 98,6 |

| Fichero | Tamano | Texto top-1 | Texto KL | Codigo top-1 | Codigo KL |
|---|---:|---:|---:|---:|---:|
| RCO · IQ2_XXS_RXS | 7,46 GB | 76,882 % | 0,463859 | 79,399 % | 0,433517 |
| GSQ-RCO · IQ2_XXS_S | 7,95 GB | 80,663 % | 0,330077 | 81,953 % | 0,326984 |
| RCO · IQ2_XXS_RM | 8,70 GB | 84,806 % | 0,197388 | 85,264 % | 0,220786 |

## Requisitos de hardware

- El fichero recomendado por el autor, Q4_K_M, ocupa 16,94 GB, por lo que requiere al menos una GPU de 24 GB (RTX 3090, RTX 4090, A10G) para residir completo en VRAM con margen para el contexto.
- Las cuantizaciones de 7 a 10 GB (IQ2_XXS, RCO, GSQ-RCO, IQ2_S, IQ2_XS) permiten, según el tamaño, cargar el modelo en GPU de 8 a 12 GB, a costa de un acuerdo top-1 que baja hasta el 75,6 %.
- Q8_0 (29,61 GB) y Q6_K (22,87 GB) exigen GPU profesional (A100 40/80 GB, H100 80 GB) o reparto entre varias GPU; el modelo completo en precisión nativa requeriría del orden de 56 GB solo en pesos.
- La inferencia sobre imágenes necesita además 3,85 GB para el proyector de visión en BF16 o F16, que debe sumarse a la VRAM o alojarse en CPU mediante `--no-mmproj-offload`.
- El único dato de throughput disponible es en H100 80 GB con `llama-bench`: de 73,6 tok/s (Q8_0) a 119,8 tok/s (Q2_K). No se publican latencias ni rendimiento en GPU de consumo.
- Opciones de despliegue: llama.cpp (formato nativo del artefacto y soporte explícito de `mmproj`), compatible con endpoints y con los servidores de llama.cpp; vLLM, Ollama o TGI no están documentados para estos ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (Hoppychops69/Muse-Glimmer-1.5-30B-Uncensored-Abliterated) | ~27,9 B | no disponible | GGUF, LoRA GGUF, mmproj BF16/F16 | apache-2.0 | Abliterado, 18 cuantizaciones, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | no disponible | Modelo base original; referencia para el acuerdo top-1 |
| Otras alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, pero no garantiza coherencia: es esperable más contenido sensible, menos adherencia a instrucciones de seguridad y posibles degradaciones en tareas que dependían del alineamiento original.
- No hay ni un solo benchmark de capacidad (razonamiento, código, matemáticas, multimodal) que respalde el rendimiento del modelo; las únicas métricas son de fidelidad de cuantización frente al BF16.
- El autor advierte explícitamente de que las cifras de velocidad y acuerdo se entregan tal como se generaron y no se han vuelto a ejecutar.
- Las cuantizaciones de 2 bits (IQ2_XXS, IQ2_XS, IQ2_S) pierden entre el 13 % y el 24 % de acuerdo top-1 frente al BF16; no son adecuadas para tareas sensibles a la precisión.
- La model card incluye enlaces promocionales hacia un servicio de pago (aimlapi.com) y las URL de descarga apuntan al repositorio `aimlapi/...`, no al aquí listado como `Hoppychops69/...`; conviene verificar la procedencia de los ficheros antes de usarlos en producción.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo 2026-12-28: no existe evidencia comunitaria de funcionamiento ni de integridad más allá de los checksums SHA-256 enlazados.
- El tamaño del repositorio (240,4 GB) incluye las 18 cuantizaciones más los proyectores de visión; es necesario descargar solo el fichero elegido.
- La licencia apache-2.0 del artefacto no aclara si cubre los pesos derivados del modelo base de meta-models; no consta la licencia de ese modelo base en la información disponible.
- No hay información sobre idiomas soportados, sesgos conocidos ni longitud de contexto efectiva.
- El uso de la variante abliterated con el proyector de visión mantiene la capacidad de procesar imágenes, lo que amplía la superficie de riesgo al contenido visual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hoppychops69/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checksums SHA-256: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/SHA256SUMS
- Medidas de las variantes GSQ-RCO y RCO en A100: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/gsq-results.json
- Servicio de API promocionado en la model card: https://aimlapi.com/uncensored-ai?utm_source=huggingface&utm_medium=model_card&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored

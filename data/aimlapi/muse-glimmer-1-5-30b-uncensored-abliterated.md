# aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Abliterated es una cuantización GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por aimlapi. Sobre los pesos originales en BF16 se ha aplicado una edición de la dirección de rechazo (abliteration) para eliminar los mecanismos de negativa del modelo base, y el resultado se distribuye en 18 variantes de cuantización compatibles con llama.cpp, además de un LoRA opcional de 8,62 MB que reproduce la edición sobre cualquier GGUF estándar.

El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de texto e imagen; para el modo visión se requiere descargar un proyector multimodal adicional de 3,85 GB (BF16 o F16). Los metadatos del Hub registran 27.854.794.240 parámetros en los pesos completos, lo que corresponde a un modelo denso de aproximadamente 30B (sin parámetros activos diferenciados, al no tratarse de una arquitectura MoE según la información disponible).

La relevancia actual del repositorio radica en su volumen de adopción (142.486 descargas y 154 likes) y en que ofrece una vía práctica para ejecutar un modelo de 30B con capacidades de visión en hardware de consumo mediante cuantizaciones de 7,46 GB a 29,61 GB, con métricas de acuerdo top-1 frente al BF16 original publicadas por el autor. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal image-text-to-text; sin confirmación de MoE) |
| Parametros totales | 27.854.794.240 (≈30B) según metadatos del Hub |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, además de variantes RCO y GSQ-RCO (IQ3_S_RCO, IQ2_XXS_RL, IQ2_XXS_RM, IQ2_XXS_RXS, IQ2_XXS_S); LoRA de 8,62 MB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF; proyector multimodal BF16/F16 en GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se especifica si emplea atención estándar, atención lineal u otro esquema, ni el número de capas, cabezas o dimensión oculta. El pipeline image-text-to-text y la existencia de un proyector multimodal separado (mmproj de 3,85 GB) indican un diseño con codificador visual acoplado a un modelo de lenguaje, pero el autor no documenta los componentes concretos.

Tampoco se publican datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí documenta el autor es el proceso de posentrenamiento aplicado en este repositorio: una edición de la dirección de rechazo (abliteration) integrada en los pesos, más una cuantización con imatrix a GGUF. Se ofrecen variantes RCO (con LoRA 1.1 integrado) y GSQ-RCO, evaluadas en A100 con métricas de acuerdo top-1 y divergencia KL frente al BF16 original, tanto en texto como en código.

## Capacidades

- Generación de texto conversacional (etiqueta conversational en el Hub).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), previa carga del proyector multimodal.
- Comportamiento sin negativas: la edición de abliteración elimina la dirección de rechazo del modelo base, de modo que el modelo no declina peticiones por política de contenido.
- Ejecución local mediante llama.cpp, con soporte de cuantizaciones desde Q8_0 hasta IQ2_XXS.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con la API de aimlapi.
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento extendido ni audio en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el repositorio permite estudiar el efecto de la abliteración comparando las salidas del modelo editado con el BF16 original mediante las métricas top-1 y KL publicadas, útil para analizar cómo se degrada la fidelidad al eliminar la dirección de rechazo.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido sensible donde el modelo base rechazaría la petición; la edición de rechazo permite completar el texto sin negativas, a costa de la pérdida de acuerdo top-1 documentada (94,0% en Q4_K_M).
- Análisis de imágenes en local: con el proyector mmproj de 3,85 GB se pueden describir, etiquetar o extraer información de imágenes en equipos sin GPU de datacenter, usando cuantizaciones de 7,46 a 16,94 GB según la VRAM disponible.
- Asistente conversacional autoalojado: el formato GGUF y la etiqueta conversational permiten desplegar el modelo con llama.cpp u Ollama en estaciones de trabajo, con velocidades de generación de 73,6 a 119,8 tok/s medidas en una H100 80 GB según el autor.
- Evaluación de cuantizaciones extremas: las variantes RCO y GSQ-RCO (7,46 a 10,65 GB) permiten comparar el compromiso entre tamaño y fidelidad (76,9% a 90,0% de acuerdo top-1) para elegir la cuantización óptima en hardware limitado.
- Integración vía API: la etiqueta endpoints_compatible y la oferta de API de aimlapi permiten consumir el modelo sin GPU propia, útil para prototipado rápido antes de decidir un despliegue local.
- Ajuste fino con LoRA: el LoRA de 8,62 MB que aplica la edición sobre un GGUF estándar facilita reproducir el comportamiento sin filtros sobre otras cuantizaciones o combinarlo con adaptadores propios.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al BF16 original (acuerdo top-1 en 16 fragmentos de 2.048 tokens) y velocidad con llama-bench en una H100 80 GB. El autor advierte que estas cifras se incluyeron con la build y no se han vuelto a ejecutar.

| Cuantizacion | Tamano | Acuerdo top-1 | Tok/s (H100 80 GB) |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7% | 73,6 |
| Q6_K | 22,87 GB | 95,7% | 78,2 |
| Q5_K_M | 19,81 GB | 95,2% | 80,6 |
| Q4_K_M | 16,94 GB | 94,0% | 91,9 |
| IQ4_XS | 15,22 GB | 93,9% | 110,1 |
| Q3_K_M | 13,68 GB | 90,3% | 98,9 |
| IQ3_S | 12,52 GB | 91,6% | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1% | 88,8 |
| Q2_K | 10,69 GB | 86,0% | 119,8 |
| RCO · IQ3_S_RCO | 10,65 GB | 90,0% | 90,8 |
| IQ2_M | 9,85 GB | 85,6% | 89,6 |
| RCO · IQ2_XXS_RL | 9,80 GB | 88,5% | 90,3 |
| IQ2_S | 9,13 GB | 82,6% | 91,3 |
| IQ2_XS | 8,71 GB | 80,6% | 94,4 |
| RCO · IQ2_XXS_RM | 8,70 GB | 84,8% | 94,1 |
| IQ2_XXS | 7,96 GB | 75,6% | 102,4 |
| GSQ-RCO · IQ2_XXS_S | 7,95 GB | 80,7% | 96,2 |
| RCO · IQ2_XXS_RXS | 7,46 GB | 76,9% | 98,6 |

Además, para las variantes RCO y GSQ-RCO (LoRA 1.1 integrado) se publican mediciones en A100 con acuerdo top-1 y KL en texto y código:

| Cuantizacion | Tamano | Texto top-1 | Texto KL | Codigo top-1 | Codigo KL |
|---|---:|---:|---:|---:|---:|
| RCO · IQ2_XXS_RXS | 7,46 GB | 76,882% | 0,463859 | 79,399% | 0,433517 |
| GSQ-RCO · IQ2_XXS_S | 7,95 GB | 80,663% | 0,330077 | 81,953% | 0,326984 |
| RCO · IQ2_XXS_RM | 8,70 GB | 84,806% | 0,197388 | 85,264% | 0,220786 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,46 GB (IQ2_XXS_RXS) y 29,61 GB (Q8_0) para los pesos, más overhead de contexto KV; el proyector multimodal suma 3,85 GB si se usa visión.
- GPU de datacenter: H100 80 GB es la referencia de las mediciones de velocidad (73,6 a 119,8 tok/s); las variantes RCO/GSQ-RCO se midieron en A100.
- GPU de consumo: las cuantizaciones de 7,46 a 16,94 GB (IQ2_XXS_RXS hasta Q4_K_M) caben en tarjetas de 12 a 24 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti 16 GB, RTX 4090 24 GB) con Q4_K_M como opción recomendada por el autor (16,94 GB, 94,0% de acuerdo top-1).
- Despliegue: llama.cpp (formato nativo), Ollama y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible indica compatibilidad con la API de aimlapi. No se documenta soporte de vLLM ni TGI.
- Para visión en CPU, el autor indica usar el proyector F16 con la opción `--no-mmproj-offload`; en CUDA, el proyector BF16.
- Latencia y throughput: solo se conocen los tok/s de la tabla anterior en H100 80 GB; no hay datos para otras GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a los datos verificables de este repositorio. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Abliterated (este) | 27,85B | no disponible | Apache 2.0 | GGUF (18 cuantizaciones) + LoRA | Edición de rechazo integrada; multimodal |
| Muse-Glimmer-1.5-30B (base, meta-models) | ≈30B (según nombre) | no disponible | no disponible | BF16 original | Referencia de fidelidad top-1 |
| Otros modelos de 30B con abliteración | no disponible | no disponible | no disponible | GGUF | Sin datos en la búsqueda web |

No se han encontrado en la búsqueda web alternativas concretas con especificaciones comparables (parámetros, contexto, rendimiento, licencia) para construir una tabla más completa.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, de modo que el modelo no aplica negativas de seguridad; esto implica riesgo de generar contenido dañino, ilegal o sensible y traslada toda la responsabilidad de filtrado al entorno de despliegue.
- La edición degrada la fidelidad respecto al BF16 original: el acuerdo top-1 baja del 95,7% (Q8_0/Q6_K) al 75,6% (IQ2_XXS), y en las variantes RCO/GSQ-RCO el KL en texto alcanza 0,46 en IQ2_XXS_RXS.
- Las cuantizaciones por debajo de Q4_K_M (especialmente IQ2_*) presentan pérdidas notables de calidad; el propio autor recomienda empezar por Q4_K_M.
- Las métricas de velocidad y acuerdo "se incluyeron con la build y no se han vuelto a ejecutar" según el autor; deben tratarse como no verificadas de forma independiente.
- El modelo base es de meta-models y este repositorio es una build experimental ("First experimental build"): no hay garantía de estabilidad ni de soporte.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos; en un modelo abliterado es esperable que los sesgos del base se manifiesten sin atenuación por negativas.
- La licencia Apache 2.0 se declara sobre la cuantización, pero no se aclara en la información disponible si los pesos originales de meta-models imponen condiciones adicionales para uso comercial.
- El repositorio ocupa 240,4 GB por las 18 cuantizaciones; descargar solo el archivo necesario y verificar los SHA-256 publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checksums SHA-256: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/SHA256SUMS
- Mediciones GSQ/RCO en A100: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/blob/main/gsq-results.json
- LoRA de abliteración: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf
- Proyector multimodal BF16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf
- Proyector multimodal F16: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-Abliterated/resolve/main/mmproj-Muse-Glimmer-1.5-30B-Uncensored-F16.gguf
- API de aimlapi: https://aimlapi.com/uncensored-ai
- Catálogo de modelos de aimlapi: https://aimlapi.com/models
- Documentación de aimlapi: https://docs.aimlapi.com/
- GitHub de aimlapi: https://github.com/aimlapi/

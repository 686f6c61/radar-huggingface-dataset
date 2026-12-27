# Lbionic/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview, publicado en Hugging Face por Lbionic bajo el nombre comercial de Mistral 5 Nano Preview, es un modelo multimodal de tipo mixtura de expertos (MoE) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token. Forma parte de la familia NemoChonk y se presenta como el primer modelo preentrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition.

Su propuesta técnica es conseguir un nivel de razonamiento comparable al de modelos abiertos fronterizos con un coste de inferencia muy contenido, gracias a los 6,7B de parámetros activos y a una ventana de contexto de 1 millón de tokens. Acepta texto e imagen como entrada y genera texto, incorpora un esfuerzo de razonamiento configurable por petición (low, high, max) y se distribuye en precisión MXFP4 para ejecutarse en una sola H100 o H200.

Es relevante para desarrolladores que buscan un modelo multimodal de gran contexto capaz de sostener flujos agénticos largos, generación de código y traducción en aproximadamente 50 idiomas sin escalar a un clúster multi-GPU, y para investigadores que quieran ejecutar y afinar un modelo de esta categoría en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) de tipo transformer, entrada texto e imagen, salida texto |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precisión declarada); FP8 mencionado para el despliegue en H100/H200; otras cuantizaciones no disponibles |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or (aproximadamente 50) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | no disponible (tamaño del repositorio: 63,3 GB) |
| Tokenizador | n4-v6, vocabulario de ~262k tokens |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Hardware requerido (autor) | 1x H100 o 1x H200 (FP8) |
| Pipeline en Hugging Face | image-text-to-text |
| Herramienta de despliegue etiquetada | vLLM |

## Arquitectura y entrenamiento

La información disponible confirma una arquitectura de mixtura de expertos con 95,2B parámetros totales y 6,7B activos, orientada a reducir el coste de inferencia en volúmenes altos manteniendo una ventana de contexto de 1M tokens. El modelo es multimodal en entrada (texto e imagen) y solo texto en salida, y emplea el tokenizador n4-v6 con un vocabulario de aproximadamente 262k tokens. El autor lo describe como el primer modelo preentrenado conjuntamente con NVIDIA a través de la Nemotron Coalition.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del conjunto de datos, el uso de RLHF o DPO, ni innovaciones específicas de atención o decodificación más allá del esfuerzo de razonamiento ajustable. Los parámetros de muestreo recomendados por el autor son temperature=1.0, top_p=1.0 y min_p=0.005.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables por petición: low (respuestas más rápidas), high (equilibrio, valor por defecto) y max (razonamiento más exhaustivo para tareas de varios pasos).
- Comprensión de imágenes con salida en texto (pipeline image-text-to-text): descripción, extracción de información y preguntas sobre contenido visual.
- Generación y análisis de código, con resultados reportados en evaluaciones de agentes de programación como Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0.
- Soporte para agentes y razonamiento multi-paso: el autor recomienda descomponer la tarea en pasos explícitos y definir las herramientas que el modelo puede invocar, lo que implica soporte de tool calling.
- Capacidades multilingües en aproximadamente 50 idiomas, incluidos español, catalán no listado, pero sí gallego (ga), además de euskera no listado; sí constan ga, mt, or, ur, ta, te, kn, ml, mr, gu, bn, ne, he y otros.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Etiquetas think: la información disponible no menciona su uso explícito, aunque el ajuste de esfuerzo de razonamiento sugiere un modo de razonamiento controlable.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la sesión sin truncar, y responder con esfuerzo low en consultas simples para reducir latencia.
- Copilotos de código en producción: con 6,7B parámetros activos y soporte de tool calling, puede integrarse en pipelines de CI/CD o en asistentes de IDE para revisión, explicación y generación de código, ajustando el esfuerzo a max en tareas complejas de depuración.
- Procesamiento de documentos extensos: contratos, informes técnicos o expedientes de cientos de miles de tokens caben en una sola pasada, con extracción de datos estructurados y resumen sin estrategias de chunking.
- Traducción multilingüe: cubre aproximadamente 50 idiomas, incluidos pares poco frecuentes como neerlandés-griego o gaélico-español, con un único modelo en lugar de una matriz de modelos por idioma.
- Flujos agénticos de varios pasos: el autor recomienda descomponer tareas y declarar herramientas; el modelo encaja en agentes que encadenan búsquedas, llamadas a API y verificación de resultados durante sesiones largas.
- Análisis de capturas y documentos escaneados: al aceptar imagen y texto, puede extraer información de capturas de pantalla, diagramas o PDF renderizados y combinarla con el contexto textual de la conversación.
- Evaluación y prototipado en investigación: al ejecutarse en una sola H100 o H200, permite a grupos de investigación desplegar y afinar un modelo de categoría fronteriza sin infraestructura multi-nodo.

## Benchmarks y rendimiento

Datos publicados en la model card (Artificial Analysis Intelligence Index v5.0.2, configuración Max para Mistral 5 Nano Preview):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B total / 6,7B activos | Inkling 2 Small 594B / 17B | Qwen4 35B A3B (xhigh) 35B / 3B | Qwen3.8-Flash-Next 125B / 6B |
|---|---|---|---|---|
| Intelligence Index total | 35,6 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | 40,0 | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | 33,8 | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | 82,4 | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | 28,7 | 11,1 | 16,3 |

Datos de Artificial Analysis Coding Agent Index v2.1 (media ponderada de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0, ejecutados en el arnés Mistral Vibe):

| Benchmark | Mistral 5 Nano Preview (Max) | GLM-5.3-Flash (Max) 320B / 18B |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Inkling 2 Small, Qwen4 35B A3B y Qwen3.8-Flash-Next no tienen puntuaciones publicadas en el Coding Agent Index v2.1 según la model card. También se menciona un Artificial Analysis Cyber Index v1 preliminar (CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA), pero la tabla correspondiente aparece cortada en la información disponible.

## Requisitos de hardware

- El autor indica que el modelo se ejecuta en una sola GPU: 1x H100 o 1x H200 en FP8.
- El repositorio ocupa 63,3 GB, lo que es coherente con pesos en MXFP4 para 95,2B parámetros totales; el pico de memoria en inferencia será mayor por la caché KV, especialmente con contextos cercanos a 1M tokens.
- No se han publicado requisitos para GPU de consumo (RTX 4090, etc.); por el tamaño del repositorio y la precisión declarada, no es esperable que quepa en una GPU de consumo de 24 GB sin cuantizaciones adicionales no documentadas.
- Despliegue: el modelo está etiquetado para vLLM. No se documentan en la información disponible otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas de rendimiento |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M tokens | mistral-5-ecosystem-open-weight-license | Intelligence Index 35,6; Coding Agent Index 31,1 |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | Intelligence Index 30,7; mejor en HLE-Diamond y AA-Omniscience Accuracy |
| Qwen4 35B A3B | 35B / 3B (más 20B de embedding n-gram y 2B de cabeza MTP) | no disponible | no disponible | Intelligence Index 24,7 |
| Qwen3.8-Flash-Next | 125B / 6B (más 51B de embedding n-gram y 4B de cabeza MTP) | no disponible | no disponible | Intelligence Index 28,2 |
| GLM-5.3-Flash | 320B / 18B | no disponible | no disponible | Coding Agent Index 36,8, superior en Terminal-Bench y SWE-Atlas-QnA-AA |

El modelo destaca frente a sus comparables en razonamiento científico y agéntico (Terminal-Bench-Science, CritPt, Terminal-Bench) y en no alucinación, pero queda por detrás en precisión de conocimiento enciclopédico (AA-Omniscience Accuracy) frente a Inkling 2 Small y en índices de agente de código frente a GLM-5.3-Flash, un modelo bastante más grande.

## Limitaciones y advertencias

- Riesgo de alucinación presente, aunque con una tasa de no alucinación reportada del 82,4 en AA-Omniscience v1.1; el autor advierte explícitamente de que no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Precisión de conocimiento factual inferior a la de modelos más grandes (19,7 en AA-Omniscience Accuracy), lo que aconseja verificación externa en consultas de tipo enciclopédico.
- Licencia "mistral-5-ecosystem-open-weight-license" (etiquetada como otras): no es una licencia abierta estándar tipo Apache 2.0; conviene revisar los términos en LICENSE.md antes de uso comercial o redistribución, ya que las condiciones no se detallan en la información disponible.
- Modelo en estado Preview: la versión puede cambiar y los apoyos de harness y cuantizaciones publicados son limitados.
- Soporte de cuantizaciones distinto de MXFP4/FP8 y requisitos en GPU de consumo no documentados.
- Aunque la lista de idiomas es amplia, no se han publicado métricas por idioma que permitan garantizar la paridad de calidad fuera del inglés.
- La evaluación comparativa de Coding Agent Index no cubre a todos los modelos de referencia, lo que limita la comparación directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lbionic/NemoChonk-Nano-95B-A7B-Preview
- Organización Mistral en Hugging Face (referenciada en la model card): https://huggingface.co/mistralai
- Licencia: LICENSE.md dentro del repositorio del modelo: https://huggingface.co/Lbionic/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio del tokenizador n4-v6, paper y blog oficial: no disponibles en la información proporcionada.

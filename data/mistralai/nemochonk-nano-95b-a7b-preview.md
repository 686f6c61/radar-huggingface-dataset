# mistralai/NemoChonk-Nano-95B-A7B-Preview

## Resumen

Mistral 5 Nano Preview, también denominado NemoChonk Nano 95B A7B, es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. Es el primer modelo preentrenado conjuntamente por ambas compañías y se publica como preview dentro de la familia NemoChonk. Combina 95,2 mil millones de parámetros totales con solo 6,7 mil millones activos por token, lo que reduce el coste de inferencia en cargas de alto volumen manteniendo un rendimiento que el autor sitúa al nivel de modelos frontera open source.

El modelo acepta entradas multimodales de texto e imagen y produce texto, con una ventana de contexto de 1 millón de tokens y un esfuerzo de razonamiento configurable por petición (low, high, max). Su huella de hardware es reducida para su clase: cabe en una única GPU H100 o H200 en precisión FP8, lo que lo hace atractivo para despliegues en producción con recursos limitados.

Su relevancia actual radica en la combinación de contexto extremadamente largo, capacidades agénticas y coste de inferencia bajo, con soporte para aproximadamente 50 idiomas y licencia de pesos abiertos de Mistral. En los benchmarks publicados por Artificial Analysis obtiene un Intelligence Index de 35,7, por delante de alternativas MoE más grandes o de tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; detalles de capas y atención no disponibles |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precisión de entrenamiento/publicación); FP8 para despliegue en H100/H200; otras cuantizaciones no disponibles |
| Idiomas soportados | Aproximadamente 50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | No disponible explícitamente; el repositorio ocupa 63,4 GB y se referencia vLLM como runtime |

## Arquitectura y entrenamiento

La información disponible indica que Mistral 5 Nano Preview es un modelo mixture-of-experts con 95,2B parámetros totales y 6,7B activos, entrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. No se han publicado detalles sobre el número de capas, la configuración de atención, el número de expertos por capa ni la estrategia de enrutamiento. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Como innovaciones técnicas destacables, la model card menciona el uso de precisión MXFP4, un tokenizador propio denominado n4-v6 con un vocabulario de aproximadamente 262k tokens, una ventana de contexto de 1M tokens y un mecanismo de esfuerzo de razonamiento ajustable por petición en tres niveles (low, high y max, con high por defecto). El modelo acepta texto e imagen como entrada y genera texto como salida. No hay información pública sobre decodificación especulativa, atención lineal u otras optimizaciones internas.

## Capacidades

- Generación de texto en aproximadamente 50 idiomas, incluidos español, inglés, francés, alemán, chino, árabe, hindi y tailandés, entre otros.
- Razonamiento de múltiples pasos con esfuerzo configurable: modo low para tareas simples y sensibles a latencia, modo high por defecto y modo max para razonamiento complejo.
- Comprensión de imágenes como entrada (multimodal texto+imagen a texto).
- Generación y análisis de código, con resultados destacados en evaluaciones de agentes de programación como Terminal-Bench 4.1 y FrontierCode 2.0.
- Capacidades agénticas y de automatización: la model card recomienda descomponer tareas en pasos explícitos y definir las herramientas disponibles, lo que implica soporte de tool calling y flujos multi-paso.
- Contexto de 1M tokens adecuado para documentos extensos y sesiones agénticas prolongadas.
- Capacidades de seguridad defensiva evaluadas en el Cyber Index de Artificial Analysis (detección y parcheo de vulnerabilidades en código fuente).
- No se mencionan capacidades de audio ni de salida multimodal distinta de texto.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, manteniendo contexto de interacciones previas y documentación de producto sin truncar.
- Copilotos de código en producción: con 6,7B parámetros activos y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y triaje de hallazgos de escáneres de seguridad, como reflejan los resultados en Terminal-Bench 4.1 y SWE-Atlas-QnA-AA.
- Procesamiento de documentos largos: análisis, resumen y extracción de información de contratos, informes o expedientes de cientos de miles de tokens en una sola pasada, sin necesidad de técnicas de chunking agresivas.
- Traducción multilingüe: cobertura de aproximadamente 50 idiomas, útil para localización de contenido y atención multilingüe en una única instancia de modelo.
- Flujos agénticos de automatización: descomposición de tareas en pasos con llamadas a herramientas, con esfuerzo de razonamiento ajustable por petición para equilibrar latencia y precisión.
- Análisis de imágenes en contexto empresarial: extracción de información de capturas, diagramas o documentos escaneados combinada con razonamiento textual, por ejemplo en verificación de formularios o revisión de interfaces.
- Investigación y fine-tuning local: al caber en una sola H100/H200, investigadores pueden ejecutar y ajustar un modelo de clase frontera en infraestructura propia.
- Evaluación de seguridad defensiva: identificación, reproducción y parcheo de vulnerabilidades de memoria en código fuente, según las evaluaciones del Cyber Index.

## Benchmarks y rendimiento

Resultados publicados por Artificial Analysis en la model card. Todos los modelos se evalúan con sus propios ajustes de esfuerzo de razonamiento indicados entre paréntesis.

### Artificial Analysis Intelligence Index v5.0.2

| Benchmark | Mistral 5 Nano (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
|---|---|---|---|---|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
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

### Artificial Analysis Coding Agent Index v2.1

| Benchmark | Mistral 5 Nano (Max) 95,2B/6,7B | GLM-5.3-Flash (Max) 320B/18B |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Inkling 2 Small, Qwen4 35B A3B y Qwen3.8-Flash-Next no tienen puntuación publicada en este índice. Se compara con GLM-5.3-Flash, un modelo considerablemente mayor (320B totales, 18B activos).

### Artificial Analysis Cyber Index v1

Los resultados de este índice aparecen truncados en la información disponible: solo se muestra la cabecera con Mistral 5 Nano (95,2B/6,7B), GLM-5.3-Flash (Max) (320B/18B) e Inkling 2 Small (594B/17B activos), sin valores numéricos completos. El índice es preliminar y promedia tres evaluaciones de seguridad defensiva sobre código fuente: CWE-Bench-AA, DeepsecBench-AA y CyberGym-E2E-AA.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 63,4 GB en pesos MXFP4; en FP8 el modelo requiere aproximadamente una GPU H100 o H200 de 80 GB, según la model card.
- GPU recomendadas: 1x NVIDIA H100 o 1x NVIDIA H200 en FP8. No se mencionan alternativas como A100, H20 ni GPUs de consumo.
- GPU de consumo: no disponible. Con 95,2B parámetros totales, el modelo no cabe en GPUs de consumo (RTX 4090 con 24 GB) ni siquiera en cuantizaciones agresivas sin offloading, aunque no hay datos oficiales al respecto.
- Opciones de despliegue: vLLM es el runtime referenciado en los tags del repositorio. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Con 6,7B parámetros activos se espera un throughput alto por token generado, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview | 95,2B / 6,7B | 1M tokens | 35,7 | Mistral 5 Ecosystem Open-Weight | Pesos abiertos en Hugging Face |
| Inkling 2 Small | 594B / 17B | No disponible | 30,7 | No disponible | No disponible |
| Qwen4 35B A3B | 35B / 3B (excluye 20B embedding n-gram y 2B cabeza MTP) | No disponible | 24,7 | No disponible | No disponible |
| Qwen3.8-Flash-Next | 125B / 6B (excluye 51B embedding n-gram y 4B cabeza MTP) | No disponible | 28,2 | No disponible | No disponible |
| GLM-5.3-Flash | 320B / 18B | No disponible | No disponible (Coding Agent Index 36,8) | No disponible | No disponible |

Mistral 5 Nano lidera el Intelligence Index frente a los tres modelos comparados en la tabla de Artificial Analysis, con la salvedad de que Inkling 2 Small obtiene mejores resultados en GDP.pdf, AA-Omniscience Accuracy y HLE-Diamond. En el Coding Agent Index, GLM-5.3-Flash, con más del triple de parámetros totales, supera a Nano en Terminal-Bench 4.1 y SWE-Atlas-QnA-AA, aunque Nano gana en FrontierCode 2.0.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo obtiene 82,4 en AA-Omniscience Non-hallucination, el mejor de la comparativa, pero 19,7 en Accuracy, el segundo peor, lo que sugiere que evita afirmar cuando no sabe más que acierta cuando responde.
- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible.
- Idiomas: aunque declara aproximadamente 50 idiomas, el rendimiento por idioma no está desglosado y no hay garantías de calidad homogénea fuera de los principales.
- Licencia: Mistral 5 Ecosystem Open-Weight License, una licencia "other" con términos específicos definidos en LICENSE.md; es necesario revisar las restricciones de uso comercial antes de desplegar en producción.
- Estado preview: el modelo se publica como preview, con fecha de creación en diciembre de 2026 y una única actualización posterior; no hay garantía de estabilidad de API ni de soporte a largo plazo.
- Uso responsable: la model card indica explícitamente que no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Hardware: requiere una H100 o H200 en FP8, lo que excluye despliegues en GPUs de consumo o de gama media sin cuantización adicional no documentada.
- Contexto de 1M tokens: no hay datos publicados sobre degradación de calidad en ventanas muy largas ni sobre el coste real de atención en ese régimen.
- Sin datos de entrenamiento: no se conoce el volumen de tokens, la composición del dataset ni el proceso de alineación, lo que limita la evaluación de riesgos de contaminación o sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Organización Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio del modelo
- Artificial Analysis: referencia a los índices Intelligence Index v5.0.2, Coding Agent Index v2.1 y Cyber Index v1 citados en la model card; no se proporciona URL directa en la información disponible.

# emee-ai/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una cuantización en formato GGUF del modelo Mistral 5 Nano Preview, un mixture-of-experts de 95.200 millones de parámetros totales con 6.700 millones activos, publicado por emee-ai a partir del checkpoint oficial de mistralai. El modelo está diseñado para ofrecer capacidades de frontera con un coste de inferencia propio de un modelo de 6.700 millones de parámetros activos, lo que permite servirlo en una sola GPU.

La cuantización emplea el esquema Unsloth Dynamic v3.1 con matrices de importancia (imatrix), orientada a inferencia local en llama.cpp y Unsloth Desktop. El modelo base admite una ventana de contexto de 1 millón de tokens, entrada multimodal de texto e imagen, y unos 50 idiomas, con un mecanismo de esfuerzo de razonamiento configurable (low, high, max).

Es relevante porque combina contexto de 1M tokens, visión y razonamiento ajustable en un paquete MoE que, según la documentación del autor, alcanza 172 tokens por segundo en una RTX 5090 y cabe en una H100 o H200 en FP8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos no disponibles |
| Parámetros totales | 95.192.439.439 (~95,2B) |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | GGUF con Unsloth Dynamic v3.1 (imatrix); cuantizaciones concretas y sus bits no detallados en la información disponible |
| Idiomas soportados | ~50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (repositorio de 283,4 GB); el modelo base usa precisión MXFP4 |

Otros datos relevantes: tokenizador n4-v6 con vocabulario de ~262.000 tokens; modalidades texto e imagen de entrada, texto de salida; esfuerzo de razonamiento low/high/max (por defecto high).

## Arquitectura y entrenamiento

El modelo es un mixture-of-experts con 95,2B parámetros totales y 6,7B activos por token, entrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition, según la model card. Se desconoce el número de tokens de entrenamiento, la composición del dataset y si se aplicaron etapas de RLHF o DPO; esa información no está disponible.

La versión distribuida aquí es una cuantización GGUF generada con Unsloth Dynamic v3.1 e imatrix a partir del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La innovación técnica más destacable del modelo base es la combinación de contexto de 1M tokens con un esfuerzo de razonamiento ajustable por petición, que permite intercambiar latencia por precisión sin cambiar de modelo. La model card recomienda muestreo con temperature=1.0, top_p=1.0 y min_p=0.005.

## Capacidades

- Generación de texto en ~50 idiomas, incluido castellano.
- Razonamiento de múltiples pasos con tres niveles de esfuerzo (low, high, max) seleccionables por petición.
- Entrada multimodal: texto e imagen de entrada, salida de texto.
- Generación y análisis de código, incluyendo tareas agenticas de terminal y edición de código (evaluadas en Terminal-Bench 4.1 y FrontierCode 2.0-AA).
- Flujos agenticos y llamadas a herramientas: la model card incluye recomendaciones para definir herramientas y descomponer tareas en pasos explícitos.
- Contexto largo de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Traducción y resumen entre los idiomas soportados.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline conversacional.

## Casos de uso

- Copilotos y chat de alta volumetría: con 6,7B parámetros activos el coste por token es bajo, y el esfuerzo de razonamiento "low" reduce la latencia en consultas simples.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar informes, contratos o expedientes completos sin troceado agresivo.
- Agentes de terminal y automatización de tareas de desarrollo: los resultados en Terminal-Bench 4.1 (32,8 en el modelo base) lo sitúan como opción para agentes que ejecutan comandos y editan ficheros.
- Generación de código asistida: la puntuación de 28,2 en FrontierCode 2.0-AA y su soporte de tool calling lo hacen apto para integración en pipelines de revisión y generación de código.
- Atención al cliente multilingüe: cubre ~50 idiomas, con castellano entre ellos, y mantiene conversaciones multiturno largas gracias al contexto de 1M tokens.
- Procesamiento de imagen con salida textual: extracción de información de capturas, formularios o diagramas combinada con razonamiento posterior.
- Investigación y ajuste fino local: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo con llama.cpp o Unsloth para experimentación y fine-tuning.

## Benchmarks y rendimiento

Datos de la model card para Mistral 5 Nano Preview (Max), 95,2B totales / 6,7B activos, en el Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | NemoChonk 95B A7B (Max) | Inkling 2 Small (594B/17B) | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next (125B/6B) |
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

La model card menciona también el Artificial Analysis Coding Agent Index v2.1 (media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0) con comparación frente a GLM-5.3-Flash (320B/18B), pero los valores numéricos de esa tabla no aparecen en la información disponible.

## Requisitos de hardware

- El modelo base requiere 1x H100 o 1x H200 en FP8 según la model card.
- Unsloth documenta 172 tokens por segundo en una RTX 5090 con Unsloth Desktop para NemoChonk 95B; la cuantización concreta usada no se especifica.
- Repositorio GGUF de 283,4 GB en total; el tamaño en VRAM depende de la cuantización elegida, y las cifras por variante no están disponibles en la información proporcionada.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (documentados por el autor); vLLM, Ollama y TGI no se mencionan en la información disponible.
- Las guías de RAM/VRAM por cuantización están en la documentación de Unsloth enlazada en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Intelligence Index (v5.0.2) | Licencia |
|---|---|---|---|---|
| NemoChonk 95B A7B | 95,2B / 6,7B | 1M tokens | 35,7 | Mistral 5 Ecosystem Open-Weight |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible |
| Qwen4 35B A3B | 35B / 3B | no disponible | 24,7 | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible |

Las cifras de parámetros son las reportadas por cada fabricante; la model card aclara que en Qwen4 35B A3B se excluyen 20B de embedding n-gram y 2B de cabeza MTP, y en Qwen3.8-Flash-Next, 51B de embedding n-gram y 4B de cabeza MTP.

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo no está pensado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- AA-Omniscience v1.1 Accuracy de 19,7: el conocimiento fáctico cerrado es bajo en comparación con Inkling 2 Small (33,8), aunque su tasa de no alucinación es alta (82,4).
- GDP.pdf (23,6) queda ligeramente por debajo de Inkling 2 Small (25,2) en tareas de documentos tipo PDF.
- Licencia no estándar (mistral-5-ecosystem-open-weight-license): es necesario revisar LICENSE.md antes de uso comercial en producción.
- La cuantización GGUF introduce pérdida de precisión respecto al base MXFP4; no hay datos publicados de degradación por variante en la información disponible.
- El contexto efectivo en GGUF suele verse limitado por la memoria disponible en inferencia local; no se aportan cifras concretas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria visible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/emee-ai/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/mistral-5-nemochonk
- Documentación de GGUFs dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Comunidad de Unsloth en Discord: https://discord.gg/unsloth

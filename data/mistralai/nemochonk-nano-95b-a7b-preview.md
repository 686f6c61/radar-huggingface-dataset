# mistralai/NemoChonk-Nano-95B-A7B-Preview

## Resumen

Mistral 5 Nano Preview (NemoChonk-Nano-95B-A7B-Preview) es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. Combina 95,2B parametros totales con solo 6,7B parametros activos por token, lo que permite servir el modelo en una unica GPU H100 o H200 manteniendo un coste de inferencia bajo en cargas de produccion de alto volumen.

El modelo acepta entrada de texto e imagen y genera texto, con una ventana de contexto de 1M tokens y soporte para aproximadamente 50 idiomas. Incorpora un mecanismo de "esfuerzo de razonamiento" configurable por peticion (low, high, max), lo que permite ajustar latencia frente a precision. Es el primer modelo preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition.

Su relevancia actual radica en que ofrece capacidades de nivel frontera con una huella de hardware reducida, compitiendo en el Indice de Inteligencia de Artificial Analysis (v5.0.2) con modelos mucho mayores: obtiene 35,6 frente a los 30,7 de Inkling 2 Small (594B totales, 17B activos) o los 28,2 de Qwen3.8-Flash-Next (125B totales, 6B activos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precision de referencia); FP8 para despliegue en H100/H200 |
| Idiomas soportados | ~50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | no disponible |
| Tokenizer | n4-v6, vocabulario de ~262k tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Tamano del repositorio | 63,3 GB |

## Arquitectura y entrenamiento

La model card confirma que se trata de un modelo de mezcla de expertos con 95,2B parametros totales y 6,7B activos, entrenado en precision MXFP4 y disenado para caber en una sola GPU H100 o H200 en FP8. No se especifican en la informacion disponible detalles sobre el numero de capas, el numero de expertos, la estrategia de enrutamiento ni si emplea atencion lineal u otras innovaciones de atencion. Tampoco se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El dato mas relevante del entrenamiento es que Mistral 5 Nano Preview es el primer modelo preentrenado de forma conjunta con NVIDIA a traves de la Nemotron Coalition. La model card no proporciona informacion adicional sobre el proceso de preentrenamiento, el postentrenamiento ni la alineacion.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max) por peticion.
- Capacidad multimodal de vision: acepta imagenes junto con texto y genera texto (pipeline image-text-to-text).
- Procesamiento de documentos largos y sesiones agenticas extendidas gracias a la ventana de 1M tokens.
- Razonamiento matematico y cientifico: la model card reporta resultados en CritPt v2 Hard y Terminal-Bench-Science.
- Generacion de codigo y tareas de agente de codigo (Terminal-Bench, SWE-Atlas-QnA, FrontierCode).
- Seguridad defensiva: evaluaciones de deteccion y parcheo de vulnerabilidades (CWE-Bench, DeepsecBench, CyberGym).
- Multilingue: aproximadamente 50 idiomas, incluyendo lenguas de la India (hi, bn, ta, te, kn, ml, mr, gu, ur, or) y europeas.
- La model card menciona el uso de etiquetas think para el modo de razonamiento, aunque no detalla el formato exacto de invocacion.
- No se menciona explicitamente soporte de tool calling o function calling en la informacion disponible, aunque la model card recomienda definir herramientas en flujos agenticos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (1M tokens) y mantener el historial completo de interacciones sin truncamiento, con esfuerzo de razonamiento "low" para respuestas rapidas.
- Copilotos de codigo en produccion: con 6,7B parametros activos, el coste por token es bajo; puede integrarse en editores y pipelines de CI/CD para generacion y revision de codigo, con esfuerzo "high" o "max" en tareas complejas.
- Agentes de codigo autonomos: los resultados en Terminal-Bench 4.1 (32,8) y AutomationBench-AA (70,2) lo hacen adecuado para agentes que ejecutan tareas multi-paso en terminales y entornos automatizados.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada, con entrada de imagenes para documentos escaneados.
- Traduccion multilingue: con ~50 idiomas soportados, puede usarse en plataformas de traduccion automatica y localizacion de contenido, incluyendo idiomas menos habituales como ne, ga, mt o or.
- Revision de seguridad defensiva: las evaluaciones de la Cyber Index (deteccion y parcheo de vulnerabilidades desde codigo fuente) lo posicionan para herramientas de analisis estatico asistido y triaje de hallazgos de escaneres.
- Investigacion y fine-tuning local: al caber en una sola GPU H100/H200, es viable para investigadores que necesitan un modelo de nivel frontera ejecutable y ajustable en su propia infraestructura.
- Resumen y sintesis de documentacion tecnica: con esfuerzo "max" para documentos complejos y "low" para resumenes rapidos de alto volumen.

## Benchmarks y rendimiento

### Artificial Analysis Intelligence Index v5.0.2

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B total / 6,7B activos | Inkling 2 Small 594B total / 17B activos | Qwen4 35B A3B (xhigh) 35B total / 3B activos | Qwen3.8-Flash-Next 125B total / 6B activos |
|---|---|---|---|---|
| Intelligence Index total | **35,6** | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | **54,6** | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | **70,2** | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | **25,2** | 15,6 | 15,6 |
| FrontierCode 2.0-AA | **28,2** | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | **32,8** | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | **18,1** | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | **40,0** | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | **33,8** | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | **82,4** | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | **28,7** | 11,1 | 16,3 |

### Artificial Analysis Coding Agent Index v2.1

Media equiponderada de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0, ejecutados en un harness de agente de codigo.

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B / 6,7B (Mistral Vibe) | GLM-5.3-Flash (Max) 320B / 18B (Mistral Vibe) |
|---|---|---|
| Coding Agent Index total | 31,1 | **36,8** |
| Terminal-Bench 4.1 | 25,8 | **34,3** |
| SWE-Atlas-QnA-AA | 48,4 | **57,3** |
| FrontierCode 2.0 | **19,2** | 18,8 |

Artificial Analysis no ha publicado puntuaciones de Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next. La comparacion con GLM-5.3-Flash se hace con un modelo considerablemente mayor (320B totales, 18B activos frente a 95,2B totales y 6,7B activos).

### Artificial Analysis Cyber Index v1 (preliminar)

Media equiponderada de tres evaluaciones de seguridad defensiva desde codigo fuente: CWE-Bench-AA (deteccion y parcheo de debilidades), DeepsecBench-AA (triaje de hallazgos de escaneres, F2) y CyberGym-E2E-AA (deteccion, reproduccion y parcheo de bugs de memoria). La informacion disponible de esta tabla esta incompleta: solo se muestra la cabecera con Mistral 5 Nano Preview, GLM-5.3-Flash (Max) e Inkling (truncado), sin valores numericos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card indica que requiere 1x H100 o 1x H200 en FP8. El repositorio ocupa 63,3 GB.
- GPU recomendadas: 1x NVIDIA H100 o 1x NVIDIA H200 (FP8). La model card afirma que "runs on one H100 or H200".
- GPU de consumo: la informacion disponible no menciona compatibilidad con GPUs de consumo (RTX 4090, etc.). Con 95,2B parametros totales y pesos en MXFP4/FP8, no es esperable que quepa en GPUs de consumo sin cuantizacion adicional no documentada.
- Opciones de despliegue: la etiqueta del repositorio incluye vLLM, lo que indica soporte previsto para ese servidor de inferencia. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras concretas. La model card destaca que los 6,7B parametros activos mantienen bajo el coste de inferencia en alto volumen y que el esfuerzo de razonamiento permite intercambiar tiempo de respuesta por precision por peticion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview | 95,2B / 6,7B | 1M tokens | 35,6 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (preview) |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B (excluye 20B embedding n-gram y 2B cabeza MTP) | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B (excluye 51B embedding n-gram y 4B cabeza MTP) | no disponible | 28,2 | no disponible | no disponible |
| GLM-5.3-Flash (Max) | 320B / 18B | no disponible | no disponible en Intelligence Index | no disponible | no disponible |

Mistral 5 Nano lidera el Intelligence Index de Artificial Analysis entre los modelos comparados pese a tener menos parametros totales que Inkling 2 Small y Qwen3.8-Flash-Next. En Coding Agent Index, GLM-5.3-Flash lo supera (36,8 frente a 31,1) con mas del triple de parametros totales y casi el triple de activos. En AA-Omniscience v1.1 Accuracy, Inkling 2 Small obtiene 33,8 frente a 19,7 de Nano, aunque Nano lidera en Non-hallucination (82,4 frente a 73,3). El contexto de los modelos comparables no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Es una version "Preview": la model card no garantiza estabilidad de API ni continuidad de pesos para produccion.
- Riesgo de alucinacion: aunque obtiene 82,4 en AA-Omniscience Non-hallucination, su precision factual en ese mismo benchmark es baja (19,7), por debajo de Inkling 2 Small (33,8) y Qwen3.8-Flash-Next (23,5).
- La model card declara explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Licencia: Mistral 5 Ecosystem Open-Weight License (license: other). Las condiciones exactas de uso comercial no se detallan en la informacion disponible; hay que consultar LICENSE.md en el repositorio.
- El rendimiento reportado corresponde al modo de esfuerzo "Max"; con "Low" o "High" los resultados pueden diferir.
- No se documentan sesgos conocidos, limitaciones por idioma dentro de los ~50 soportados, ni el formato exacto de invocacion del modo de razonamiento.
- Los resultados de la Cyber Index son preliminares y la tabla disponible esta incompleta.
- El requisito de una H100 o H200 limita el despliegue a infraestructura de datacenter; no hay indicacion de soporte en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Licencia: LICENSE.md en el repositorio de Hugging Face
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo o demos adicionales.

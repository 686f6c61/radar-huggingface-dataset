# mistralai/NemoChonk-Nano-95B-A7B-Preview

## Resumen

Mistral 5 Nano Preview (NemoChonk-Nano-95B-A7B-Preview) es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. Cuenta con 95,2B parametros totales y solo 6,7B parametros activos por token, lo que permite desplegarlo en una unica GPU H100 o H200 manteniendo un rendimiento de nivel frontier. Acepta texto e imagen como entrada y genera texto, con una ventana de contexto de 1 millon de tokens.

El modelo esta disenado para cargas de trabajo de alto volumen en produccion (chat, copilots, generacion de codigo, resumen, traduccion en unos 50 idiomas y flujos agenticos de sesiones largas), asi como para investigadores que necesitan ejecutar y ajustar un modelo frontier en local. Incluye un mecanismo de esfuerzo de razonamiento ajustable por peticion (low, high, max) que permite intercambiar latencia por precision. Es la primera colaboracion de preentrenamiento conjunto entre Mistral AI y NVIDIA en el marco de la Nemotron Coalition.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer; detalles finos no disponibles |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precision de referencia); otras cuantizaciones no disponibles |
| Idiomas soportados | ~50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | No disponible (repo de 63,3 GB; compatible con vLLM) |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Hardware minimo | 1x H100 o 1x H200 (FP8) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |

## Arquitectura y entrenamiento

La model card confirma que se trata de una arquitectura mixture-of-experts con 95,2B parametros totales y 6,7B activos, entrenada conjuntamente con NVIDIA a traves de la Nemotron Coalition. No se detallan en la informacion disponible datos como el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el tipo exacto de atencion ni innovaciones como decodificacion especulativa o atencion lineal.

El modelo emplea un tokenizer propio (n4-v6) con un vocabulario de aproximadamente 262k tokens, orientado a cubrir los ~50 idiomas soportados. La precision de referencia es MXFP4 y se menciona compatibilidad con FP8 en despliegue sobre H100/H200. La model card tambien indica que el modelo permite ajustar el esfuerzo de razonamiento por peticion, con tres niveles (low, high, max), lo que sugiere entrenamiento con modos de razonamiento diferenciados, aunque los detalles tecnicos no se han publicado en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo ajustable (low, high, max).
- Capacidad multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extensas.
- Generacion de codigo y tareas de ingenieria de software (evaluado en benchmarks de coding agents).
- Soporte multilingue en aproximadamente 50 idiomas, incluidos espanol, catalan (ca), euskera (eu) y gallego (gl) entre las lenguas disponibles.
- Flujos agenticos y razonamiento multi-paso: la model card recomienda descomponer tareas en pasos explicitos y definir las herramientas que el modelo puede invocar.
- Capacidades de ciberseguridad defensiva evaluadas en el Cyber Index (busqueda y parcheo de vulnerabilidades, triaje de hallazgos).
- No se menciona soporte explicito de tool calling/function calling, audio ni etiquetas think en la informacion disponible; el ajuste de esfuerzo de razonamiento es la funcion relacionada con razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (1M tokens) y en ~50 idiomas, lo que permite mantener historial completo de cliente y documentacion asociada sin truncar.
- Generacion de codigo en produccion: con 6,7B parametros activos y despliegue en una sola GPU, es adecuado para alto volumen de peticiones en pipelines de CI/CD, revision de codigo y agentes de programacion (evaluado en Terminal-Bench 4.1 y FrontierCode 2.0).
- Resumen y analisis de documentos largos: la ventana de 1M tokens permite procesar informes extensos, expedientes o libros completos en una sola pasada sin tecnicas de chunking agresivas.
- Traduccion multilingue: cobertura de ~50 idiomas con tokenizer de 262k entradas, util para traduccion de contenido, localizacion y atencion multilingue en produccion.
- Copilots con entrada de imagen: al aceptar imagen y texto, puede integrarse en asistentes que interpretan capturas de pantalla, diagramas o documentos escaneados junto con instrucciones textuales.
- Flujos agenticos de sesiones largas: el contexto de 1M tokens y los niveles de esfuerzo de razonamiento permiten agentes que ejecutan tareas multi-paso con historial extenso de herramientas y observaciones.
- Investigacion y fine-tuning local: al caber en una H100/H200 con pesos MXFP4, investigadores pueden ejecutar y ajustar el modelo en infraestructura propia sin cluster multi-GPU.
- Ciberseguridad defensiva: evaluado en tareas de localizacion y parcheo de vulnerabilidades (CWE-Bench-AA, CyberGym-E2E-AA), puede apoyar revisiones de seguridad de codigo fuente.

## Benchmarks y rendimiento

Resultados publicados en la model card (Artificial Analysis Intelligence Index v5.0.2):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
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

Resultados del Coding Agent Index v2.1 (media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B (Mistral Vibe) | GLM-5.3-Flash (Max) 320B/18B (Mistral Vibe) |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Artificial Analysis no habia publicado puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next en el momento de la informacion disponible. La model card indica que la seccion del Cyber Index v1 es preliminar; los resultados concretos de esa tabla no aparecen completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo esta pensado para ejecutarse en una unica GPU H100 o H200 con precision FP8; con pesos MXFP4 el repo ocupa 63,3 GB, por lo que una GPU de 80 GB es suficiente. No se publican cifras de VRAM para otras cuantizaciones.
- GPU recomendadas: 1x H100 o 1x H200 (FP8) segun la model card.
- Uso en GPU consumer: no disponible; el modelo (95,2B totales, 63,3 GB en MXFP4) no cabe en GPUs consumer de 24 GB como la RTX 4090 sin cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM (etiqueta oficial `vLLM` en el repo). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card destaca que los 6,7B parametros activos mantienen bajo el coste de inferencia a alto volumen, y que el nivel de esfuerzo de razonamiento (low/high/max) permite ajustar latencia por peticion.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview | 95,2B / 6,7B | 1M tokens | 35,7 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (preview) |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B (excluye 20B embedding n-gram y 2B cabeza MTP) | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B (excluye 51B embedding n-gram y 4B cabeza MTP) | no disponible | 28,2 | no disponible | no disponible |
| GLM-5.3-Flash | 320B / 18B | no disponible | no disponible (Coding Agent Index 36,8) | no disponible | no disponible |

Mistral 5 Nano Preview destaca por obtener el mayor Intelligence Index total (35,7) con el menor numero de parametros activos (6,7B) frente a alternativas mucho mas grandes, y por su ventana de 1M tokens. En el Coding Agent Index queda por detras de GLM-5.3-Flash (31,1 frente a 36,8), aunque gana en FrontierCode 2.0 (19,2 frente a 18,8).

## Limitaciones y advertencias

- La model card declara explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: en AA-Omniscience v1.1 obtiene 19,7 de precision (frente a 33,8 de Inkling 2 Small), aunque su tasa de no alucinacion es alta (82,4). La precision en conocimiento factual es relativamente baja.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con condiciones especificas que deben revisarse en `LICENSE.md` antes de uso comercial; no es una licencia permisiva estandar como Apache 2.0.
- Es una version Preview: el comportamiento y los pesos pueden cambiar en versiones posteriores; conviene validar en produccion antes de adoptarlo.
- No se detallan sesgos conocidos ni limitaciones por idioma en la informacion disponible; el soporte de ~50 idiomas no implica calidad uniforme en todos ellos.
- El despliegue de referencia requiere hardware de datacenter (H100/H200); no hay informacion sobre cuantizaciones para GPU consumer.
- En tareas de coding agents queda por detras de modelos mas grandes como GLM-5.3-Flash, por lo que no es la mejor opcion para cargas agenticas de codigo de maxima exigencia.
- Los resultados del Cyber Index v1 son preliminares segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md en el repo): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai

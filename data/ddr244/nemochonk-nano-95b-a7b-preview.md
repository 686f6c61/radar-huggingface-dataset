# ddr244/NemoChonk-Nano-95B-A7B-Preview

## Resumen
NemoChonk-Nano-95B-A7B-Preview es una publicación de terceros (usuario ddr244 en Hugging Face) que redistribuye Mistral 5 Nano Preview, un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. Con 95,2B parámetros totales y 6,7B activos, está diseñado para ofrecer capacidades de frontera con un coste de inferencia bajo y una huella de GPU reducida: un único H100 o H200 en FP8.

El modelo acepta texto e imagen como entrada y genera texto, con una ventana de contexto de 1M tokens y un esfuerzo de razonamiento configurable por petición (low, high, max). Su relevancia actual radica en combinar razonamiento de frontera, multimodalidad y contexto ultralargo en un paquete MoE que cabe en una sola GPU, lo que lo hace apto para cargas de producción de alto volumen y para investigación local con ajuste fino.

La ficha se basa únicamente en la información pública disponible del repositorio y de la model card; no se dispone de detalles sobre datos de entrenamiento ni de pesos en cuantizaciones alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer multimodal (texto e imagen) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precisión declarada); no se detallan otras cuantizaciones |
| Idiomas soportados | Aproximadamente 50 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta `license: other`) |
| Formato de pesos | No disponible (el repositorio ocupa 63,3 GB; no se especifica el formato) |

## Arquitectura y entrenamiento
La arquitectura es un mixture-of-experts multimodal con 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste de inferencia en cargas de alto volumen. Acepta entradas de texto e imagen y produce texto, con un tokenizador denominado n4-v6 de vocabulario aproximado de 262k tokens. El modelo incorpora un mecanismo de esfuerzo de razonamiento configurable por petición (low, high, max; por defecto high) que permite intercambiar latencia por precisión.

Según la model card, es el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones internas de atención o decodificación.

## Capacidades
- Generación de texto y razonamiento con esfuerzo configurable (low, high, max).
- Comprensión de imágenes como entrada (pipeline image-text-to-text).
- Generación de código y tareas de agente de codificación (evaluado en Terminal-Bench, FrontierCode y SWE-Atlas-QnA-AA).
- Razonamiento multi-paso y flujos agénticos con descomposición explícita de tareas y definición de herramientas.
- Capacidades multilingües en aproximadamente 50 idiomas.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Recomendaciones de muestreo: temperature=1.0, top_p=1.0, min_p=0.005.
- No se menciona soporte explícito de tool calling/function calling en la información disponible, aunque la model card sugiere definir herramientas en flujos agénticos.

## Casos de uso
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana de 1M tokens, con esfuerzo de razonamiento low para respuestas rápidas en consultas simples.
- Generación de código en producción: integración en pipelines de CI/CD y tareas de agente de codificación, apoyándose en los resultados de Terminal-Bench y FrontierCode.
- Resumen y análisis de documentos extensos: procesamiento de informes o contratos de cientos de miles de tokens sin truncado, con esfuerzo high o max según la complejidad.
- Traducción multilingüe: cobertura de aproximadamente 50 idiomas, adecuada para flujos de localización de contenido.
- Copilotos multimodales: entrada de imagen y texto para asistencia sobre capturas, diagramas o documentación visual.
- Investigación y ajuste fino local: al caber en una sola H100/H200, permite experimentación y fine-tuning en entornos con recursos limitados.
- Evaluación de seguridad defensiva: la model card reporta resultados en el Cyber Index (CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA), orientado a encontrar y parchear vulnerabilidades.

## Benchmarks y rendimiento

Artificial Analysis Intelligence Index v5.0.2 (Mistral 5 Nano Preview en modo Max):

| Benchmark | Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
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

Artificial Analysis Coding Agent Index v2.1:

| Benchmark | Nano Preview (Max) Mistral Vibe | GLM-5.3-Flash (Max) 320B/18B Mistral Vibe |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Nota: Artificial Analysis no ha publicado puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next. La model card menciona también un Cyber Index v1 preliminar sin tabla completa en la información disponible.

## Requisitos de hardware
- Hardware declarado: 1x H100 o 1x H200 en FP8.
- Precisión de referencia: MXFP4; el repositorio ocupa 63,3 GB.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); por el tamaño del repositorio y el hardware recomendado, no es esperable en consumer GPU sin cuantización adicional no documentada.
- Opciones de despliegue: el tag del repositorio incluye vLLM; no se detallan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral 5 Nano Preview (NemoChonk) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (repositorio de terceros) |
| Inkling 2 Small | 594B / 17B | No disponible | No disponible | No disponible |
| Qwen4 35B A3B | 35B / 3B | No disponible | No disponible | No disponible |
| Qwen3.8-Flash-Next | 125B / 6B | No disponible | No disponible | No disponible |
| GLM-5.3-Flash | 320B / 18B | No disponible | No disponible | No disponible |

Según los datos de Artificial Analysis, Nano Preview supera a los tres modelos Qwen/Inkling comparados en Intelligence Index total (35,6 frente a 30,7, 24,7 y 28,2), pero queda por detrás de GLM-5.3-Flash en Coding Agent Index (31,1 frente a 36,8) y de Inkling 2 Small en HLE-Diamond y AA-Omniscience Accuracy.

## Limitaciones y advertencias
- La model card declara que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: la puntuación de no alucinación en AA-Omniscience v1.1 es 82,4, pero la precisión en ese mismo benchmark es baja (19,7).
- Sesgos conocidos: no se documentan en la información disponible.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; deben revisarse los términos de `LICENSE.md` antes de uso comercial.
- El repositorio es una redistribución de terceros (ddr244) con 0 descargas y 0 likes; conviene verificar la integridad y procedencia de los pesos frente al repositorio oficial de Mistral.
- No se detallan limitaciones específicas de contexto o idioma más allá de los aproximadamente 50 idiomas listados.
- El formato de pesos no está especificado, lo que puede complicar el despliegue directo en algunos frameworks.

## Enlaces
- Hugging Face: https://huggingface.co/ddr244/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oficial de Mistral en Hugging Face (referenciado en la model card): https://huggingface.co/mistralai
- Licencia: LICENSE.md dentro del repositorio del modelo
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.

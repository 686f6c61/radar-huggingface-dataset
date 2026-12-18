# giocom/NemoChonk-Nano-95B-A7B-Preview-basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-basalt es una cuantización en formato Basalt del modelo Mistral 5 Nano Preview, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. El modelo original cuenta con 95.2B parámetros totales y 6.7B parámetros activos por token, lo que permite servirlo en una única GPU H100 o H200 manteniendo un rendimiento de nivel frontier.

La versión publicada por el usuario giocom en Hugging Face es una conversión al formato Basalt (librería `basalt`) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, con un tamaño de repositorio de 59.2 GB. El modelo soporta entrada multimodal (texto e imagen), una ventana de contexto de 1M tokens y un mecanismo de esfuerzo de razonamiento configurable (low, high, max).

Su relevancia radica en combinar capacidades de nivel frontier con un coste de inferencia reducido gracias a los 6.7B parámetros activos, además de una ventana de contexto de 1M tokens orientada a flujos agénticos y documentos extensos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parámetros totales | 95.2B |
| Parámetros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | MXFP4 (precisión del modelo base); formato Basalt en esta versión |
| Idiomas soportados | Aproximadamente 50 idiomas (según la model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Basalt (librería `basalt`); el modelo base se distribuye en MXFP4 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura mixture-of-experts con 95.2B parámetros totales y 6.7B activos por token, lo que reduce el coste computacional por inferencia. Utiliza el tokenizador `n4-v6` con un vocabulario de aproximadamente 262k tokens. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition, siendo el primer modelo de esta colaboración.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta un mecanismo de esfuerzo de razonamiento configurable por petición (low, high, max, con high por defecto) que permite ajustar el tiempo de respuesta frente a la precisión. Esta versión concreta es una cuantización en formato Basalt del modelo base, realizada por el usuario giocom.

## Capacidades

- Generación de texto con razonamiento configurable en tres niveles (low, high, max).
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Soporte multilingüe en aproximadamente 50 idiomas.
- Capacidades de código y tareas de ingeniería (evaluadas en FrontierCode, Terminal-Bench y SWE-Atlas-QnA).
- Capacidades de razonamiento científico y matemático (CritPt, HLE-Diamond, Terminal-Bench-Science).
- Flujos agénticos y multi-paso (AutomationBench-AA, Terminal-Bench).
- Capacidades de seguridad defensiva (Cyber Index: CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA).
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible, aunque la model card menciona definir herramientas para flujos agénticos.

## Casos de uso

- Atención al cliente y copilotos conversacionales: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo coste de inferencia bajo por los 6.7B parámetros activos, adecuado para alto volumen.
- Generación de código en producción: los resultados en FrontierCode 2.0 (28.2) y Terminal-Bench 4.1 (32.8) lo hacen apto para tareas de agente de código; se integraría en harnesses de coding-agent para resolución de issues y parcheo.
- Procesamiento de documentos extensos: con 1M tokens de contexto y entrada de imagen, puede resumir, extraer información y responder preguntas sobre contratos, informes o documentación técnica de cientos de páginas.
- Traducción multilingüe: cubre aproximadamente 50 idiomas, útil para pipelines de localización y traducción automática en producción.
- Automatización de flujos agénticos: su puntuación en AutomationBench-AA (70.2) lo hace adecuado para orquestar tareas multi-paso con descomposición explícita y herramientas definidas.
- Seguridad defensiva y análisis de código: el Cyber Index evalúa tareas de detección y parcheo de vulnerabilidades (CWE-Bench-AA, CyberGym-E2E-AA), aplicable a revisión de código y triaje de hallazgos de escáneres.
- Investigación y fine-tuning local: al caber en una sola H100/H200, permite a investigadores ejecutar y ajustar un modelo de nivel frontier en infraestructura propia.
- Razonamiento científico y matemático: con esfuerzo max, adecuado para tareas complejas de varios pasos.

## Benchmarks y rendimiento

Resultados del Artificial Analysis Intelligence Index v5.0.2 (modelo base Mistral 5 Nano Preview en modo Max):

| Benchmark | Mistral 5 Nano Preview (Max) 95.2B/6.7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
|---|---|---|---|---|
| Intelligence Index total | 35.7 | 30.7 | 24.7 | 28.2 |
| AA-Briefcase v1.1 | 54.6 | 51.4 | 49.4 | 53.2 |
| AutomationBench-AA | 70.2 | 45.6 | 57.9 | 55.9 |
| GDP.pdf | 23.6 | 25.2 | 15.6 | 15.6 |
| FrontierCode 2.0-AA | 28.2 | 25.4 | 16.1 | 27.1 |
| Terminal-Bench 4.1 | 32.8 | 13.6 | 21.2 | 24.2 |
| Terminal-Bench-Science 0.1 | 18.1 | 5.7 | 5.2 | 7.1 |
| CritPt v2 Hard | 40.0 | 35.0 | 13.5 | 24.5 |
| AA-Omniscience v1.1 Accuracy | 19.7 | 33.8 | 18.9 | 23.5 |
| AA-Omniscience v1.1 Non-hallucination | 82.4 | 73.3 | 79.6 | 53.2 |
| HLE-Diamond | 24.6 | 28.7 | 11.1 | 16.3 |

Artificial Analysis Coding Agent Index v2.1:

| Benchmark | Mistral 5 Nano Preview (Max) 95.2B/6.7B | GLM-5.3-Flash (Max) 320B/18B |
|---|---|---|
| Coding Agent Index total | 31.1 | 36.8 |
| Terminal-Bench 4.1 | 25.8 | 34.3 |
| SWE-Atlas-QnA-AA | 48.4 | 57.3 |
| FrontierCode 2.0 | 19.2 | 18.8 |

El Cyber Index v1 se describe como preliminar en la model card, pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- Hardware recomendado por el fabricante: 1x H100 o 1x H200 en FP8 para el modelo base.
- El modelo base se distribuye en precisión MXFP4, lo que reduce el footprint de memoria.
- Esta versión Basalt ocupa 59.2 GB en el repositorio de Hugging Face.
- Opciones de despliegue: librería Basalt (formato nativo de esta versión). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview | 95.2B / 6.7B | 1M | 35.7 | Mistral 5 Ecosystem Open-Weight | Pesos abiertos |
| Inkling 2 Small | 594B / 17B | No disponible | 30.7 | No disponible | No disponible |
| Qwen4 35B A3B | 35B / 3B | No disponible | 24.7 | No disponible | No disponible |
| Qwen3.8-Flash-Next | 125B / 6B | No disponible | 28.2 | No disponible | No disponible |
| GLM-5.3-Flash | 320B / 18B | No disponible | No disponible (Coding Agent Index 36.8) | No disponible | No disponible |

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: la puntuación en AA-Omniscience Non-hallucination es 82.4, pero la precisión en AA-Omniscience es baja (19.7), lo que sugiere que el modelo puede ser conservador pero con conocimiento factual limitado en ese benchmark.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo "other"; deben revisarse sus términos antes de uso comercial.
- Esta versión concreta es una cuantización en formato Basalt realizada por un tercero (giocom), no por Mistral AI; puede haber diferencias de rendimiento respecto al modelo base.
- No se documentan sesgos conocidos específicos en la información disponible.
- Los idiomas soportados (aproximadamente 50) se indican en la model card del modelo base, pero no se detalla la lista ni el nivel de calidad por idioma.
- El Cyber Index se describe como preliminar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giocom/NemoChonk-Nano-95B-A7B-Preview-basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Organización Mistral en Hugging Face: https://huggingface.co/mistralai

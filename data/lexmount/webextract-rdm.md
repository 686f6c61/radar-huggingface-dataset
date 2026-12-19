# Lexmount/WebExtract-RDM

## Resumen

WebExtract-RDM es un checkpoint de pesos abiertos desarrollado por Lexmount, obtenido mediante ajuste fino y fusión lineal (`0.55 / 0.45`) de dos sistemas sobre el modelo base Apache-2.0 Qwen/Qwen4-35B-A3B. Está especializado en extracción estructurada de información web con esquemas JSON estrictos, y su rasgo diferencial es un diseño de "doble sistema": un modo System-1 que resuelve la selección de nodos del DOM mediante decisiones recursivas de un solo token (sin generación libre) y un modo System-2 centrado en generación JSON guiada sobre los bloques ya seleccionados.

El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa con 56.823.261.843 parámetros totales y aproximadamente 2,97B parámetros activos por token, según la model card. Un único checkpoint estático en BF16 sirve simultáneamente para el endpoint `/v1/decide` (System-1, decodificación bayesiana de conjuntos GFM en `O(m²)`) y `/v1/chat/completions` (System-2, generación JSON guiada con enrutado calibrado mediante una cabeza `p_span` con umbral τ = 0,15).

Su relevancia actual radica en que aborda un problema práctico de producción: la extracción de campos desde páginas web con esquemas anidados, donde los LLM genéricos fallan entre el 37,3% y el 53,3% de los esquemas JSON. El modelo está publicado con licencia Apache 2.0, soporte para vLLM y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, derivada de Qwen/Qwen4-35B-A3B (transformer) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~2,97B por token (según model card) |
| Longitud de contexto | No disponible (la model card menciona poda en páginas de más de 38k caracteres) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | en, zh, de, ru, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 113,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE disperso de 35B parámetros totales con ~2,97B activos por token. Sobre esa base, Lexmount aplica un ajuste fino supervisado (SFT) y una fusión lineal de pesos con proporción `0.55 / 0.45` entre dos sistemas, dando lugar a un checkpoint único que expone dos modos de inferencia. La model card documenta la procedencia de los datos de SFT y afirma "zero leakage" en el conjunto de entrenamiento, con auditoría publicada en el repositorio de GitHub.

Las innovaciones técnicas destacables son: (1) System-1, que realiza selección recursiva de nodos del DOM con decisiones de un solo token y decodificación exacta de conjuntos bayesianos GFM en `O(m²)`, sin tokens de generación libre; (2) System-2, que aplica generación JSON guiada (Guided-JSON) sobre los bloques preseleccionados por System-1, con poda automática en páginas de más de 38k caracteres; y (3) un enrutador calibrado mediante una cabeza `p_span` con umbral τ = 0,15 que decide dinámicamente cuándo invocar System-2 para síntesis de sub-tramos planos. La selección recursiva reduce los tokens de inferencia de SFT un 47,1% frente a la selección de un solo paso.

## Capacidades

- Extracción estructurada de información web con esquemas JSON estrictos (json-schema).
- Selección recursiva de nodos del DOM mediante decisiones de un solo token (System-1, sin generación libre).
- Generación JSON guiada sobre bloques preseleccionados (System-2) para esquemas anidados con `array_of_objects` y `$defs`.
- Enrutado calibrado entre System-1 y System-2 mediante la cabeza `p_span` (umbral τ = 0,15).
- Soporte de salida estructurada conforme a esquema con alta tasa de cumplimiento (hasta 99,00% en `human_eval` con Guided-JSON).
- Capacidades multilingües en inglés, chino, alemán, ruso, coreano y árabe.
- Integración con vLLM como librería de inferencia declarada.
- No se documenta soporte explícito de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Extracción de fichas de producto en comercio electrónico: el modelo puede recuperar precio, SKU y disponibilidad desde páginas de tiendas mediante System-1 puro (0 tokens de generación), con macro-F1 de 88,38% en el conjunto Zyte de tres campos. Es adecuado porque evita la generación libre y reduce coste y latencia.
- Scraping a escala con esquemas anidados: para esquemas con `array_of_objects` profundos, el enrutado directo a System-2 con Guided-JSON mantiene el cumplimiento de esquema donde los LLM externos fallan entre el 37,3% y el 53,3% de los casos.
- Monitorización de precios y disponibilidad: el modo System-1 con decodificación bayesiana de conjuntos ofrece decisiones calibradas y deterministas, adecuadas para pipelines programados que comparan valores entre ejecuciones.
- Extracción de noticias y contenidos editoriales multilingües: el soporte de seis idiomas permite procesar páginas en inglés, chino, alemán, ruso, coreano y árabe con el mismo checkpoint.
- Preguntas y respuestas sobre páginas web (WebSRC): el modelo obtiene 87,43 en WebSRC Dev, por lo que puede emplearse en tareas de QA extractivo sobre documentos HTML.
- Enriquecimiento de catálogos y bases de datos: la salida JSON conforme a esquema se puede insertar directamente en un pipeline ETL sin post-procesado heurístico, gracias al 99,00% de cumplimiento observado con Guided-JSON.
- Auditoría y trazabilidad de extracciones: el repositorio publica trazas verbatim (por ejemplo `examples/bd3f5662_trace.json`), lo que facilita depurar decisiones de selección en producción.

## Benchmarks y rendimiento

Resultados de System-1 puro (0 tokens de generación) frente a modelos base y backends de decisión, según la model card:

| Sistema / Backend | Zyte Price | Zyte SKU | Zyte Avail. | SWDE-8k | LiveWeb-IE | Exp. SWDE | NewsXLM | WebSRC Dev |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| Base Qwen4-35B-A3B (Direct) | 91,04 | 73,99 | 87,12 | 69,64 | 35,98 | 83,76 | 56,45 | 87,16 |
| DeepSeek-v4.1-flash (Direct) | 91,0 | 74,0 | 83,21 | 69,91 | 39,87 | 67,34 | 50,43 | 80,94 |
| GPT-6-Luna (Direct) | 90,30 | 66,18 | 79,38 | 71,77 | 52,12 | 80,70 | 61,89 | 89,19 |
| AutoTrust JEV-35B | 87,02 | 61,00 | 88,06 | 57,13 | 39,88 | 58,91 | 53,83 | 73,86 |
| Typesafe JEV | 88,64 | 65,41 | 88,24 | 63,58 | 38,12 | 74,10 | 56,59 | 84,14 |
| Wald-26B-A4B | 90,30 | 77,49 | 90,11 | 75,16 | 47,39 | 72,02 | 60,18 | 80,03 |
| AutoTrust JEV-27B | 91,32 | 69,63 | 92,81 | 76,88 | 47,62 | 66,81 | 61,28 | 80,00 |
| GPT-6-Luna Decisions | 89,73 | 70,15 | 87,12 | 78,18 | 47,92 | 58,81 | 64,20 | 83,81 |
| Perplexity PPLX-Decider | 92,48 | 74,63 | 92,31 | 83,60 | 52,10 | 76,82 | 67,90 | 80,25 |
| WebExtract-RDM | 90,98 | 78,83 | 95,34 | 85,15 | 52,98 | 87,14 | 70,18 | 87,43 |

Resultados de System-2 y enrutado calibrado en ScrapeGraphAI-100k (`human_eval`, n=100):

| Método / Política | Cumplimiento de esquema | Strict Value | Raw Value |
|:--|--:|--:|--:|
| DeepSeek-v4.1-flash (Direct) | 50,00% | 33,67% | 41,21% |
| GPT-6-Luna (Direct) | 62,00% | 38,77% | 46,79% |
| Base Qwen4-35B-A3B (Direct + Guided-JSON) | 99,00% | 43,37% | 43,37% |
| SFT Qwen4-35B-A3B (Direct + Guided-JSON) | 98,00% | 43,10% | 43,10% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 56,8B parámetros totales en BF16, el checkpoint completo ocupa aproximadamente 113,7 GB, por lo que la carga en BF16 requiere al menos dos GPU de 80 GB o cuantización.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del checkpoint, el despliegue en BF16 encaja en configuraciones multi-GPU tipo A100/H100 de 80 GB; no se documenta compatibilidad con GPU de consumo.
- Opciones de despliegue: vLLM es la librería declarada (`library_name: vllm`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la selección recursiva reduce los tokens de inferencia de SFT un 47,1% frente a la selección de un solo paso, y que el enrutado `p_span` ahorra un 8,74% de tokens de System-2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (SWDE-8k) | Licencia | Disponibilidad |
|:--|:--|:--|--:|:--|:--|
| WebExtract-RDM | 56,8B totales / ~2,97B activos | No disponible | 85,15 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Wald-26B-A4B | 26B totales / 4B activos | No disponible | 75,16 | No disponible | Backend de decisión comparado en la model card |
| AutoTrust JEV-27B | 27B | No disponible | 76,88 | No disponible | Backend de decisión comparado en la model card |
| Perplexity PPLX-Decider | No disponible | No disponible | 83,60 | No disponible | Backend de decisión comparado en la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modo System-1 no genera texto libre, lo que reduce el riesgo en extracción plana; en System-2 la generación JSON guiada limita la deriva de formato, pero no se aportan métricas de fidelidad semántica más allá de Strict Value y Raw Value.
- Limitaciones de contexto: la model card menciona poda en páginas de más de 38k caracteres, pero no se especifica la longitud máxima de contexto del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.
- Caveats para producción: el checkpoint en BF16 ocupa 113,7 GB, lo que exige infraestructura multi-GPU; no se documentan cuantizaciones oficiales. El enrutado `p_span` con τ = 0,15 se calibró en `human_eval` y se congeló en un conjunto disjunto, por lo que su comportamiento fuera de esa distribución no está garantizado. La model card está truncada en la información proporcionada, por lo que faltan detalles de la sección de System-2 y de las limitaciones declaradas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lexmount/WebExtract-RDM
- Repositorio de código y benchmarks: https://github.com/lexmount/webextract-rdm
- Demo en Hugging Face Space: https://huggingface.co/spaces/Lexmount/WebExtract-RDM-Demo
- Documentación de procedencia de datos SFT: https://github.com/lexmount/webextract-rdm/blob/main/docs/SFT_DATA_PROVENANCE.md
- Traza de ejemplo: https://github.com/lexmount/webextract-rdm/blob/main/examples/bd3f5662_trace.json
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

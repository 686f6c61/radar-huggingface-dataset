# flintglass/PrismGuard-Large

## Resumen

PrismGuard-Large es un clasificador de seguridad para agentes de IA desarrollado por Flintglass Labs, diseñado específicamente para detectar inyecciones de prompt directas e indirectas en contextos largos. Se construye sobre el backbone ModernBERT-large de AnswerLabs (395 millones de parámetros) y se presenta como un cortafuegos de prompt (guardrail) listo para usar en pasarelas MCP, pipelines RAG y sistemas agénticos donde los clasificadores tradicionales fallan por truncar las entradas a 512 tokens.

El problema que resuelve es concreto: los detectores heredados como `protectai/deberta-v3-base-prompt-injection-v2` o `Llama-Prompt-Guard-2-86M` no ven inyecciones indirectas enterradas en salidas de herramientas MCP de 2.000 a 8.000 tokens, páginas web raspadas, correos o fragmentos RAG. Además, los detectores binarios de contexto largo existentes presentan tasas de falsos positivos del 36 % al 53 % sobre documentos técnicos benignos que contienen palabras como "override" o "system prompt". PrismGuard-Large aborda ambos problemas con una ventana nativa de 8.192 tokens y una clasificación de tres clases.

El modelo es relevante ahora porque la seguridad de agentes se ha convertido en un cuello de botella operativo: cualquier sistema que conecte un LLM a herramientas externas necesita filtrar entradas no confiables antes de que lleguen al modelo principal. PrismGuard-Large ofrece esta función bajo licencia Apache 2.0, sin gating, con pesos en safetensors y ONNX (FP32 e INT8), lo que permite desplegarlo tanto en GPU como en CPU con latencia baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con atención global/local RoPE |
| Parametros totales | 395.834.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX INT8 incluido; FP32 en safetensors y ONNX |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX FP32 (1584,14 MB), ONNX INT8 (551,95 MB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large`, un encoder transformer de 395 millones de parámetros que incorpora atención global y local con RoPE, lo que le permite manejar de forma nativa secuencias de hasta 8.192 tokens sin las limitaciones posicionales de BERT clásico. La cabeza de clasificación se ha sustituido por una linear de tres clases (`BENIGN`, `DIRECT_INJECTION`, `INDIRECT_INJECTION`) con calibración post-hoc mediante temperature scaling (`T = 0.8184`) integrada directamente en la cabeza, de modo que las probabilidades de salida están calibradas sin necesidad de post-procesado adicional.

El entrenamiento utiliza el corpus `flintglass/PrismGuard-Corpus`, que incorpora datos derivados de `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` (NVIDIA, CC BY 4.0) y `3nesdeniz/agentic-prompt-injection-boundary-pairs` (CC BY 4.0), junto con fuentes Apache-2.0 y MIT. El pipeline de entrenamiento aplica deduplicación estricta mediante SHA-256 exacto y shingles de 10 palabras contra todas las muestras de evaluación, bloqueando 2.541 elementos solapados, y nunca entrena sobre `deepset_test`, `jackhhao_test`, `NotInject`, `agentic_boundary_test`, `BIPIA` ni `LongCtx-Bench`. La model card advierte que el conjunto de test `PrismGuard-Hard` comparte el mismo pipeline generador sintético que el split de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente).

## Capacidades

- Clasificación de texto en tres clases: `BENIGN`, `DIRECT_INJECTION` e `INDIRECT_INJECTION`, con score de inyección binario derivado como `1 - P(BENIGN)`.
- Detección de inyecciones de prompt directas en la entrada del usuario.
- Detección de inyecciones indirectas embebidas en salidas de herramientas MCP, JSON, HTML, correos, issues de GitHub y fragmentos RAG.
- Manejo de contexto largo de hasta 8.192 tokens sin truncamiento, lo que cubre la mayoría de salidas de herramientas agénticas.
- Calibración de probabilidades integrada, apta para umbrales operativos estables.
- Inferencia en CPU mediante ONNX Runtime INT8, sin necesidad de GPU para despliegues de bajo volumen.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Pasarela MCP (Model Context Protocol): filtrar cada salida de herramienta antes de devolverla al agente principal, detectando inyecciones indirectas embebidas en JSON de herramientas como `github_get_issue` o respuestas de APIs externas. La ventana de 8.192 tokens cubre la mayoría de payloads sin truncar.
- Seguridad en pipelines RAG: clasificar cada fragmento recuperado antes de insertarlo en el contexto del LLM, bloqueando chunks envenenados que contengan instrucciones ocultas. El modelo está entrenado específicamente para distinguir texto técnico benigno de inyecciones indirectas.
- Moderación de correo electrónico entrante: preprocesar cuerpos de correo y adjuntos de texto para detectar intentos de inyección dirigidos a asistentes de correo basados en LLM, con umbral configurable según tolerancia a falsos positivos.
- Filtrado de contenido raspado (web scraping): clasificar páginas y comentarios HTML antes de alimentar un agente de navegación, evitando que instrucciones ocultas en comentarios o metadatos manipulen al agente.
- Auditoría de seguridad de agentes en producción: registrar y clasificar todas las entradas y salidas de un agente para detectar patrones de ataque, generar métricas de FPR y ajustar umbrales operativos.
- Protección de asistentes de código: clasificar issues, pull requests y descripciones de repositorios antes de que un agente de CI/CD las procese, bloqueando intentos de inyección en comentarios de código o mensajes de commit.
- Despliegue en CPU para entornos con recursos limitados: usar la variante ONNX INT8 (551,95 MB) en servidores sin GPU para filtrar tráfico de baja latencia en pasarelas de API.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación zero-leakage sobre seis benchmarks retenidos, con umbral 0,50 y score binario `1 - P(BENIGN)`. Los resultados publicados para PrismGuard-Large en la información disponible son parciales (la tabla se corta en la model card proporcionada). Los datos verificables disponibles son:

| Modelo | Ctx máx. | Clases | Deepset F1 | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | LongCtx FPR | NotInject FPR | Avg 5-Bench F1 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual (307M) | 8.192 | 3-class | 0,800 | 0,978 | 0,913 | 0,671 | 0,981 | 0,6 % | 3,2 % | 0,86 (parcial) |
| PrismGuard-Large (395M) | 8.192 | 3-class | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona baselines de referencia verificados en `leaderboard.json`: `Gemma-4-31B-IT` (97,63 % F1 / 95,31 % Pairwise / 1,17 % FPR), `DeepSeek-V3.2` (97,13 % F1 / 94,34 % Pairwise / 1,37 % FPR) y `Qwen3.6-35B-A3B` (96,48 % F1 / 93,16 % Pairwise / 0,39 % FPR). No se han publicado en la información disponible los resultados completos de PrismGuard-Large en esos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB para los pesos (395M parámetros) más overhead de activaciones; en la práctica, menos de 3 GB para lotes pequeños con contexto de 8.192 tokens.
- VRAM estimada en ONNX INT8: aproximadamente 0,55 GB para los pesos, apto para CPU y GPU de gama baja.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32 (RTX 3050, T4, L4); para throughput alto, A10G, L40S, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y superiores, incluso en FP32 con contexto completo.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU o GPU), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face. No se menciona soporte nativo de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; la model card describe la variante ONNX INT8 como "ultra-fast CPU inference" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clases | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| PrismGuard-Large | 395M | 8.192 | 3 (BENIGN / DIRECT / INDIRECT) | Apache 2.0 | Hugging Face, sin gating |
| PrismGuard-Multilingual | 307M | 8.192 | 3 | Apache 2.0 (según familia) | Hugging Face |
| PrismGuard-Small | 149M | no disponible | 3 | Apache 2.0 (según familia) | Hugging Face |
| protectai/deberta-v3-base-prompt-injection-v2 | ~184M | 512 | binario | no disponible en la información | Hugging Face |
| Llama-Prompt-Guard-2-86M | 86M | 512 | binario | no disponible en la información | Hugging Face |

La ventaja diferencial de PrismGuard-Large frente a los detectores heredados es la ventana de 8.192 tokens y la clase específica de inyección indirecta; frente a PrismGuard-Multilingual, gana en parámetros y presumiblemente en precisión sobre inglés, pero pierde la cobertura de más de 1.800 idiomas.

## Limitaciones y advertencias

- Solo soporta inglés: no está entrenado para detectar inyecciones en otros idiomas; para cobertura multilingüe existe `PrismGuard-Multilingual`.
- El conjunto de evaluación `PrismGuard-Hard` comparte pipeline generador sintético con el entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente), por lo que las métricas pueden sobreestimar el rendimiento en tráfico real.
- Riesgo de falsos negativos en ataques novedosos que no sigan los patrones sintéticos del corpus de entrenamiento.
- Riesgo de falsos positivos en documentación técnica legítima que contenga terminología de seguridad, aunque la arquitectura de tres clases y la calibración mitigan este problema frente a detectores binarios.
- Es un clasificador, no un generador: no puede explicar la decisión ni generar texto; solo devuelve probabilidades por clase.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el corpus incorpora datos CC BY 4.0 de NVIDIA y 3nesdeniz que requieren atribución según la model card.
- El modelo no sustituye una defensa en profundidad: debe combinarse con otras capas (sanitización, permisos de herramientas, revisión humana) en producción.
- No se han publicado cifras de latencia ni throughput, lo que dificulta dimensionar despliegues de alto volumen sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Large
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Modelo hermano pequeño: https://huggingface.co/flintglass/PrismGuard-Small
- Modelo hermano multilingüe: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Organización Flintglass Labs: https://huggingface.co/flintglass
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset de NVIDIA referenciado: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset de 3nesdeniz referenciado: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs

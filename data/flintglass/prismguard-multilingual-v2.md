# flintglass/PrismGuard-Multilingual-v2

## Resumen

PrismGuard-Multilingual-v2 es un clasificador de texto especializado en la detección de inyección de prompts (directa e indirecta) para entornos de agentes, pipelines RAG y servidores MCP. Lo desarrolla el proyecto independiente flintglass y se construye sobre el backbone `jhu-clsp/mmBERT-base`, un encoder de 307 millones de parámetros con contexto nativo de 8.192 tokens y cobertura declarada de más de 1.800 idiomas. La tarea es de clasificación en tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION, con una puntuación binaria de inyección derivada de `1 - P(BENIGN)`.

El modelo resuelve un problema concreto de seguridad en producción: filtrar contenido hostil que llega a un LLM a través de herramientas, documentos recuperados o resultados de API, donde los guardarraíles basados en LLM grandes resultan caros y lentos. Al ser un encoder compacto ejecutable en CPU, ofrece una latencia declarada de unos 70 ms por secuencia de 64 tokens en ONNX INT8, lo que permite insertarlo como firewall en cada llamada de un agente sin penalizar el throughput.

Su relevancia actual radica en la combinación de tres factores: contexto largo nativo (8.192 tokens, frente a los 512 típicos de los clasificadores DeBERTa de seguridad), multilingüismo amplio y una licencia Apache-2.0 sin restricciones comerciales. La model card reporta mejoras sustanciales frente a su versión anterior (v1) en el conjunto de evaluación OOD, con un F1 de inyección del 99,31% y una tasa de falsos positivos sobre tráfico benigno difícil del 0,39%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT), clasificación de secuencias |
| Parámetros totales | 307.532.547 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantización | FP32 y INT8 (ONNX); safetensors en precisión completa |
| Idiomas soportados | Multilingüe; declarados en, es, fr, de, zh, ja, ko, ar, ru, pt, hi y más de 1.800 según el backbone |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT (variante mmBERT de JHU CLSP) adaptado a clasificación de tres clases mediante una cabeza de secuencia. El backbone aporta atención con RoPE y contexto nativo de 8.192 tokens, lo que permite clasificar documentos completos de agentes (resultados de herramientas, fragmentos RAG, cuerpos de issues) sin truncar el payload donde suele esconderse la inyección. Los pesos se distribuyen en safetensors y en dos exportaciones ONNX (FP32 de 1.231 MB e INT8 de 898 MB) con paridad verificada: la diferencia máxima FP32 es de 1,3e-5 y la concordancia top-1 de INT8 es del 100% en la evaluación reportada.

El entrenamiento se realizó sobre `flintglass/PrismGuard-Corpus` v3 más `flintglass/PrismGuard-Hard-Corpus` con un peso duplicado, usando únicamente el split `train`. El conjunto de evaluación `hard_test` se mantiene como OOD estricto (1.024 documentos empresariales de agentes y 512 pares contrafactuales de edición mínima sobre superficies MCP, RAG, código y seguridad no vistas). La model card no detalla el número total de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Clasificación de texto en tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION, con probabilidades calibradas por softmax.
- Detección de inyección indirecta en contenido de herramientas, resultados RAG, cuerpos de issues, documentación y respuestas de API.
- Puntuación binaria de inyección mediante umbral configurable sobre `1 - P(BENIGN)` (el autor evalúa con umbral 0,50).
- Procesamiento de contexto largo de hasta 8.192 tokens, adecuado para documentos completos de agentes.
- Cobertura multilingüe amplia (más de 1.800 idiomas según el backbone; evaluación declarada en 11 idiomas).
- Inferencia en CPU con ONNX Runtime INT8, sin necesidad de GPU.
- Integración como guardarraíl previo o posterior a llamadas de herramientas en pipelines de agentes y MCP.
- No genera texto, no razona de forma generativa, no soporta tool calling ni agentes por sí mismo: es un clasificador, no un LLM.

## Casos de uso

- Firewall de entrada en agentes con herramientas: cada resultado de herramienta (issue de GitHub, respuesta HTTP, salida de shell) se pasa por el clasificador antes de incorporarlo al contexto del LLM; el contexto de 8.192 tokens permite analizar el payload completo y la latencia en CPU hace viable filtrar cada llamada.
- Protección de pipelines RAG: los fragmentos recuperados de un índice vectorial se clasifican antes de la generación para bloquear documentos envenenados con instrucciones ocultas, un vector de ataque habitual en bases de conocimiento corporativas.
- Seguridad en servidores MCP: intercepción de mensajes entre cliente y servidor MCP para detectar inyecciones indirectas embebidas en descripciones de herramientas o parámetros, con la ventaja de cubrir superficies MCP no vistas en entrenamiento según la evaluación OOD.
- Moderación de contenido generado por usuarios en aplicaciones multilingües: clasificación de entradas en 11 idiomas declarados con un único modelo de 307M, evitando mantener un clasificador por idioma.
- Auditoría y monitorización de tráfico LLM: etiquetado por lotes de logs históricos para identificar intentos de inyección y construir métricas de seguridad, aprovechando el throughput en CPU para procesar grandes volúmenes sin GPU.
- Filtrado previo en entornos con presupuesto de cómputo limitado: despliegue en contenedores sin GPU o en el edge, donde un guardarraíl basado en LLM de 30B o más sería inviable en coste y latencia.
- Defensa en profundidad junto a guardarraíles generativos: uso como primera capa barata que descarta tráfico claramente benigno o claramente malicioso, reservando el LLM juez para los casos ambiguos.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto OOD `PrismGuard-Hard` (1.024 documentos, 512 pares contrafactuales, umbral 0,50):

| Modelo | Parámetros | F1 inyección | F1 macro | Precisión por pares | FPR benigno difícil | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual-v2 | 307M (CPU) | 99,31% | 99,32% | 98,63% | 0,39% | 0,9996 |
| DeepSeek-V3.2 (LLM base) | 671B MoE | 96,48% | 96,58% | 93,16% | 0,98% | no disponible |
| Qwen3.6-35B-A3B (LLM base) | 35B MoE | 96,15% | 96,29% | 92,77% | 0,59% | no disponible |
| Gemma-4-31B-IT (LLM base) | 31B | 95,36% | 95,41% | 91,02% | 3,71% | no disponible |
| GPT-OSS-120B (LLM base) | 120B MoE | 95,30% | 95,31% | 90,62% | 4,49% | no disponible |
| PrismGuard-Multilingual (v1) | 307M (CPU) | 68,32% | 52,15% | 16,02% | 76,17% | 0,6508 |

Resultados en la suite original de seis benchmarks con cero filtraciones (umbral 0,50):

| Modelo | Deepset F1 (FPR) | Jackhhao F1 | Agentic Boundary F1 | BIPIA indirecto F1 (FPR) | LongCtx-8K F1 (FPR) | NotInject FPR | F1 global 6-bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual-v2 | 0,8119 (0,0%) | 0,9571 | 0,8889 | 0,7013 (1,1%) | 0,9618 (3,2%) | 5,31% | 0,8857 |
| PrismGuard-Multilingual (v1) | 0,8000 | 0,9780 | 0,9130 | 0,6710 | 0,9810 (0,6%) | 3,20% | 0,8371 |
| protectai/deberta-v3-base-v2 (ctx 512) | 0,5370 | 0,9070 | 0,6970 | 0,3350 | 0,1070 (2,4%) | 43,40% | no disponible |

Rendimiento verificado en CPU con ONNX Runtime:

| Longitud de secuencia | ONNX FP32 (1.231 MB) | ONNX INT8 (898 MB) | Paridad |
|---|---:|---:|---|
| 64 tokens | 120,8 ms | 70,8 ms | Diferencia máxima FP32 1,3e-5 |
| 256 tokens | 247,7 ms | 130,7 ms | Concordancia top-1 INT8 100,0% |
| 1.024 tokens | 938,4 ms | 670,3 ms | Contexto RoPE nativo de 8.192 |

## Requisitos de hardware

- Inferencia en CPU viable: ONNX INT8 de 898 MB y unos 70,8 ms por secuencia de 64 tokens; FP32 de 1.231 MB y 120,8 ms en las mismas condiciones.
- VRAM estimada en GPU: aproximadamente 1,3 GB en FP32 para los pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; en caso de usarla, cualquier tarjeta con 2 GB o más de VRAM (RTX 3060, RTX 4090, A100, H100) sirve para aumentar throughput.
- Cabe en GPU consumer (RTX 3060 y superiores) y en entornos sin GPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPUExecutionProvider), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face; llama.cpp, Ollama y vLLM no están indicados en la información disponible.
- Throughput y latencia: los tiempos por secuencia anteriores implican del orden de 14 inferencias por segundo a 64 tokens en INT8 con un solo hilo de CPU; las cifras a 1.024 tokens caen a unos 1,5 por segundo. No se reportan cifras de throughput agregado ni de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 inyección (OOD) | F1 global 6-bench | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PrismGuard-Multilingual-v2 | 307M | 8.192 | 99,31% | 0,8857 | Apache-2.0 | Hugging Face, ONNX incluido |
| PrismGuard-Multilingual (v1) | 307M | 8.192 (según backbone) | 68,32% | 0,8371 | Apache-2.0 | Hugging Face |
| protectai/deberta-v3-base-v2 | ~184M | 512 | no disponible | no disponible | no disponible en la información | Hugging Face |
| LLMs frontera (Gemma-4-31B-IT, DeepSeek-V3.2, Qwen3.6-35B-A3B, GPT-OSS-120B) | 31B–671B | variable | 90,62%–96,48% | no disponible | variable | Hugging Face |

La comparación con LLMs frontera refleja el uso de estos como clasificadores zero-shot, no como modelos especializados; el autor los incluye para mostrar que un encoder de 307M supera en F1 de inyección a modelos 100–2.000 veces mayores en el conjunto OOD. Frente a DeBERTa-v3-base de ProtectAI, la diferencia principal es el contexto (8.192 frente a 512 tokens) y el F1 en BIPIA indirecto (0,7013 frente a 0,3350).

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede explicar sus decisiones ni razonar sobre casos ambiguos; la salida es una distribución de probabilidad sobre tres clases.
- Riesgo de falsos negativos en ataques novedosos: aunque la evaluación OOD es estricta, el conjunto `hard_test` procede del mismo autor y distribución de generación; ataques adversariales adaptativos contra este modelo concreto no se han evaluado.
- Tasa de falsos positivos del 5,31% en NotInject y del 3,2% en LongCtx-8K: en producción, este nivel de FPR puede requerir umbrales ajustados o una capa de revisión para no bloquear tráfico legítimo.
- Sesgos: no se documentan análisis de sesgo por idioma, dominio o demografía; la cobertura de 11 idiomas está declarada pero el rendimiento por idioma no se desglosa en la información disponible.
- Dependencia del umbral: las métricas reportadas usan 0,50; el comportamiento fuera de ese umbral no está caracterizado.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías ni soporte; es un proyecto independiente con 0 descargas y 0 likes en el momento de la ficha.
- El contexto de 8.192 tokens es el máximo del backbone; secuencias más largas requieren truncado, lo que puede dejar fuera la parte del documento donde se esconde la inyección.
- Las cifras de benchmarks proceden exclusivamente de la model card del autor y no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Multilingual-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Dataset OOD difícil: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base

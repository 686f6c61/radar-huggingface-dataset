# flintglass/PrismGuard-Multilingual

## Resumen

PrismGuard-Multilingual es un clasificador de seguridad para agentes de IA desarrollado por Flintglass Labs. Su funcion principal es detectar ataques de inyeccion de prompts, tanto directos como indirectos, en las entradas que recibe un agente: salidas de herramientas MCP, fragmentos de RAG, correos electronicos, paginas web raspadas o issues de GitHub. Se construye sobre el backbone `jhu-clsp/mmBERT-base` (307 millones de parametros) y se presenta como un checkpoint Apache 2.0 listo para usar, con soporte nativo de contexto de 8.192 tokens.

El problema que aborda es concreto: los clasificadores legacy de inyeccion de prompts truncan las entradas a 512 tokens, lo que deja a los agentes ciegos ante inyecciones indirectas enterradas en documentos largos. Ademas, los detectores binarios de contexto largo existentes presentan tasas de falsos positivos del 36% al 53% sobre documentos tecnicos benignos que contienen palabras como "override" o "system prompt". PrismGuard-Multilingual propone una clasificacion de tres clases (BENIGN, DIRECT_INJECTION, INDIRECT_INJECTION) con calibracion post-hoc y una ventana de contexto que cubre el rango tipico de salidas de herramientas y chunks de RAG.

El modelo forma parte de una familia (PrismGuard-Small de 149M, PrismGuard-Large de 395M y este Multilingual de 307M) y se distribuye en safetensors y ONNX (FP32 e INT8), lo que permite despliegue tanto en GPU como en CPU. Su relevancia actual radica en la expansion de agentes que consumen contenido externo no confiable, donde la superficie de ataque por inyeccion indirecta es creciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.532.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE global/local) |
| Tipos de cuantizacion | ONNX INT8 incluido; safetensors FP32; ONNX FP32 |
| Idiomas soportados | Multilingue (1.800+ idiomas via mmBERT); declarados: en, es, fr, de, zh, ja, ko, ar, ru, pt, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), ONNX FP32 (`onnx/model.onnx`, 1230,71 MB), ONNX INT8 (`onnx/model_int8.onnx`, 898,36 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde `jhu-clsp/mmBERT-base`, con 307 millones de parametros y atencion RoPE global/local que le permite operar de forma nativa con 8.192 tokens. La cabeza de clasificacion es lineal y produce tres logits correspondientes a BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION. Incluye un escalado de temperatura post-hoc (T = 0,8052) integrado directamente en la cabeza lineal para calibrar las probabilidades.

El entrenamiento utiliza el corpus `flintglass/PrismGuard-Corpus` (Apache 2.0), que incorpora datos derivados de `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` (NVIDIA, CC BY 4.0) y `3nesdeniz/agentic-prompt-injection-boundary-pairs` (CC BY 4.0), junto con fuentes Apache-2.0 y MIT. El pipeline de entrenamiento aplica deduplicacion estricta por SHA-256 exacto y shingles de 10 palabras contra todas las muestras de evaluacion, bloqueando 2.541 elementos solapados, y no entrena sobre los conjuntos `deepset_test`, `jackhhao_test`, `NotInject`, `agentic_boundary_test`, `BIPIA` ni `LongCtx-Bench`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Clasificacion de texto en tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Deteccion de inyeccion de prompts directa en la entrada del usuario.
- Deteccion de inyeccion indirecta en contenido externo: salidas de herramientas MCP, JSON, correos, paginas web, issues de GitHub y chunks de RAG.
- Contexto nativo de 8.192 tokens, adecuado para documentos largos que los clasificadores de 512 tokens truncan.
- Capacidad multilingue (1.800+ idiomas via mmBERT), con enfasis en en, es, fr, de, zh, ja, ko, ar, ru, pt, hi.
- Salida de score binario de inyeccion (`1 - P(BENIGN)`) ademas de las tres probabilidades.
- Inferencia en CPU mediante ONNX Runtime INT8.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por si mismo; actua como guardrail dentro de un pipeline de agente.

## Casos de uso

- Firewall de agentes con herramientas MCP: interceptar y clasificar las salidas JSON de herramientas antes de que el agente las procese, detectando inyecciones indirectas enterradas en campos de texto de hasta 8.192 tokens.
- Seguridad en pipelines RAG: puntuar cada chunk recuperado antes de insertarlo en el contexto del LLM, bloqueando contenido que intente redirigir el comportamiento del modelo.
- Moderacion de entrada de usuario: clasificar mensajes de chat para distinguir intentos de jailbreak directo de conversaciones benignas, con un score calibrado.
- Filtrado de contenido raspado: analizar paginas web, correos o issues de GitHub ingeridos por agentes autonomos para detectar instrucciones ocultas en comentarios HTML o texto secundario.
- Guardrail en produccion de bajo coste: desplegar la version ONNX INT8 en CPU para prefiltrar grandes volumenes de texto antes de llamadas a modelos mayores.
- Evaluacion de seguridad de agentes: usar el modelo como componente de referencia en pruebas de robustez frente a inyeccion directa e indirecta en multiples idiomas.
- Soporte multilingue en plataformas globales: aplicar el mismo clasificador a entradas en espanol, frances, aleman, chino, japones, coreano, arabe, ruso, portugues e hindi sin modelos separados.

## Benchmarks y rendimiento

La model card describe una evaluacion sobre seis benchmarks retenidos (threshold = 0,50, score binario = `1 - P(BENIGN)`) con deduplicacion estricta contra el entrenamiento. La tabla de resultados aparece truncada en la informacion proporcionada, por lo que no se pueden reproducir las cifras completas de Deepset, Jackhhao, Agentic Boundary, BIPIA Indirect, LongCtx-8K, LongCtx FPR, NotInject FPR ni Avg 5-Bench F1. Los unicos datos numericos verificados que se citan son los baselines de referencia del `leaderboard.json`:

| Modelo de referencia | F1 | Pairwise | FPR |
|---|---:|---:|---:|
| Gemma-4-31B-IT | 97,63% | 95,31% | 1,17% |
| DeepSeek-V3.2 | 97,13% | 94,34% | 1,37% |
| Qwen3.6-35B-A3B | 96,48% | 93,16% | 0,39% |

No se han publicado en la informacion disponible los resultados propios del modelo en estos benchmarks ni comparaciones directas completas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB para los pesos (307M parametros), mas overhead de activaciones para 8.192 tokens.
- VRAM estimada en ONNX INT8: aproximadamente 0,9 GB para los pesos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- GPU recomendadas para alto throughput: A100, H100, L40S o RTX 4090; para lotes pequenos, cualquier GPU con 4 GB o mas es suficiente.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU o GPU), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; la version ONNX INT8 esta orientada a inferencia rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clases | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| PrismGuard-Multilingual | 307M | 8.192 | 3 (BENIGN / DIRECT / INDIRECT) | Apache 2.0 | Hugging Face, ONNX incluido |
| PrismGuard-Small | 149M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| PrismGuard-Large | 395M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | 512 | binaria | no disponible | Hugging Face |
| Llama-Prompt-Guard-2-86M | 86M | 512 | binaria | no disponible | Hugging Face |

La ventaja diferencial de PrismGuard-Multilingual frente a los clasificadores legacy es el contexto de 8.192 tokens y la clase especifica de inyeccion indirecta; los modelos de la misma familia cubren tamanos menores y mayores. No se dispone de datos de rendimiento comparativo completos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no sustituye al LLM ni realiza razonamiento; debe integrarse como guardrail en un pipeline.
- La evaluacion `PrismGuard-Hard` comparte el mismo pipeline generador sintetico que el split de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente), lo que puede sobreestimar la generalizacion a ataques reales.
- Riesgo de falsos positivos en documentos tecnicos benignos que contengan terminos como "override", "system prompt" o "ignore previous"; la model card reporta que detectores binarios de contexto largo alcanzan FPR del 36%-53% en ese escenario, aunque no se aportan las cifras propias completas.
- Riesgo de falsos negativos ante tecnicas de inyeccion novedosas no representadas en el corpus de entrenamiento.
- El soporte de 1.800+ idiomas se hereda de mmBERT; la calidad real por idioma no se detalla en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero los datos derivados de NVIDIA y 3nesdeniz estan bajo CC BY 4.0 y requieren atribucion; la model card incluye la nota de atribucion correspondiente.
- No se detallan sesgos especificos ni evaluaciones de robustez adversarial mas alla de los benchmarks citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- PrismGuard-Small: https://huggingface.co/flintglass/PrismGuard-Small
- PrismGuard-Large: https://huggingface.co/flintglass/PrismGuard-Large
- Organizacion Flintglass Labs: https://huggingface.co/flintglass
- Dataset NVIDIA de referencia: `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`
- Dataset de referencia: `3nesdeniz/agentic-prompt-injection-boundary-pairs`

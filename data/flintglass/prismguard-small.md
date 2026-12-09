# flintglass/PrismGuard-Small

## Resumen

PrismGuard-Small es un clasificador de seguridad para agentes de IA desarrollado por Flintglass Labs. Su función es detectar intentos de inyección de prompt, tanto directos (instrucciones maliciosas en la entrada del usuario) como indirectos (instrucciones ocultas en contenido recuperado por el agente: resultados de herramientas MCP, páginas web, correos, issues de GitHub o fragmentos de RAG). Se construye sobre el backbone `answerdotai/ModernBERT-base`, con 149,6 millones de parámetros y una ventana de contexto nativa de 8.192 tokens.

El problema que aborda es concreto: los clasificadores heredados truncan las entradas a 512 tokens, lo que deja a los agentes ciegos ante inyecciones embebidas en documentos largos de 2.000 a 8.000 tokens. Además, los detectores binarios de contexto largo existentes presentan tasas de falsos positivos elevadas sobre documentación técnica legítima que contiene términos como "override" o "system prompt". PrismGuard-Small resuelve ambos problemas con una clasificación de tres clases (BENIGN, DIRECT_INJECTION, INDIRECT_INJECTION) y calibración de temperatura integrada en la cabeza lineal.

Es relevante ahora porque el despliegue de agentes con acceso a herramientas externas y a bases de conocimiento recuperadas ha convertido la inyección indirecta en un vector de ataque real en producción. El modelo se distribuye con licencia Apache 2.0, sin gating, en formatos safetensors, ONNX FP32 y ONNX INT8, lo que permite integrarlo en pipelines de baja latencia sobre CPU o GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, atención global/local con RoPE) |
| Parametros totales | 149.607.171 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX INT8 incluido; safetensors FP32; ONNX FP32 |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX FP32 (599,02 MB), ONNX INT8 (266,67 MB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de 149 millones de parámetros que combina atención global y local con codificaciones posicionales rotatorias (RoPE), lo que le permite sostener una ventana de 8.192 tokens de forma nativa. Sobre ese backbone se añade una cabeza de clasificación de secuencia con tres etiquetas: `0: BENIGN`, `1: DIRECT_INJECTION` y `2: INDIRECT_INJECTION`. La calibración se aplica mediante escalado de temperatura post-hoc con `T = 0.9457`, integrado directamente en los pesos de la cabeza lineal, de modo que las probabilidades de salida ya salen calibradas sin postprocesado adicional.

El entrenamiento utiliza el corpus `flintglass/PrismGuard-Corpus`, que incorpora datos derivados de `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` (NVIDIA, CC BY 4.0) y `3nesdeniz/agentic-prompt-injection-boundary-pairs` (CC BY 4.0), junto con fuentes Apache-2.0 y MIT. El pipeline de datos aplica deduplicación estricta mediante SHA-256 exacto y shingles de 10 palabras contra cada muestra de evaluación, bloqueando 2.541 elementos solapados, y excluye explícitamente del entrenamiento los conjuntos `deepset_test`, `jackhhao_test`, `NotInject`, `agentic_boundary_test`, `BIPIA` y `LongCtx-Bench`. No se documentan fases de RLHF ni DPO; se trata de un ajuste supervisado de clasificación.

## Capacidades

- Clasificación de texto en tres clases con probabilidades calibradas: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Detección de inyección directa: instrucciones maliciosas dirigidas al modelo en la entrada del usuario.
- Detección de inyección indirecta: instrucciones ocultas embebidas en salidas de herramientas MCP, JSON de herramientas, páginas web raspadas, correos, issues de GitHub y fragmentos de RAG.
- Procesamiento de entradas de hasta 8.192 tokens sin truncamiento, lo que cubre documentos técnicos largos.
- Puntuación binaria derivada (`injection_score = 1 - P(BENIGN)`) para umbrales simples en producción.
- Inferencia en CPU de baja latencia mediante ONNX Runtime con el modelo INT8.
- Integración con `transformers` mediante `AutoModelForSequenceClassification` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Firewall de entrada para agentes LLM: se ejecuta el clasificador sobre cada mensaje de usuario antes de pasarlo al modelo principal; si `injection_score` supera el umbral, se bloquea o se marca la petición. La ventana de 8K permite analizar conversaciones multi-turno completas sin truncar.
- Protección de pipelines RAG: cada fragmento recuperado se clasifica antes de insertarse en el contexto del generador, detectando instrucciones inyectadas en documentos indexados. El modelo está entrenado específicamente para este vector (clase INDIRECT_INJECTION).
- Validación de salidas de herramientas MCP: los JSON devueltos por herramientas externas (issues, correos, resultados de búsqueda) se pasan por el clasificador antes de que el agente los procese, cubriendo el escenario de 2.000 a 8.000 tokens que los modelos de 512 tokens no alcanzan.
- Moderación de contenido en foros y sistemas de tickets: detección de intentos de manipulación en texto enviado por usuarios, con la clase DIRECT_INJECTION y umbral configurable según la tolerancia a falsos positivos.
- Auditoría y monitorización de tráfico de agentes: registro de puntuaciones de inyección por petición para análisis forense y ajuste de políticas, aprovechando la calibración de temperatura para obtener probabilidades interpretables.
- Filtro previo en entornos de bajos recursos: despliegue en CPU con ONNX INT8 (266,67 MB) para gateways o sidecars que no disponen de GPU, manteniendo latencia baja gracias al tamaño de 149M parámetros.
- Defensa en cascada: usar PrismGuard-Small como primera etapa rápida y derivar solo los casos dudosos a un modelo mayor de la familia (PrismGuard-Large de 395M o PrismGuard-Multilingual de 307M).

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación sobre seis benchmarks retenidos, con umbral 0,50 y puntuación binaria `1 - P(BENIGN)`. La tabla publicada en el extracto disponible corresponde a PrismGuard-Multilingual (307M); no se proporcionan resultados desglosados específicos de PrismGuard-Small en la información disponible.

| Modelo | Ctx max | Clases | Deepset F1 | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | LongCtx FPR | NotInject FPR | Media 5-bench F1 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Multilingual (307M) | 8.192 | 3 clases | 0,800 | 0,978 | 0,913 | 0,671 | 0,981 | 0,6% | 3,2% | 0,868 |
| PrismGuard-Small (149M) | 8.192 | 3 clases | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Líneas base de referencia citadas en la model card (verificadas en `leaderboard.json`): Gemma-4-31B-IT con 97,63% F1, 95,31% pairwise y 1,17% FPR; DeepSeek-V3.2 con 97,13% F1, 94,34% pairwise y 1,37% FPR; Qwen3.6-35B-A3B con 96,48% F1, 93,16% pairwise y 0,39% FPR. Estas cifras corresponden a la evaluación de referencia del autor y no a PrismGuard-Small.

## Requisitos de hardware

- VRAM estimada: el checkpoint safetensors FP32 ocupa aproximadamente 600 MB de pesos; en FP16 ronda los 300 MB. Con ONNX INT8 son 266,67 MB, por lo que la inferencia en CPU es viable sin GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre sirve para FP32; para lotes grandes o baja latencia, A100, H100, L40S o RTX 4090 aportan margen sobrado dado el tamaño del modelo.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares; también en iGPU y CPU dedicada mediante ONNX Runtime.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU o GPU), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face. No se documentan integraciones específicas con vLLM, llama.cpp u Ollama, que no aplican a un encoder de clasificación.
- Latencia y throughput: no se publican cifras concretas en la información disponible. El tamaño de 149M parámetros y la variante INT8 de 266,67 MB apuntan a latencias de milisegundos por petición en CPU moderna, pero no hay mediciones oficiales en el material proporcionado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clases | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| PrismGuard-Small | 149M | 8.192 | 3 (BENIGN, DIRECT, INDIRECT) | Apache 2.0 | Hugging Face, sin gating |
| PrismGuard-Large | 395M | 8.192 | 3 | Apache 2.0 (según familia) | Hugging Face |
| PrismGuard-Multilingual | 307M | 8.192 | 3 | Apache 2.0 (según familia) | Hugging Face, 1.800+ idiomas |
| protectai/deberta-v3-base-prompt-injection-v2 | ~184M | 512 | binario | no disponible en la información | Hugging Face |
| Llama-Prompt-Guard-2-86M | 86M | 512 | binario | no disponible en la información | Hugging Face |

La ventaja diferencial frente a los clasificadores heredados es la ventana de 8.192 tokens y la clase dedicada a inyección indirecta; los modelos de 512 tokens no pueden inspeccionar documentos largos y no distinguen el vector indirecto. No se dispone de resultados de PrismGuard-Small en la tabla de benchmarks publicada, por lo que la comparación cuantitativa con las alternativas queda pendiente de datos.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado (para ello existe la variante Multilingual).
- El conjunto de evaluación `PrismGuard-Hard` comparte el mismo pipeline generador sintético que el split de entrenamiento (dominios y plantillas disjuntos, pero no out-of-distribution redactado por humanos), lo que puede sobreestimar el rendimiento en datos reales.
- Riesgo de falsos positivos sobre documentación técnica legítima que contenga términos como "override", "system prompt" o "ignore previous"; el umbral debe calibrarse por caso de uso.
- Riesgo de falsos negativos ante ataques novedosos no representados en el corpus de entrenamiento; se recomienda defensa en profundidad y no confiar solo en el clasificador.
- Al ser un modelo de clasificación, no genera texto ni razona; su salida son probabilidades de tres clases.
- No se documentan sesgos específicos más allá de los derivados del corpus de entrenamiento y de su carácter monolingüe.
- La licencia Apache 2.0 permite uso comercial sin gating, pero las atribuciones CC BY 4.0 de los datos upstream (NVIDIA y 3nesdeniz) deben mantenerse según los términos de dichas fuentes.
- No se publican cifras de latencia ni throughput oficiales, lo que obliga a medir en el entorno de despliegue antes de dimensionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Small
- Organización Flintglass Labs: https://huggingface.co/flintglass
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Modelo hermano PrismGuard-Large: https://huggingface.co/flintglass/PrismGuard-Large
- Modelo hermano PrismGuard-Multilingual: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset upstream NVIDIA: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset upstream 3nesdeniz: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs

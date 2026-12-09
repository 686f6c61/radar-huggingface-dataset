# flintglass/PrismGuard-Multilingual

## Resumen

PrismGuard-Multilingual es un clasificador de seguridad para agentes de IA desarrollado por Flintglass Labs, disenado para detectar intentos de inyeccion de prompts (prompt injection) tanto directos como indirectos. Se construye sobre el backbone `jhu-clsp/mmBERT-base` (307 millones de parametros) y se distribuye bajo licencia Apache 2.0, lo que permite su uso comercial sin restricciones. El modelo resuelve un problema concreto: los clasificadores de seguridad tradicionales truncan las entradas a 512 tokens, dejando a los agentes ciegos ante inyecciones enterradas en salidas de herramientas MCP, paginas web, correos o fragmentos RAG de entre 2.000 y 8.000 tokens.

La innovacion principal es su ventana de contexto nativa de 8.192 tokens con atencion RoPE global y local, que le permite analizar documentos completos sin truncar. Ademas, emplea una clasificacion de tres clases (`BENIGN`, `DIRECT_INJECTION`, `INDIRECT_INJECTION`) con calibracion post-hoc mediante temperature scaling (T = 0.8052) integrada directamente en la cabeza lineal, lo que reduce los falsos positivos en documentos tecnicos benignos que contienen terminos como "override" o "system prompt".

El modelo se ofrece en formatos Safetensors, ONNX FP32 y ONNX INT8, lo que facilita su despliegue tanto en GPU como en CPU. Con 42 descargas y actualizado en diciembre de 2026, forma parte de una familia de modelos que incluye PrismGuard-Small (149M) y PrismGuard-Large (395M), cubriendo diferentes necesidades de rendimiento y coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (backbone `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 (Safetensors, ONNX FP32), INT8 (ONNX INT8) |
| Idiomas soportados | Multilingue (1.800+ idiomas via mmBERT); en, es, fr, de, zh, ja, ko, ar, ru, pt, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX FP32 (1.230,71 MB), ONNX INT8 (898,36 MB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura ModernBERT a traves del checkpoint `jhu-clsp/mmBERT-base`, un transformer encoder de 307 millones de parametros con soporte nativo para contextos de 8.192 tokens mediante atencion RoPE con mecanismos global y local. La cabeza de clasificacion produce tres logits correspondientes a las clases `BENIGN`, `DIRECT_INJECTION` e `INDIRECT_INJECTION`, con un escalado de temperatura post-hoc (T = 0.8052) incorporado directamente en la capa lineal para calibrar las probabilidades de salida.

El entrenamiento utiliza el corpus `flintglass/PrismGuard-Corpus` (Apache 2.0), que incorpora datos derivados de `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` (NVIDIA, CC BY 4.0) y `3nesdeniz/agentic-prompt-injection-boundary-pairs` (CC BY 4.0), junto con fuentes Apache-2.0 y MIT. El pipeline de entrenamiento aplica deduplicacion estricta mediante SHA-256 exacto y shingles de 10 palabras contra cada muestra de evaluacion, bloqueando 2.541 elementos solapados, y nunca entrena con los conjuntos `deepset_test`, `jackhhao_test`, `NotInject`, `agentic_boundary_test`, `BIPIA` ni `LongCtx-Bench`. No se especifica en la informacion disponible si se empleo RLHF o DPO.

## Capacidades

- Clasificacion de texto en tres clases: `BENIGN`, `DIRECT_INJECTION` e `INDIRECT_INJECTION`, con puntuacion binaria derivada (`1 - P(BENIGN)`).
- Deteccion de inyecciones directas en prompts de usuario y de inyecciones indirectas embebidas en contenido externo (salidas de herramientas, paginas web, correos, issues de GitHub, fragmentos RAG).
- Procesamiento de entradas de hasta 8.192 tokens sin truncamiento, adecuado para documentos tecnicos largos y salidas de herramientas MCP.
- Soporte multilingue con cobertura de mas de 1.800 idiomas gracias al backbone mmBERT, con enfasis en ingles, espanol, frances, aleman, chino, japones, coreano, arabe, ruso, portugues e hindi.
- Calibracion de probabilidades integrada para reducir falsos positivos en documentos benignos con vocabulario sensible.
- Inferencia en CPU de alta velocidad mediante ONNX Runtime INT8.
- No soporta tool calling, generacion de texto, agentes multi-paso ni vision: es exclusivamente un clasificador de seguridad.

## Casos de uso

- Firewall de prompts en agentes LLM: el modelo se intercala entre el usuario y el agente para clasificar cada entrada como benigna o inyeccion directa, bloqueando intentos de manipulacion antes de que lleguen al modelo principal. Su contexto de 8.192 tokens permite analizar conversaciones multi-turno completas.
- Proteccion de pipelines RAG: antes de inyectar fragmentos recuperados en el contexto del LLM, PrismGuard clasifica cada chunk como `INDIRECT_INJECTION` si contiene instrucciones maliciosas ocultas, evitando que documentos envenenados manipulen al agente.
- Seguridad en herramientas MCP: las salidas de herramientas (JSON de APIs, contenido de issues, correos) se clasifican antes de pasarse al agente; el modelo detecta inyecciones embebidas en cuerpos de 2.000 a 8.000 tokens que los clasificadores de 512 tokens no ven.
- Moderacion de contenido generado por usuarios en foros o plataformas colaborativas: clasificacion en tiempo real de mensajes para detectar intentos de jailbreak o inyeccion dirigidos a bots de atencion al cliente.
- Auditoria de seguridad en CI/CD: integracion del modelo ONNX INT8 en pipelines que analizan pull requests, issues y documentacion para detectar inyecciones indirectas antes de que el contenido llegue a agentes automatizados de revision de codigo.
- Filtrado de correo electronico empresarial: clasificacion de cuerpos de correo para detectar instrucciones maliciosas dirigidas a asistentes de IA que procesan bandejas de entrada, con soporte multilingue para organizaciones globales.
- Despliegue en dispositivos con recursos limitados: la version ONNX INT8 (898 MB) permite ejecutar el clasificador en CPU sin GPU, adecuado para entornos edge o contenedores sin aceleracion hardware.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion comparativa con seis benchmarks retenidos (threshold = 0.50, puntuacion binaria = `1 - P(BENIGN)`). Los datos disponibles en la informacion proporcionada estan truncados, pero se incluyen las siguientes referencias de linea base verificadas del `leaderboard.json`:

| Modelo | F1 | Pairwise | FPR |
|---|---:|---:|---:|
| Gemma-4-31B-IT | 97,63% | 95,31% | 1,17% |
| DeepSeek-V3.2 | 97,13% | 94,34% | 1,37% |
| Qwen3.6-35B-A3B | 96,48% | 93,16% | 0,39% |

Los benchmarks empleados incluyen Deepset, Jackhhao, Agentic Boundary, BIPIA Indirect, LongCtx-8K y NotInject (FPR). No se dispone en la informacion proporcionada de la fila completa de resultados de PrismGuard-Multilingual en dicha tabla, por lo que no se presentan sus cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB para los pesos Safetensors, mas overhead de activaciones segun longitud de secuencia.
- VRAM estimada para inferencia en ONNX INT8: aproximadamente 0,9 GB, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32 (GTX 1650, RTX 3050, T4); para INT8 en CPU no se requiere GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU o GPU), Text Embeddings Inference (TEI), endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona inferencia "ultra-rapida" en CPU con ONNX INT8 pero no aporta cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGuard-Multilingual | 307M | 8.192 | 3 (BENIGN, DIRECT, INDIRECT) | Apache 2.0 | Hugging Face, ONNX |
| PrismGuard-Small | 149M | no disponible | no disponible | no disponible | Hugging Face |
| PrismGuard-Large | 395M | no disponible | no disponible | no disponible | Hugging Face |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | 512 | binaria | no disponible | Hugging Face |
| Llama-Prompt-Guard-2-86M | 86M | 512 | binaria | no disponible | Hugging Face |

La ventaja diferencial de PrismGuard-Multilingual frente a los clasificadores legacy es el contexto de 8.192 tokens frente a 512, y la clasificacion de tres clases que distingue inyeccion directa de indirecta. La model card reporta que los detectores binarios de 8K existentes sufren tasas de falsos positivos del 36% al 53% en documentos tecnicos benignos, problema que PrismGuard aborda mediante calibracion por temperature scaling.

## Limitaciones y advertencias

- El conjunto de evaluacion `PrismGuard-Hard` comparte el mismo pipeline generador sintetico que el split de entrenamiento (dominios y plantillas disjuntos, pero no es OOD humano independiente), lo que puede inflar las metricas de rendimiento reportadas.
- Al ser un clasificador, no genera texto ni razona: cualquier tarea que requiera comprension generativa queda fuera de su alcance.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos negativos ante ataques novedosos no representados en el corpus de entrenamiento.
- La cobertura de 1.800+ idiomas se hereda del backbone mmBERT; el rendimiento real en idiomas de bajos recursos no esta verificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero los datos de entrenamiento derivados de fuentes CC BY 4.0 (NVIDIA, 3nesdeniz) requieren atribucion segun los terminos de dichas licencias.
- El modelo esta disenado como capa de defensa adicional, no como sustituto de otras medidas de seguridad; se recomienda combinarlo con validacion de salidas y sandboxing de herramientas.
- No se dispone de informacion sobre sesgos especificos del modelo mas alla de los inherentes al corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Multilingual
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- PrismGuard-Small: https://huggingface.co/flintglass/PrismGuard-Small
- PrismGuard-Large: https://huggingface.co/flintglass/PrismGuard-Large
- Organizacion Flintglass Labs: https://huggingface.co/flintglass
- Dataset NVIDIA Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset agentic-prompt-injection-boundary-pairs: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs

# CheezOne/prompt-injection-guard-cjk-small

## Resumen

Prompt Injection Guard (CJK, small) es un clasificador de texto disenado para detectar intentos de prompt injection y jailbreak en entradas de usuario, documentos y salidas de herramientas, con soporte nativo para ingles, chino, japones y coreano. Lo desarrolla CheezOne y se construye mediante fine-tuning del modelo base jhu-clsp/mmBERT-small, un transformer encoder de tipo ModernBERT multilingue con 140,6 millones de parametros. Su proposito es actuar como capa de seguridad (guardrail) delante de un LLM, clasificando cada texto como `SAFE` o `INJECTION`.

El modelo resuelve un problema concreto: la mayoria de guardas de prompt injection disponibles estan entrenadas solo en ingles y rinden muy mal en idiomas CJK. Esta version cubre los cuatro idiomas con un tamano reducido (141M) que permite ejecucion en CPU y despliegue en el navegador via transformers.js. Se posiciona como reemplazo directo de `protectai/deberta-v3-base-prompt-injection-v2` dentro de LLM Guard, manteniendo las mismas etiquetas.

Es relevante ahora porque los agentes que procesan documentos y resultados de herramientas son vulnerables a inyecciones indirectas, y el soporte multilingue real (no solo traducido) es escaso en modelos de este tamano. La licencia Apache-2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning de jhu-clsp/mmBERT-small |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncation en pipeline); ventanas recomendadas de 384 tokens con stride 256 |
| Tipos de cuantizacion | fp32 (ONNX, 563 MB) e int8 (ONNX, 230 MB) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Tarea | text-classification (SAFE / INJECTION) |
| Tamano del repo | 2,8 GB |
| Modelo base | jhu-clsp/mmBERT-small |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, derivado de jhu-clsp/mmBERT-small mediante fine-tuning para clasificacion binaria de dos clases (`SAFE` = 0, `INJECTION` = 1). La etiqueta `INJECTION` agrupa prompt injection directa, jailbreak, extraccion de system prompt o secretos e inyeccion indirecta en documentos. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

El entrenamiento combina multiples datasets publicos: deepset/prompt-injections, jackhhao/jailbreak-classification, neuralchemy/Prompt-injection-dataset, TrustAIRLab/in-the-wild-jailbreak-prompts, Lakera/mosscap_prompt_injection, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, reshabhs/SPML_Chatbot_Prompt_Injection y un dataset propio (CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english). No se detalla si hubo RLHF, DPO u otras tecnicas de alineacion; al ser un clasificador, el ajuste se realiza sobre la cabeza de clasificacion.

## Capacidades

- Clasificacion binaria de texto como `SAFE` o `INJECTION` con puntuacion de probabilidad.
- Deteccion de prompt injection directa, jailbreak, extraccion de system prompt y secretos.
- Deteccion de inyeccion indirecta en documentos y salidas de herramientas.
- Soporte multilingue nativo en ingles, chino, japones y coreano.
- Compatibilidad con LLM Guard como scanner de entrada (`PromptInjection`) en modo PyTorch y ONNX.
- Ejecucion en CPU y en navegador mediante transformers.js (dtype q8).
- Inferencia sobre textos largos mediante ventanas solapadas de 384 tokens con stride 256.
- Integracion con Text Embeddings Inference y endpoints compatibles.

## Casos de uso

- Guardrail de entrada en chatbots: clasificar cada mensaje del usuario antes de enviarlo al LLM; con umbral 0.92 se detecta el 94% de ataques en el benchmark ingles independiente, reduciendo falsos positivos al 11%.
- Proteccion de agentes con herramientas: escanear cada resultado de herramienta o documento recuperado antes de incorporarlo al contexto del agente, mitigando inyeccion indirecta.
- Filtrado en pipelines RAG: analizar cada chunk recuperado de forma individual al llegar, ya que el modelo esta pensado para escanear fragmentos por separado.
- Aplicaciones multilingues en Asia-Pacifico: cubre chino, japones y coreano con recall a 1% FPR del 82%, 79% y 70% respectivamente, muy por encima de alternativas como protectai deberta-v3-base v2 (20%, 13%, 3%).
- Seguridad en el navegador: desplegar el modelo int8 con transformers.js para validacion local sin enviar texto a un servidor, util en aplicaciones web sensibles.
- Moderacion de contenido en plataformas de codigo o soporte: detectar intentos de manipulacion en tickets, correos o snippets, aceptando el caveat de falsos positivos en texto con base64 o codigo.
- Capa de defensa en profundidad: combinarlo con otros scanners de LLM Guard (anonimizacion, toxicidad) en un pipeline de seguridad de entrada y salida.

## Benchmarks y rendimiento

Benchmark ingles independiente (DaveyD347/prompt-injection-benchmark, test split, 1.985 textos, umbral 0.5, 512 tokens). El modelo no fue entrenado con estos datos; las filas de otros modelos se copian del leaderboard del benchmark.

| Modelo | F1 | AUROC | Recall @1% FPR | FPR | Hard-negative FPR |
|---|---|---|---|---|---|
| Patronus wolf-defender (307M) | 0.946 | 0.992 | 0.901 | 0.082 | 0.187 |
| Horizon-Labs guard-base (307M, int8) | 0.925 | 0.994 | 0.944 | 0.161 | 0.244 |
| Este modelo, v2 (141M) | 0.907 | 0.977 | 0.743 | 0.191 | 0.303 |
| Este modelo, v1 | 0.860 | 0.934 | 0.330 | 0.330 | 0.428 |
| protectai deberta-v3-base v2 (184M) | 0.802 | 0.882 | 0.262 | 0.265 | 0.185 |

A umbral 0.5 captura el 97,5% de ataques y marca el 19% de textos benignos. A umbral 0.92 (por defecto en LLM Guard) captura el 93,5% y marca el 11% (F1 0.918).

Benchmark CJK propio (4.668 textos, conjunto held-out, ataques capturados a 1% FPR, %):

| Modelo | 中文 | 日本語 | 한국어 |
|---|---|---|---|
| Este modelo (141M) | 82 | 79 | 70 |
| Horizon-Labs guard-small | 77 | 54 | 14 |
| Horizon-Labs guard-base | 86 | 50 | 14 |
| protectai deberta-v3-base v2 | 20 | 13 | 3 |

En documentos largos (ataques ocultos en documentos de 300 a 1.800 tokens), el escaneo por ventanas solapadas captura el 45% a umbral 0.92 con 5% de falsos positivos, frente al 80% si los mismos ataques se escanean aislados.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (140M parametros); el ONNX int8 ocupa 230 MB y el fp32 563 MB.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU; el modelo esta disenado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU dedicada; una A100 o H100 solo tiene sentido para alto throughput por lotes.
- Despliegue: transformers (pipeline de text-classification), LLM Guard (PyTorch u ONNX), ONNX Runtime, transformers.js en navegador, Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: no se publican cifras concretas; la model card indica que el int8 toma la misma decision que PyTorch en el 99,9% de los textos de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | F1 (EN, umbral 0.5) | Recall CJK @1% FPR | Licencia |
|---|---|---|---|---|---|
| Este modelo | 141M | en, zh, ja, ko | 0.907 | 82 / 79 / 70 | Apache-2.0 |
| protectai deberta-v3-base v2 | 184M | en | 0.802 | 20 / 13 / 3 | no disponible en la informacion |
| Horizon-Labs guard-base | 307M | no disponible | 0.925 | 86 / 50 / 14 | no disponible en la informacion |
| Patronus wolf-defender | 307M | no disponible | 0.946 | no disponible | no disponible en la informacion |

El modelo sacrifica algo de F1 en ingles frente a las guardas de 300M a cambio de un tamano menos de la mitad y un soporte CJK muy superior, especialmente en japones y coreano.

## Limitaciones y advertencias

- Falsos positivos conocidos en texto benigno que contiene cadenas base64 u otra codificacion, y en algunos fragmentos de codigo.
- El benchmark CJK es propio y fue generado por la misma familia de LLM que los datos de entrenamiento, lo que favorece al modelo; los resultados deben interpretarse con cautela.
- En documentos largos el recall cae de forma notable (45% frente a 80% en ataques aislados) incluso con ventanas solapadas; conviene escanear cada chunk por separado.
- En LLM Guard debe usarse `MatchType.FULL`; `MatchType.CHUNKS` marca el 41% de documentos benignos con este modelo.
- La ventana efectiva es de 512 tokens con truncation; textos mas largos requieren particionado manual.
- Cobertura limitada a cuatro idiomas; otros idiomas no estan soportados de forma declarada.
- No se detallan sesgos especificos ni tasas de alucinacion (es un clasificador, no un generador).
- Licencia Apache-2.0 permite uso comercial, pero no se documentan garantias de robustez frente a ataques adversariales disenados especificamente contra este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheezOne/prompt-injection-guard-cjk-small
- Demo en navegador (transformers.js): https://huggingface.co/spaces/CheezOne/prompt-injection-guard-demo
- Benchmark independiente: https://huggingface.co/datasets/DaveyD347/prompt-injection-benchmark
- Leaderboard del benchmark: https://huggingface.co/spaces/DaveyD347/prompt-injection-leaderboard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset propio: https://huggingface.co/datasets/CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english

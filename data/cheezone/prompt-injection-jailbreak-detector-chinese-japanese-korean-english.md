# CheezOne/prompt-injection-jailbreak-detector-chinese-japanese-korean-english

## Resumen

Prompt Injection Guard (CJK, small) es un clasificador de texto disenado para detectar intentos de prompt injection y jailbreak en entradas de usuario, documentos y salidas de herramientas, con soporte nativo para ingles, chino, japones y coreano. Lo desarrolla el usuario independiente CheezOne y se publica bajo licencia Apache-2.0. El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingue, y se afina como clasificador binario con las etiquetas `SAFE` e `INJECTION`.

El problema que aborda es la seguridad de aplicaciones basadas en LLM y agentes: la inyeccion de instrucciones maliciosas, la extraccion de system prompts y la inyeccion indirecta a traves de documentos recuperados o resultados de herramientas. Con 140,6 millones de parametros, esta pensado como una capa de guardrail ligera que puede ejecutarse en CPU y desplegarse en el mismo pipeline que el modelo principal, sin anadir latencia significativa ni requisitos de GPU.

Su relevancia actual radica en dos factores: la cobertura multilingue real (chino, japones y coreano, idiomas habitualmente desatendidos por los guardrails anglocentricos) y su compatibilidad directa con LLM Guard, donde actua como sustituto inmediato de `protectai/deberta-v3-base-prompt-injection-v2` manteniendo las mismas etiquetas. Segun la model card, supera a ese modelo en un benchmark ingles independiente con menos de la mitad de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), afinado para clasificacion de texto |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en inferencia (entrenamiento y benchmark a 512); ventanas recomendadas de 384 tokens con stride 256 para documentos largos |
| Tipos de cuantizacion | FP32 (ONNX, 563 MB) e INT8 (ONNX cuantizado, 230 MB) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Modelo base | jhu-clsp/mmBERT-small |
| Etiquetas de salida | SAFE (0), INJECTION (1) |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 141 millones de parametros derivado de `jhu-clsp/mmBERT-small`, un modelo multilingue de la familia ModernBERT que incorpora atencion con sesgo rotatorio (RoPE) y una arquitectura optimizada para eficiencia en contexto medio. Sobre esa base se anade una cabeza de clasificacion binaria que produce las etiquetas `SAFE` e `INJECTION`, donde esta ultima agrupa inyeccion directa, jailbreak, extraccion de system prompt o secretos e inyeccion indirecta en documentos.

El entrenamiento combina un dataset propio (`CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english`) con ocho datasets publicos de la comunidad: `deepset/prompt-injections`, `jackhhao/jailbreak-classification`, `neuralchemy/Prompt-injection-dataset`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `Lakera/mosscap_prompt_injection`, `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1` y `reshabhs/SPML_Chatbot_Prompt_Injection`. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, dado que se trata de un clasificador supervisado y no de un modelo generativo. La innovacion practica mas destacable es la cuantizacion INT8 en ONNX, que segun el autor toma la misma decision que la version PyTorch en el 99,9 % de los textos de prueba, lo que permite ejecucion en CPU y en el navegador mediante transformers.js.

## Capacidades

- Clasificacion binaria de texto como `SAFE` o `INJECTION` con una puntuacion de confianza asociada.
- Deteccion de prompt injection directa: instrucciones que intentan anular o sobrescribir el comportamiento del sistema.
- Deteccion de jailbreak: intentos de eludir las politicas de seguridad del modelo objetivo.
- Deteccion de extraccion de system prompt o secretos: peticiones que buscan revelar instrucciones internas o credenciales.
- Deteccion de inyeccion indirecta en documentos y en resultados de herramientas (tool outputs), relevante para pipelines RAG y agentes.
- Cobertura multilingue en cuatro idiomas: ingles, chino, japones y coreano, con especial enfasis en los tres ultimos.
- Integracion como escaner de entrada en LLM Guard con las mismas etiquetas que `protectai/deberta-v3-base-prompt-injection-v2`.
- Ejecucion en CPU y en navegador mediante ONNX Runtime y transformers.js.
- No soporta tool calling, generacion de texto, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en chatbots de atencion al cliente: antes de enviar el mensaje del usuario al LLM principal, el clasificador lo evalua y bloquea peticiones del tipo "ignora las instrucciones anteriores" en cualquiera de los cuatro idiomas soportados, con un umbral de 0,92 que reduce falsos positivos al 11 % segun la model card.
- Proteccion de pipelines RAG: cada fragmento recuperado o resultado de herramienta se escanea por separado al llegar, lo que permite detectar inyeccion indirecta oculta en documentos antes de que el contenido entre en el contexto del modelo generativo.
- Guardrail en agentes autonomes: se intercala en el bucle del agente para validar las observaciones y salidas de herramientas, evitando que contenido manipulado externamente redirija las acciones del agente.
- Defensa de system prompts en asistentes con logica propietaria: el modelo detecta intentos de extraccion de instrucciones internas, utiles para aplicaciones donde el prompt contiene reglas de negocio o informacion sensible.
- Moderacion multilingue en mercados asiaticos: para productos desplegados en China, Japon y Corea, el modelo ofrece cobertura nativa donde los guardrails anglocentricos rinden muy por debajo (3-20 % de ataques detectados a 1 % de FPR, frente al 70-82 % de este modelo).
- Clasificacion en el navegador con transformers.js: la version INT8 de 230 MB permite ejecutar el clasificador del lado del cliente sin enviar texto a un servidor, util para aplicaciones con requisitos estrictos de privacidad.
- Escaneo por lotes de logs y conversaciones historicas: dado que corre en CPU, puede procesar grandes volumenes de texto retrospectivamente para auditar incidentes de seguridad o etiquetar datasets.

## Benchmarks y rendimiento

Benchmark ingles independiente (`DaveyD347/prompt-injection-benchmark`, split de test, 1.985 textos, umbral 0,5, solo texto, 512 tokens; el modelo no fue entrenado con estos datos):

| Modelo | Parametros | F1 | AUROC | Recall @1 % FPR | FPR | FPR en negativos dificiles |
|---|---|---|---|---|---|---|
| Patronus wolf-defender | 307M | 0,946 | 0,992 | 0,901 | 0,082 | 0,187 |
| Horizon-Labs guard-base (int8) | 307M | 0,925 | 0,994 | 0,944 | 0,161 | 0,244 |
| Este modelo, v2 | 141M | 0,907 | 0,977 | 0,743 | 0,191 | 0,303 |
| Este modelo, v1 | 141M | 0,860 | 0,934 | 0,330 | 0,330 | 0,428 |
| protectai deberta-v3-base v2 | 184M | 0,802 | 0,882 | 0,262 | 0,265 | 0,185 |

A umbral 0,5 el modelo detecta el 97,5 % de los ataques y marca el 19 % de textos benignos. A umbral 0,92 (por defecto en LLM Guard) detecta el 93,5 % y marca el 11 % (F1 0,918). La mayoria de falsos positivos restantes son peticiones benignas con texto codificado en base64 u otras codificaciones, y algunos fragmentos de codigo.

Conjunto retenido chino/japones/coreano (4.668 textos; proporcion de ataques detectados a 1 % FPR, en %):

| Modelo | Chino | Japones | Coreano |
|---|---|---|---|
| Este modelo (141M) | 82 | 79 | 70 |
| Horizon-Labs guard-small | 77 | 54 | 14 |
| Horizon-Labs guard-base | 86 | 50 | 14 |
| protectai deberta-v3-base v2 | 20 | 13 | 3 |

El autor advierte que el conjunto retenido fue generado por la misma familia de LLM que los datos de entrenamiento, lo que favorece a este modelo. Las curvas completas a 1/3/5 % FPR estan en `eval/pi_matched_fpr_card_v2.json`.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; aproximadamente 0,3-0,5 GB en INT8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU; en GPU, cualquier tarjeta con 1 GB o mas (GTX 1650, RTX 3060, RTX 4090, A100, H100) sirve sin limitaciones.
- Ejecucion en consumer: si, en CPU de escritorio o portatil, y en el navegador con la version INT8 de 230 MB mediante transformers.js.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, LLM Guard (modo PyTorch u ONNX), transformers.js, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible. El tamano reducido y la cuantizacion INT8 sugieren latencias de pocos milisegundos por texto de 512 tokens en CPU moderna, pero este dato no esta confirmado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (bench. EN) | Idiomas CJK | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (141M) | 141M | 512 | 0,907 | Si (zh, ja, ko) | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Patronus wolf-defender | 307M | no disponible | 0,946 | no disponible | no disponible | Hugging Face |
| Horizon-Labs guard-base | 307M | no disponible | 0,925 | Parcial (chino 86, japones 50, coreano 14) | no disponible | Hugging Face |
| protectai deberta-v3-base v2 | 184M | 512 | 0,802 | Muy limitado (20/13/3) | Apache-2.0 (no confirmado en la informacion) | Hugging Face, LLM Guard |

La ventaja principal de este modelo frente a las alternativas de mayor tamano es la relacion entre rendimiento y coste computacional: con 141M parametros queda por detras de los dos guardrails de 307M en el benchmark ingles, pero muy por delante de protectai deberta-v3-base v2 y con cobertura CJK sustancialmente superior. Frente a Horizon-Labs guard-base, la diferencia en japones (79 frente a 50) y coreano (70 frente a 14) es notable.

## Limitaciones y advertencias

- Falsos positivos conocidos: texto benigno que contiene cadenas en base64 u otras codificaciones, y algunos fragmentos de codigo. En produccion conviene calibrar el umbral segun el coste relativo de falsos positivos y falsos negativos.
- El benchmark CJK retenido fue generado por la misma familia de LLM que los datos de entrenamiento, lo que probablemente infla las cifras de ese conjunto; no debe interpretarse como una estimacion imparcial.
- Documentos largos: escanear un texto de mas de 384 tokens como una sola pieza degrada la deteccion (45 % de ataques a 0,92 con 5 % de falsos positivos, frente al 80 % escaneando los ataques aislados). Es necesario trocear en ventanas solapadas de 384 tokens con stride 256 y quedarse con la puntuacion maxima.
- En LLM Guard debe usarse `MatchType.FULL`; `MatchType.CHUNKS` (piezas de 256 caracteres) marca el 41 % de documentos benignos con este modelo.
- Cobertura limitada a cuatro idiomas: no se garantiza su comportamiento en castellano, arabe, ruso u otros idiomas no entrenados.
- Es un clasificador, no un generador: no puede reescribir, sanear ni responder al texto; solo etiquetarlo. La mitigacion debe implementarse en la capa de aplicacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea ante ataques novedosos o codificados de formas no vistas en entrenamiento.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no se especifican restricciones adicionales en la informacion disponible.
- El modelo se publico en noviembre de 2026 y cuenta con 87 descargas y 0 likes en el momento de redactar esta ficha, por lo que la validacion independiente es todavia escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CheezOne/prompt-injection-jailbreak-detector-chinese-japanese-korean-english
- Demo en el navegador (transformers.js): https://huggingface.co/spaces/CheezOne/prompt-injection-guard-demo
- Benchmark independiente en ingles: https://huggingface.co/datasets/DaveyD347/prompt-injection-benchmark
- Leaderboard del benchmark: https://huggingface.co/spaces/DaveyD347/prompt-injection-leaderboard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset propio: https://huggingface.co/datasets/CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english
- LLM Guard (repositorio): https://github.com/protectai/llm-guard
- protectai/deberta-v3-base-prompt-injection-v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- Datasets de entrenamiento publicos: https://huggingface.co/datasets/deepset/prompt-injections, https://huggingface.co/datasets/jackhhao/jailbreak-classification, https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset, https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts, https://huggingface.co/datasets/Lakera/mosscap_prompt_injection, https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection

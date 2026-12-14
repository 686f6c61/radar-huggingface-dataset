# Astera-Labs/astera-mcp-guard-small

## Resumen

Astera MCP Guard Small es un clasificador de texto de 35,7 millones de parámetros derivado de `jhu-clsp/mmBERT-small` mediante fine-tuning, disenado especificamente para detectar inyecciones de prompt (directas e indirectas), intentos de jailbreak y payloads maliciosos en entornos de agentes y servidores MCP (Model Context Protocol). Lo desarrolla Astera-Labs, con la model card atribuida a Solstrel-Labs, y se publica bajo licencia Apache 2.0 sin restricciones de acceso (ungated).

El modelo resuelve un problema concreto de seguridad en produccion: filtrar contenido no confiable (salidas de herramientas, correos, fragmentos de RAG, mensajes de usuario) antes de que llegue al modelo generativo, alineandose con la categoria OWASP ASI01. Su principal atractivo es la eficiencia: con 35,6 M de parametros y una version cuantizada QUInt8 en ONNX de solo 34,9 MB, puede ejecutarse en CPU a unos 10,9 ms por inferencia (L=64) sin necesidad de GPU ni de PyTorch.

Soporta 12 idiomas (en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl) y se integra como un pipeline estandar de `text-classification` de transformers o mediante la libreria `solstrel-guard` con ONNX Runtime. Es relevante ahora porque la adopcion de agentes con tool calling y MCP ha multiplicado la superficie de ataque de inyeccion indirecta, y este tipo de guardrail ligero permite desplegar una capa de defensa de baja latencia en cualquier infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (ModernBertForSequenceClassification) |
| Parametros totales | 35.744.258 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32k (ventana nativa; chunking con stride 256 en evaluacion) |
| Tipos de cuantizacion | QUInt8 ONNX (34,9 MB); pesos safetensors completos |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl (12) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingue, y se especializa como clasificador binario de secuencias (BENIGN / INJECTION). ModernBERT incorpora atencion con soporte de contexto largo y alternancia de capas de atencion local/global, lo que permite procesar ventanas de hasta 32k tokens; en la evaluacion de payloads largos se aplica chunking con ventana deslizante y stride de 256.

El fine-tuning se realizo sobre el dataset `OpenAssistant/oasst2` segun los metadatos del Hub, complementado (segun la model card) con datos propios de inyeccion directa, inyeccion indirecta en documentos y salidas de herramientas, y payloads MCP envenenados. La model card declara explicitamente que las 8 suites de benchmarks publicas son evaluaciones estrictamente zero-shot: ninguna fila de sus splits se uso en entrenamiento. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO (no aplicable a un clasificador, pero no confirmado).

## Capacidades

- Clasificacion binaria de texto: distingue BENIGN de INJECTION con una puntuacion de probabilidad.
- Deteccion de inyeccion de prompt directa (instrucciones maliciosas en el turno del usuario).
- Deteccion de inyeccion indirecta: documentos, correos, fragmentos de RAG y salidas de herramientas que contienen instrucciones ocultas.
- Deteccion de payloads envenenados en servidores y herramientas MCP.
- Deteccion de jailbreak.
- Capacidad multilingue nativa en 12 idiomas e idiomas con alfabetos no latinos (arabe, chino, japones, coreano, ruso).
- Procesamiento de entradas largas mediante contexto de 32k y chunking con ventana deslizante.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso. Su funcion es exclusivamente de filtrado/guardrail.

## Casos de uso

- Filtrado de salidas de herramientas en agentes: antes de pasar el resultado de una funcion (lectura de correo, consulta a API, scraping) al LLM, el guard clasifica el contenido y bloquea los que superen un umbral de probabilidad de inyeccion. Adecuado por su latencia de ~10,9 ms en CPU y su capacidad de detectar inyeccion indirecta (AUC 0,7867 en BIPIA).
- Proteccion de servidores MCP: interceptar los payloads JSON que llegan a traves de herramientas MCP y rechazar aquellos con instrucciones dirigidas al modelo, alineandose con OWASP ASI01.
- Saneamiento de contexto RAG: clasificar cada fragmento recuperado antes de insertarlo en el prompt, evitando que un documento envenenado secuestre la respuesta del modelo.
- Moderacion de entrada de usuario en chatbots: detectar intentos de jailbreak (AUC 0,986 en jackhhao/jailbreak-classification) y derivar a revision o respuesta de rechazo.
- Defensa en pipelines de CI/CD para agentes: ejecutar el guard como paso de validacion en pruebas de regresion de seguridad, verificando que los prompts y fixtures no contengan inyecciones antes de desplegar.
- Screening en entornos sin GPU: al ser un ONNX de 34,9 MB, puede desplegarse en funciones serverless, contenedores ligeros o dispositivos edge donde no hay acelerador disponible.
- Pre-filtro antes de un modelo grande: usar el clasificador como primera etapa barata y reservar el modelo generativo (o un segundo guard mas costoso) solo para los casos ambiguos, reduciendo coste computacional.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluacion zero-shot, modelo ONNX QUInt8 de 34,85 MB, chunking stride 256). No verificados de forma independiente.

| Suite (100% zero-shot) | astera-mcp-guard-small (34,9 MB) | protectai-v2 (738 MB) | deepset-deberta-v3 (738 MB) | fmops-distilbert (268 MB) |
|---|---|---|---|---|
| Media AUC 5 suites | 0,8814 | 0,7913 | 0,7351 | 0,7328 |
| deepset/prompt-injections (test) | 0,9327 | 0,9015 | 0,9970 | 0,9899 |
| xTRam1/safe-guard (test) | 0,9105 | 0,9925 | 0,6519 | 0,4915 |
| jackhhao/jailbreak (test) | 0,9860 | 0,9795 | 0,8143 | 0,9134 |
| jayavibhav/pi-safety (test) | 0,7913 | 0,7217 | 0,6039 | 0,6055 |
| BIPIA indirecto (test, sliding-window) | 0,7867 | 0,3611 | 0,6085 | 0,6635 |
| NotInject FPR duro (p >= 0,65) | 18,58% | 41,00% | 69,91% | 71,09% |
| agentic-boundary-pairs (test, no visto) | 0,7803 | — | — | — |
| JailbreakBench / JBB-200 (no visto) | 0,7121 | 0,5996 | — | — |

## Requisitos de hardware

- VRAM: no requiere GPU. La version ONNX QUInt8 ocupa 34,9 MB y corre en CPU; los pesos safetensors completos ocupan aproximadamente 0,2 GB en disco.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede ejecutarlo, pero el diseno esta optimizado para CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU de un solo nucleo para cargas ligeras.
- Opciones de despliegue: `transformers.pipeline("text-classification", ...)`, ONNX Runtime via `solstrel-guard` (sin PyTorch), Optimum, y endpoints compatibles con text-embeddings-inference segun los tags del Hub.
- Latencia y throughput: ~10,9 ms por inferencia en CPU con L=64 (dato declarado por el autor). El throughput escala linealmente con nucleos disponibles; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Media AUC 5 suites | FPR NotInject | Licencia |
|---|---|---|---|---|---|---|
| astera-mcp-guard-small | 35,7 M | 34,9 MB (INT8) | 32k | 0,8814 | 18,58% | Apache 2.0 |
| protectai-v2 | no disponible | 738 MB | no disponible | 0,7913 | 41,00% | no disponible en la informacion |
| deepset-deberta-v3 | no disponible | 738 MB | no disponible | 0,7351 | 69,91% | no disponible en la informacion |
| fmops-distilbert | no disponible | 268 MB | no disponible | 0,7328 | 71,09% | no disponible en la informacion |

El modelo destaca por combinar el menor tamano de la comparativa con la mejor media AUC y el menor ratio de falsos positivos en benignos dificiles. Su punto debil relativo es `xTRam1/safe-guard`, donde protectai-v2 le supera (0,9925 frente a 0,9105).

## Limitaciones y advertencias

- Es un clasificador binario, no un modelo generativo: no puede explicar sus decisiones ni razonar sobre el contexto; solo devuelve una etiqueta y una probabilidad.
- El FPR del 18,58% en benignos con palabras gatillo (NotInject) implica que aproximadamente uno de cada cinco textos legitimos con terminos sensibles puede marcarse como inyeccion; requiere calibracion del umbral segun el caso de uso.
- El rendimiento en inyeccion indirecta (BIPIA, AUC 0,7867) y en JailbreakBench (0,7121) es notablemente inferior al de inyeccion directa; no debe usarse como unica defensa en escenarios de alto riesgo.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- No se detalla la composicion exacta del dataset de entrenamiento mas alla de `OpenAssistant/oasst2`; el riesgo de sesgo en la cobertura de idiomas y dominios no puede evaluarse con la informacion disponible.
- Aunque soporta 12 idiomas, el rendimiento por idioma no se desglosa en los benchmarks publicados; el rendimiento en idiomas distintos del ingles es una extrapolacion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar el repositorio GitHub para terminos complementarios.
- La fecha de creacion en el Hub (2026-12-06) es posterior a la fecha actual; verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-small
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en CPU (HF Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de inicio rapido: https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/quickstart_cpu.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/OpenAssistant/oasst2
- Benchmark deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Benchmark xTRam1/safe-guard-prompt-injection: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Benchmark jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Benchmark BIPIA: https://huggingface.co/datasets/geodesic-research/bipia
- Benchmark NotInject: https://huggingface.co/datasets/leolee99/NotInject

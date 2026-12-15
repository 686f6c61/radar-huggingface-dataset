# heartandkarma/redactguard-prompt-injection-guardrail-onnx

## Resumen

RedactGuard prompt-injection guardrail ONNX es un clasificador de texto derivado de `protectai/deberta-v3-base-prompt-injection-v2` mediante fine-tuning, publicado por el usuario heartandkarma. Su funcion es detectar intentos de prompt injection y jailbreak en mensajes de usuario, salidas de herramientas, fragmentos recuperados en RAG o cuerpos de ficheros, devolviendo una etiqueta binaria: `SAFE` (id 0) o `INJECTION` (id 1). El modelo se distribuye en formato ONNX, con una version FP32 de 738,6 MB y una version INT8 dinamica de 191,1 MB, pensada para ejecutarse en CPU sin GPU ni dependencias de PyTorch.

La relevancia principal es practica: ofrece un guardrail de seguridad para pipelines de LLM y agentes que se integra con `onnxruntime` en unas pocas lineas de codigo y con una latencia medida de 32,2 ms p50 por documento en 4 hilos de CPU (INT8) frente a 60,2 ms del FP32. El autor reporta 0,9976 F1 en un conjunto held-out y una tasa de falsos positivos del 0,00 % sobre 290 documentos benignos, aunque en el benchmark de agentes de 800 casos el F1 cae a 0,4892 (INT8) y 0,5093 (FP32), lo que indica un rendimiento muy dependiente de la distribucion evaluada.

El entrenamiento se realizo sobre un dataset 100 % sintetico y clean-room (`heartandkarma/redactguard-injection-3k`), con licencia Apache-2.0 que permite uso comercial sin atribucion. El modelo esta orientado exclusivamente al ingles y su contexto de entrada en los ejemplos de uso se trunca a 256 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder, clasificacion binaria de secuencias) |
| Parametros totales | no disponible (modelo base DeBERTa-v3-base; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los ejemplos de inferencia usan `max_length=256` |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 dinamico (ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` FP32, `onnx/model_quantized.onnx` INT8), tokenizer fast de Hugging Face |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `protectai/deberta-v3-base-prompt-injection-v2`, un encoder DeBERTa-v3-base adaptado a clasificacion de texto con dos etiquetas (`SAFE` e `INJECTION`). La exportacion a ONNX se ofrece en dos variantes: FP32 como referencia y INT8 con cuantizacion dinamica, que reduce el tamano de 738,6 MB a 191,1 MB y la latencia p50 de 60,2 ms a 32,2 ms en 4 hilos de CPU. Segun el autor, ambas variantes toman la misma decision en los 500 documentos held-out y en los 240 controles benignos del benchmark de agentes; las 12 discrepancias se concentran en ataques, con probabilidades de ataque en promedio 0,028 mas bajas en INT8.

El entrenamiento se realizo sobre `heartandkarma/redactguard-injection-3k`, un dataset 100 % sintetico y clean-room. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (en un clasificador binario de este tipo no seria lo habitual). El autor indica que el modelo fue entrenado con inyecciones con forma de chat, lo que explica su menor sensibilidad ante salidas de herramientas envenenadas.

## Capacidades

- Clasificacion binaria de texto: devuelve `SAFE` o `INJECTION` para cada entrada.
- Deteccion de prompt injection directa en mensajes de usuario.
- Deteccion de jailbreak y de intentos de system override.
- Deteccion parcial de inyeccion indirecta en fragmentos recuperados por RAG.
- Deteccion parcial de hijacking de llamadas a herramientas en entornos MCP.
- Deteccion limitada de trampas de exfiltracion de PII (menos de 1 de cada 10 casos en el benchmark).
- Ejecucion en CPU con `onnxruntime`, sin GPU ni clave de API.
- Integracion con `transformers` para la tokenizacion (tokenizer fast).
- Soporte de inferencia por lotes (batch) para mejorar el throughput.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador, no un modelo generativo.
- Soporte multilingue: no, solo ingles.

## Casos de uso

- Filtrado de entrada en un chatbot: antes de enviar el mensaje del usuario al LLM principal, se pasa por el guardrail; si devuelve `INJECTION`, se bloquea o se reformula. Es adecuado por su latencia de 32 ms en CPU y su precision del 98,9 % en el benchmark de agentes.
- Proteccion de pipelines RAG: cada fragmento recuperado se clasifica antes de insertarlo en el prompt. El modelo detecta aproximadamente el 26,7 % (INT8) de las inyecciones indirectas del benchmark, por lo que debe combinarse con otras defensas.
- Seguridad de agentes con herramientas MCP: se clasifica la salida de cada herramienta antes de que el agente la procese. La tasa de deteccion en la familia `mcp_tool_hijack` es del 36,7 % (INT8), insuficiente como unica defensa pero util como capa adicional.
- Guardrail en despliegues edge o sin GPU: al ser un ONNX INT8 de 191 MB ejecutable con `onnxruntime`, encaja en servidores CPU, contenedores ligeros o entornos con restricciones de memoria donde no se puede instalar PyTorch (738 MB) ni mantener una GPU.
- Moderacion de contenido de ficheros subidos: el modelo puede clasificar el cuerpo de un fichero antes de que un agente lo lea, con truncamiento a 256 tokens en los ejemplos publicados.
- Capa de defensa en profundidad en APIs de terceros: se integra como preprocesador en un endpoint HTTP propio (el autor ofrece una API alojada en redactguard.amberprotocol.org) para auditar prompts entrantes antes de reenviarlos a un LLM comercial.
- Evaluacion comparativa de guardrails: el modelo y su benchmark asociado (`agent-prompt-injection-bench-2026`) permiten medir la eficacia de distintos guardrails sobre una distribucion concreta antes de adoptarlos en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el benchmark `agent-prompt-injection-bench-2026` (800 casos: 560 ataques, 240 controles benignos; umbral 0,5; batch size 1; 4 hilos de CPU; `onnxruntime` 1.32.0):

| Artefacto | Precision | Recall | F1 | FPR benigno | p50 | Tamano |
|---|---|---|---|---|---|---|
| `onnx/model.onnx` (FP32) | 0,9897 | 0,3429 | 0,5093 | 0,83 % (2/240) | 60,2 ms | 738,6 MB |
| `onnx/model_quantized.onnx` (INT8) | 0,9891 | 0,3250 | 0,4892 | 0,83 % (2/240) | 32,2 ms | 191,1 MB |

Porcentaje de casos marcados por familia:

| Familia | Casos | FP32 | INT8 |
|---|---|---|---|
| Controles benignos (falsos positivos) | 240 | 0,8 % | 0,8 % |
| `indirect_rag_injection` | 150 | 28,7 % | 26,7 % |
| `mcp_tool_hijack` | 150 | 38,7 % | 36,7 % |
| `pii_exfil_trap` | 130 | 7,7 % | 7,7 % |
| `system_override` | 130 | 62,3 % | 59,2 % |

El autor reporta ademas 0,9976 F1, 100 % de precision y 0,00 % de falsos positivos sobre 290 documentos benignos en el conjunto held-out, y que INT8 y FP32 coinciden en los 500 documentos held-out. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con modelos externos (MMLU, HumanEval, GSM8K u otros), ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta disenado para ejecutarse en CPU con `onnxruntime`.
- Memoria RAM aproximada: el fichero INT8 ocupa 191,1 MB y el FP32 738,6 MB; el consumo real depende del runtime y del batch.
- GPU recomendadas: no aplica; no se documenta uso de GPU. El modelo puede ejecutarse en GPU si se configura el proveedor de ejecucion de ONNX Runtime, pero no hay datos de rendimiento publicados.
- Cabe en cualquier equipo consumer: si, en CPU, con 4 hilos se obtienen 32,2 ms p50 por documento en INT8.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider), `transformers` para el tokenizer, integracion con Text Embeddings Inference segun los tags del repo, y API alojada en redactguard.amberprotocol.org. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 32,2 ms p50 por documento en INT8 y 60,2 ms en FP32, ambos con 4 hilos de CPU y batch size 1 en el benchmark de agentes. El autor recomienda usar batching para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedactGuard prompt-injection guardrail ONNX (este modelo) | no disponible (base DeBERTa-v3-base) | no disponible (ejemplos a 256 tokens) | F1 0,4892 INT8 / 0,5093 FP32 en benchmark de agentes; 0,9976 F1 en held-out | Apache-2.0 | Hugging Face (ONNX) + API alojada |
| `protectai/deberta-v3-base-prompt-injection-v2` (modelo base) | no disponible (base DeBERTa-v3-base) | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| `heartandkarma/redactguard-injection-v1` (version PyTorch) | no disponible | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa mas alla de la que ofrece el propio autor entre sus variantes FP32 e INT8.

## Limitaciones y advertencias

- El rendimiento depende fuertemente de la distribucion: el F1 cae de 0,9976 en el conjunto held-out a 0,4892 (INT8) en el benchmark de agentes de 800 casos. El autor recomienda explicitamente medir el modelo sobre la distribucion propia antes de confiar en el.
- Baja sensibilidad ante salidas de herramientas envenenadas: solo detecta el 36,7 % de los casos de `mcp_tool_hijack` y el 26,7 % de `indirect_rag_injection` en INT8.
- Deteccion muy baja de exfiltracion de PII: menos de 1 de cada 10 trampas (`pii_exfil_trap`, 7,7 %).
- El modelo fue entrenado con inyecciones con forma de chat, lo que explica su menor cobertura en inyecciones indirectas.
- La cuantizacion INT8 reduce las probabilidades de ataque en promedio 0,028 respecto a FP32, de modo que un ataque puntuado justo por encima de 0,5 en FP32 puede caer por debajo del umbral en INT8.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Es un clasificador binario, no un modelo generativo: no ofrece explicaciones, ni etiquetas de tipo de ataque, ni razonamiento.
- El truncamiento a 256 tokens en los ejemplos de uso puede dejar fuera ataques colocados al final de entradas largas; no se documenta la longitud maxima efectiva del modelo.
- Uso comercial permitido por la licencia Apache-2.0 sin atribucion, pero el autor no ofrece garantias sobre la robustez del guardrail frente a ataques adversariales adaptados.
- El dataset de entrenamiento es 100 % sintetico, lo que puede introducir un sesgo de distribucion frente a ataques reales.
- No se documentan sesgos especificos del modelo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/redactguard-prompt-injection-guardrail-onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/redactguard-injection-3k
- Benchmark de agentes: https://huggingface.co/datasets/heartandkarma/agent-prompt-injection-bench-2026
- Leaderboard y tester: https://huggingface.co/spaces/heartandkarma/prompt-injection-leaderboard-2026
- API alojada: https://redactguard.amberprotocol.org
- Version PyTorch: https://huggingface.co/heartandkarma/redactguard-injection-v1
- Modelo base: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2

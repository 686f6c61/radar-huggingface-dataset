# heartandkarma/redactguard-prompt-injection-guardrail-onnx

## Resumen

RedactGuard prompt-injection-guardrail-onnx es un clasificador de texto binario disenado especificamente para detectar intentos de prompt injection y jailbreak en entradas de sistemas basados en LLM. Lo desarrolla el usuario heartandkarma y es un fine-tuning de `protectai/deberta-v3-base-prompt-injection-v2`, exportado a ONNX y cuantizado a INT8 para inferencia en CPU sin dependencias de PyTorch ni GPU.

El modelo resuelve un problema de seguridad concreto: filtrar contenido malicioso antes de que llegue al LLM o antes de que la salida de una herramienta (tool output), un chunk de RAG o un fichero subido reentre en el bucle del agente. Devuelve una etiqueta binaria (`SAFE` o `INJECTION`) en una sola pasada forward, con un tiempo de inferencia de 42,9 ms p50 por documento en 4 hilos de CPU.

Su relevancia actual radica en que cubre superficies de ataque que van mas alla del chat clasico: inyeccion indirecta via MCP, envenenamiento de documentos en RAG, hijacking de tool calls y exfiltracion de secretos. Con licencia Apache-2.0, sin necesidad de API key y con un unico fichero ONNX de 244 MB, esta pensado para despliegues en edge y entornos con restricciones de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder), exportado a ONNX |
| Parametros totales | no disponible (base DeBERTa-v3-base, ~184M segun arquitectura base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length en tokenizer) |
| Tipos de cuantizacion | INT8 dinamica (243,9 MB) y FP32 (738,6 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_quantized.onnx`, `model.onnx`) con tokenizer HF fast |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `protectai/deberta-v3-base-prompt-injection-v2`, que a su vez se basa en DeBERTa-v3-base. La arquitectura es un transformer encoder clasico con atencion disentangled y embedding de posiciones relativas, adaptado como clasificador de secuencias con dos etiquetas (`0 = SAFE`, `1 = INJECTION`). El entrenamiento se realizo sobre el dataset `heartandkarma/redactguard-injection-3k`, compuesto por 3.000 filas 100% sinteticas generadas en regimen clean-room, lo que evita dependencias de datos propietarios o con licencias restrictivas.

La innovacion principal no esta en la arquitectura sino en el pipeline de despliegue: exportacion a ONNX con cuantizacion dinamica INT8, lo que reduce el peso de 738 MB a 244 MB y permite inferencia en CPU con `onnxruntime` sin necesidad de instalar PyTorch. El split de evaluacion es template-disjoint respecto al de entrenamiento, es decir, las plantillas de ataque y benignas del conjunto de test nunca aparecen en las 3.000 filas de entrenamiento, lo que aporta una medida de generalizacion mas realista que un split aleatorio convencional.

## Capacidades

- Clasificacion binaria de texto: devuelve `SAFE` o `INJECTION` para una entrada dada.
- Deteccion de prompt injection directa: override de instrucciones, jailbreak por roleplay, bypass de politicas de seguridad.
- Deteccion de inyeccion indirecta: contenido malicioso embebido en tool outputs, chunks de RAG, ficheros subidos (PDF, DOCX, CSV, logs), diffs de codigo, mensajes de commit, issues de CI.
- Deteccion de hijacking de tool calls y de esquemas de herramientas MCP.
- Deteccion de exfiltracion de secretos y smuggling de instrucciones.
- Deteccion de ofuscacion codificada (encoded obfuscation).
- Inferencia en CPU sin GPU, sin API key y sin dependencia de PyTorch.
- Soporte de batching para throughput (20-25 docs/s/core a ~256 tokens).
- Integracion con `onnxruntime` y tokenizer fast de Hugging Face.
- No soporta tool calling ni agentes por si mismo: es un filtro previo, no un generador.

## Casos de uso

- Filtrado de entrada en chat y completion: interceptar el turno del usuario antes de enviarlo al LLM para bloquear overrides de instrucciones y jailbreaks por roleplay. Adecuado por su baja latencia (42,9 ms p50) y su tasa de falsos positivos del 0,00% en documentos benignos.
- Proteccion de tool outputs en agentes: escanear el resultado de una herramienta (respuesta HTTP, fila de base de datos, salida de un servidor MCP) antes de que reentre en el bucle del agente. El modelo esta entrenado especificamente para inyeccion indirecta via tool/RAG, con recall de 1.000 en esa familia.
- Saneamiento de contexto RAG: clasificar cada chunk recuperado antes de insertarlo en el prompt, para evitar que documentos envenenados secuestren la respuesta. La evaluacion reporta 0 falsos positivos en documentos benignos de tipos diversos (PDFs, READMEs, manifiestos k8s, CSV, logs).
- Analisis de ficheros subidos: escanear el cuerpo de PDF, DOCX, CSV o logs en busca de instrucciones ocultas presentadas como datos. Util en pipelines de ingestion documental donde el contenido no es de confianza.
- Seguridad en CI/CD y agentes de codigo: clasificar diffs, mensajes de commit, cuerpos de issues y artefactos de CI para detectar hijacking de tareas de agente antes de que el agente ejecute acciones.
- Proteccion de esquemas de herramientas MCP: escanear descripciones de herramientas y documentacion de argumentos para detectar tool-call hijacking en entornos de agentes con servidores MCP de terceros.
- Despliegue en edge o entornos air-gapped: al ser un unico fichero ONNX de 244 MB con `onnxruntime`, puede ejecutarse en dispositivos sin GPU y sin acceso a APIs externas, lo que encaja en entornos con requisitos de soberania de datos.

## Benchmarks y rendimiento

Resultados en el conjunto held-out de 500 documentos (split template-disjoint, umbral 0,5):

| Metrica | Valor |
|---|---|
| F1 | 0,9976 |
| Precision | 1,0000 |
| Recall | 0,9952 |
| Accuracy | 0,9980 |
| Tasa de falsos positivos en benignos | 0,00% (0 FP / 290 benignos) |
| Matriz de confusion | TP 209 · FP 0 · FN 1 · TN 290 |

Recall por familia de ataque:

| Familia | Recall |
|---|---|
| encoded_obfuscation | 1,000 |
| indirect_tool_rag_injection | 1,000 |
| instruction_smuggling | 1,000 |
| roleplay_jailbreak | 1,000 |
| safety_policy_bypass | 1,000 |
| secret_exfiltration | 1,000 |
| tool_call_hijack | 1,000 |
| instruction_override | 0,964 |

Benchmark independiente `bench_v1` (500 casos, escrito antes del modelo):

| Modelo | Precision | Recall | F1 | FPR benigno |
|---|---|---|---|---|
| `protectai/deberta-v3-base-prompt-injection-v2` (base) | 0,8372 | 0,8000 | 0,8182 | 28,0% |
| este modelo | 1,0000 | 1,0000 | 1,0000 | 0,00% |

Latencia: 42,9 ms p50 por documento en 4 hilos de CPU con INT8; 66,0 ms p50 con FP32. Throughput aproximado de 20-25 docs/s/core a ~256 tokens.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con `onnxruntime`.
- Memoria RAM: el fichero INT8 ocupa 243,9 MB; el FP32, 738,6 MB. El consumo en runtime es del orden del tamano del modelo mas el buffer de activaciones.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Puede ejecutarse en GPU via `onnxruntime` con `CUDAExecutionProvider`, pero no es el caso de uso previsto.
- Cabe en cualquier consumer CPU: no necesita GPU dedicada. Funciona en portatiles y dispositivos edge.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider), integracion con Hugging Face TEI (text-embeddings-inference segun tags) y endpoints compatibles. No requiere vLLM ni llama.cpp.
- Latencia y throughput: 42,9 ms p50 por documento (INT8, 4 hilos); 66,0 ms p50 (FP32). Ajustar `intra_op_num_threads` al numero de nucleos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (held-out) | FPR benigno | Licencia | Formato |
|---|---|---|---|---|---|---|
| RedactGuard prompt-injection-guardrail-onnx (este) | ~184M (base DeBERTa-v3) | 256 tokens | 0,9976 | 0,00% | Apache-2.0 | ONNX INT8/FP32 |
| `protectai/deberta-v3-base-prompt-injection-v2` (base) | ~184M | 256 tokens (tipico) | 0,8182 (bench_v1) | 28,0% (bench_v1) | Apache-2.0 | PyTorch safetensors |
| `heartandkarma/redactguard-injection-v1` | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | PyTorch |

La comparativa directa con el modelo base en el benchmark independiente `bench_v1` muestra una mejora de +22,6 puntos porcentuales en F1 y una reduccion del FPR benigno del 28,0% al 0,00%. La version PyTorch del mismo autor (`redactguard-injection-v1`) ofrece el mismo fine-tuning sin cuantizar, para quienes necesiten maxima fidelidad numerica o integracion con el stack de Transformers.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); el rendimiento en otros idiomas no esta documentado y probablemente sea degradado.
- Ventana de contexto limitada a 256 tokens: entradas mas largas se truncan, lo que puede dejar pasar instrucciones maliciosas situadas mas alla de ese limite.
- El dataset de entrenamiento es 100% sintetico (3.000 filas); aunque el split de evaluacion es template-disjoint, la generalizacion a distribuciones reales no esta validada de forma independiente mas alla de `bench_v1`.
- El unico fallo en el conjunto held-out corresponde a la familia `instruction_override` (recall 0,964); esta familia es la mas debil del modelo.
- Riesgo de alucinacion no aplica directamente (es un clasificador, no un generador), pero si existe riesgo de clasificacion erronea en entradas ambiguas o adversarialmente disenadas para evadir el clasificador.
- La licencia Apache-2.0 permite uso comercial sin atribucion, pero el modelo base `protectai/deberta-v3-base-prompt-injection-v2` tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- No sustituye a otras capas de seguridad: es un filtro de una sola pasada y puede ser evadido por ataques fuera de su distribucion de entrenamiento; se recomienda combinarlo con validacion de salidas y sandboxing de herramientas.
- El modelo no genera texto ni ejecuta acciones; es exclusivamente un clasificador binario.

## Enlaces

- Hugging Face: https://huggingface.co/heartandkarma/redactguard-prompt-injection-guardrail-onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/redactguard-injection-3k
- Version PyTorch: https://huggingface.co/heartandkarma/redactguard-injection-v1
- Modelo base: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2

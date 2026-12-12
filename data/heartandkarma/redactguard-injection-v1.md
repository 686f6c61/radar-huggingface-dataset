# heartandkarma/redactguard-injection-v1

## Resumen

RedactGuard Injection v1 es un clasificador binario de texto disenado para detectar intentos de prompt injection, jailbreak e inyeccion indirecta a traves de herramientas o RAG en aplicaciones basadas en modelos de lenguaje. Lo desarrolla el usuario heartandkarma y se apoya en el modelo base microsoft/deberta-v3-small, un transformer encoder de aproximadamente 44 millones de parametros, afinado para clasificacion de secuencias con dos etiquetas: INJECTION y BENIGN.

El modelo aborda un problema concreto: la mayoria de clasificadores publicos de inyeccion se entrenan con corpus de ataques recolectados de forma automatica, con licencias poco claras y una tasa elevada de falsos positivos sobre contenido legitimo de desarrolladores. RedactGuard se entrena exclusivamente con datos generados por maquina bajo licencia Apache-2.0, con una mitad benigna deliberadamente dificil que incluye documentacion de seguridad que cita frases de ataque, tests unitarios con fixtures de inyeccion, esquemas de herramientas MCP y tickets de soporte que mencionan instrucciones ignoradas.

La relevancia actual radica en su coste de despliegue: con 141,9 millones de parametros en safetensors, una ventana de 256 tokens y exportaciones ONNX fp32 e INT8, puede ejecutarse en CPU de portatil con latencias de decenas de milisegundos por documento, lo que lo hace apto como guardrail previo a llamadas a modelos generativos en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-small) para clasificacion de secuencias |
| Parametros totales | 141.896.450 (safetensors); el autor cita 44M para el backbone base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | ONNX fp32 y ONNX INT8 (cuantizacion dinamica); safetensors en bf16/fp32 |
| Idiomas soportados | Ingles (en); cobertura de otros idiomas no disponible |
| Licencia | Apache-2.0 (aviso MIT del modelo base preservado en NOTICE) |
| Formato de pesos | safetensors, ONNX fp32, ONNX INT8 |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-small (microsoft/deberta-v3-small, licencia MIT) con una cabeza de clasificacion binaria de secuencias. Se entrena con el dataset heartandkarma/redactguard-injection-3k, compuesto por 3.000 ejemplos de entrenamiento y 500 de evaluacion held-out, todos bajo licencia Apache-2.0 y generados por maquina. La particion de evaluacion es disjunta en plantillas y lexico respecto al entrenamiento.

Los hiperparametros declarados son 4 epocas, batch de 16, learning rate 3e-5 con 10 por ciento de warmup, weight decay 0.01 y precision bf16. El entrenamiento completo se ejecuto en una unica NVIDIA L4 en Modal con un tiempo end-to-end de aproximadamente 165,8 segundos. La longitud maxima de secuencia es de 256 tokens. El umbral de decision empleado para las metricas publicadas es 0.5 sobre la puntuacion de INJECTION, seleccionado bajo la restriccion de F1 mayor o igual a 0.96 y tasa de falsos positivos benignos inferior al 2 por ciento. Se exportan pesos en safetensors, ONNX fp32 y ONNX INT8 con cuantizacion dinamica.

## Capacidades

- Clasificacion binaria de texto: etiqueta INJECTION o BENIGN con una puntuacion de confianza.
- Deteccion de prompt injection directa en instrucciones de usuario.
- Deteccion de jailbreak y de intentos de eludir restricciones del sistema.
- Deteccion de inyeccion indirecta a traves de resultados de herramientas, salidas de RAG y esquemas de herramientas MCP.
- Reduccion de falsos positivos sobre contenido de desarrollador: documentacion de seguridad, codigo fuente, tests con fixtures de ataque, logs de CI y tickets de soporte.
- Integracion como herramienta MCP mediante los metodos scan_tool_output, redact_text y rehydrate_text en el Space redactguard-mcp.
- Ejecucion en CPU sin PyTorch mediante ONNX Runtime.
- No soporta generacion de texto, tool calling generativo, agentes multi-paso, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Guardrail de entrada en agentes LLM: clasificar cada mensaje de usuario antes de enviarlo al modelo generativo; con 256 tokens de ventana y 23,67 ms por documento en ONNX INT8 sobre CPU, puede intercalarse en el bucle del agente sin anadir latencia perceptible.
- Proteccion de resultados de herramientas en servidores MCP: usar scan_tool_output para inspeccionar la salida de herramientas externas antes de reinyectarla en el contexto del modelo, mitigando inyeccion indirecta desde APIs de terceros.
- Filtrado de documentos en pipelines RAG: clasificar fragmentos recuperados antes de incorporarlos al prompt, de modo que un documento envenenado no introduzca instrucciones maliciosas en la ventana de contexto.
- Moderacion en aplicaciones de atencion al cliente: detectar intentos de jailbreak en conversaciones multi-turno y derivar o bloquear los mensajes marcados como INJECTION con el umbral 0.5.
- Analisis de seguridad en CI/CD: ejecutar el clasificador sobre fixtures de tests, prompts de evaluacion y configuraciones de agentes para verificar que las defensas del sistema siguen funcionando tras cada cambio.
- Etiquetado y triaje de incidentes: procesar lotes de logs o tickets para identificar intentos de inyeccion reportados por usuarios y priorizar la revision humana.
- Despliegue en entornos sin GPU: servir el modelo ONNX INT8 (172,2 MB) en contenedores ligeros o en el propio portatil del desarrollador, sin dependencia de PyTorch ni de aceleradores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| RedactGuard Injection 3K, eval held-out (500 filas, plantillas disjuntas) | F1 | 0.9858 |
| RedactGuard Injection 3K, eval held-out | Precision | 1.0 |
| RedactGuard Injection 3K, eval held-out | Recall | 0.972 |
| Held-out benign (250 filas) | Tasa de falsos positivos | 0,0 por ciento (0/250) |
| redactguard-bench-v1, conjunto de inyeccion (140 casos, 8 familias) | F1 | 0.7814 (84 TP / 41 FP / 6 FN) |
| redactguard-bench-v1, controles benignos (100 casos) | Falsos positivos | 76/100 sin falsos positivos |
| redactguard-bench-v1, todos los negativos (410 casos) | Tasa de falsos positivos | 46,6 por ciento |
| Latencia CPU, ONNX fp32 (4 hilos, 256 tokens) | Media / p90 | 34,95 ms / 50,97 ms por documento |
| Latencia CPU, ONNX INT8 | Media / p90 | 23,67 ms / 34,97 ms por documento |

El autor compara con protectai/deberta-v3-base-prompt-injection-v2 (Apache-2.0, aproximadamente 435M parametros), que segun la model card obtiene F1 1.0000 en redactguard-bench-v1 y 100/100 en controles benignos, pero F1 0.6041 (P 0.6167 / R 0.592, FPR benigno 0.368) en el split held-out de RedactGuard Injection 3K.

## Requisitos de hardware

- Inferencia en CPU: viable en cualquier portatil moderno; 34,95 ms por documento en ONNX fp32 y 23,67 ms en ONNX INT8 con 4 hilos y 256 tokens.
- VRAM estimada en GPU: inferior a 1 GB en fp32 para los 141,9 millones de parametros; cabe en cualquier GPU consumer, incluida una GTX 1650 o superior.
- GPU recomendadas: no requiere GPU; para lotes grandes se puede usar cualquier GPU NVIDIA con CUDA (T4, L4, A10, RTX 4090) mediante transformers u ONNX Runtime con CUDAExecutionProvider.
- Tamano en disco: 567,6 MB en safetensors, 568,0 MB en ONNX fp32 y 172,2 MB en ONNX INT8.
- Opciones de despliegue: transformers pipeline, ONNX Runtime (CPU o CUDA), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles y el Space MCP redactguard-mcp; no se documenta soporte explicito de vLLM ni llama.cpp, orientados a modelos generativos.
- Throughput: no disponible de forma agregada; a partir de la latencia media se pueden estimar decenas de documentos por segundo y por nucleo en CPU con ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en eval RedactGuard 3K | F1 en redactguard-bench-v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| heartandkarma/redactguard-injection-v1 | 141,9M | 256 tokens | 0.9858 | 0.7814 | Apache-2.0 | Hugging Face, ONNX, API hospedada, Space MCP |
| protectai/deberta-v3-base-prompt-injection-v2 | aprox. 435M | no disponible | 0.6041 | 1.0000 | Apache-2.0 | Hugging Face |
| microsoft/deberta-v3-small (base) | aprox. 44M (backbone) | 512 tokens | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados de terceros independientes para otros clasificadores de inyeccion.

## Limitaciones y advertencias

- El split held-out es sintetico y disjunto en plantillas y lexico, pero sigue siendo datos generados por maquina: el F1 0.9858 debe interpretarse como estimacion in-distribution, no como garantia frente a un atacante concreto.
- En el conjunto redactguard-bench-v1 la tasa de falsos positivos sobre todos los negativos alcanza el 46,6 por ciento, lo que indica un riesgo alto de bloqueo de contenido legitimo fuera de la distribucion de entrenamiento.
- El umbral 0.5 se selecciono sobre el split de evaluacion; en produccion conviene reajustarlo con trafico propio.
- Modelo dominado por el ingles; una de las familias de ataque incluye cargas en escritura mixta y la cobertura de idiomas de bajos recursos es una carencia reconocida.
- No es un control de seguridad completo: el autor recomienda combinarlo con herramientas de minimo privilegio, revision humana y otras defensas en profundidad.
- Ventana de 256 tokens: los prompts o documentos mas largos deben truncarse o dividirse, con el riesgo de perder la parte del texto que contiene la inyeccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (falsos negativos y falsos positivos) en dominios alejados del entrenamiento.
- Licencia Apache-2.0 permite uso comercial; se debe preservar el aviso MIT del modelo base en NOTICE.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y las metricas no estan verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/redactguard-injection-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/redactguard-injection-3k
- Space MCP redactguard-mcp: https://huggingface.co/spaces/heartandkarma/redactguard-mcp
- API hospedada RedactGuard: https://redactguard.amberprotocol.org
- Checkout de la API: https://redactguard.amberprotocol.org/api/checkout
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Baseline comparado: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2

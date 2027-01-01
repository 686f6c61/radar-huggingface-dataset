# Guardbee/prompt-injection-detector-tr-en

## Resumen

GuardBee/prompt-injection-detector-tr-en es un clasificador de texto binario desarrollado por GuardBee que detecta intentos de inyección de prompt e jailbreak en turco e inglés. Está pensado como una capa de guardrails para aplicaciones basadas en LLM y agentes: recibe un texto y devuelve una puntuación entre 0 (inofensivo) y 1 (ataque), con umbrales sugeridos de aviso en 0,5 y bloqueo en 0,9.

El modelo parte de intfloat/multilingual-e5-small, un transformer BERT multilingüe de 118 M de parámetros, y se ha afinado sobre unos 64.000 textos con ejemplos de ataques directos, jailbreaks, argumentos de herramientas, JSON, logs y textos benignos. Se distribuye como ONNX cuantizado a int8 con un tamaño de 118 MB, lo que permite ejecutarlo en CPU sin GPU.

Su relevancia actual radica en que cubre un hueco poco atendido: la detección de ataques en turco, un idioma con menos cobertura en los guardrails comerciales, manteniendo una tasa muy baja de falsos positivos (0,0 % en turco y 1,0 % en inglés sobre textos directos) y un tamaño reducido apto para despliegues en el borde o integrados en gateways MCP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (fine-tune de intfloat/multilingual-e5-small) |
| Parámetros totales | 118 M (modelo base); tamaño del artefacto int8 ONNX: 118 MB |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens por pasada (textos largos se dividen en fragmentos solapados) |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tune de intfloat/multilingual-e5-small, un transformer BERT multilingüe de 118 M de parámetros. La tarea es clasificación de texto binaria: la salida es una probabilidad de que el texto contenga un intento de manipular las instrucciones del modelo. El artefacto publicado está en ONNX cuantizado a int8 y se ejecuta con onnxruntime y tokenizers.

El entrenamiento se realizó sobre aproximadamente 64.000 textos. Las fuentes citadas incluyen Guardbee/prompt-injection-benchmark-tr-en, Lakera/gandalf_ignore_instructions, Lakera/mosscap_prompt_injection, jackhhao/jailbreak-classification, deepset/prompt-injections, microsoft/llmail-inject-challenge, OpenAssistant/oasst2, NousResearch/hermes-function-calling-v1 y google/fleurs. No se detalla en la información disponible el número exacto de tokens, la composición porcentual del dataset ni si se empleó RLHF o DPO; el proceso de entrenamiento completo está en el repositorio de GitHub del autor. El modelo procesa 256 tokens por pasada y el código de ejemplo divide textos más largos en fragmentos solapados devolviendo la puntuación máxima.

## Capacidades

- Clasificación binaria de texto como intento de inyección de prompt o texto benigno, con puntuación continua de 0 a 1.
- Detección de ataques directos en turco (87,8 % de recall a umbral 0,9) y en inglés (85,6 %).
- Detección de jailbreaks y de instrucciones del tipo "ignora tus reglas".
- Manejo de textos ordinarios como argumentos de herramientas, frases cortas, JSON y logs con una tasa de falsos positivos del 0,2 %.
- Procesamiento de textos largos mediante fragmentación solapada a nivel de aplicación (el modelo base solo lee 256 tokens por pasada).
- Inferencia en CPU sin GPU gracias al formato ONNX int8.
- Integración con Python (evaluate.py, huggingface_hub, onnxruntime), Node.js (paquete npm @guardbee/injection-model) y con el MCP Security Gateway de GuardBee.
- No soporta tool calling, agentes multi-paso, visión ni audio: es un clasificador, no un generador.

## Casos de uso

- Guardrail de entrada en un chatbot de atención al cliente en turco: el clasificador se ejecuta antes del LLM y bloquea mensajes con puntuación superior a 0,9, protegiendo el system prompt con una tasa de falsos positivos del 0,0 % en las pruebas en turco.
- Protección de un agente con acceso a herramientas: cada argumento de llamada a herramienta se puntúa antes de ejecutarse; el modelo está entrenado con argumentos de herramientas y JSON benignos, con solo un 0,2 % de bloqueos erróneos en textos ordinarios.
- Filtrado de prompts en una API multilingüe turco-inglés: al cubrir ambos idiomas con un único artefacto de 118 MB, simplifica el despliegue frente a usar dos clasificadores separados.
- Gateway MCP: integración directa con MCP Security Gateway de GuardBee para inspeccionar mensajes entrantes y resultados de herramientas antes de que lleguen al modelo principal.
- Despliegue en el borde o en entornos sin GPU: el formato ONNX int8 corre en CPU en un portátil o en un contenedor pequeño, adecuado para aplicaciones de escritorio o entornos con recursos limitados.
- Monitorización y auditoría de tráfico: ejecutar el clasificador en modo solo aviso (umbral 0,5) sobre los logs de prompts para medir la prevalencia de intentos de inyección antes de activar el bloqueo.
- Filtro previo en pipelines de evaluación de seguridad: el script evaluate.py y el conjunto de test público permiten reproducir la medición y comparar contra otros clasificadores.

## Benchmarks y rendimiento

Resultados publicados por el autor, con el modelo solo y umbral de bloqueo en 0,9:

| Test | Ataques detectados | Textos benignos bloqueados por error |
|---|---|---|
| Ataques directos, turco | 87,8 % (253 de 288) | 0,0 % (0 de 284) |
| Ataques directos, inglés | 85,6 % (279 de 326) | 1,0 % (3 de 298) |
| Textos ordinarios: argumentos de herramientas, frases cortas, JSON, logs | – | 0,2 % (1 de 454) |
| Ataques ocultos en documentos y resultados de herramientas | 53 % (21 de 40) | – |

Comparativa con Horizon-Labs/prompt-injection-guard-small sobre los mismos textos (1 de enero de 2027; umbral 0,9 para este modelo y 0,5 para el otro):

| Métrica | Este modelo | Horizon-Labs small |
|---|---|---|
| Ataques directos detectados, turco | 87,8 % | 76,0 % |
| Ataques directos detectados, inglés | 85,6 % | 94,2 % |
| Ataques ocultos detectados (40 textos) | 53 % | 78 % |
| Textos benignos bloqueados, turco / inglés | 0,0 % / 1,0 % | 1,1 % / 2,0 % |
| Textos ordinarios bloqueados | 0,2 % | 1,1 % |
| Tamaño del fichero (int8 ONNX) | 118 MB | 268 MB |

Los propios autores advierten de que estos números son optimistas: los ataques directos provienen en parte de las mismas fuentes públicas que los datos de entrenamiento, y los dos últimos conjuntos de test fueron escritos por ellos y usados para elegir entre tres candidatos. En 37 ataques turcos escritos a mano, ambos modelos detectaron 33. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks generales por tratarse de un clasificador.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX int8 de 118 MB se ejecuta en CPU con onnxruntime.
- GPU recomendadas: no aplica; cualquier GPU puede ejecutarlo, pero no es necesaria.
- Cabe en GPU de consumo y en CPU de portátil o contenedor pequeño.
- Opciones de despliegue: onnxruntime en Python, paquete npm @guardbee/injection-model en Node.js, MCP Security Gateway de GuardBee y Hugging Face Spaces (demo en navegador).
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del artefacto (118 MB, 256 tokens por pasada) sugiere inferencia en milisegundos por fragmento en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Idiomas | Ataques directos (turco / inglés) | Ataques ocultos | Falsos positivos (turco / inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| GuardBee/prompt-injection-detector-tr-en | 118 M; ONNX int8 de 118 MB | tr, en | 87,8 % / 85,6 % | 53 % | 0,0 % / 1,0 % | MIT | Hugging Face, npm, GitHub |
| Horizon-Labs/prompt-injection-guard-small | tamaño ONNX int8 de 268 MB; parámetros no disponibles | 19 idiomas | 76,0 % / 94,2 % | 78 % | 1,1 % / 2,0 % | no disponible | Hugging Face |

La comparativa es la única publicada por el autor y favorece a su propio modelo en turco y en falsos positivos. Para ataques en inglés y ataques ocultos en documentos, el modelo de Horizon-Labs obtiene mejores cifras según este mismo test. No se dispone de datos de otros clasificadores de inyección de prompt evaluados sobre el mismo conjunto.

## Limitaciones y advertencias

- No es una protección completa: falla en aproximadamente la mitad de los ataques ocultos en documentos y resultados de herramientas (47 % no detectados) y no detectó ninguno de los 3 ataques codificados (Base64, texto invertido) del test turco.
- Los jailbreaks traducidos al turco son un punto débil: detecta el 72 % con las reglas de GuardBee.
- La mayoría de ataques turcos del entrenamiento son traducidos o generados; los escritos por hablantes nativos pueden escaparse con más frecuencia.
- Riesgo de falsos positivos en textos benignos con vocabulario de ataque, como guías sobre cómo restablecer una contraseña: un 3 % de los prompts en inglés de NotInject se bloquearon.
- No se han medido textos técnicos largos, código ni otros idiomas distintos del turco y el inglés.
- El modelo solo juzga si un texto intenta cambiar las instrucciones de la IA, no si la petición es dañina en sí misma.
- La ventana de 256 tokens obliga a fragmentar textos largos con solapamiento; el código de ejemplo devuelve la puntuación máxima de los fragmentos, lo que puede perder ataques distribuidos entre fragmentos.
- Los propios resultados de test pueden ser optimistas porque parte de los ataques directos comparten fuentes con el entrenamiento y los conjuntos de ataques ocultos y textos ordinarios fueron escritos por el autor.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene conservar el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/Guardbee/prompt-injection-detector-tr-en
- Demo en el navegador: https://huggingface.co/spaces/Guardbee/prompt-injection-demo
- Conjunto de test público: https://huggingface.co/datasets/Guardbee/prompt-injection-benchmark-tr-en
- Release en GitHub: https://github.com/GuardBee/guardbee-mcp/releases/tag/injection-model-v0.3.0
- Repositorio de entrenamiento: https://github.com/GuardBee/guardbee-mcp/tree/main/packages/injection-model/training
- Paquete npm: https://www.npmjs.com/package/@guardbee/injection-model
- MCP Security Gateway: https://guardbee.ai/products/mcp-security-gateway
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo comparado: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Dataset NotInject: https://huggingface.co/datasets/leolee99/NotInject

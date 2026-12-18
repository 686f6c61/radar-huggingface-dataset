# Aneurologic/afm-juri-68m

## Resumen

AFM Juri 68M es un modelo de decisión de 68,1 millones de parámetros desarrollado por Aneurologic (AFM corresponde a Aneurologic Foundational Model). No genera texto: recibe un contexto y una o varias preguntas (de tipo sí/no o de elección entre varias opciones) y devuelve, en una única pasada forward, una probabilidad para cada opción. Está construido sobre el checkpoint `cross-encoder/ettin-reranker-68m-v1`, de arquitectura ModernBERT, y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en el nicho que ocupa: clasificación y enrutamiento de decisiones de baja latencia en dispositivos, con 68 M de parámetros que caben en memoria de un portátil y que se ejecutan en torno a 10 ms por pasada en una NVIDIA Jetson Orin Nano Super con grafos CUDA capturados. En la suite pública Decision Index 0.3 obtiene 38,07 (media de cuatro entrenamientos: 37,78), en línea con Amber 68M (37,89), pero con una licencia permisiva para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (ModernBERT), modelo de decisión con cabeza de clasificación |
| Parámetros totales | 68.932.097 (68,1 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens, sin truncado |
| Tipos de cuantización | No disponible (pesos en safetensors; el modelo base admite fp16/fp32 en la documentación de velocidad) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | cross-encoder/ettin-reranker-68m-v1 |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `cross-encoder/ettin-reranker-68m-v1` (Apache-2.0), un reranker basado en ModernBERT procedente de `jhu-clsp/ettin-encoder-68m` (MIT). Sobre esa base se añade una cabeza de decisión que puntúa descripciones de opciones: cada pregunta se procesa como su propia secuencia dentro de una misma pasada forward batcheada, de modo que varias preguntas sobre un mismo contexto se resuelven de una vez. La entrada admite cadenas de texto o diccionarios planos (renderizados como líneas `clave: valor`), y las preguntas pueden ser de tipo `yes_no` (con opciones personalizables para "sí" y "no") o `choice` (dos o más opciones con descripción).

El entrenamiento de decisión consistió en 2 épocas, 100.807 pasos de optimizador y 3.000 millones de tokens, con secuencias de hasta 8.192 tokens y aproximadamente 1,26 millones de registros de decisión. Como objetivos, cada pregunta se entrenó con su respuesta correcta y, en la mayoría de los casos, con las probabilidades de dos modelos de decisión propios de 400 M de parámetros, cada uno etiquetando únicamente registros fuera de su conjunto de entrenamiento. No se menciona RLHF ni DPO.

## Capacidades

- Clasificación de decisiones con probabilidades por opción en una sola pasada forward, sin generación de texto.
- Preguntas de tipo sí/no y de elección entre varias opciones descritas.
- Detección de intención en diálogo: BANKING77 con skill 0,92 y CLINC150 con 0,89.
- Decisiones de phishing sobre el benchmark PhishNChips (0,85).
- Comprobación de llamadas a funciones (BFCL 0,79) y decisiones de llamar, preguntar o responder en formato When2Call (0,76) y API-Bank (0,63).
- Procesamiento batcheado de varias preguntas sobre el mismo contexto.
- Ejecución en dispositivo (on-device), con ruta optimizada mediante grafos CUDA para Jetson.
- Solo inglés; no soporta generación, razonamiento de conocimiento ni otras modalidades.

## Casos de uso

- Enrutamiento de intención en atención al cliente: clasificar el mensaje del usuario entre un conjunto cerrado de intenciones (tarjeta perdida, consulta de saldo, transferencia, comisiones) con probabilidades calibradas, usando preguntas `choice` con descripciones específicas de cada opción.
- Filtro de primera pasada en pipelines de agentes: decidir si una llamada a herramienta propuesta es correcta o si debe bloquearse, aprovechando su rendimiento en BFCL y API-Bank antes de invocar el modelo generativo principal.
- Detección de phishing y contenido sospechoso: puntuar mensajes o URLs candidatas con la pregunta adecuada, como paso rápido previo a un análisis más costoso.
- Clasificación de tickets y correos en servidores sin GPU: con 75 ms por pasada en CPU x86 de 4 hilos, puede procesar lotes moderados en infraestructura convencional.
- Decisiones en el borde (edge): en una Jetson Orin Nano Super, con fp16 y grafos CUDA, cada pasada tarda unos 10,2 ms, lo que permite enrutar decisiones en tiempo real en dispositivos embebidos.
- Enrutamiento de consultas en sistemas RAG: elegir entre varias rutas o fuentes de recuperación descritas como opciones, con una sola pasada y contexto de hasta 8.192 tokens.
- Moderación de flujos de trabajo: decidir entre acciones predefinidas (aprobar, escalar, pedir más información) en formularios o procesos internos, siempre que se valide con datos propios.

## Benchmarks y rendimiento

| Modelo | Parámetros | Índice público (Decision Index 0.3) | Licencia |
|---|---:|---:|---|
| AFM Juri 68M (este checkpoint) | 68 M | 38,07 | Apache-2.0 |
| AFM Juri 68M, media de 4 entrenamientos | 68 M | 37,78 (rango 37,43 a 38,07) | Apache-2.0 |
| Amber 68M (según el tablero) | 68 M | 37,89 | CC BY-NC 4.0 |

Desglose por área del Decision Index 0.3 (0 = azar):

| Área | Puntuación |
|---|---:|
| Conocimiento y razonamiento | 0,107 |
| Lenguaje | 0,353 |
| Recuperación y clasificación | 0,631 |
| Herramientas y automatización | 0,569 |
| Artes | 0,315 |

En familias de tareas no vistas en entrenamiento (6.179 preguntas): precisión 0,55, Brier score 0,53 y error de calibración esperado 0,080.

Rendimiento por tarea destacado: BANKING77 0,92, CLINC150 0,89, PhishNChips 0,85, BFCL 0,79, When2Call 0,76, API-Bank 0,63. En pruebas de conocimiento y razonamiento está cerca del azar: HLE 0,00, GSM8K 0,01, MMLU-Pro 0,05, GPQA Diamond ~0,06, WinoGrande 0,17.

Velocidad de la pasada forward (entrada de 256 tokens, 4 opciones, batch 1, mediana):

| Hardware | Configuración | Tiempo por pasada |
|---|---|---:|
| CPU x86 (AWS m6i.2xlarge, Xeon 8375C), 4 hilos | PyTorch fp32 | 75 ms |
| NVIDIA Jetson Orin Nano Super | fp16, grafo CUDA capturado | 10,2 ms |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB; en fp32 los 68,9 M de parámetros equivalen a unos 276 MB de pesos, y en fp16 a unos 138 MB. Con activaciones y overhead de runtime, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor reporta mediciones en NVIDIA L40S (evaluación) y Jetson Orin Nano Super (inferencia). Funciona también en CPU.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4090 o inferiores, y en portátiles sin GPU dedicada.
- Opciones de despliegue: librería `transformers` con safetensors y el código `juri.py` incluido en el repositorio; ruta con grafos CUDA mediante `Juri.load(path, graph=True)`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 75 ms por pasada en CPU x86 de 4 hilos (fp32) y 10,2 ms en Jetson Orin Nano Super (fp16 con grafos CUDA), para 256 tokens y 4 opciones. No hay mediciones en portátiles Apple ni cifras end-to-end de `juri.py` para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice público | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| AFM Juri 68M | 68 M | 8.192 tokens | 38,07 (media 4 runs: 37,78) | Apache-2.0 | Hugging Face |
| Amber 68M | 68 M | No disponible | 37,89 | CC BY-NC 4.0 | Tablero Decision Index |
| AFM Juri Lite 32M | 32 M | No disponible | No disponible | No disponible | Model card propia |

La diferencia entre AFM Juri 68M y Amber 68M está dentro de la variabilidad entre semillas (0,11 puntos sobre la media de cuatro entrenamientos); la ventaja principal de AFM Juri es la licencia Apache-2.0, que permite uso comercial, frente a la CC BY-NC 4.0 de Amber.

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe.
- Cerca del azar en conocimiento y razonamiento (HLE 0,00, GSM8K 0,01, MMLU-Pro 0,05, WinoGrande 0,17): no es un modelo de conocimiento.
- Las preguntas sí/no sobre tareas nuevas son el punto débil de la familia: en el modelo de 32 M, comprobaciones manuales dieron probabilidades similares para entradas claramente distintas, y las decisiones libres de agente (llamar a herramienta, preguntar al usuario, responder, rechazar) resultaron poco fiables. No se repitieron esas pruebas en este checkpoint; conviene asumir la misma debilidad y validar con datos propios.
- Se recomienda usar preguntas de elección con opciones descritas y descripciones cortas y específicas, ya que el modelo puntúa esas descripciones.
- No es un guardarraíl de seguridad ni un filtro de contenido, y no se ha probado en decisiones de alto riesgo.
- Las cifras de velocidad corresponden a mediciones de la arquitectura con la misma forma, tomadas antes de existir este checkpoint, no a tiempos end-to-end de `juri.py`.
- El checkpoint publicado es el mejor de cuatro entrenamientos; la media de los cuatro (37,78) es la comparación más justa frente a otros modelos.
- Licencia Apache-2.0: permite uso comercial y no comercial, pero el modelo base y el encoder subyacente tienen sus propias licencias (Apache-2.0 y MIT) que conviene conservar.

## Enlaces

- Hugging Face: https://huggingface.co/Aneurologic/afm-juri-68m
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- Encoder subyacente: https://huggingface.co/jhu-clsp/ettin-encoder-68m

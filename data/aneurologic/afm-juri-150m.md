# Aneurologic/afm-juri-150m

## Resumen

AFM Juri 150M es un modelo de decisión de 150,8 millones de parámetros desarrollado por Aneurologic (bajo la denominación Aneurologic Foundational Model). No es un modelo generativo: recibe un contexto y una o varias preguntas con opciones predefinidas (sí/no o elección entre alternativas) y devuelve, en una única pasada forward, una probabilidad para cada opción. Resuelve el problema de clasificación y enrutamiento de decisiones en entornos con recursos limitados, donde no es viable desplegar un modelo grande.

El modelo parte del checkpoint `cross-encoder/ettin-reranker-150m-v1`, basado en la arquitectura ModernBERT, y se ha afinado sobre aproximadamente 1,26 millones de registros de decisión y 3.000 millones de tokens. Su tamaño reducido (150M de parámetros, repo de 0,6 GB) permite ejecutarlo en CPU de portátil o en dispositivos como Jetson Orin Nano, con latencias de decenas de milisegundos.

Es relevante porque ofrece una alternativa con licencia Apache-2.0 (uso comercial libre) en la categoría de modelos de decisión pequeños, donde el referente Amber 150M está bajo CC BY-NC 4.0 (sin uso comercial). Aunque su puntuación media en el Decision Index 0.3 (41,49) queda 1,26 puntos por debajo de Amber (42,75), su licencia y su empaquetado completo lo hacen utilizable en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, derivado de `cross-encoder/ettin-reranker-150m-v1`) |
| Parámetros totales | 150.785.281 (149,0M reportados en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (sin truncado) |
| Tipos de cuantización | No disponible (el autor menciona fp32 en CPU y fp16 en Jetson, pero no publica cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde el reranker Ettin de 150M (a su vez derivado de `jhu-clsp/ettin-encoder-150m`, MIT). No genera texto: formula la decisión como una clasificación sobre secuencias que combinan contexto y descripción de opciones, y devuelve probabilidades por opción en una sola pasada. Admite preguntas de tipo `yes_no` (con descripciones opcionales de qué significa "sí" y "no") y `choice` (dos o más opciones con descripción); todas las preguntas de una llamada se procesan como un batch forward, cada una como secuencia independiente.

El entrenamiento de decisión consistió en 2 épocas, 100.807 pasos de optimizador y 3.000 millones de tokens, con secuencias de hasta 8.192 tokens y aproximadamente 1,26 millones de registros de decisión. Cada pregunta se entrenó con su respuesta correcta y, para la mayoría, también con las probabilidades de dos modelos de decisión propios de 400M de parámetros (destilación parcial). El checkpoint publicado es el mejor de cuatro ejecuciones que solo difieren en semilla aleatoria.

## Capacidades

- Clasificación de intención y decisión: devuelve probabilidad por opción en una sola pasada forward, sin generación de texto.
- Preguntas de sí/no con descripciones opcionales de las opciones.
- Preguntas de elección única entre dos o más opciones descritas.
- Procesamiento por lotes de varias preguntas en una misma llamada (cada una como secuencia independiente).
- Contexto largo de hasta 8.192 tokens sin truncado.
- Decisiones de uso de herramientas y comprobaciones de llamadas a función (BFCL 0,86 según el autor).
- Decisiones de tipo call/ask/answer en el formato When2Call (0,74) y API-Bank (0,68).
- Detección de phishing sobre el benchmark PhishNChips (0,90).
- Ejecución en dispositivo (on-device) en CPU y en Jetson Orin.
- No soporta generación de texto, visión, audio, tool calling generativo ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de intención en atención al cliente: dado un mensaje de usuario, clasificarlo entre intenciones predefinidas (tarjeta perdida, consulta de saldo, transferencia, comisiones). El modelo devuelve probabilidades calibradas (ECE 0,067 en tareas held-out) que permiten fijar umbrales y derivar a un humano cuando la confianza es baja.
- Primera pasada de clasificación en pipelines de agentes: decidir si un turno requiere llamar a una herramienta, preguntar al usuario o responder directamente, con latencia de decenas de milisegundos en Jetson y ~160 ms en CPU de servidor.
- Moderación y triaje de tickets: clasificar grandes volúmenes de mensajes por categoría antes de enviarlos a un modelo generativo más caro, reduciendo coste computacional.
- Detección de phishing y fraude: clasificar correos o mensajes como sospechosos o legítimos usando el contexto completo (hasta 8.192 tokens) en una sola pasada.
- Verificación de llamadas a función en sistemas de tool use: comprobar si una llamada propuesta es correcta o pertinente antes de ejecutarla, con una precisión reportada de 0,86 en BFCL.
- Clasificación en dispositivos edge: despliegue en Jetson Orin Nano Super (19,7 ms por forward en fp16 con CUDA graph) para decisiones locales sin conexión a la nube.
- Análisis de sentimiento y etiquetado por lotes: el ejemplo del repositorio plantea dos preguntas (intención y sentimiento) por mensaje, lo que permite etiquetar varios aspectos en una sola llamada.

## Benchmarks y rendimiento

Resultados publicados por el autor en el Decision Index 0.3 (37 benchmarks en cinco áreas, corregido por azar; 0 = aleatorio). Las filas del modelo se ejecutaron en una NVIDIA L40S; la fila de Amber es la puntuación listada en el tablero del Decision Index, no re-ejecutada por el autor.

| Modelo | Parámetros | Índice público | Licencia |
|---|---:|---:|---|
| AFM Juri 150M (este checkpoint) | 150M | 41,83 | Apache-2.0 |
| AFM Juri 150M, media de 4 ejecuciones | 150M | 41,49 (rango 41,07–41,83) | Apache-2.0 |
| Amber 150M (según tablero) | 150M | 42,75 | CC BY-NC 4.0 |

Desglose por área del checkpoint publicado:

| Área (0 = azar) | Conocimiento y razonamiento | Lenguaje | Recuperación y clasificación | Herramientas y automatización | Artes |
|---|---:|---:|---:|---:|---:|
| AFM Juri 150M | 0,133 | 0,423 | 0,656 | 0,591 | 0,353 |

Tareas held-out (6.179 preguntas de familias no vistas en entrenamiento): precisión 0,59, Brier score 0,50, error de calibración esperado 0,067.

Resultados por tarea citados por el autor: BANKING77 0,93, CLINC150 0,91, PhishNChips 0,90, BFCL 0,86, When2Call 0,74, API-Bank 0,68. En pruebas de conocimiento y razonamiento está cerca del azar: HLE 0,00, GSM8K 0,01, MMLU-Pro 0,05, GPQA Diamond ~0,06, WinoGrande 0,25.

Velocidad (forward del modelo solo, entrada de 256 tokens con 4 opciones, batch 1, mediana de llamadas repetidas; medidas de la arquitectura, no end-to-end):

| Hardware | Configuración | Tiempo por forward |
|---|---|---:|
| CPU x86 (AWS m6i.2xlarge, Xeon 8375C), 4 hilos | PyTorch fp32 | 160 ms |
| NVIDIA Jetson Orin Nano Super | fp16, CUDA graph capturado | 19,7 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 150M de parámetros, los pesos ocupan aproximadamente 0,6 GB en fp32 y ~0,3 GB en fp16, más memoria para activaciones y batch.
- GPU recomendadas: no requiere GPU; el autor reporta ejecución en CPU de servidor y en Jetson Orin Nano Super. Cualquier GPU con al menos 1–2 GB de VRAM libre es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque su diseño apunta a CPU y edge.
- Opciones de despliegue: `transformers` con el wrapper `juri.py` incluido en el repo (`Juri.load(path)` usa CUDA si está disponible, si no CPU; `Juri.load(path, graph=True)` para la ruta rápida en Jetson). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 160 ms por forward en CPU x86 con 4 hilos (fp32) y 19,7 ms en Jetson Orin Nano Super (fp16 con CUDA graph); el autor advierte que las llamadas end-to-end añaden tiempo de tokenización y copia de entradas. No se ha medido en portátiles Apple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice Decision 0.3 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| AFM Juri 150M | 150M | 8.192 | 41,49 (media de 4 ejecuciones) | Apache-2.0 | Hugging Face |
| Amber 150M | 150M | No disponible | 42,75 | CC BY-NC 4.0 (sin uso comercial) | Hugging Face |
| AFM Juri Lite 32M | 32M | No disponible | No disponible | No disponible | Hugging Face (citado por el autor) |

El autor reconoce explícitamente que Amber 150M obtiene mejor puntuación media (42,75 frente a 41,49), pero justifica la publicación de AFM Juri por su licencia Apache-2.0 y su empaquetado probado. AFM Juri Lite 32M se menciona como variante menor de la misma familia, sin datos de rendimiento en la información disponible.

## Limitaciones y advertencias

- No es un modelo de conocimiento ni de razonamiento: rinde cerca del azar en HLE (0,00), GSM8K (0,01), MMLU-Pro (0,05), GPQA Diamond (~0,06) y WinoGrande (0,25).
- Las preguntas de sí/no sobre tareas nuevas son el punto débil de la familia: en el modelo de 32M, comprobaciones manuales dieron probabilidades similares para entradas claramente distintas, y las decisiones libres de agente (llamar herramienta, preguntar, responder, rechazar) resultaron poco fiables. El autor no ha repetido esas pruebas en este modelo y recomienda asumir la misma debilidad.
- Solo inglés; no soporta otros idiomas.
- No es un guardarraíl de seguridad ni un filtro de contenido, y no se ha probado en decisiones de alto riesgo.
- El checkpoint publicado es el mejor de cuatro ejecuciones; la comparación justa es la media (41,49), no el 41,83 del mejor caso.
- Los resultados de velocidad corresponden a la arquitectura, no a llamadas end-to-end con el wrapper `juri.py`.
- No se han publicado cuantizaciones (GGUF, AWQ, GPTQ) ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto), pero sí de calibración incorrecta fuera de la distribución de entrenamiento; se recomienda validar con datos propios antes de producción.
- Licencia Apache-2.0: permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aneurologic/afm-juri-150m
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- Encoder original: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Paper de ModernBERT: no disponible en la información proporcionada
- Decision Index (tablero de benchmarks): no disponible enlace directo en la información proporcionada
- Repositorio de código (`juri.py`, `example.py`): incluido en el repositorio de Hugging Face del modelo
- Demo: no disponible

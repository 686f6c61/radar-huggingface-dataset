# Aneurologic/afm-juri-150m

## Resumen
AFM Juri 150M es un modelo de decisión de 150 millones de parámetros desarrollado por Aneurologic (AFM son las siglas de Aneurologic Foundational Model). No es un modelo generativo: recibe un contexto y una o varias preguntas (de tipo sí/no o de elección entre varias opciones) y devuelve una probabilidad calibrada para cada opción en un único pase hacia delante. Está pensado para clasificación y toma de decisiones en dispositivos, con un tamaño que cabe en memoria en un portátil y que se ejecuta en decenas de milisegundos en una Jetson Orin.

Se construye mediante ajuste fino del reranker `cross-encoder/ettin-reranker-150m-v1`, de arquitectura ModernBERT, y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones. Su relevancia radica en ofrecer una alternativa de código abierto frente a modelos de decisión similares con licencias no comerciales (como Amber 150M, CC BY-NC 4.0), empaquetada con código de inferencia propio (`juri.py`) y evaluada en el conjunto público Decision Index 0.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `cross-encoder/ettin-reranker-150m-v1`) |
| Parametros totales | 150.785.281 (150M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (sin truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona fp32 en CPU y fp16 en Jetson) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de `cross-encoder/ettin-reranker-150m-v1`, un encoder ModernBERT derivado de `jhu-clsp/ettin-encoder-150m` (MIT), y se ajusta como modelo de decisión. Cada pregunta se procesa como una secuencia independiente dentro de un mismo pase en lote: el modelo puntúa las descripciones de las opciones y devuelve probabilidades normalizadas. El contexto puede ser una cadena o un diccionario plano que se renderiza como líneas `clave: valor`. Admite preguntas `yes_no` (con opciones opcionales que definen qué significa "sí" y "no") y `choice` (dos o más opciones con descripción).

El entrenamiento de decisión consistió en 2 épocas y 100.807 pasos de optimizador sobre aproximadamente 3.000 millones de tokens (el dato aparece truncado en la model card como "3.0 billi..."). El checkpoint publicado es el mejor de cuatro ejecuciones de entrenamiento que difieren solo en la semilla aleatoria; la media de las cuatro ejecuciones es 41,49 en el Decision Index 0.3, frente a 41,83 del checkpoint publicado.

## Capacidades
- Clasificación de intención en conversaciones: detección de intención con buen rendimiento en BANKING77 (0,93) y CLINC150 (0,91).
- Decisiones de tipo phishing: 0,90 en el benchmark PhishNChips.
- Comprobación de llamadas a funciones: 0,86 en BFCL.
- Decisiones de llamar, preguntar o responder en formato When2Call (0,74) y API-Bank (0,68).
- Preguntas de elección única con opciones descritas (el modo recomendado por el autor).
- Preguntas de sí/no con opciones personalizadas que definen el significado de cada respuesta.
- Procesamiento en lote de varias preguntas en un único pase hacia delante.
- No genera texto: solo devuelve probabilidades por opción.
- Sin soporte multilingüe (solo inglés).
- Sin modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso
- Enrutamiento de intención en atención al cliente: el modelo clasifica el mensaje del usuario entre un conjunto de intenciones descritas (por ejemplo, tarjeta perdida, consulta de saldo, transferencia) y devuelve probabilidades que permiten dirigir la conversación al flujo adecuado con un coste de inferencia mínimo.
- Detección de phishing en correos o mensajes: con el contexto del mensaje y una pregunta de elección entre "phishing" y "legítimo", el modelo actúa como primer filtro rápido antes de un análisis más costoso.
- Validación de llamadas a herramientas en agentes: antes de ejecutar una función, el modelo comprueba si la llamada propuesta es coherente con el contexto y la intención del usuario (BFCL 0,86), reduciendo ejecuciones erróneas.
- Decisión de intervención en agentes conversacionales: determinar si el agente debe llamar a una herramienta, preguntar al usuario o responder directamente, usando preguntas de elección con opciones descritas.
- Moderación y clasificación de contenido en el borde: al caber en memoria en un portátil y ejecutarse en 19,7 ms en Jetson Orin Nano Super, puede desplegarse en dispositivos para clasificar mensajes localmente sin enviar datos a la nube.
- Filtrado previo en pipelines de recuperación: como modelo de decisión puede puntuar si un documento recuperado responde a una pregunta concreta antes de pasarlo a un modelo generativo, ahorrando tokens y latencia.
- Clasificación por lotes de encuestas o tickets: procesar varias preguntas (intención, sentimiento, categoría) sobre cada mensaje en un solo pase en lote, con hasta 8.192 tokens de contexto por secuencia.

## Benchmarks y rendimiento

| Modelo | Parametros | Decision Index 0.3 (indice publico) | Licencia |
|---|---:|---:|---|
| AFM Juri 150M (este checkpoint) | 150M | 41,83 | Apache-2.0 |
| AFM Juri 150M (media de 4 ejecuciones) | 150M | 41,49 (rango 41,07-41,83) | Apache-2.0 |
| Amber 150M (tabla del Decision Index) | 150M | 42,75 | CC BY-NC 4.0 |

Desglose por area del Decision Index 0.3 (escala corregida por azar, 0 = aleatorio):

| Area | Puntuacion |
|---|---:|
| Knowledge & reasoning | 0,133 |
| Language | 0,423 |
| Retrieval & classification | 0,656 |
| Tools & automation | 0,591 |
| Arts | 0,353 |

Tareas retenidas (6.179 preguntas de familias de tareas no usadas en entrenamiento): exactitud 0,59, Brier score 0,50, error de calibración esperado 0,067.

Rendimiento por benchmark concreto (destacados por el autor): BANKING77 0,93; CLINC150 0,91; PhishNChips 0,90; BFCL 0,86; When2Call 0,74; API-Bank 0,68. En pruebas de conocimiento y razonamiento el rendimiento es cercano al azar: HLE 0,00; GSM8K 0,01; MMLU-Pro 0,05; GPQA Diamond ~0,07; WinoGrande 0,25; CLadder y ChessBench también cercanos al azar.

Velocidad (pase hacia delante del modelo, entrada de 256 tokens con 4 opciones, lote 1, mediana de llamadas repetidas; mediciones de la arquitectura, no de `juri.py` de extremo a extremo):

| Hardware | Configuracion | Tiempo por pase |
|---|---|---:|
| CPU x86 servidor (AWS m6i.2xlarge, Xeon 8375C), 4 hilos | PyTorch fp32 | 160 ms |
| NVIDIA Jetson Orin Nano Super | fp16, CUDA graph capturado | 19,7 ms |

No se ha medido en portátiles Apple.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 150M parámetros; en fp32 ocupa aproximadamente 0,6 GB de pesos y en fp16 aproximadamente 0,3 GB, más el overhead de activaciones y el contexto de hasta 8.192 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor ha medido en NVIDIA Jetson Orin Nano Super con fp16 y CUDA graph capturado (19,7 ms por pase).
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (por ejemplo RTX 3060 o superior) y en GPUs integradas con suficiente memoria compartida; también funciona en CPU (160 ms por pase en un Xeon 8375C con 4 hilos).
- Opciones de despliegue: librería `transformers` con safetensors; el repositorio incluye el módulo `juri.py` con `Juri.load(path)` (CUDA si está disponible, si no CPU) y `Juri.load(path, graph=True)` para la ruta rápida en Jetson. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 19,7 ms por pase en Jetson Orin Nano Super (fp16, CUDA graph) y 160 ms en CPU x86 con 4 hilos (fp32), para entrada de 256 tokens y 4 opciones. Las llamadas de extremo a extremo añaden tiempo de tokenización y copia de entradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index 0.3 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| AFM Juri 150M | 150M | 8.192 tokens | 41,83 (mejor de 4 ejecuciones); 41,49 de media | Apache-2.0 | Hugging Face, transformers |
| Amber 150M | 150M | no disponible | 42,75 | CC BY-NC 4.0 (sin uso comercial) | Hugging Face |
| AFM Juri Lite 32M | 32M | no disponible | no disponible | no disponible | mencionado en la model card del autor |

El autor señala que Amber 150M puntúa cada pregunta con dos ordenaciones de las opciones y promedia, por lo que hace más trabajo por pregunta que AFM Juri 150M, que usa una sola. En la media de cuatro ejecuciones, AFM Juri 150M queda 1,26 puntos por debajo de Amber 150M (41,49 frente a 42,75). La ventaja de AFM Juri 150M es la licencia Apache-2.0, que permite uso comercial, frente a la CC BY-NC 4.0 de Amber.

## Limitaciones y advertencias
- Solo inglés: no soporta otros idiomas.
- No es un modelo de conocimiento: en pruebas de conocimiento y razonamiento (HLE, GSM8K, MMLU-Pro, GPQA Diamond, WinoGrande, CLadder, ChessBench) obtiene resultados cercanos al azar.
- Las preguntas de sí/no en tareas nuevas son el punto débil de esta familia de modelos: en el modelo de 32M, comprobaciones manuales de sí/no dieron probabilidades similares para entradas claramente distintas, y las decisiones libres de agente (llamar a herramienta, preguntar al usuario, responder, rechazar) fueron poco fiables. El autor no ha repetido esas comprobaciones en este modelo y recomienda asumir la misma debilidad y probar con datos propios.
- Se recomienda usar preguntas de elección única con opciones descritas en lugar de preguntas de sí/no.
- Debe usarse como clasificador de primera pasada rápido, validado con datos propios; no es un guardrail de seguridad ni un filtro de contenido.
- No ha sido probado para decisiones de alto riesgo.
- El checkpoint publicado es el mejor de cuatro ejecuciones; la media de las cuatro es inferior (41,49 frente a 41,83), por lo que el rendimiento esperado en producción puede ser algo menor.
- Riesgo de alucinación: no aplica en el sentido generativo, ya que el modelo no produce texto, pero las probabilidades pueden estar mal calibradas en tareas fuera de su dominio de entrenamiento.
- Licencia Apache-2.0: sin restricciones para uso comercial, pero se recomienda revisar las obligaciones de atribución.
- El dato de tokens de entrenamiento aparece truncado en la model card ("3.0 billi..."), por lo que la cifra exacta no está confirmada.

## Enlaces
- Hugging Face: https://huggingface.co/Aneurologic/afm-juri-150m
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- Encoder original: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.

# Aneurologic/afm-juri-68m

## Resumen

AFM Juri 68M es un modelo de decisión de pequeno tamano desarrollado por Aneurologic (AFM son las siglas de Aneurologic Foundational Model). No es un modelo generativo: recibe un contexto y una o varias preguntas de tipo si/no o de eleccion entre opciones descritas, y devuelve en un unico forward pass una probabilidad calibrada para cada opcion. Con 68,9 millones de parametros, esta pensado para ejecutarse en CPU de portatil o en dispositivos embebidos como una Jetson Orin Nano.

El modelo parte del checkpoint `cross-encoder/ettin-reranker-68m-v1`, construido sobre la arquitectura ModernBERT, y se ha afinado especificamente para tareas de decision: deteccion de intencion, comprobacion de llamadas a funciones, clasificacion de phishing o decisiones de tipo llamar/preguntar/responder en agentes. Su relevancia actual reside en que ofrece una alternativa ligera, con licencia Apache-2.0 y sin restricciones de uso comercial, a modelos de decision de tamano similar con licencias mas restrictivas.

Aneurologic lo presenta como un clasificador de primera pasada rapido, no como un modelo de conocimiento ni como una barrera de seguridad. Soporta entradas de hasta 8.192 tokens sin truncado y ejecuta todas las preguntas de una misma llamada como un lote de secuencias en un solo paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), derivada de `cross-encoder/ettin-reranker-68m-v1` |
| Parametros totales | 68.932.097 (68,1 M segun model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (sin truncado) |
| Tipos de cuantizacion | no disponible (fp32 y fp16 documentados en las mediciones de velocidad) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, heredado del reranker Ettin de 68 M de parametros (a su vez derivado de `jhu-clsp/ettin-encoder-68m`, con licencia MIT). Sobre esa base se realizo un afinamiento de decision de 2 epocas, 100.807 pasos de optimizador y 3.000 millones de tokens, con secuencias de hasta 8.192 tokens y aproximadamente 1,26 millones de registros de decision.

Los objetivos de entrenamiento combinan la respuesta correcta de cada pregunta con, para la mayoria de preguntas, las probabilidades predichas por dos modelos de decision propios de 400 M de parametros de Aneurologic. Cada uno de esos dos modelos etiqueto solo la mitad de los registros que no habia visto durante su propio entrenamiento, y se excluyeron las familias de tareas en las que apenas superaban la linea base de responder siempre la opcion mas frecuente. El checkpoint publicado es el mejor de cuatro ejecuciones de entrenamiento que solo difieren en la semilla aleatoria.

La innovacion practica no esta en la arquitectura sino en el paradigma de uso: en lugar de generar texto, el modelo puntua directamente las descripciones de las opciones en un unico forward pass, lo que elimina la necesidad de decodificacion autoregresiva y reduce la latencia a decenas de milisegundos en CPU y a unos 10 ms en una Jetson Orin Nano Super con fp16 y CUDA graph capturado.

## Capacidades

- Clasificacion de intencion en dominios de banca y atencion al cliente (BANKING77, CLINC150).
- Decisiones de tipo si/no con opciones descritas opcionalmente (`true`/`false`).
- Decisiones de eleccion unica entre dos o mas opciones con descripcion libre.
- Comprobacion de llamadas a funciones y decisiones de uso de herramientas (BFCL, API-Bank, When2Call).
- Deteccion de phishing sobre el benchmark PhishNChips.
- Puntuacion calibrada por opcion (probabilidades, no etiquetas duras).
- Procesamiento por lotes: todas las preguntas de una llamada se ejecutan como un lote de secuencias en un solo paso.
- No genera texto, no razona, no responde preguntas de conocimiento y no soporta tool calling generativo.
- Solo ingles.

## Casos de uso

- Enrutado de intencion en atencion al cliente: dado el mensaje de un cliente, el modelo devuelve la probabilidad de cada intencion (tarjeta perdida, saldo, transferencia, comisiones) en un unico forward pass, lo que permite derivar la conversacion al flujo adecuado antes de invocar un LLM generativo.
- Clasificacion previa en pipelines de agentes: decidir si una peticion requiere llamar a una herramienta, preguntar al usuario o responder directamente, usando preguntas de eleccion con opciones descritas; encaja como primer filtro barato antes de un modelo mayor.
- Filtrado de phishing y contenido sospechoso: el modelo obtiene 0,85 en PhishNChips, por lo que puede actuar como clasificador de primera pasada en correos o mensajes, siempre con validacion sobre datos propios.
- Despliegue en dispositivos embebidos: con 68 M de parametros y unos 10 ms por forward pass en Jetson Orin Nano Super, es viable para decidir en local en robots, camaras o pasarelas IoT sin conexion a la nube.
- Moderacion y triaje en CPU: en un servidor x86 con 4 hilos y fp32 el forward pass tarda unos 75 ms, suficiente para clasificar en tiempo casi real sin GPU.
- Etiquetado y aumento de datos: usar las probabilidades por opcion como senal blanda para preetiquetar grandes volumenes de texto en tareas de clasificacion, reduciendo el coste de anotacion manual.
- Comprobacion de argumentos en function calling: validar si una llamada a funcion propuesta por otro modelo cumple los requisitos esperados (BFCL 0,79) antes de ejecutarla.

## Benchmarks y rendimiento

Resultados publicados en la model card (Decision Index 0.3, 37 benchmarks en cinco areas, corregido por azar; 0 = aleatorio):

| Modelo | Parametros | Indice publico | Licencia |
|---|---:|---:|---|
| AFM Juri 68M (este checkpoint) | 68 M | 38,07 | Apache-2.0 |
| AFM Juri 68M, media de 4 ejecuciones | 68 M | 37,78 (rango 37,43-38,07) | Apache-2.0 |
| Amber 68M (segun el board) | 68 M | 37,89 | CC BY-NC 4.0 |

Desglose por area de este checkpoint (0 = azar):

| Area | Puntuacion |
|---|---:|
| Conocimiento y razonamiento | 0,107 |
| Lenguaje | 0,353 |
| Recuperacion y clasificacion | 0,631 |
| Herramientas y automatizacion | 0,569 |
| Artes | 0,315 |

Resultados en familias de tareas no vistas en entrenamiento (6.179 preguntas): exactitud 0,55, Brier score 0,53, error de calibracion esperado 0,080.

Habilidades concretas destacadas: BANKING77 0,92, CLINC150 0,89, PhishNChips 0,85, BFCL 0,79, When2Call 0,76, API-Bank 0,63. En pruebas de conocimiento y razonamiento esta practicamente en azar: HLE 0,00, GSM8K 0,01, MMLU-Pro 0,05, GPQA Diamond ~0,06, WinoGrande 0,17.

Velocidad del forward pass (entrada de 256 tokens con 4 opciones, lote 1, mediana):

| Hardware | Configuracion | Tiempo por forward pass |
|---|---|---:|
| CPU x86 (Xeon 8375C, 4 hilos) | PyTorch fp32 | 75 ms |
| NVIDIA Jetson Orin Nano Super | fp16, CUDA graph capturado | 10,2 ms |

## Requisitos de hardware

- VRAM estimada: muy baja; con 68 M de parametros en fp16 ocupa aproximadamente 140 MB de pesos y en fp32 unos 280 MB, mas el coste de activaciones para secuencias de hasta 8.192 tokens.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo esta pensado para CPU y para NVIDIA Jetson Orin Nano Super. En servidor, una L40S se uso para las evaluaciones, pero no es necesaria.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU de portatil.
- Opciones de despliegue: libreria transformers con safetensors; el repositorio incluye el wrapper `juri.py` con `Juri.load(path)` y `Juri.load(path, graph=True)` para la ruta rapida con CUDA graph en Jetson. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia: 75 ms por forward pass en CPU x86 con 4 hilos (fp32) y 10,2 ms en Jetson Orin Nano Super (fp16 con CUDA graph). No se han publicado mediciones en portatiles Apple ni cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Indice publico (Decision Index 0.3) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| AFM Juri 68M | 68 M | 8.192 | 38,07 (media 4 ejecuciones 37,78) | Apache-2.0 | Hugging Face |
| Amber 68M | 68 M | no disponible | 37,89 | CC BY-NC 4.0 | Hugging Face |
| AFM Juri Lite 32M (misma familia) | 32 M | no disponible | no disponible en esta ficha | Apache-2.0 (presumible, no confirmado) | Hugging Face |

La comparacion principal es con Amber 68M: mismo tamano, puntuacion practicamente identica dentro del ruido entre ejecuciones (diferencia de 0,11), pero con licencia Apache-2.0 que permite uso comercial sin las restricciones de CC BY-NC 4.0. Como alternativa dentro de la propia familia, AFM Juri Lite 32M ofrece un modelo aun mas pequeno, con cifras end-to-end de latencia documentadas en su propia model card.

## Limitaciones y advertencias

- No es un modelo de conocimiento ni de razonamiento: obtiene practicamente azar en HLE, GSM8K, MMLU-Pro, GPQA Diamond, CLadder, ChessBench y WinoGrande. No debe usarse para responder preguntas factuales.
- Las preguntas de tipo si/no sobre tareas nuevas son el punto debil de la familia: en el modelo de 32 M, comprobaciones manuales dieron probabilidades similares para entradas claramente distintas, y las decisiones libres de agente (llamar herramienta, preguntar, responder, rechazar) resultaron poco fiables. No se han repetido esas comprobaciones para este checkpoint, por lo que debe asumirse la misma debilidad y validarse con datos propios.
- No es una barrera de seguridad ni un filtro de contenido, y no se ha probado en decisiones de alto riesgo.
- Solo soporta ingles; no hay capacidades multilingues.
- No genera texto ni soporta tool calling generativo; es un clasificador de opciones.
- El checkpoint publicado es el mejor de cuatro ejecuciones, lo que puede inflar ligeramente la expectativa de rendimiento frente a la media real (37,78).
- Licencia Apache-2.0: permite uso comercial y no comercial, pero conviene revisar las condiciones del modelo base (`cross-encoder/ettin-reranker-68m-v1`, Apache-2.0) y de `jhu-clsp/ettin-encoder-68m` (MIT) por si se redistribuyen pesos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de calibracion: las probabilidades deben validarse con el error de calibracion esperado observado (0,080) y pueden degradarse fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aneurologic/afm-juri-68m
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- Encoder original Ettin: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Repositorio con `example.py` y wrapper `juri.py`: incluido en el propio repositorio de Hugging Face del modelo
- Decision Index (suite de evaluacion): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible

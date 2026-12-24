# litert-community/MoViNet-A0-Stream-LiteRT

## Resumen

MoViNet-A0-Stream-LiteRT es una version convertida a LiteRT (TFLite) del modelo MoViNet-A0 de Google Research, especializada en reconocimiento de acciones en video de forma continua. Se trata de un modelo de clasificacion de video que procesa un flujo de fotogramas de camara uno a uno, con memoria constante y en tiempo real, y esta disenado para ejecutarse integramente en el delegado GPU de LiteRT (`CompiledModel`), sin recurso a CPU. Clasifica 600 clases de acciones humanas del dataset Kinetics-600 y esta publicado bajo licencia Apache 2.0 por la comunidad litert-community.

El modelo parte de un checkpoint oficial de MoViNet-A0 (arquitectura convolucional causal 2+1D) convertido desde PyTorch, con aproximadamente 3,75 millones de parametros y un tamano de 15 MB. Su principal aportacion tecnica es que ha sido reescrito como un grafo funcional unicamente 4D, con 47 entradas y 28 salidas, de modo que el estado recurrente (buffers de convoluciones temporales y sumas acumuladas de pooling) se transporta explicitamente por las entradas y salidas del grafo en lugar de residir en tensores 5D que el delegado GPU no puede compilar.

Es relevante porque permite reconocimiento de acciones en video en dispositivos Android o en navegador via WebGPU, con latencias de milisegundos (4,63 ms p50 en Raspberry Pi 5 con CPU/XNNPACK y 13,3 ms p50 en Chromium sobre M4 Max con WebGPU), cumpliendo el objetivo de inferencia en el borde sin servidor ni GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN causal 2+1D (MoViNet-A0, variante streaming) |
| Parametros totales | ~3,75 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (streaming de fotogramas; 1 fotograma por invocacion, memoria constante) |
| Tipos de cuantizacion | no disponible (grafo convertido en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`) |
| Entrada | `[1,3,172,172]` RGB NCHW, rango 0..1, mas 46 entradas de estado |
| Salida | `[1,600]` logits Kinetics-600 mas 27 salidas de estado |
| Numero de clases | 600 (Kinetics-600) |
| Tamano del repo | 0.0 GB (pesos ~15 MB) |
| Libreria | litert / ai-edge-litert |

## Arquitectura y entrenamiento

MoViNet-A0 es una red convolucional causal disenada por Google Research para reconocimiento de video eficiente (paper arXiv:2103.11511). A diferencia de un transformer de video, emplea convoluciones separables 2+1D con causalidad temporal, de modo que cada prediccion depende solo del pasado y del fotograma actual. Las convoluciones temporales y los global-average-pool mantienen buffers del pasado reciente, lo que permite alimentar la red fotograma a fotograma mientras la prediccion se afina a medida que llegan mas fotogramas de la misma accion.

La conversion a LiteRT reescribe el grafo de streaming original, que usaba tensores de estado 5D `[1,T,H,W,C]`, en una version de un solo fotograma y solo 4D: el estado recurrente se expone como entradas y salidas explicitas. En concreto, la entrada 0 es el fotograma actual; las entradas 1 a 28 son los buffers de las 11 convoluciones temporales (con profundidades DIMS `[2,2,2,4,2,2,4,2,2,2,4]`); las entradas 29 a 44 son las sumas acumuladas de pooling espacial (15 bloques SE y la cabeza); la entrada 45 es `inv_count = 1/n`; y la entrada 46 es una constante 1.0. Las salidas 1 a 11 devuelven el fotograma actual de cada convolucion temporal y las salidas 12 a 27 las medias espaciales frescas. El desplazamiento de los buffers y la acumulacion de sumas se hacen en el host.

El convertido es todo float32, sin tensores de rango mayor que 4 y sin operadores incompatibles con GPU. Segun la model card, el grafo coincide con el modelo PyTorch original con correlacion 0.99999999999 y top-5 identico. No hay informacion disponible sobre el dataset de entrenamiento especifico ni sobre el uso de RLHF o DPO (no aplica a un clasificador de video).

## Capacidades

- Reconocimiento de acciones humanas en video con 600 clases de Kinetics-600.
- Clasificacion streaming: una inferencia por fotograma, con prediccion que se afina con los fotogramas sucesivos.
- Inferencia 100 % en dispositivo, con delegado GPU de LiteRT (`CompiledModel`, Accelerator.GPU) sin fallback a CPU.
- Memoria constante respecto a la longitud del video, adecuada para flujos de camara indefinidos.
- Ejecucion en Android (Kotlin) mediante LiteRT CompiledModel y en navegador mediante LiteRT.js con WebGPU.
- Soporte de ejecucion en CPU/XNNPACK para entornos sin GPU.
- No incluye tool calling, function calling, agentes, generacion de texto, vision general, audio ni capacidades multilingues: es exclusivamente un clasificador de video.

## Casos de uso

- Vigilancia en camaras IP o domoticas: alimentar el modelo fotograma a fotograma con la salida de una camara, manteniendo el estado en el host, para detectar acciones como caidas, persecuciones o intrusiones con latencia de milisegundos por fotograma.
- Analisis de video en Android en tiempo real: integrar el `.tflite` via LiteRT CompiledModel con Accelerator.GPU en una app de camara para etiquetar acciones en directo sin subir video a la nube, aprovechando el tamano de 15 MB y el grafo 4D compatible con GPU.
- Filtrado de clips en el navegador: con LiteRT.js y WebGPU en Chromium, clasificar fotogramas de un video subido por el usuario en cliente (13,3 ms p50 sobre M4 Max) para pre-filtrar o etiquetar antes de enviar solo los segmentos relevantes al servidor.
- Sistemas de monitorizacion industrial o deportiva: procesar flujos de camara con memoria constante para detectar posturas o acciones repetitivas o anomalas sin almacenar el video completo.
- Automatizacion de anotacion de datasets de video: aplicar el modelo a videos largos fotograma a fotograma para generar etiquetas preliminares de Kinetics-600 sobre las que revisar manualmente.
- Prototipado en Raspberry Pi 5: dado el rendimiento medido de 4,63 ms p50 con CPU/XNNPACK a 4 hilos, usar el modelo como clasificador en un dispositivo de borde para demos de interaccion o robots pequenos.
- Gestion de catalogos de video (clasificacion automatica de contenido de acciones) en entornos sin GPU de servidor, delegando la clasificacion a dispositivos cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible (es un clasificador de video, no un modelo de lenguaje). Los unicos datos de rendimiento publicados en la model card son mediciones en dispositivo:

| Entorno | Runtime / acelerador | Latencia p50 | Fecha | Notas |
|---|---|---|---|---|
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | 4,63 ms | 2026-08-31 | Medido "on device" |
| Chromium 151 sobre M4 Max | LiteRT.js 2.5.3, WebGPU | 13,3 ms | 2026-08-11 | La salida difiere de CPU (diff relativa maxima 0,042) |
| Pixel 8a | LiteRT CompiledModel GPU | no disponible (solo se indica que fija "jumping jacks" en unos pocos fotogramas) | no disponible | Comportamiento cualitativo |

Paridad con el modelo original: correlacion de 0,99999999999 y top-5 identico frente al modelo PyTorch (dato de la model card). No hay metricas de precision (top-1, top-5) sobre Kinetics-600 publicadas en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria: al ser un modelo de ~3,75 M de parametros en float32, los pesos ocupan del orden de 15 MB; los buffers de estado del host son pequenos (11 shift registers y 16 sumas), de modo que cabe holgadamente en cualquier dispositivo con memoria GPU compartida para tensores 4D.
- GPU de escritorio o servidor: no esta pensado para A100/H100; su delegado objetivo es GPU movil/embebida compatible con LiteRT (Mali, con advertencias conocidas) y WebGPU en navegador.
- GPU de consumo: funciona en el cuerpo de la GPU integrada de dispositivos Android y en WebGPU sobre Apple M4 Max; no hay datos publicados para RTX 4090 ni similares bajo LiteRT.
- CPU: funciona en Raspberry Pi 5 con XNNPACK a 4,63 ms p50, lo que cubre escenarios sin GPU.
- Despliegue: LiteRT (Python, `ai_edge_litert.interpreter`), LiteRT `CompiledModel` en Android con Accelerator.GPU, y LiteRT.js con WebGPU en navegador. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de grafo TFLite.
- Latencia: 4,63 ms p50 (CPU en Raspberry Pi 5) y 13,3 ms p50 (WebGPU en M4 Max). Throughput no publicado.
- Restriccion clara: el grafo requiere tensores de rango <= 4 y el estado se gestiona en el host; no hay fallback automatico de GPU a CPU.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion disponible. Las alternativas naturales (otras variantes de MoViNet como A1 o A2, o modelos de acciones como SlowFast o X3D) no aparecen con datos en la ficha; se indica "no disponible" para una comparativa con numeros. La unica referencia cruzada disponible es el checkpoint original de MoViNet-A0 (via `Atze00/MoViNet-pytorch`) frente al cual este modelo mantiene paridad numerica (correlacion 0,99999999999, top-5 identico) pero con ejecucion en LiteRT GPU y estado expuesto por I/O.

## Limitaciones y advertencias

- La salida en WebGPU difiere de la de CPU (diff relativa maxima 0,042), por lo que pueden producirse cambios en el top-1 en algunos fotogramas; validar en el dispositivo objetivo.
- El modelo esta restringido a 600 clases de Kinetics-600; cualquier accion fuera de ese vocabulario se mapeara a la clase mas cercana.
- No hay informacion sobre sesgos del conjunto Kinetics-600 ni sobre su comportamiento en entornos no representados; como modelo entrenado en video de acciones humanas, hereda los sesgos del dataset.
- Riesgo de confusion en acciones visualmente similares; la prediccion se afina solo con fotogramas nuevos, por lo que clips muy cortos dan predicciones poco fiables.
- La gestion del estado recurrente es responsabilidad del host (desplazar buffers, acumular sumas, reiniciar estado por clip); un error en esta plomeria degrada silenciosamente la precision.
- Segun la model card, mantener el estado dentro del grafo provoco tres bugs silenciosos en Mali CompiledModel; el diseno host-side es una mitigacion, no una garantia.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar la obligacion de incluir el texto de licencia y avisos.
- No es un modelo generativo: no debe usarse para texto, dialogos, agentes ni tareas de razonamiento.
- No hay datos de cuantizacion ni de variantes INT8 en la informacion disponible; el grafo convertido es float32.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/MoViNet-A0-Stream-LiteRT
- Paper MoViNet (arXiv): https://arxiv.org/abs/2103.11511
- Repositorio del convertidor PyTorch: https://github.com/Atze00/MoViNet-pytorch
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/movinet-a0-stream/CARD.md
- Dataset Kinetics: https://github.com/cvdfoundation/kinetics-dataset

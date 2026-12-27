# Me-Daniel/SenseNova-Decision-4B-3.4GB-GGUF

## Resumen

SenseNova-Decision-4B-3.4GB-GGUF es una cuantización comunitaria en formato GGUF del modelo multimodal SenseNova-Decision-4B de SenseNova, publicada por el usuario Me-Daniel. El modelo original es un "modelo de decisión": recibe texto, imágenes o vídeo junto con una pregunta y responde en una sola pasada sin generar texto libre, devolviendo probabilidades sobre opciones, una probabilidad sí/no, una puntuación, una caja delimitadora sobre la imagen o un intervalo temporal sobre el vídeo.

La cuantización reduce el tamaño del original BF16 de 9,1 GB a 3,4 GB, manteniendo intactas la parte de visión y las cabezas de salida (opción, caja y tiempo). Según la model card, con 820 preguntas de opción múltiple en inglés y chino, el archivo replica la respuesta del original en 811 de 820 casos, con una accuracy de 85,6 % frente al 85,6 % del BF16 y una KL media de 0,0043 frente a 0,0110 de la cuantización Q4_K_M oficial de SenseNova.

Es relevante porque demuestra una cuantización selectiva por capas (embedding a 3 bits, matrices de atención a 5-8 bits, capas feed-forward a 4-5 bits) que mejora la fidelidad frente a un Q4_K_M estándar al mismo tamaño. Conviene advertir que **no funciona en llama.cpp, LM Studio ni Ollama estándar**: requiere el runtime específico de SenseNova-Decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 capas, una de cada cuatro con atención completa y el resto con atención lineal |
| Parametros totales | 4.547.151.364 (~4,55 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF DMix Q4_K_M (layout mixto: embedding 3 bits, atención 5-8 bits, feed-forward 4-5 bits); generada con importance matrix |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (SenseNova-Decision-4B-3.4G-DMix-Q4_K_M.gguf, 3,4 GB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida de 32 capas en la que una de cada cuatro capas usa atención completa y las tres restantes atención lineal. Recibe entradas de texto, imagen y vídeo y produce salidas estructuradas mediante cabezas dedicadas: probabilidades de opción, probabilidad sí/no, rating, caja delimitadora y intervalo temporal. La cuantización conserva sin cambios la parte de visión y las cabezas de salida del original.

El proceso de cuantización de esta versión comunitaria consta de tres pasos descritos en la model card: (1) recogida de una importance matrix en el runtime de SenseNova-Decision a partir de 690 peticiones de decisión (texto en inglés y chino, imágenes, cajas y fotogramas de vídeo) no usadas para evaluación; (2) ajuste del layout por capas evaluando la degradación por GB ahorrado, lo que llevó a almacenar el embedding a 3 bits, las matrices de atención a 5-8 bits y las capas feed-forward a 4-5 bits; (3) reutilización intacta de visión y cabezas. No se dispone en la información proporcionada de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO del modelo base.

## Capacidades

- Clasificación de opciones múltiples: devuelve probabilidades por opción a partir de texto o texto más imagen.
- Preguntas binarias: probabilidad sí/no.
- Ratings y puntuaciones numéricas.
- Image grounding: devuelve una caja delimitadora sobre la imagen.
- Video temporal grounding: devuelve un intervalo temporal sobre una línea de tiempo.
- Entrada multimodal combinada: texto, imagen y vídeo (fotogramas) en la misma petición.
- Clasificación de texto (pipeline tag `text-classification`).
- Extracción de características (tag `feature-extraction`).
- Multilingüe limitado a chino e inglés.
- No genera texto libre: la salida es siempre estructurada.
- Sin soporte documentado de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Enrutado de peticiones en atención al cliente: dado un mensaje del usuario, obtener la probabilidad de cada categoría o intención con una sola pasada, lo que evita la latencia de decodificación autoregresiva.
- Moderación de contenido binaria: cálculo rápido de probabilidad sí/no sobre texto o imagen para filtrar contenido antes de un pipeline más costoso.
- Detección localizada en imagen: devolver la caja delimitadora de un objeto o región descrita en texto, útil en pipelines de inspección visual o anotación asistida.
- Búsqueda por intervalos en vídeo: localizar el tramo temporal donde ocurre un evento descrito en texto, aplicable a indexación y resumen de archivos de vídeo.
- Evaluación de reseñas y encuestas: asignar ratings numéricos o categorías a reseñas en inglés y chino sin generar texto intermedio.
- Control visual en robótica o automatización: clasificar entre opciones discretas y localizar la región relevante de un fotograma para decisiones de bajo nivel.
- Despliegue en equipos con poca memoria: al ocupar 3,4 GB, puede ejecutarse en Mac con Apple silicon o GPUs de consumo con capacidad suficiente, siempre que se use el runtime específico.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados en el runtime de SenseNova-Decision sobre 820 preguntas de opción múltiple (inglés y chino, con y sin imagen) y sobre 80 cajas y 40 intervalos temporales.

| Métrica | Este archivo (3,4 GB) | SenseNova Q4_K_M (3,4 GB) | Original BF16 (9,1 GB) |
|---|---|---|---|
| KL media al original (menor es mejor) | 0,0043 | 0,0110 | – |
| Misma respuesta que el original | 811 / 820 | 800 / 820 | – |
| — Texto en inglés | 474 / 480 | 466 / 480 | – |
| — Texto en chino | 179 / 180 | 176 / 180 | – |
| — Preguntas con imagen | 158 / 160 | 158 / 160 | – |
| Accuracy | 85,6 % | 85,3 % | 85,6 % |
| Cajas (80): IoU con el original | 0,979 | 0,973 | – |
| Cajas: IoU con la caja correcta | 0,849 | 0,845 | 0,846 |
| Tiempo (40): IoU con el original | 0,950 | 0,905 | – |
| Tiempo: IoU con el intervalo correcto | 0,724 | 0,703 | 0,732 |

Distancia (KL media) al original por benchmark, este archivo frente a SenseNova Q4_K_M:

| Benchmark | Este archivo | SenseNova Q4_K_M |
|---|---|---|
| ARC | 0,00041 | 0,00138 |
| ANLI | 0,00461 | 0,01443 |
| CLINC150 | 0,01701 | 0,01801 |
| When2Call | 0,00649 | 0,04151 |
| Amazon reviews | 0,00169 | 0,00622 |
| SST-2 | 0,00186 | 0,00187 |
| CMMLU | 0,00681 | 0,01080 |
| OCNLI | 0,00104 | 0,00546 |
| C3 | 0,00118 | 0,00239 |
| AI2D | 0,00616 | 0,01709 |
| ScienceQA | 0,00058 | 0,00131 |
| Global | 0,0043 | 0,0110 |

La KL media de este archivo es 0,40 veces la del Q4_K_M oficial (intervalo del 95 %: 0,23-0,67). Es más cercano al original en diez de once benchmarks y está a la par en SST-2. La confianza de la respuesta elegida varía menos de 0,1 puntos porcentuales de media, aunque puede moverse hasta 33 puntos en una pregunta individual reñida.

## Requisitos de hardware

- VRAM estimada: entorno a 3,4 GB solo para los pesos; hay que sumar la memoria del runtime (parte de visión y cabezas) y el contexto, no cuantificados de forma explícita en la información disponible.
- GPU recomendadas: no se listan modelos concretos en la información disponible; por tamaño debería caber en GPUs de consumo con 6-8 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090), además de GPUs de datacenter (A100, H100) sin ser necesarias.
- Compatibilidad en consumo: el tamaño de 3,4 GB permite ejecución en sistemas con memoria moderada; la model card muestra instrucciones explícitas para Mac con Apple silicon (Xcode Command Line Tools, `uv` y `ffmpeg` para vídeo).
- Opciones de despliegue: runtime específico SenseNova-Decision (repositorio en GitHub, también distribuido como `runtime.tar.gz` en el repo oficial GGUF). **No funciona en llama.cpp estándar, LM Studio ni Ollama.**
- Latencia y throughput: no disponible; el modelo responde en una sola pasada sin generación de texto, lo que reduce la latencia frente a modelos generativos del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Me-Daniel SenseNova-Decision-4B 3.4GB GGUF | ~4,55 B | no disponible | Accuracy 85,6 % en 820 preguntas; KL 0,0043 al BF16 | Apache-2.0 | Hugging Face, runtime SenseNova-Decision |
| SenseNova-Decision-4B-GGUF-Q4 (oficial) | ~4,55 B | no disponible | Accuracy 85,3 %; KL 0,0110 al BF16 | Apache-2.0 | Hugging Face, runtime SenseNova-Decision |
| SenseNova-Decision-4B (original BF16) | ~4,55 B | no disponible | Accuracy 85,6 %; referencia | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (decisión multimodal con salidas estructuradas) en la información proporcionada.

## Limitaciones y advertencias

- No es ejecutable en llama.cpp, LM Studio ni Ollama; depende del runtime SenseNova-Decision y su API de configuración.
- Es una cuantización comunitaria, no oficial de SenseNova.
- Cualquier pregunta individual puede ver alterada su probabilidad hasta 33 puntos porcentuales frente al original, aunque la media cambie menos de 0,1.
- El modelo no genera texto libre; no sirve para tareas generativas.
- Idiomas limitados a zh y en; no se declara soporte de castellano.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación en el sentido habitual reducido al no generar texto, pero las salidas estructuradas (cajas, intervalos, probabilidades) pueden ser incorrectas y deben validarse en producción.
- Licencia Apache-2.0: uso comercial permitido con atribución y avisos; sin embargo, el modelo base puede estar sujeto a términos adicionales que conviene revisar.
- Los benchmarks publicados se limitan a 820 preguntas, 80 cajas y 40 intervalos; las cifras deben tratarse como indicativas.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Me-Daniel/SenseNova-Decision-4B-3.4GB-GGUF
- Modelo base: https://huggingface.co/sensenova/SenseNova-Decision-4B
- GGUF Q4 oficial de SenseNova: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- Runtime SenseNova-Decision: https://github.com/OpenSenseNova/SenseNova-Decision
- Runtime descargable: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF (archivo `runtime.tar.gz`)

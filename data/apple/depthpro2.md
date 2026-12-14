# apple/DepthPro2

## Resumen

Depth Pro 2 es un modelo de estimación de profundidad monocular métrica desarrollado por Apple, orientado a generar mapas de profundidad densos (un valor en metros por píxel) a partir de una sola imagen, una secuencia de vídeo o una señal de cámara en directo, manteniendo la resolución completa de la entrada. Su propuesta central es doble: bordes de profundidad nítidos en las siluetas de los objetos y coherencia temporal estable entre fotogramas consecutivos, dos problemas que los métodos de profundidad monocular previos solían tratar por separado.

La familia se publica en cuatro tamaños (S, B, L y H+) con 24M, 97M, 334M y 872M parámetros respectivamente, todos ellos compartiendo un estimador de distancia focal independiente de 23,5M parámetros que se activa cuando la imagen o el vídeo no traen la focal registrada. La arquitectura combina un transformer multi-vista que procesa conjuntamente uno o varios fotogramas con un decodificador DPT por fotograma que predice profundidad inversa.

Es relevante ahora porque unifica en un solo modelo la profundidad por imagen y la profundidad por vídeo con una sola pasada, algo poco habitual en la categoría, y porque ofrece variantes que van desde 97 MB hasta 3,5 GB de descarga, lo que permite desplegarlo tanto en un móvil o dispositivo embebido como en una GPU de servidor. La licencia es propia de Apple (apple-amlr), no permisiva genérica, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multi-vista con decodificador DPT por fotograma; estimador de FOV independiente |
| Parámetros totales | 24M (S), 97M (B), 334M (L), 872M (H+); más 23,5M del estimador de focal |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa lotes de 16 fotogramas en el ejemplo de vídeo) |
| Tipos de cuantización | no disponible; la model card indica que se ejecuta en bfloat16 en GPU |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apple-amlr (Apple AI/ML Research License) |
| Formato de pesos | safetensors |
| Tarea | Estimación de profundidad monocular métrica (imagen y vídeo) |
| Tamaño de descarga | 97 MB (S), 386 MB (B), 1,3 GB (L), 3,5 GB (H+); 94 MB el estimador de focal |
| Repositorio | apple/DepthPro2 (hub de la familia); pesos en repositorios por tamaño |

## Arquitectura y entrenamiento

El modelo se compone de un transformer multi-vista que procesa de forma conjunta uno o varios fotogramas de entrada y, a continuación, un decodificador DPT que predice un mapa de profundidad inversa para cada fotograma. Según la descripción del método en la model card, tras el primer tercio de los bloques del transformer se produce una modificación en el flujo de información (el texto de la model card se corta en ese punto, por lo que el detalle completo no está disponible). La salida es profundidad métrica en metros por píxel, con valor infinito en regiones como el cielo.

Un componente separado, apple/DepthPro2-focal (23,5M parámetros), estima la distancia focal cuando no se conoce, y se carga junto con cualquiera de los cuatro tamaños. El ejemplo de vídeo procesa 16 fotogramas por lote, generando una predicción por fotograma en orden, lo que sugiere que la consistencia temporal se obtiene por atención conjunta sobre la ventana de fotogramas.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o ajuste por preferencias (poco probables en un modelo de profundidad). Tampoco se detalla la innovación concreta que permite la coherencia temporal más allá de la arquitectura multi-vista.

## Capacidades

- Estimación de profundidad métrica densa (un valor en metros por píxel) a resolución completa de la entrada.
- Funciona con una sola imagen, con secuencias de vídeo y con señal de cámara en directo.
- Coherencia temporal entre fotogramas: la profundidad predicha se mantiene estable de un fotograma al siguiente (métrica de jitter).
- Nitidez en los bordes de los objetos (métrica Boundary F1), superior a métodos de un solo fotograma y de varios fotogramas según la model card.
- Estimación automática de la distancia focal cuando no está registrada, mediante el modelo auxiliar DepthPro2-focal.
- Manejo de regiones a distancia infinita (cielo, horizonte) devolviendo profundidad infinita.
- Cuatro tamaños intercambiables con el mismo código de inferencia, para equilibrar calidad y velocidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y fotogrametría: a partir de una foto o de un vídeo se obtiene un mapa de profundidad métrica por píxel que alimenta pipelines de nube de puntos o malla, sin necesidad de calibración de la cámara gracias al estimador de focal.
- Realidad aumentada en móvil: la variante S (24M parámetros, 97 MB) permite insertar objetos virtuales con oclusión correcta en tiempo real en un dispositivo de gama media.
- Edición fotográfica con desenfoque selectivo: el mapa de profundidad nítido en los bordes permite separar sujeto y fondo con precisión y aplicar bokeh sintético sin máscaras manuales.
- Conducción y robótica: la profundidad métrica por fotograma y la coherencia temporal permiten estimar distancias a obstáculos desde una cámara monocular barata, útil en sistemas de asistencia o de navegación de robots de bajo coste.
- Vídeo volumétrico y postproducción: la consistencia temporal reduce el parpadeo (jitter) entre fotogramas, lo que facilita la generación de vídeo con profundidad para efectos visuales o conversión 2D a 3D.
- Análisis de escenas y accesibilidad: describir la distancia de los objetos en una escena capturada con una cámara para aplicaciones de asistencia a personas con discapacidad visual.
- Control de calidad industrial: medir distancias a piezas desde una única cámara en una línea de montaje, con la variante H+ para máxima nitidez en los bordes.

## Benchmarks y rendimiento

La model card presenta resultados gráficos (no tabulados) de nitidez de bordes (Boundary F1) frente a consistencia temporal (Jitter), promediados sobre los conjuntos Sintel y Spring, y afirma que Depth Pro 2 supera a trabajos previos de un solo fotograma y de varios fotogramas en ambas métricas (mayor F1 y menor jitter). No se proporcionan los valores numéricos concretos ni comparaciones con modelos nombrados en la información disponible.

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de profundidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, la variante S (97 MB) cabe en cualquier GPU consumer, la B (386 MB) y la L (1,3 GB) también, y la H+ (3,5 GB) requiere al menos unos 4-6 GB de VRAM en bfloat16 para los pesos, más memoria para activaciones.
- GPU recomendadas: no especificadas en la model card; por tamaño, una RTX 4090 o superior para la H+ en producción, y GPUs de datacenter (A100, H100) para lotes grandes de vídeo.
- Cabe en GPU consumer: sí, todas las variantes; la S y la B incluso en GPUs de gama baja o integradas con suficiente memoria.
- Opciones de despliegue: el paquete oficial `depth-pro-2` instalable desde GitHub, con soporte de PyTorch y bfloat16; incluye interfaz de línea de comandos y ejemplo de cámara en directo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos numéricos de modelos comparables (por ejemplo, Depth Pro original, MiDaS o Depth Anything) que permitan una comparación rigurosa de parámetros, contexto y rendimiento. La model card solo indica que Depth Pro 2 supera a métodos previos de un solo fotograma y de varios fotogramas en Boundary F1 y Jitter sobre Sintel y Spring, sin nombrarlos ni dar cifras.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Depth Pro 2 (S/B/L/H+) | 24M / 97M / 334M / 872M | no disponible | apple-amlr | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia apple-amlr: no es una licencia permisiva genérica; conviene revisar el texto completo en el enlace de licencia antes de cualquier uso comercial o de redistribución.
- La model card no documenta sesgos del dataset de entrenamiento ni su composición, por lo que no es posible evaluar sesgos geográficos, demográficos o de escena.
- Riesgo de alucinación en el sentido de profundidades plausibles pero incorrectas en escenas fuera de la distribución de entrenamiento (superficies reflectantes, transparentes, texturas repetitivas o iluminación extrema).
- El detalle del método se corta en la model card proporcionada; no se puede verificar la innovación técnica exacta ni el proceso de entrenamiento.
- No hay información sobre idiomas porque el modelo no procesa texto; no aplica.
- El tamaño del repositorio aparece como 0.0 GB en los metadatos, probablemente porque los pesos se distribuyen en repositorios separados por tamaño (DepthPro2-S, -B, -L, -H y -focal).
- Para producción en vídeo, la ventana de procesamiento por lotes (16 fotogramas en el ejemplo) puede limitar la coherencia en secuencias muy largas o con cortes de escena.
- La licencia y la falta de benchmarks numéricos publicados dificultan la comparación objetiva con alternativas antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apple/DepthPro2
- Variante S: https://huggingface.co/apple/DepthPro2-S
- Variante B: https://huggingface.co/apple/DepthPro2-B
- Variante L: https://huggingface.co/apple/DepthPro2-L
- Variante H+: https://huggingface.co/apple/DepthPro2-H
- Estimador de focal: https://huggingface.co/apple/DepthPro2-focal
- Repositorio GitHub: https://github.com/apple-aiml-research/ml-depth-pro-2
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26603
- Página del proyecto: https://apple-aiml-research.github.io/ml-depth-pro-2/
- Licencia del modelo: https://github.com/apple-aiml-research/ml-depth-pro-2/blob/main/LICENSE_MODEL

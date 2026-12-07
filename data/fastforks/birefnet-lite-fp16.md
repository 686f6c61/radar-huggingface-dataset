# fastforks/birefnet-lite-fp16

## Resumen

birefnet-lite-fp16 es una conversión a float16 de los pesos de BiRefNet_lite, un modelo de segmentación dicotómica de imágenes de alta resolución (DIS) y matting desarrollado por ZhengPeng y colaboradores y publicado en el artículo "Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (CAAI AIR 2024). No se trata de un modelo nuevo ni reentrenado: es exactamente el mismo conjunto de pesos que el original en float32, redondeado a media precisión para reducir a la mitad el espacio en disco y, presumiblemente, el uso de memoria en inferencia. La conversión la firma fastforks, un proyecto de herramientas de carga de pesos que no tiene relación con los autores originales.

El modelo resuelve la tarea de separar un objeto saliente del fondo con un canal alfa de alta calidad, es decir, genera una máscara de matting (alpha matte) a partir de una imagen RGB. Su relevancia práctica está en el tamaño: con 89,2 MB en float16 (frente a 177,6 MB del original), es un candidato ligero para pipelines de recorte, edición fotográfica, generación de assets o preprocesado en producción donde el presupuesto de memoria y almacenamiento importa.

La arquitectura subyacente es BiRefNet, una red con backbone Swin Transformer de variante ligera (Swin-T) y módulos de referencia bilateral para combinar información de alto y bajo nivel. La model card no detalla el número de parámetros ni la longitud de contexto (no aplica, al ser un modelo de visión), y la información disponible se limita a la conversión de pesos y su verificación numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (backbone Swin Transformer ligero, Swin-T) con módulos de referencia bilateral |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | float16 (esta versión); el original está en float32 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`birefnet_lite-fp16.safetensors`, 89,2 MB) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación diseñada para la tarea de segmentación dicotómica de imágenes de alta resolución (DIS), en la que se separa un objeto saliente del fondo con bordes finos. Emplea un backbone Swin Transformer en su variante ligera (Swin-T) y añade módulos de referencia bilateral que combinan características de alto nivel (semántica) con características de bajo nivel (detalle espacial) para refinar la máscara. El resultado es un canal alfa (alpha matte) por píxel.

El modelo original se entrenó con conjuntos de datos de objeto saliente y matting de estilo DIS5K / HRSOD, según indica la model card, y el backbone Swin-T se preentrenó en ImageNet. No hay información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este tipo de modelo). La conversión a float16 realizada por fastforks no incluye reentrenamiento: cada valor float16 es el redondeo del float32 original. De los 531 tensores en coma flotante, 158 son float16 y el resto se mantienen en float32: 98 por nombre (estadísticas de normalización, embeddings de posición y de tokens) y 275 tensores de dimensión 0 o 1 (sesgos, afines de normalización, escalas). Los nombres de claves, las formas y los tensores enteros no cambian. La conversión es determinista y se realizó con el script `convert_fp16.py` del repositorio de fastforks.

## Capacidades

- Segmentación dicotómica de imágenes de alta resolución: genera una máscara alfa que separa el objeto saliente del fondo.
- Matting de bordes finos: produce un canal alfa continuo, útil para recortes con detalle en pelo, bordes suaves o transparencias.
- Procesamiento de imagen RGB de entrada y salida de máscara por píxel.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la imagen de entrada.
- Compatible con la ruta de carga de fastforks (`fastforks.matting.load`) y, como safetensors estándar, con `load_state_dict` que convierte los tensores float16 al dtype del modelo original.

## Casos de uso

- Recorte automático de producto en e-commerce: el modelo genera la máscara alfa del producto sobre fondo neutro; con 89,2 MB en float16 se puede desplegar en servidores modestos y procesar lotes de imágenes sin reentrenar.
- Edición fotográfica y eliminación de fondo: integrado en una herramienta de escritorio o web, produce un canal alfa de bordes finos que se compone sobre un nuevo fondo; el tamaño reducido permite incluirlo en aplicaciones de cliente ligero.
- Generación de assets para diseño gráfico: extracción de sujetos de fotos para stickers, miniaturas o composiciones; la naturaleza determinista de los pesos facilita resultados reproducibles.
- Preprocesado en pipelines de visión por computador: como paso previo a clasificación, detección o generación de imágenes, se usa para aislar el objeto de interés y reducir ruido de fondo.
- Procesamiento por lotes en CPU/GPU de gama media: al ser un modelo ligero, se puede ejecutar en lotes grandes en una sola GPU consumer, lo que abarata el coste por imagen en tareas de moderación o catalogación.
- Investigación en segmentación y matting: sirve como baseline reproducible en float16 para comparar el impacto de la precisión reducida frente al original float32, con tolerancias verificadas (error medio de 4e-06 a 5e-06 en la máscara alfa).
- Integración en aplicaciones móviles o edge: el archivo de 89,2 MB es manejable para empaquetarse en apps que necesiten recorte local sin conexión.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo de segmentación. Sí incluye una verificación numérica de la conversión frente al original float32, con la media y el máximo del error absoluto de la máscara alfa contra la salida de referencia almacenada, ejecutada en una RTX 5060 Ti con torch 2.14.1+cu130 el 2026-12-07:

| Modo | Este archivo (media / máx) | Original (media / máx) | Cota (media / máx) | Este archivo vs original | Resultado |
|---|---|---|---|---|---|
| portable | 4e-06 / 1,4e-05 | 4e-06 / 1,4e-05 | 6e-06 / 2,1e-05 | idéntico | PASS |
| kernels | 5e-06 / 1,5e-05 | 5e-06 / 1,5e-05 | 6e-06 / 2,1e-05 | idéntico | PASS |

No se han publicado resultados de benchmarks en la información disponible más allá de esta verificación de equivalencia numérica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 89,2 MB en float16, por lo que la huella de memoria es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: la verificación se ejecutó en una RTX 5060 Ti; por tamaño, debería funcionar en cualquier GPU con al menos unos pocos GB de VRAM (no se especifica el mínimo exacto).
- Cabe en GPU consumer: sí, con alta probabilidad en cualquier GPU moderna de gama media o superior; el dato exacto de VRAM mínima no está disponible.
- Opciones de despliegue: la vía documentada es `fastforks.matting.load("birefnet-lite", weights=<archivo>)`; como safetensors estándar también se puede cargar con `load_state_dict` en el modelo de los autores. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| birefnet-lite-fp16 (este) | no disponible | no aplica | Segmentación DIS / matting | MIT | Hugging Face, 89,2 MB |
| ZhengPeng7/BiRefNet_lite (original) | no disponible | no aplica | Segmentación DIS / matting | MIT | Hugging Face, 177,6 MB en float32 |
| Otros modelos de matting/segmentación | no disponible | no aplica | Segmentación / matting | no disponible | no disponible |

La única comparación con datos concretos es frente al original float32: misma arquitectura y mismos pesos, con la mitad de tamaño y una diferencia numérica en la máscara alfa indistinguible según la verificación (idéntico en media y máximo). No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con conjuntos de objeto saliente y matting, puede tener un rendimiento desigual según el tipo de objeto o fondo.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la máscara puede incluir regiones incorrectas en imágenes ambiguas o con múltiples objetos salientes.
- Limitaciones de contexto o idioma: no aplica contexto de texto; no procesa lenguaje natural ni instrucciones.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución del aviso de copyright original (Copyright (c) 2024 ZhengPeng). La conversión float16 es de los mantenedores de fastforks, no de los autores.
- Caveat de producción: fastforks no usa este repositorio por defecto; la model card de `birefnet-lite` sigue apuntando al archivo float32 original, por lo que hay que indicar explícitamente la ruta de los pesos al cargar.
- La carga con fastforks registra un aviso de "pesos proporcionados por el usuario"; sin fastforks, `load_state_dict` convierte los tensores float16 al dtype del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `fastforks` es específica del proyecto; la integración en otros frameworks no está documentada.
- No se dispone de información sobre latencia, throughput ni VRAM mínima, lo que limita la planificación de capacidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/birefnet-lite-fp16
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Revisión concreta del modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite/tree/aa62cd87eafb9cc43056d08ef3615a14628b831d
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/tools/convert_fp16.py
- Script de verificación: https://github.com/kleinicke/fastforks/blob/f1afffdf1c2590a1c9bab0541e8f1ee54c69dda4/results/weights_16bit_survey/verify_batch1.py
- Repositorio de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Licencia del código de BiRefNet: https://github.com/ZhengPeng7/BiRefNet/blob/main/LICENSE

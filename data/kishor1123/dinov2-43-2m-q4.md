# kishor1123/dinov2-43.2m-q4

## Resumen

`dinov2-43.2m-q4` es un clasificador de imágenes derivado de Meta DINOv2 ViT-B con registros, ajustado fino sobre las 1.000 clases de ImageNet-1K y almacenado con cuantización de 4 bits (4 bits por peso de media). Lo publica el usuario kishor1123 con peso total de 43,2 millones de pesos en un único archivo de 23,5 MB, lo que reduce drásticamente el tamaño de descarga y almacenamiento.

El modelo resuelve una tarea concreta: asignar una imagen RGB de 224 × 224 píxeles a una de las 1.000 clases de ImageNet-1K. Su interés radica en el compromiso entre tamaño de almacenamiento (23,5 MB) y precisión reportada (83,82 % top-1, 97,05 % top-5), útil para entornos con restricciones de descarga o de empaquetado de artefactos.

No es un modelo de lenguaje: no genera texto ni dispone de ventana de contexto conversacional. La arquitectura base es un Vision Transformer (ViT-B) de 86 millones de parámetros en su versión original, aquí destilado a 43,2 millones de pesos efectivos tras el ajuste y la cuantización. La inferencia requiere el archivo `model.py` incluido en el repositorio, ya que no es compatible con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-B with registers, fine-tuned) |
| Parametros totales | 43,2 millones de pesos (22.466.408 parámetros reportados en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de 224 × 224 píxeles RGB) |
| Tipos de cuantizacion | 4-bit (4 bits por peso de media); los pesos se descomprimen a float32 al cargar |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 para el modelo base; los términos de ImageNet-1K restringen el uso comercial del clasificador |
| Formato de pesos | safetensors (requiere `model.py` del repositorio; no compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-with-registers-base`, un ViT-B de DINOv2 con tokens de registro, una variante que añade tokens adicionales para mejorar la coherencia de los mapas de atención y eliminar artefactos en la representación de características. Sobre esa base se ha realizado un ajuste fino supervisado para clasificación en las 1.000 clases de ImageNet-1K, añadiendo la cabeza de clasificación correspondiente.

La cuantización a 4 bits reduce el almacenamiento a 23,5 MB, pero los pesos se descomprimen a float32 en memoria durante la carga: el uso en memoria es de aproximadamente 175 MB, con un pico de 217 MB de VRAM para una imagen y 735 MB para un lote de 64 imágenes (medido en PyTorch en float32, sin contar el propio consumo del framework). La model card no describe los detalles de entrenamiento (número de épocas, hiperparámetros, composición del dataset más allá de ImageNet-1K). No se menciona uso de RLHF ni DPO, lo cual es coherente con un modelo discriminativo.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K.
- Extracción de características visuales de la imagen de entrada (la salida es un vector de 1.000 puntuaciones de clase).
- Inferencia por lotes: soporta lotes de 64 imágenes con 735 MB de pico de VRAM.
- Entrada fija de 224 × 224 píxeles RGB, con recorte central (center crop) en la evaluación.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- Capacidades especiales: cuantización 4-bit para almacenamiento compacto.

## Casos de uso

- Clasificación de imágenes en el borde o en entornos con restricciones de descarga: el archivo de 23,5 MB permite empaquetar el modelo en contenedores, firmware o dispositivos con poco almacenamiento, clasificando imágenes de 224 × 224 píxeles en una de las 1.000 categorías de ImageNet-1K.
- Filtrado y etiquetado automático de conjuntos de datos: procesar lotes de 64 imágenes con 735 MB de pico de VRAM para preetiquetar millones de imágenes en un pipeline de curación de datasets, siempre que las categoralías coincidan con las de ImageNet-1K.
- Extracción de características como backbone congelado: la salida intermedia del ViT-B puede emplearse como representación visual de 768 dimensiones (según la base DINOv2 ViT-B) para tareas downstream de búsqueda por similitud o clustering visual.
- Prototipado y demostraciones en tiempo real: el pico de 217 MB de VRAM para una imagen permite ejecutar la inferencia en GPU consumer de gama baja (por ejemplo, tarjetas con 4 GB o menos) y en portátiles con 8 GB de RAM.
- Verificación de calidad de modelos de clasificación: como referencia compacta para comparar el impacto de la cuantización 4-bit frente al modelo base en un conjunto de validación de 50.000 imágenes de ImageNet-1K.
- Selección de contenido en sistemas de moderación visual asistida: encuadrar la tarea dentro de las 1.000 clases de ImageNet-1K para detección de categorías concretas (por ejemplo, objetos peligrosos o tipos de producto), sin que el modelo pueda ir más allá de esa taxonomía.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1K (validación, 50.000 imagenes) | Top-1 accuracy | 83,82 % (±0,32, intervalo de confianza del 95 %) |
| ImageNet-1K (validación) | Top-5 accuracy | 97,05 % |

Evaluado con los archivos del repositorio, un recorte central por imagen a 224 × 224 píxeles.

| Dato de inferencia | Valor |
|---|---|
| Peso del archivo | 23,5 MB |
| Bits por peso | 4 de media |
| Entrada | 224 × 224 píxeles RGB |
| Pesos en memoria | ~175 MB |
| Pico de VRAM, 1 imagen | 217 MB |
| Pico de VRAM, 64 imágenes | 735 MB |

No hay otros benchmarks publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 217 MB de pico para una imagen y 735 MB para un lote de 64 imágenes en float32 (medido en PyTorch, sin contar el consumo del framework).
- Memoria en RAM/VRAM de los pesos: ~175 MB tras descomprimir.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona en GPUs consumer (RTX 4090, RTX 3060, GTX 1650, etc.) y previsiblemente en CPU con latencias mayores.
- Cabe en GPU consumer: sí, en cualquier modelo con más de 1 GB de VRAM.
- Opciones de despliegue: PyTorch con el `model.py` del repositorio; no es compatible con `transformers`, por lo que no se puede cargar directamente en vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea / dataset | Top-1 | Licencia | Formato |
|---|---|---|---|---|---|
| kishor1123/dinov2-43.2m-q4 | 43,2 M (22.466.408 en metadatos) | ImageNet-1K | 83,82 % | Apache 2.0 (con restricción ImageNet-1K) | safetensors + model.py |
| facebook/dinov2-with-registers-base | ~86 M (ViT-B) | Backbone vision / clasificación | no disponible en la información | Apache 2.0 | safetensors (`transformers`) |
| Otros clasificadores ViT-B de ImageNet-1K | no disponible | ImageNet-1K | no disponible | variable | variable |

La única referencia directa disponible es el modelo base `facebook/dinov2-with-registers-base`; no se han proporcionado datos de benchmarks de terceros para comparar de forma cuantitativa.

## Limitaciones y advertencias

- El tamaño reducido es para almacenamiento y descarga: al cargar, los pesos se descomprimen a float32 y el consumo real de memoria es ~175 MB, no 23,5 MB.
- Solo conoce las 1.000 clases de ImageNet-1K y siempre responde con una de ellas; cualquier entrada fuera de esa taxonomía recibirá una etiqueta incorrecta.
- La evaluación se limita a ImageNet-1K; no hay datos de rendimiento en otros dominios ni con otras resoluciones o aumentos de datos.
- La model card no describe los detalles de entrenamiento (datos, hiperparámetros, duración), lo que dificulta auditar sesgos y comportamiento en dominios fuera de distribución.
- Licencia: el modelo base es Apache 2.0, pero los términos de ImageNet-1K permiten únicamente investigación y educación no comerciales. El uso comercial del clasificador queda restringido por dichos términos.
- Requiere el archivo `model.py` del repositorio; no es compatible con `transformers` ni con pipelines estándar, lo que añade fricción de integración y riesgo de mantenimiento.
- Riesgo de alucinación de etiquetas: al mapear siempre a una de las 1.000 clases, pueden producirse falsos positivos en escenarios de moderación o filtrado automático.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, y creado el 2 de enero de 2027: el soporte comunitario y la validación independiente son inexistentes.

## Enlaces

- https://huggingface.co/kishor1123/dinov2-43.2m-q4
- https://huggingface.co/facebook/dinov2-with-registers-base
- Dataset de referencia (ImageNet-1K): https://huggingface.co/datasets/ILSVRC/imagenet-1k

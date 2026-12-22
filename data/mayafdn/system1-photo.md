# MayaFDN/system1-photo

## Resumen

`MayaFDN/system1-photo` es la torre de imagen del modelo `google/siglip-base-patch16-224` exportada a ONNX (opset 17) y cuantizada a int8. El autor, MayaFDN, la publica como un artefacto de inferencia autocontenido de unos 96 MB (0,1 GB de repositorio) pensado para extraer un vector de características de 768 dimensiones a partir de una imagen de 224x224 píxeles. No es un modelo generativo ni un clasificador con etiquetas: es un extractor de embeddings visuales.

La relevancia de esta ficha es acotada pero clara: se trata de un ejemplo de redistribución optimizada de un modelo base abierto (Apache-2.0) para ejecución en dispositivo, con verificación de integridad mediante longitud y SHA-256, y con una cuantización selectiva que deja las convoluciones en fp32 y solo cuantiza las MatMul. Esa decisión de compromiso entre tamaño y precisión es el aspecto técnicamente más interesante del artefacto.

El modelo está orientado a la aplicación Maya, que lo usa como "photo helper" en el dispositivo. No hay información publicada sobre idiomas, benchmarks ni datos de entrenamiento propios, ya que hereda íntegramente el entrenamiento del SigLIP original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (SigLIP, patch 16, resolución 224) exportado a ONNX opset 17 |
| Parametros totales | no disponible (repo de 0,1 GB; fichero ONNX de 96.304.167 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | int8 dinámica, solo MatMul, per channel; convoluciones en fp32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (fichero `siglip-base-patch16-224-image-qint8-matmul-pc.onnx`) |

Detalles de entrada y salida declarados por el autor:

| Elemento | Valor |
|---|---|
| Entrada `x` | pixel values, shape (1, 3, 224, 224), redimensionado y normalizado con media 0,5 y desviación 0,5 por canal (rango -1 a 1) |
| Salida `v` | vector de imagen pooled de 768 números, sin normalización L2 |
| SHA-256 | `2322c25b123708e99366d28d111df979eeed2fecbbdbf25cedbce8eaca48e7e1` |
| Runtime de cuantización | onnxruntime 1.32.0 |
| Revisión del modelo base | `7fd15f0689c79d79e38b1c2e2e2370a7bf2761ed` |

## Arquitectura y entrenamiento

El artefacto deriva de `google/siglip-base-patch16-224`, un Vision Transformer con parches de 16x16 sobre entradas de 224x224 píxeles. SigLIP se describe en Zhai et al., "Sigmoid Loss for Language Image Pre-Training" (2023), y sustituye la pérdida contrastiva softmax clásica de CLIP por una pérdida sigmoide por pares, lo que permite entrenar sin normalización global sobre el lote. MayaFDN no ha reentrenado nada: exporta la torre de imagen del checkpoint indicado y la cuantiza.

La parte técnica propia del artefacto es la cuantización: dinámica, int8, aplicada únicamente a las operaciones MatMul, con escala por canal, mientras que las convoluciones permanecen en fp32. Este esquema reduce el peso del fichero hasta 96 MB manteniendo las capas donde la cuantización suele degradar más la representación. La exportación se hizo con ONNX opset 17 y la cuantización con onnxruntime 1.32.0. No se documenta calibración con dataset, ni métricas de degradación de calidad respecto al modelo fp32 original.

## Capacidades

- Extracción de características visuales: produce un embedding de 768 dimensiones por imagen, sin normalizar.
- Procesamiento de imagen a resolución fija 224x224 con normalización media 0,5 y desviación 0,5 por canal.
- Inferencia en ONNX Runtime, con cuantización int8 parcial para reducir huella de memoria.
- Verificación de integridad del artefacto mediante longitud y SHA-256, según describe el autor.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye torre de texto: no puede calcular similitudes texto-imagen por sí solo sin emparejarlo con el codificador de texto correspondiente de SigLIP.

## Casos de uso

- Búsqueda visual en dispositivo: el embedding de 768 dimensiones sirve para indexar fotos localmente y recuperar imágenes similares por distancia coseno o producto escalar, sin enviar datos a la nube. Encaja por su tamaño (96 MB) y su ejecución en ONNX Runtime.
- Clasificación zero-shot mediante vecinos cercanos: emparejando este extractor con embeddings de texto precalculados de SigLIP, se pueden etiquetar fotos por similitud sin entrenar un clasificador específico.
- Deduplicación y agrupación de fotos: calcular el vector de cada imagen y agrupar por cercanía permite detectar duplicados, ráfagas o fotos casi idénticas en una galería local.
- Filtrado previo en pipelines de visión: usar el embedding como entrada de un clasificador ligero (regresión logística, MLP pequeño) para tareas como detección de capturas de pantalla, documentos o fotos de producto.
- Búsqueda y recuperación dentro de una aplicación móvil: el autor indica que el modelo se usa en el "photo helper" de la app Maya, ejecutándose en el dispositivo y permaneciendo desactivado hasta superar sus pruebas.
- Verificación de integridad en despliegues: el patrón de comprobar longitud y SHA-256 antes de cargar el fichero es reutilizable en cualquier pipeline que distribuya modelos ONNX a clientes.
- Prototipado rápido de sistemas de recomendación de imágenes: al ser un ONNX pequeño, permite iterar en local sin GPU ni infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (recall@k), precisión de clasificación zero-shot ni comparación de calidad entre la versión int8 y el checkpoint fp32 original.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero ONNX ocupa 96.304.167 bytes (aproximadamente 92 MiB); en ejecución hay que sumar las activaciones de una entrada 1x3x224x224, por lo que el pico de memoria es del orden de unos cientos de MiB.
- GPU recomendadas: no hay datos publicados. Por tamaño, cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) es sobrada; el modelo está claramente orientado a CPU y a dispositivos móviles.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas; también en CPU sin aceleración dedicada.
- Opciones de despliegue: ONNX Runtime (librería declarada por el autor, versión de cuantización 1.32.0); también es exportable a otros runtimes compatibles con ONNX, aunque no está documentado por el autor.
- Latencia y throughput estimados: no disponibles. No se publican mediciones en CPU, GPU ni móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MayaFDN/system1-photo | no disponible (ONNX de 96 MB) | imagen 224x224, salida 768 dims | sin benchmarks publicados | apache-2.0 | Hugging Face, ONNX |
| google/siglip-base-patch16-224 | no disponible en la información | imagen 224x224, salida 768 dims | referencia del base; sin cifras en esta ficha | apache-2.0 | Hugging Face, PyTorch/Safetensors |
| google/siglip-so400m-patch14-384 | no disponible en la información | imagen 384x384 | no disponible | apache-2.0 | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | no disponible en la información | imagen 224x224, salida 512 dims | no disponible | licencia propia de OpenAI | Hugging Face |

La comparativa relevante es frente al propio `google/siglip-base-patch16-224`: misma arquitectura y misma salida de 768 dimensiones, pero este artefacto añade exportación ONNX y cuantización int8 parcial, a cambio de una posible degradación de precisión no medida. Frente a CLIP ViT-B/32, SigLIP usa pérdida sigmoide y salida de 768 dimensiones en lugar de 512.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones.
- La salida no está normalizada L2; cualquier uso con distancia coseno debe normalizar explícitamente el vector.
- La cuantización int8 de MatMul puede introducir una pérdida de calidad frente al checkpoint fp32; el autor no publica métricas de esa degradación.
- La entrada está fijada a 224x224 con normalización media 0,5 y desviación 0,5; usar otra normalización o resolución produce embeddings inválidos.
- No incluye torre de texto, por lo que no sirve por sí solo para búsqueda texto-imagen.
- Sesgos conocidos: no documentados en la información disponible; hereda los del dataset de entrenamiento de SigLIP, no descritos aquí.
- Riesgo de alucinación: no aplica en el sentido habitual, pero los embeddings pueden producir vecinos cercanos engañosos en dominios alejados de los datos de entrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia; el autor remite al fichero `LICENSE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha; no hay evidencia pública de uso fuera de la app Maya.
- El autor indica que la app comprueba longitud y SHA-256 antes de abrir el fichero y que el modelo permanece desactivado hasta superar sus pruebas; conviene replicar esa verificación en cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MayaFDN/system1-photo
- Modelo base: https://huggingface.co/google/siglip-base-patch16-224
- Paper de SigLIP (Zhai et al., 2023, "Sigmoid Loss for Language Image Pre-Training"): no se proporciona URL en la información disponible.

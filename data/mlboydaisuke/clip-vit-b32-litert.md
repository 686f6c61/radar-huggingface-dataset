# mlboydaisuke/clip-vit-b32-litert

## Resumen

CLIP ViT-B/32 LiteRT es un export del codificador de imágenes de CLIP ViT-B/32 (familia OpenAI CLIP / OpenCLIP) convertido con litert-torch para el delegado GPU de LiteRT (`CompiledModel`, ML Drift) en Android. El autor, mlboydaisuke, publica el grafo completo verificado en un Pixel 8a, con las 691 operaciones ejecutándose en el delegado OpenCL.

El modelo no es un clasificador cerrado: es un codificador de imágenes que produce un vector de 512 dimensiones normalizado en L2, que se compara por similitud coseno contra embeddings de texto precalculados. El repositorio incluye `text_embeddings.bin` con 96 etiquetas y `labels.txt`, con el prompt `"a photo of a {label}"`, lo que permite clasificación zero-shot en dispositivo.

Su relevancia actual es de tipo de ingeniería: resuelve un problema concreto de conversión (los tensores 5D de `nn.MultiheadAttention` que no compila el delegado GPU, cuyo máximo es 4D) mediante una reescritura de la atención en 4D con matrices explícitas, más la aproximación estándar GELU → x·sigmoid(1.702x). El resultado es un modelo ligero (repo de 0,4 GB, MLP-torch/utils) desplegable en móvil sin dependencia de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-B/32 (Vision Transformer, patch 32, 12 capas, 768 de dimensión; CLIP) |
| Parámetros totales | No disponible en la información proporcionada (el checkpoint CLIP ViT-B/32 ronda los 86 M en el codificador de imagen, dato no confirmado en la ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de imagen `[1, 3, 224, 224]` |
| Tipos de cuantización | No disponible (el repo publica `.tflite`; no se especifica si cuantizado a int8/fp16) |
| Idiomas soportados | No disponible (el codificador de imagen es independiente del idioma; las etiquetas están en inglés) |
| Licencia | MIT (OpenAI CLIP / OpenCLIP) |
| Formato de pesos | TFLite / LiteRT (`clip_image_encoder.tflite`), más `text_embeddings.bin` (float32 little-endian) y `labels.txt` |

## Arquitectura y entrenamiento

El encoder es el ViT-B/32 de CLIP: un Vision Transformer con parches de 32x32 sobre entradas de 224x224, que devuelve un embedding de 512 dimensiones normalizado en L2. La conversión a LiteRT no entrena nada: es un export del codificador de imagen, con los pesos copiados de forma literal desde el modelo original.

La innovación técnica del export es la compatibilidad con el delegado GPU de ML Drift. Una conversión estándar no compila porque `torch.nn.MultiheadAttention` se baja a tensores RESHAPE de 5D y el delegado GPU admite como máximo 4D. La solución aplicada es reescribir la atención de forma manual en 4D (matmul explícito + softmax), copiando los pesos verbatim para mantener la equivalencia numérica, junto con la aproximación de GELU a x·sigmoid(1.702x). Con ello, el grafo queda limpio para GPU: 691 de 691 operaciones en el delegado.

El lado de texto no se ejecuta en dispositivo: se usan embeddings precalculados con el prompt `"a photo of a {label}"`, guardados en un binario con cabecera `int32 num_labels, int32 dim, float32[num_labels*dim]` (`[96, 512]`). El preprocesado es el estándar de CLIP: RGB, recorte central cuadrado, redimensionado a 224x224, normalización con media `[0.4815, 0.4578, 0.4082]` y desviación `[0.2686, 0.2613, 0.2758]` multiplicadas por 255, en formato planar NCHW. La puntuación se obtiene por similitud coseno y softmax con escala de logit 100.

## Capacidades

- Codificación de imágenes a vectores de 512 dimensiones normalizados en L2.
- Clasificación zero-shot de imágenes frente a un conjunto de etiquetas de texto precalculadas.
- Inferencia en dispositivo en Android sobre el delegado GPU OpenCL (ML Drift) de LiteRT.
- Flujo completo verificado en hardware concreto: Pixel 8a, 691/691 operaciones en GPU.
- Comparación frente a las 96 etiquetas incluidas en el repositorio; ampliable recalculando `text_embeddings.bin` con CLIP ViT-B/32.
- No incluye codificador de texto en dispositivo, ni tool calling, ni razonamiento multi-paso, ni capacidades de agente, ni audio.
- Capacidad multilingüe: no aplicable al encoder de imagen; las etiquetas del paquete están en inglés y la alineación texto-imagen depende del modelo CLIP de origen.

## Casos de uso

- Clasificación de fotos en galería en el propio teléfono: el encoder procesa la imagen y se compara por similitud coseno contra las 96 etiquetas, sin enviar datos a servidor; adecuado por el bajo coste de cómputo y la ejecución 100 % en GPU del dispositivo.
- Filtrado y etiquetado previo de catálogo en aplicaciones de segunda mano: asignar categorías a fotos subidas por el usuario en el momento de la captura, usando las etiquetas del paquete o un conjunto propio.
- Moderación de contenido en el borde: puntuar imágenes frente a etiquetas sensibles antes de subirlas a la nube, reduciendo el tráfico y la exposición de datos personales.
- Búsqueda visual local en aplicaciones de notas o recuerdos: indexar embeddings de 512 dimensiones y recuperar las imágenes más cercanas a una consulta textual cuyos embeddings se calculan fuera del dispositivo.
- Detección de cámara orientada a objetos en aplicaciones de accesibilidad: clasificación continua de fotogramas frente a un conjunto cerrado de etiquetas con latencia baja y sin red.
- Verificación de contenido en pipelines de visión de bajo consumo: usar el embedding como entrada de un clasificador ligero posterior o para deduplicación por similitud entre imágenes.
- Prototipado de aplicaciones Android de visión: punto de partida reproducible con LiteRT `CompiledModel` y un grafo ya validado en GPU, útil para quien necesite exportar otros modelos con la misma técnica de atención en 4D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada por el autor es de compatibilidad: 691 de 691 operaciones del grafo ejecutándose en el delegado GPU OpenCL en un Pixel 8a. No se publican latencias, throughput, ni exactitud frente a ImageNet u otro conjunto.

## Requisitos de hardware

- Huella del repositorio: 0,4 GB, lo que incluye el `.tflite` del encoder, los embeddings de texto de `[96, 512]` y `labels.txt`.
- Entrada fija y pequeña (`[1, 3, 224, 224]`) y salida `[1, 512]`, por lo que la VRAM/ memoria necesaria en inferencia es reducida; cifra exacta no disponible.
- Hardware de referencia declarado: Google Pixel 8a (GPU Mali con soporte OpenCL y delegado ML Drift).
- Dispositivos Android con GPU OpenCL y LiteRT; el export está pensado para el delegado GPU, no para CPU.
- Entorno de escritorio: no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; el formato es TFLite/LiteRT, fuera de esos ecosistemas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entrada/salida | Ejecución en dispositivo | Licencia | Estado |
|---|---|---|---|---|
| CLIP ViT-B/32 LiteRT (este) | `[1, 3, 224, 224]` → `[1, 512]` | Sí, delegado GPU OpenCL en Android (691/691 ops) | MIT | Publicado, 34 descargas, 0 likes |
| CLIP ViT-B/32 original (OpenAI / OpenCLIP) | Imagen y texto, 512 de dimensión | Requiere adaptación; no trae export GPU | MIT (CLIP/OpenCLIP) | Disponible |
| CLIP ViT-B/16 original | Imagen y texto, 512 de dimensión | No disponible en este formato | MIT (CLIP/OpenCLIP) | Disponible; mayor coste por parche de 16 |
| Otros exports LiteRT de CLIP | No disponible | No disponible | No disponible | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- El modelo es solo el encoder de imagen: no ejecuta el codificador de texto en dispositivo, de modo que las etiquetas disponibles sin trabajo adicional son las 96 del paquete. Cualquier etiqueta nueva exige recalcular `text_embeddings.bin` con CLIP ViT-B/32.
- La equivalencia numérica del export se afirma para la atención reescrita en 4D; no se aportan métricas de pérdida de precisión frente al modelo original, ni de la aproximación GELU.
- La verificación es en un único dispositivo (Pixel 8a). La compatibilidad con otros SoC o delegados GPU no está documentada.
- Riesgo de error del clasificador zero-shot fuera de dominio: CLIP ViT-B/32 tiene sesgos de asociación conocidos en la literatura y falla en clases ambiguas; aquí se añade la limitación del conjunto fijo de 96 etiquetas y del prompt único `"a photo of a {label}"`.
- No se especifica si el `.tflite` está cuantizado ni en qué precisión; conviene comprobar tamaño y tipo antes de medir consumo o comparar exactitud.
- Licencia MIT declarada (heredera de CLIP/OpenCLIP); el autor no añade restricciones en el texto, pero conviene revisar las condiciones del modelo CLIP de origen si se redistribuye.
- El repositorio tiene uso muy bajo (34 descargas, 0 likes) y el mantenimiento depende de un único autor; no hay test ni CI publicados en la ficha.
- El aviso de peticiones de modelos enlaza a un repositorio de terceros (`github.com/john-rocky/on-device-requests`); no es parte del funcionamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/clip-vit-b32-litert
- Peticiones de modelos en dispositivo (enlace incluido en la model card): https://github.com/john-rocky/on-device-requests

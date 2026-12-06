# mayocream/yuzumarker-fontdetection

## Resumen

YuzuMarker Font Detection es un modelo de clasificación de imágenes especializado en reconocer la tipografía de texto CJK (japonés, chino y coreano) en viñetas de manga. Lo desarrolla originalmente Haoyun Qin (JeffersonQin) como parte del proyecto YuzuMarker, una herramienta de traducción y edición de manga; esta ficha concreta es una conversión no oficial a Safetensors mantenida por el usuario mayocream. El modelo resuelve un problema muy específico: dado un recorte de imagen que contiene texto, identificar cuál de 6.150 archivos de fuente se usó para renderizarlo, además de estimar dirección del texto, color, tamaño, grosor de trazo, interlineado y ángulo.

Técnicamente es una ResNet-50 de torchvision cuya capa final se sustituye por una proyección de 2048 a 6.162 salidas: 6.150 logits de fuente, 2 logits de dirección de texto y 10 valores de regresión. El modelo tiene 36.187.090 parámetros, se distribuye en FP32 (unos 0,1 GB de repositorio) y trabaja sobre recortes RGB de 512×512 estirados sin preservar la relación de aspecto. No es un modelo de lenguaje ni un modelo multimodal general: es un clasificador de imagen puro, pensado para integrarse en pipelines de procesamiento de manga.

Su relevancia es acotada pero clara para quien trabaja en digitalización, traducción o retipografiado de cómics asiáticos: permite inferir la fuente original de un texto para reconstruirlo fielmente tras la traducción. Conviene subrayar que la precisión reportada por el proyecto original es modesta (48,99% top-1 entre 6.150 fuentes en su mejor checkpoint, medido sobre datos sintéticos) y que este checkpoint concreto no tiene métricas publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (torchvision) con capa final 2048 → 6162 |
| Parámetros totales | 36.187.090 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 512×512 píxeles) |
| Tipos de cuantización | no disponible (pesos publicados en FP32; no se documentan variantes GGUF, INT8 ni otras) |
| Idiomas soportados | CJK: japonés, chino y coreano (según etiquetas y datos de entrenamiento); textos mixtos con palabras en inglés |
| Licencia | MIT (Copyright (c) 2021 gyro永不抽风) |
| Formato de pesos | Safetensors (320 tensores, FP32; `num_batches_tracked` en int64) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar de torchvision, con convoluciones 3×3, conexiones residuales y normalización por lotes, a la que se reemplaza la capa totalmente conectada final por una proyección lineal de 2048 a 6.162 dimensiones. La salida se descompone en tres cabezas: 6.150 logits con softmax para la fuente (índice en `fonts.json`), 2 logits con softmax para la dirección del texto (`ltr` horizontal o `ttb` vertical) y 10 valores con sigmoide para regresión (color RGB del texto, tamaño, grosor de trazo, color RGB del trazo, interlineado y ángulo, donde tamaño e interlineado son fracciones del ancho del recorte y el ángulo se codifica como `angle / 180 + 0.5`). La entrada es un recorte RGB alrededor del texto, estirado a 512×512 sin preservar la relación de aspecto, escalado a 0–1 y sin normalización.

El entrenamiento, según el repositorio original, se hizo exclusivamente con imágenes sintéticas: texto renderizado con PIL sobre recortes aleatorios de imágenes extraídas de pixiv, usando el paquete de fuentes CJK publicado por VCB-Studio. El texto japonés provenía de letras de canciones de uta-net; el chino y el coreano, de caracteres comunes aleatorios mezclados con palabras en inglés. Este checkpoint corresponde a la ejecución sobre el conjunto sintético cuádruple (`name=4x-epoch=18-step=368676.ckpt`). No se documenta uso de RLHF, DPO ni ajuste por preferencias, algo esperable en un clasificador de visión. La conversión a Safetensors eliminó el prefijo de envoltorio `model._orig_mod.model.`, descartó estado de optimizador, scheduler y trainer, y verificó igualdad tensor a tensor con `torch.equal`; en 18 imágenes de prueba las 6.162 salidas coincidieron con las del modelo original.

## Capacidades

- Clasificación de fuente entre 6.150 archivos de fuente CJK, devolviendo logits con softmax.
- Detección de dirección del texto: horizontal (`ltr`) o vertical (`ttb`).
- Regresión de atributos tipográficos: color RGB del texto, tamaño, grosor de trazo, color RGB del trazo, interlineado y ángulo.
- Agregación de probabilidades por estilo o *kernel* (19 categorías: antique, mincho, fangsong, gothic, rounded, kaisho, gyokai, gyosho, sosho, reisho, tensho, kointai, weibei, textbook, brush, handwriting, pop, design, decorative) mediante `kernels.json`.
- Procesamiento de texto japonés, chino y coreano, con mezcla de palabras en inglés en el entrenamiento.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo de pensamiento: es un clasificador de imagen de una sola pasada.
- No es un modelo generativo: no produce texto ni traducciones.

## Casos de uso

- Retipografiado tras traducción de manga: dado un recorte con texto original, el modelo identifica la fuente y sus atributos (tamaño, color, grosor, ángulo) para reconstruir el rótulo traducido con la tipografía y el estilo más próximos al original.
- Asistencia a equipos de scanlation: integrado en una herramienta como YuzuMarker, permite clasificar automáticamente cada globo de texto y reducir el trabajo manual de identificar fuentes en páginas con decenas de rótulos.
- Catalogación y análisis de corpus de cómics: permite agrupar páginas o viñetas por estilo tipográfico (por ejemplo, sumando probabilidades por *kernel*) para estudios de estilo editorial o de época.
- Detección de dirección de texto: el par de logits `ltr`/`ttb` sirve para decidir el flujo de lectura en páginas con columnas verticales japonesas o líneas horizontales, paso previo a OCR o a segmentación.
- Estimación de atributos de maquetación: los 10 valores de regresión (interlineado, tamaño relativo, ángulo) alimentan pipelines de reconstrucción de página o de verificación de calidad de un retipografiado.
- Preprocesamiento para OCR de manga: clasificar la fuente y la dirección antes de pasar el recorte a un motor OCR ayuda a elegir modelos o parámetros adecuados al estilo del texto.
- Filtrado y búsqueda en archivos de fuentes: dado un recorte, ordenar las 6.150 clases por probabilidad para sugerir candidatas a un diseñador que deba localizar la fuente comercial original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint. El proyecto original reporta, para otros checkpoints y sobre su propio conjunto de test sintético, un mejor resultado de 48,99% top-1 entre 6.150 fuentes; la precisión de este checkpoint concreto no está reportada y el modelo no ha sido evaluado sobre imágenes reales según el autor original.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,15 GB para pesos (36,2 M de parámetros) más activaciones de una ResNet-50 a 512×512; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes, A100, H100, L4 o RTX 4090 aumentan el throughput. Para uso individual, una GTX 1650 o superior es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo recientes (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (carga con `safetensors.torch.load_file` y `torchvision.models.resnet50`), TorchServe, Triton Inference Server, ONNX Runtime tras exportación, o integración directa en el pipeline de YuzuMarker. No se documentan pesos GGUF para llama.cpp ni soporte en Ollama o vLLM, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (ResNet-50 a 512×512) se espera del orden de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos directamente comparables en la información proporcionada. Como referencia cualitativa, se pueden considerar alternativas del mismo dominio, aunque sin cifras verificadas:

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuzuMarker Font Detection (este) | ResNet-50, clasificación de fuente CJK | 36,2 M | 512×512 píxeles | MIT | Hugging Face (conversión no oficial) |
| YuzuMarker.FontDetection original (gyrojeff) | ResNet-50, mismo propósito | no disponible | 512×512 píxeles | MIT | Hugging Face (checkpoint original en `.ckpt`) |
| Clasificadores de fuente genéricos (p. ej. basados en visión) | CNN/ViT | variable | variable | variable | no disponible |

La comparación cuantitativa con alternativas no está disponible; el propio proyecto original solo publica precisión sobre su test sintético para otros checkpoints.

## Limitaciones y advertencias

- Precisión modesta: el mejor checkpoint del proyecto original alcanza 48,99% top-1 entre 6.150 fuentes sobre datos sintéticos; este checkpoint no tiene métricas publicadas y no ha sido evaluado sobre imágenes reales.
- Sesgo de dominio: entrenado solo con imágenes sintéticas (texto renderizado con PIL sobre recortes de pixiv), por lo que puede degradarse en capturas reales, escaneos, texto manuscrito o fuentes fuera del paquete VCB-Studio.
- Distorsión geométrica: los recortes se estiran a 512×512 sin preservar la relación de aspecto, de modo que líneas largas o columnas verticales llegan a la red deformadas.
- Clases comerciales: muchas de las 6.150 fuentes son comerciales; el modelo nombra la fuente más próxima del conjunto de entrenamiento, no necesariamente una fuente que el usuario pueda usar legalmente.
- Etiquetas de *kernel* no oficiales: `kernels.json` fue anotado por el mantenedor de la conversión para el proyecto Koharu, no por el autor original, y sus etiquetas tienen precisión imperfecta (51/57 aciertos al etiquetar por nombre; aproximadamente 3 de cada 4 al etiquetar fuentes chinas y coreanas por vecinos).
- Riesgo de alucinación de clase: al ser un clasificador cerrado, siempre devuelve una de las 6.150 clases con una probabilidad, incluso ante texto de una fuente ausente del conjunto; conviene aplicar umbrales de confianza.
- Limitaciones de idioma: cubre japonés, chino y coreano con mezcla de inglés; no se documenta soporte para otros alfabetos.
- Licencia: MIT permite uso comercial, pero la licencia cubre el modelo, no las fuentes de las que aprende ni los datos de entrenamiento (imágenes de pixiv y letras de uta-net), cuyo uso comercial debe evaluarse por separado.
- Conversión no oficial: este repositorio no es un release oficial del autor original; para producción conviene validar la equivalencia con el checkpoint original en el propio conjunto de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mayocream/yuzumarker-fontdetection
- Repositorio original: https://github.com/JeffersonQin/YuzuMarker.FontDetection
- Código original (commit referenciado): https://github.com/JeffersonQin/YuzuMarker.FontDetection/tree/0a94e165fe2b08d2800b723290eabd120b2d3d58
- Checkpoint original: https://huggingface.co/gyrojeff/YuzuMarker.FontDetection/blob/882b18b3a06fc568726685d74a0d669815e07953/name%3D4x-epoch%3D18-step%3D368676.ckpt
- Proyecto Koharu (consumidor de `kernels.json`): https://github.com/koharu-rs/koharu

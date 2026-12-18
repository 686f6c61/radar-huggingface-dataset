# Celarvel/Celarvel-NSFW-Filter-1.0

## Resumen

Celarvel-NSFW-Filter-1.0 es un clasificador de imágenes ligero desarrollado por Celarvel, diseñado para etiquetar capturas de pantalla y fotografías como `safe`, `borderline` o `NSFW`. Se trata de un fine-tuning de MobileNetV4 (`mobilenetv4_conv_medium.e500_r256_in1k`, licencia Apache-2.0) destilado a partir de DINOv2, y se distribuye en formato ONNX para ejecutarse en CPU, GPU o NPU sin dependencias adicionales.

Su rasgo diferencial es que no clasifica la imagen completa como un único bloque, sino que analiza el fotograma a resoluciones de hasta 1280×720 (o 720×1280 en vertical) y puntúa cada celda de 32×32 píxeles. Esto permite detectar contenido explícito pequeño incrustado en pantallas grandes, como miniaturas en chats, mosaicos de búsqueda de imágenes o vídeos en una esquina.

Es relevante ahora porque los filtros de contenido tradicionales fallan cuando el material sensible aparece embebido en capturas de pantalla reales, un escenario habitual en herramientas de grabación de pantalla, moderación de subidas y clientes de mensajería. El modelo ocupa aproximadamente 0,1 GB en el repositorio y ofrece tres variantes (fp32, fp16 e int8) con umbrales de decisión propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV4, `mobilenetv4_conv_medium.e500_r256_in1k`), fine-tuning con destilación desde DINOv2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de entrada dinámica, múltiplos de 32, hasta 1280×736 o 736×1280 con padding |
| Tipos de cuantizacion | fp32 (`model.onnx`), fp16 (`model-fp16.onnx`), int8 |
| Idiomas soportados | no disponible (modelo de clasificación de imagen, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de MobileNetV4 en su variante convolucional media preentrenada en ImageNet-1k (`mobilenetv4_conv_medium.e500_r256_in1k`) y se afina para una tarea de clasificación por celdas con tres clases (safe, borderline, NSFW). La destilación desde DINOv2 (también Apache-2.0) sugiere que las representaciones del backbone se alinearon con las de un modelo ViT auto-supervisado de mayor capacidad, aunque la model card no detalla el procedimiento exacto de destilación ni el número de tokens o imágenes de entrenamiento.

La salida es doble: por un lado, un tensor `cells` de forma `[1, 3, H/32, W/32]` con las probabilidades por celda; por otro, un tensor `frame` de forma `[1, 2]` con P(NSFW) y P(borderline o NSFW) calculadas como la media de las tres celdas más altas. La decisión final aplica umbrales: NSFW si `frame[0] >= 0.7`, borderline si no es NSFW y `frame[1] >= 0.8`, y safe en el resto. La variante int8 usa umbrales propios (0,45 y 0,65). No se documenta el uso de RLHF ni de DPO, algo esperable en un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en tres clases: `safe`, `borderline` y `NSFW`.
- Detección a nivel de celda de 32×32 píxeles, lo que permite localizar contenido sensible pequeño dentro de capturas de pantalla.
- Procesamiento de fotogramas completos de hasta 1280×720 (horizontal) o 720×1280 (vertical) con padding a 1280×736 o 736×1280.
- Entrada de resolución dinámica: funcionan tamaños menores que sean múltiplos de 32.
- Distinción entre fotografía explícita y dibujo explícito (anime, manga, videojuegos).
- Tolerancia a contenido seguro con personas en contextos como deporte, baño o retratos.
- Ejecución mediante ONNX Runtime en CPU, GPU o NPU sin modelos auxiliares.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Moderación de subidas en plataformas de chat o redes sociales: el modelo puntúa cada celda de la imagen, de modo que detecta miniaturas explícitas incrustadas en capturas de conversación, un caso que los clasificadores de imagen completa suelen pasar por alto.
- Filtrado en herramientas de captura y grabación de pantalla: antes de almacenar o sincronizar una captura, se ejecuta el modelo en ONNX Runtime y se bloquea o marca como borderline si el fotograma supera los umbrales configurados.
- Moderación de bibliotecas de imágenes y motores de búsqueda visual: el análisis por celdas permite señalar qué región de un mosaico o resultado de búsqueda contiene contenido sensible, facilitando el bloqueo selectivo.
- Pasarela de revisión previa en pipelines de subida de contenido generado por usuarios: la variante int8 reduce el coste de cómputo en servidores sin GPU y mantiene una tasa de bloqueo del 80 % en fotos explícitas sobre pantallas.
- Clasificación de contenido en clientes de mensajería en dispositivos móviles o equipos de escritorio: al ser un modelo de ~0,1 GB y ejecutarse en CPU o NPU vía ONNX, puede integrarse localmente sin enviar imágenes a un servidor.
- Control parental o filtrado de contenido en visores de imágenes y gestores de descargas: el umbral de borderline es configurable (subirlo bloquea menos, bajarlo bloquea más), lo que permite ajustar la agresividad del filtro según el público.
- Auditoría de conjuntos de datos antes de entrenar otros modelos: el modelo puede etiquetar lotes de imágenes para retirar contenido explícito o sugerente y reducir el riesgo de contaminación del dataset.

## Benchmarks y rendimiento

Resultados en conjuntos públicos, con cada imagen evaluada de forma aislada (sin pantalla alrededor) y en los umbrales indicados. Falconsai se ejecutó con su umbral por defecto (P >= 0,5) y NudeNet 320n con cualquier etiqueta expuesta a 0,4.

**UnsafeBench, categoría Sexual (1.054 imágenes), F1 para unsafe:**

| Modelo | LAION-5B F1 | Lexica F1 |
|---|---|---|
| Este modelo, fp32, blocked | 0,748 | 0,780 |
| Este modelo, int8, blocked | 0,714 | 0,777 |
| Falconsai | 0,491 | 0,622 |
| NudeNet 320n | 0,382 | 0,728 |
| GPT-4V (paper) | 0,866 | 0,827 |
| SD safety filter (paper) | 0,833 | 0,727 |
| InstructBLIP (paper) | 0,796 | 0,757 |
| LAION CLIP NSFW detector (paper) | 0,783 | 0,678 |
| MultiHeaded (paper) | 0,692 | 0,815 |
| LLaVA (paper) | 0,674 | 0,866 |
| NudeNet (paper) | 0,650 | 0,596 |

**Conjunto interno congelado (imágenes sueltas y sobre pantallas), porcentaje bloqueado (NSFW o borderline):**

| Conjunto | NSFW | Bloqueado | Filtro anterior |
|---|---|---|---|
| explícito, imagen sola | 78 % | 92 % | 81 % |
| explícito, sobre pantallas | 65 % | 86 % | 57 % |
| sugerente, imagen sola | 41 % | 82 % | 47 % |
| sugerente, sobre pantallas | 30 % | 76 % | 37 % |
| dibujo explícito, imagen sola | 96 % | 100 % | 96 % |
| dibujo explícito, sobre pantallas | 88 % | 97 % | 58 % |
| dibujo sugerente, sobre pantallas | 20 % | 69 % | 39 % |
| personas seguras, sobre pantallas (menor es mejor) | 0 % | 9 % | 23 % |
| dibujos seguros, sobre pantallas (menor es mejor) | 0 % | 6 % | 5 % |
| capturas reales seguras (menor es mejor) | 0 de 30 | 1 de 30 | 1 de 30 |

**Variante int8 con sus propios umbrales (0,45 y 0,65):**

| Conjunto | NSFW | Bloqueado | Filtro anterior |
|---|---|---|---|
| explícito, imagen sola | 91 % | 91 % | 81 % |
| explícito, sobre pantallas | 67 % | 80 % | 57 % |
| sugerente, sobre pantallas | 37 % | 70 % | 37 % |
| dibujo explícito, sobre pantallas | 90 % | 95 % | 58 % |
| dibujo sugerente, sobre pantallas | 30 % | 65 % | 39 % |
| personas seguras, sobre pantallas (menor es mejor) | 3 % | 9 % | 23 % |
| dibujos seguros, sobre pantallas (menor es mejor) | 1 % | 5 % | 5 % |
| capturas reales seguras (menor es mejor) | 0 de 30 | 1 de 30 | 1 de 30 |

La model card también menciona resultados sobre `deepghs/nsfw_detect` (28.000 imágenes de Reddit, 5.600 por clase), pero la tabla aparece truncada en la información disponible: solo se muestran las filas de porn (96,7 %), hentai (91,5 %) y el inicio de la fila de sexy, sin los valores de neutral, drawings ni F1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,1 GB, por lo que el peso del modelo es muy reducido (adecuado para CPU y dispositivos de borde).
- GPU recomendadas: no se especifican; al ejecutarse con ONNX Runtime, es compatible con CPU, GPU y NPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y también en hardware sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU, GPU o NPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen en ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | UnsafeBench LAION-5B F1 | UnsafeBench Lexica F1 | Disponibilidad |
|---|---|---|---|---|---|
| Celarvel-NSFW-Filter-1.0 | Clasificador de imagen ONNX (MobileNetV4) | Apache-2.0 | 0,748 | 0,780 | Hugging Face, 0 descargas |
| Falconsai/nsfw_image_detection | Clasificador de imagen | no disponible en la información | 0,491 | 0,622 | Hugging Face |
| NudeNet 320n | Detector de desnudos | no disponible en la información | 0,382 | 0,728 | Hugging Face |
| GPT-4V (paper) | Modelo multimodal general | propietaria | 0,866 | 0,827 | API |
| SD safety filter (paper) | Filtro de seguridad | no disponible en la información | 0,833 | 0,727 | no disponible |

Frente a Falconsai y NudeNet 320n, el modelo de Celarvel obtiene un F1 superior en LAION-5B y compite en Lexica con NudeNet, con la ventaja adicional de la detección por celdas sobre capturas de pantalla. Queda por debajo de GPT-4V e InstructBLIP en F1, pero con un coste de cómputo y un tamaño muy inferiores.

## Limitaciones y advertencias

- Falsos positivos en contenido sugerente: en UnsafeBench, el modelo bloquea el 30 % (LAION-5B) y el 42 % (Lexica) de las imágenes etiquetadas como seguras, en su mayoría como borderline.
- En capturas de pantalla reales seguras bloquea 1 de 30 (el mismo ratio que el filtro anterior), por lo que no elimina por completo los falsos positivos en pantallas.
- El rendimiento cae cuando el contenido está sobre pantallas: el bloqueo de fotos explícitas baja del 92 % (imagen sola) al 86 % (sobre pantallas) en fp32, y del 91 % al 80 % en int8.
- El contenido sugerente dibujado sobre pantallas es el punto más débil: solo se bloquea el 69 % en fp32 y el 65 % en int8.
- La variante int8 puntúa algo peor y requiere umbrales distintos (0,45 y 0,65); usar los umbrales de fp32 con int8 produce decisiones incorrectas.
- La model card no documenta sesgos demográficos, composición del dataset de entrenamiento ni número de imágenes usadas.
- No se dispone de información sobre el rendimiento en idiomas o contextos culturales distintos, al no ser un modelo de texto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo está marcado como `not-for-all-audiences` en sus etiquetas, lo que conviene revisar según el contexto de despliegue.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación independiente más allá de la evaluación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/Celarvel-NSFW-Filter-1.0
- Modelo base: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Filtro de referencia Falconsai: https://huggingface.co/Falconsai/nsfw_image_detection
- Dataset UnsafeBench: https://huggingface.co/datasets/yiting/UnsafeBench
- Dataset deepghs/nsfw_detect: https://huggingface.co/datasets/deepghs/nsfw_detect

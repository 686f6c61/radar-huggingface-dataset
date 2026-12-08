# CHENG-CHE/directraw-segmenter

## Resumen

Directraw-segmenter es una conversión cuantizada a 8 bits del modelo SAM 2.1 Tiny de Meta FAIR, empaquetada en formato Core ML para su ejecución en dispositivos Apple. El autor, CHENG-CHE, parte de la conversión oficial de Apple (`apple/coreml-sam2.1-tiny`) y aplica una paletización de pesos con k-means (256 entradas por tensor) mediante `coremltools` 9.0, reduciendo el tamaño de los tres paquetes de 80 MB a 39 MB. El resultado se distribuye como un único Apple Archive comprimido con LZFSE de unos 32 MB.

El modelo resuelve la tarea de segmentación de imágenes y vídeo guiada por prompts (puntos, cajas o máscaras), manteniendo la misma interfaz de entrada y salida que los paquetes originales: un codificador de imagen, un codificador de prompt y un decodificador de máscara. Su relevancia radica en que permite ejecutar SAM 2.1 Tiny en hardware Apple con un consumo de almacenamiento reducido a la mitad, manteniendo una calidad de máscara muy cercana al original en float16 según las mediciones del propio autor.

No se trata de un modelo de lenguaje ni de un transformer generativo de texto: es un segmentador de visión por computador. No dispone de parámetros de contexto textual ni de capacidades de razonamiento lingüístico, y la información publicada no incluye detalles sobre el número exacto de parámetros del backbone Hiera Tiny.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (Hiera Tiny) con codificador de imagen, codificador de prompt y decodificador de máscara, convertido a Core ML |
| Parametros totales | no disponible (backbone Hiera Tiny; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | Paletización de pesos a 8 bits (k-means, tabla de 256 entradas por tensor, umbral de peso 2048) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc` compilado), empaquetado en Apple Archive `.aar` con compresión LZFSE |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SAM 2.1 de Meta FAIR, descrita en el paper "SAM 2: Segment Anything in Images and Videos" (arXiv:2408.00714). Se compone de tres submodelos: `SAM2_1TinyImageEncoder`, `SAM2_1TinyPromptEncoder` y `SAM2_1TinyMaskDecoder`. El codificador de imagen procesa la imagen de entrada y genera embeddings; el codificador de prompt transforma puntos, cajas o máscaras en representaciones; y el decodificador de máscara combina ambas para producir la segmentación. La variante Tiny emplea un backbone Hiera de escala reducida.

El autor no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO), ya que se limita a redistribuir una conversión. La única modificación técnica documentada es la cuantización: paletización de pesos a 8 bits con `coremltools` 9.0 (`OpPalettizerConfig(nbits=8, mode="kmeans", weight_threshold=2048)`) y compilación con `xcrun coremlcompiler` (Xcode 27.2). Las entradas y salidas se mantienen idénticas a los paquetes originales de Apple.

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos, cajas delimitadoras y máscaras previas.
- Segmentación de vídeo con propagación de máscaras entre fotogramas (capacidad heredada de SAM 2.1).
- Generación de máscaras de alta calidad con IoU ≥ 0.8 respecto al original float16 en el 98% de 240 pruebas de taps según el autor.
- Ejecución en dispositivo mediante Core ML, sin necesidad de servidor ni GPU dedicada.
- No soporta tool calling, function calling ni agentes multi-paso.
- No dispone de capacidades multilingües ni de generación de texto.
- No incluye modo de razonamiento, visión generativa ni audio.

## Casos de uso

- Edición de fotos en apps iOS y macOS: el modelo permite seleccionar objetos con un toque y generar máscaras para recorte o sustitución de fondo, ejecutándose localmente en el Neural Engine o la GPU del dispositivo.
- Rotoscopia y seguimiento de objetos en vídeo: la propagación de máscaras de SAM 2.1 permite aislar un sujeto a lo largo de una secuencia para efectos visuales o postproducción en apps nativas de Apple.
- Anotación asistida de datasets: integrado en herramientas de etiquetado, acelera la creación de máscaras de segmentación semántica o de instancias con intervención humana mínima.
- Realidad aumentada: segmentación en tiempo real para insertar objetos virtuales detrás de personas u objetos físicos en apps ARKit.
- Análisis médico o industrial en el borde: separación de regiones de interés en imágenes capturadas por dispositivos Apple sin enviar datos a la nube, útil por privacidad.
- Automatización de flujos de visión en macOS: procesamiento por lotes de imágenes para extraer recortes, contar objetos o preparar material para pipelines de ML posteriores.
- Prototipado rápido en investigación: al ocupar solo 32 MB y ejecutarse en Core ML, permite desplegar un segmentador en un Mac o iPhone para validar ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor solo publica una métrica de fidelidad respecto al original: IoU ≥ 0.8 en el 98% de 240 pruebas de taps frente al modelo float16. No se han publicado resultados de benchmarks estándar (mIoU en SA-1B, SA-V, etc.) en la información disponible.

| Metrica | Resultado |
|---|---|
| Fidelidad vs. float16 (IoU ≥ 0.8) | 98% de 240 taps |
| Tamano del paquete | 32.246.875 bytes (39 MB sin comprimir, 32 MB comprimido) |
| Reduccion de tamano | de 80 MB a 39 MB |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecución en dispositivo Apple, no para GPU discretas.
- Hardware objetivo: chips Apple Silicon (M1 o posterior) y Apple A-series compatibles con Core ML; se ejecuta en CPU, GPU o Neural Engine según la configuración de Core ML.
- No cabe ni está pensado para GPUs NVIDIA (A100, H100, RTX 4090); requeriría reconversión a otro formato.
- Despliegue: Core ML en apps iOS, iPadOS y macOS; no se distribuyen pesos en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| directraw-segmenter (este) | no disponible (Hiera Tiny) | no aplica | Core ML 8-bit | Apache 2.0 | Hugging Face |
| apple/coreml-sam2.1-tiny | no disponible (Hiera Tiny) | no aplica | Core ML float16 | Apache 2.0 | Hugging Face |
| facebook/sam2.1-hiera-tiny | no disponible (Hiera Tiny) | no aplica | PyTorch | Apache 2.0 | Hugging Face |
| facebook/sam2.1-hiera-small | no disponible (Hiera Small) | no aplica | PyTorch | Apache 2.0 | Hugging Face |

La ventaja de este modelo frente a las alternativas es el menor tamaño (39 MB frente a 80 MB) manteniendo la fidelidad de máscaras; la desventaja es que solo es ejecutable en el ecosistema Core ML.

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple (Core ML); no es portable a otros runtimes sin reconversión.
- La cuantización a 8 bits introduce una pérdida de fidelidad: el autor reporta IoU ≥ 0.8 en el 98% de los taps, lo que implica que un 2% queda por debajo de ese umbral.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Riesgo de máscaras imprecisas en objetos muy pequeños, oclusiones severas o imágenes de baja resolución, heredado del backbone Tiny.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución a Meta FAIR y Apple.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de la calidad reportada.
- El autor no documenta sesgos específicos ni evaluación en dominios distintos al de las 240 pruebas de taps.
- La fecha de creación del repositorio (2026-12-08) y el tamaño de repo de 0.0 GB no coinciden con el archivo de 32 MB descrito; conviene verificar la integridad con el SHA-256 publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CHENG-CHE/directraw-segmenter
- Modelo base (conversión de Apple): https://huggingface.co/apple/coreml-sam2.1-tiny
- SAM 2.1 Tiny original de Meta FAIR: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Paper SAM 2: https://arxiv.org/abs/2408.00714

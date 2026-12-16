# justindal/sharp-depthpro2-photo-coreml

## Resumen

Depth Pro 2 en formato Core ML es una conversión de los pesos originales de Depth Pro 2, un modelo de estimación de profundidad monocular de un solo fotograma desarrollado por Apple Machine Learning Research. El paquete, publicado por el usuario justindal, empaqueta los pesos en `.mlpackage` listos para ejecutarse en el ecosistema Core ML de Apple (macOS, iOS, iPadOS y visionOS), orientados específicamente a fotografías fijas y no a vídeo.

El modelo resuelve la estimación de profundidad densa a partir de una única imagen RGB, produciendo un mapa de profundidad inversa normalizado por la distancia focal. La conversión no modifica los pesos: solo aplica el exportador oficial de `ml-depth-pro-2` con coremltools 9.0, una ventana de un fotograma (`-w 1`) y cinco funciones de resolución (`res_1024x768`, `res_768x1024`, `res_1024x576`, `res_576x1024`, `res_896x896`) para cubrir formatos 4:3, 3:4, 16:9, 9:16 y 1:1 sin recorte central.

Su relevancia radica en que permite ejecutar localmente, en hardware Apple, un modelo de profundidad de alta calidad sin depender de servicios en la nube, con licencia restringida a investigación no comercial. El repositorio ocupa 2,9 GB e incluye cuatro variantes (s, b, l, h) con distinto coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimación de profundidad monocular; detalles del backbone no se especifican en la información) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 para la entrada; cuantización interna de los `.mlpackage` no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement) |
| Formato de pesos | Core ML (`.mlpackage`) |

Variantes incluidas en el repositorio:

| Paquete | Resoluciones de entrada (H×W) | Fotogramas |
|---|---|---|
| `depthpro2-s_w1.mlpackage` | 768×1024, 1024×768, 576×1024, 1024×576, 896×896 | 1 |
| `depthpro2-b_w1.mlpackage` | 768×1024, 1024×768, 576×1024, 1024×576, 896×896 | 1 |
| `depthpro2-l_w1.mlpackage` | 768×1024, 1024×768 | 1 |
| `depthpro2-h_w1.mlpackage` | 768×1024, 1024×768 | 1 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de backbone, mecanismo de atención o diseño del decoder). Se sabe que Depth Pro 2 es un modelo de estimación de profundidad monocular de un solo fotograma desarrollado por Apple Machine Learning Research, y que esta conversión mantiene los pesos sin cambios, aplicando únicamente el exportador oficial de `ml-depth-pro-2` (commit `aa389cbb0b74341664ed663a0966c859905cd6c0`) con coremltools 9.0.

La interfaz de entrada es un tensor `frame` de tipo float16 con forma `(1, 3, H, W)` en espacio RGB con valores en [0, 1]. La salida es `inverse_depth` con forma `(1, H, W)`, que representa profundidad inversa normalizada por la distancia focal, de modo que la profundidad en metros se obtiene mediante la fórmula `f_px / (W * inverse_depth)`. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino como RLHF o DPO.

## Capacidades

- Estimación de profundidad densa monocular a partir de una única fotografía RGB.
- Soporte de cinco resoluciones de entrada por paquete (4:3, 3:4, 16:9, 9:16 y 1:1) para las variantes s y b, y dos resoluciones (768×1024 y 1024×768) para l y h.
- Procesamiento de un solo fotograma (`-w 1`), orientado a imágenes fijas y no a vídeo.
- Salida de profundidad inversa normalizada por focal, convertible a metros.
- Ejecución local en el ecosistema Core ML de Apple.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingües, al ser un modelo puramente visual de profundidad.

## Casos de uso

- Medición de profundidad en fotografías de arquitectura o ingeniería: el modelo genera un mapa de profundidad denso que, combinado con la focal de la cámara, permite estimar distancias en metros a elementos de la escena, útil para documentación técnica en dispositivos Apple.
- Efectos de retrato y desenfoque selectivo en apps de fotografía: la profundidad inversa por píxel permite segmentar primer plano y fondo para aplicar bokeh sintético en tiempo de captura o postprocesado, ejecutándose en local sin subir imágenes a la nube.
- Realidad aumentada en iOS/iPadOS: la profundidad estimada de una foto o frame permite anclar objetos virtuales a superficies y planos con oclusión realista, aprovechando la integración nativa de Core ML.
- Reconstrucción 3D aproximada a partir de fotos: el mapa de profundidad sirve como entrada para generar mallas o nubes de puntos en pipelines de fotogrametría ligera, con la ventaja de requerir una sola imagen por vista.
- Edición y retoque fotográfico: la profundidad permite aplicar ajustes localizados por plano (exposición, color, nitidez) en apps de edición para macOS o iOS, con procesamiento offline.
- Prototipado de investigación en visión por computador: investigadores en dispositivos Apple pueden evaluar Depth Pro 2 sin infraestructura GPU externa, usando los `.mlpackage` directamente con coremltools o Xcode.
- Automatización de flujos de análisis de imágenes en escritorio: integrado en scripts de macOS mediante Core ML, permite procesar lotes de fotos para extraer métricas de profundidad en tareas de inspección o catalogación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio completo ocupa 2,9 GB y cada `.mlpackage` se carga en memoria unificada en hardware Apple.
- GPU recomendadas: hardware Apple con Neural Engine o GPU integrada (chips de la serie M de Apple); no se especifican modelos concretos en la información.
- Compatibilidad con GPU de consumo: orientado a dispositivos Apple (Mac, iPhone, iPad); no está pensado para GPU NVIDIA/AMD ni para CUDA.
- Opciones de despliegue: Core ML (coremltools, Xcode, Vision framework), ejecución nativa en macOS/iOS/iPadOS/visionOS. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resoluciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Depth Pro 2 (Core ML, este repo) | Profundidad monocular, 1 fotograma | 768×1024, 1024×768, 576×1024, 1024×576, 896×896 | apple-amlr (no comercial) | Hugging Face, Core ML |
| Depth Pro 2 original (Apple) | Profundidad monocular, ventana de 4 fotogramas para vídeo | 16:9 | apple-amlr | Repositorio Apple (`ml-depth-pro-2`) |
| Otros modelos de profundidad monocular | Profundidad monocular | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con la versión original de Apple, que usa una ventana de 4 fotogramas y formato 16:9 orientada a vídeo, frente a esta conversión de un fotograma y cinco resoluciones orientada a fotos. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: apple-amlr (Apple Machine Learning Research Model License Agreement), limitada a uso en investigación no comercial. No se permite uso comercial sin autorización expresa de Apple.
- El paquete es un derivado no oficial: no está hecho, soportado ni respaldado por Apple.
- Solo procesa un fotograma: no apto para vídeo ni para consistencia temporal entre frames.
- Las variantes l y h solo soportan dos resoluciones (768×1024 y 1024×768); las resoluciones 16:9 y 1:1 están pendientes según la model card.
- La salida es profundidad inversa normalizada por focal; requiere conocer `f_px` y el ancho `W` para convertir a metros, lo que introduce dependencia de los metadatos de la cámara.
- No se dispone de información sobre sesgos, dominios de entrenamiento ni robustez ante escenas no representadas.
- Riesgo de alucinación de profundidad en superficies ambiguas, reflectantes o con texturas repetitivas; no cuantificado en la información disponible.
- El repositorio ocupa 2,9 GB, lo que puede ser relevante para despliegues en dispositivos con almacenamiento limitado.
- Sin idiomas ni capacidades textuales: no debe usarse para tareas de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/justindal/sharp-depthpro2-photo-coreml
- Licencia del modelo: https://github.com/apple-aiml-research/ml-depth-pro-2/blob/main/LICENSE_MODEL
- Repositorio upstream `ml-depth-pro-2`: https://github.com/apple-aiml-research/ml-depth-pro-2
- Commit del exportador usado: `aa389cbb0b74341664ed663a0966c859905cd6c0` de `ml-depth-pro-2`

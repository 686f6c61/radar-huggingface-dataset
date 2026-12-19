# leeyunjai/easydetect-hub

## Resumen

easydetect hub es un repositorio de modelos de visión por computador publicado por el usuario leeyunjai bajo el identificador `leeyunjai/easydetect-hub`. Agrupa 550 modelos listos para ejecutar sobre 219 conjuntos de datos públicos, cubriendo cuatro tareas: detección de objetos (211 modelos), segmentación con máscaras (11), estimación de keypoints (3) y clasificación de imágenes (77). La familia principal son detectores DETR en tiempo real de la serie ed-s (10 millones de parámetros) y ed-l, en resoluciones de 224, 320 y 640 píxeles.

El objetivo del proyecto es ofrecer inferencia de visión sin PyTorch ni GPU: cada modelo es un único archivo `.onnx` con los nombres de clase y el umbral embebidos, ejecutable con ONNX Runtime u OpenVINO en CPU, NPU Intel o Raspberry Pi. El repositorio ocupa 74,2 GB y se distribuye con la librería `easydetect`, disponible en PyPI.

Es relevante ahora porque consolida en un solo paquete cientos de modelos ajustados a dominios concretos (COCO, Oxford-IIIT Pet, Global Wheat Head, D-Fire, RF100, Quick Draw, SwinePose, entre otros), con métricas publicadas sobre el conjunto de validación de cada dataset y versiones cuantizadas en INT8 para dispositivos de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DETR en tiempo real (familia ed-s / ed-l) para detección, segmentación y keypoints; clasificadores de imagen para la variante ed-s 224 |
| Parámetros totales | 10 millones (ed-s, según la model card); ed-l no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantización | ONNX en FP32 y ONNX en INT8 (8 bits) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | `other` / `dataset-terms`: la base ed-s es Apache-2.0, cada modelo hereda los términos de su dataset de origen |
| Formato de pesos | ONNX (un único archivo `.onnx` por modelo, con nombres de clase y umbral embebidos) |
| Tamaño del repositorio | 74,2 GB |
| Runtime de inferencia | ONNX Runtime y OpenVINO (sin PyTorch para inferencia) |
| Resoluciones de entrada | 224 px (clasificadores), 320 px y 640 px (detectores) |
| Tareas soportadas | Detección, segmentación, keypoints, clasificación |
| Número de modelos | 550 (225 ed-s 320, 225 ed-s 640, 23 ed-l 640, 77 clasificadores ed-s 224) |
| Número de datasets | 219 |

## Arquitectura y entrenamiento

La familia principal está formada por detectores DETR en tiempo real de la serie ed-s, con 10 millones de parámetros y sin necesidad de ajustar NMS (supresión de no máximos), lo que simplifica el postprocesado frente a detectores tipo YOLO. La model card menciona también la variante ed-l a 640 px, pensada para GPU, con puntuaciones superiores a ed-s, aunque no detalla su número de parámetros. Los clasificadores ed-s 224 son modelos de clasificación de imagen a 224 píxeles.

No se especifican en la información disponible el número de tokens de entrenamiento (no aplica a visión), la composición exacta de los datasets ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). Cada carpeta del repositorio incluye un checkpoint para reentrenamiento o ajuste fino, y el proyecto `easydetect lab` permite entrenar con imágenes propias en el navegador, incluso sin conexión. La model card indica que cada modelo se evalúa sobre las imágenes de validación de su propio dataset siguiendo el método de COCO, incluida la versión cuantizada en 8 bits.

## Capacidades

- Detección de objetos con cajas delimitadoras en 211 modelos ajustados a datasets específicos.
- Segmentación de instancias con máscaras en 11 modelos.
- Estimación de keypoints (pose) en 3 modelos, incluyendo SwinePose para ganado porcino.
- Clasificación de imágenes en 77 modelos a 224 píxeles.
- Ejecución en CPU de portátil, NPU Intel (vía OpenVINO) y Raspberry Pi 4B.
- Inferencia en un solo archivo ONNX con nombres de clase y umbral embebidos.
- Cuantización INT8 para dispositivos de borde.
- Cobertura de 219 datasets en 13 categorías de trabajo: objetos generales, objetos cotidianos, personas, seguridad y tráfico, animales y medio ambiente, agricultura y plantas, submarino, aéreo y terrestre, médico y microscopía, documentos y pantallas, industria y electrónica, juegos y vídeo, y otros.
- Demostraciones interactivas en navegador, incluyendo Quick, Draw! con 100 y 345 clases para clasificación y detección de dibujos.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de lenguaje natural.

## Casos de uso

- **Control de calidad en líneas de producción industrial**: los modelos de la categoría "industria y electrónica" permiten detectar defectos o componentes en imágenes de cámara a 640 px con ed-s en CPU, integrándose en un pipeline de inspección sin GPU dedicada.
- **Monitorización agrícola en campo**: el modelo Global Wheat Head 2021 (gwhd) detecta espigas de trigo en imágenes de cultivo; puede desplegarse en Raspberry Pi 4B a 320 px en INT8 (318 ms por imagen) para conteo automatizado en parcelas.
- **Detección temprana de incendios**: el modelo D-Fire detecta fuego y humo en imágenes; su ejecución en NPU Intel o CPU permite montar vigilancia en dispositivos de borde sin infraestructura de GPU.
- **Gestión de residuos y reciclaje**: el modelo Recode waste (RF100) clasifica y detecta residuos, útil en estaciones de reciclaje o aplicaciones móviles de concienciación ciudadana.
- **Seguimiento de ganado**: SwinePose estima keypoints en cerdos, lo que permite analizar posturas y comportamiento animal en granjas con cámaras fijas y hardware de bajo coste.
- **Aplicaciones educativas interactivas**: Quick, Draw! 100 y quickdraw-det permiten reconocer dibujos en tiempo real en el navegador, adecuado para herramientas de aula o demos de visión por computador.
- **Análisis de documentos y pantallas**: los modelos de la categoría "documentos y pantallas" permiten localizar y clasificar elementos en capturas o escaneos, útil en digitalización de formularios o auditoría de interfaces.
- **Visión submarina y aérea**: los modelos de las categorías "submarino" y "aéreo y terrestre" cubren detección en imágenes de dron o cámaras subacuáticas, con despliegue en equipos embarcados.

## Benchmarks y rendimiento

La model card no incluye tablas de resultados numéricos de benchmarks (mAP, precisión, etc.) en la información proporcionada; indica que las puntuaciones están en las tablas de cada página de modelo, pero esos valores no se han facilitado. Los únicos datos de rendimiento disponibles son latencias de inferencia:

| Escenario | Modelo | Resolución | Precisión | Latencia |
|---|---|---|---|---|
| CPU Intel | ed-s | 640 px | no especificada | 26 ms por imagen |
| NPU Intel (OpenVINO) | ed-s | 640 px | no especificada | 38 ms por imagen |
| Raspberry Pi 4B | ed-s | 320 px | INT8 (8 bits) | 318 ms por imagen |

No se han publicado resultados de benchmarks (mAP, precisión top-1, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica para inferencia en CPU; para ed-s (10 M de parámetros) el requisito de memoria es mínimo (del orden de decenas de MB en ONNX). Para ed-l no se dispone de cifra.
- **GPU recomendadas**: la model card menciona ed-l 640 para GPU, sin especificar modelos concretos (A100, H100, RTX 4090, etc. no disponibles).
- **Consumer GPU**: no se indica compatibilidad explícita; el diseño prioriza CPU, NPU Intel y Raspberry Pi.
- **CPU y dispositivos de borde**: Intel CPU de portátil (26 ms a 640 px), NPU Intel vía OpenVINO (38 ms a 640 px), Raspberry Pi 4B (318 ms a 320 px en INT8).
- **Opciones de despliegue**: ONNX Runtime y OpenVINO a través de la librería `easydetect` (`pip install easydetect`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de visión).
- **Latencia y throughput**: 26 ms/imagen en CPU Intel a 640 px (≈38 imágenes/s teóricas en un solo hilo, sin datos de paralelización); 38 ms/imagen en NPU Intel; 318 ms/imagen en Raspberry Pi 4B a 320 px en INT8.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con alternativas concretas (por ejemplo, familias YOLO, DETR original de Facebook AI o RT-DETR de Baidu). La model card solo indica que ed-s es un DETR en tiempo real sin NMS que se ejecuta en CPU, NPU y Raspberry Pi, lo que lo sitúa en la categoría de detectores ligeros para borde. Cualquier comparación numérica con modelos como YOLOv8n, YOLO11n o RT-DETR requeriría datos de benchmarks que no se han facilitado.

| Aspecto | easydetect ed-s | Alternativas (YOLO, RT-DETR) |
|---|---|---|
| Parámetros | 10 M | no disponible |
| Contexto / resolución | 320 y 640 px | no disponible |
| Licencia | Apache-2.0 (base) y términos por dataset | no disponible |
| Disponibilidad | ONNX, sin PyTorch, 550 modelos en 219 datasets | no disponible |
| Rendimiento | latencias publicadas; mAP no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia por dataset**: aunque la base ed-s es Apache-2.0, cada modelo hereda los términos de su dataset de origen (`dataset-terms`). Es obligatorio revisar la licencia de cada dataset antes de un uso comercial y mantener la atribución.
- **Sin datos de precisión en la información disponible**: no se han facilitado valores de mAP ni precisión top-1, por lo que no es posible evaluar la calidad objetiva de cada modelo sin consultar las páginas individuales.
- **Sesgos**: al estar ajustados a datasets públicos concretos, los modelos heredan los sesgos de esos conjuntos (distribución de clases, condiciones de iluminación, geografía, etc.), no detallados en la información disponible.
- **Riesgo de alucinación**: en detección, se traduce en falsos positivos o cajas espurias; no se han publicado tasas de error específicas.
- **Limitaciones de contexto e idioma**: no aplica idioma (modelo de visión); la resolución de entrada está limitada a 224, 320 o 640 px según el modelo, lo que puede afectar a objetos pequeños.
- **Restricciones de uso comercial**: sujetas a los términos de cada dataset; verificar antes de producción.
- **Caveats para producción**: la inferencia está marcada como `inference: false` en los metadatos del repositorio, lo que puede indicar que el pipeline automático de Hugging Face no la soporta directamente; el despliegue debe hacerse con la librería `easydetect` o cargando el ONNX manualmente.
- **Tamaño del repositorio**: 74,2 GB, lo que implica descargas pesadas si se quiere el conjunto completo; conviene descargar solo las carpetas de los modelos necesarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leeyunjai/easydetect-hub
- Demo en navegador: https://themakerrobot.github.io/easydetect/
- Space en Hugging Face: https://huggingface.co/spaces/leeyunjai/easydetect
- Paquete PyPI: https://pypi.org/project/easydetect/
- Repositorio GitHub: https://github.com/themakerrobot/easydetect
- Herramienta de entrenamiento easydetect lab: https://themakerrobot.github.io/easydetect-lab/
- Repositorio de easydetect lab: https://github.com/themakerrobot/easydetect-lab
- Enlace de licencia: https://huggingface.co/leeyunjai/easydetect-hub#licence

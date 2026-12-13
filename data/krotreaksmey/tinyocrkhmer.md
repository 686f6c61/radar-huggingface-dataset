# krotreaksmey/TinyOCRkhmer

## Resumen

TinyOCRkhmer es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto que combinan escritura jemer (khmer) con fórmulas matemáticas en LaTeX. Lo desarrolla el usuario krotreaksmey y está pensado para digitalizar los libros de texto del currículo nacional de matemáticas de Camboya (MoEYS), un dominio para el que existen muy pocos recursos públicos. El modelo resuelve el problema de transcribir simultáneamente texto Unicode jemer y expresiones matemáticas complejas dentro de una misma línea, tarea que los OCR genéricos abordan con una precisión muy baja.

La arquitectura es PARSeq: un codificador Vision Transformer (ViT) de 12 bloques que procesa la imagen de entrada y un decodificador transformer autorregresivo de 4 capas que genera la secuencia de tokens. El checkpoint principal (v7.0) tiene 31,4 millones de parámetros, acepta imágenes de 64 x 256 píxeles y usa un vocabulario híbrido de 478 tokens que cubre caracteres jemer, símbolos matemáticos Unicode y comandos LaTeX. Su carácter "tiny" permite inferencia muy rápida en CPU o en GPUs de consumo.

El modelo es relevante ahora porque alcanza un CER del 5,59 % y un WER del 16,99 % en su conjunto de validación, cifras que el autor presenta como el estado del arte para OCR de matemáticas en jemer. Se publica bajo licencia Apache 2.0 y con un tamaño de repositorio de 0,3 GB, lo que lo hace desplegable en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq: codificador ViT-12 + decodificador transformer autorregresivo de 4 capas |
| Parametros totales | 31.436.638 (~31,4 M): 21.528.192 en el codificador y 9.908.446 en el decodificador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 193 tokens (block size de la secuencia de salida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Jemer (km) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch); fichero de 120,01 MB |

Otros datos técnicos: resolución de entrada 64 x 256 píxeles RGB (512 parches), tamaño de parche 4 x 8, dimensión de embedding 384, 6 cabezas de atención en el codificador y 12 en el decodificador, vocabulario de 478 tokens y normalización RMSNorm con activación GELU en el decodificador.

## Arquitectura y entrenamiento

El modelo sigue la familia PARSeq, un esquema de reconocimiento de texto basado en un codificador ViT y un decodificador autorregresivo con permutación de secuencia. La imagen de la línea de texto se divide en 512 parches de 4 x 8 píxeles, que el codificador de 12 bloques proyecta a una dimensión de 384. El decodificador de 4 capas genera la transcripción token a token sobre un vocabulario de 478 entradas que mezcla caracteres jemer (incluida la ortografía Chuon Nath y los numerales Unicode jemer), símbolos matemáticos Unicode y comandos LaTeX como `\left(`, `\right)`, `\pmatrix`, `\cases`, `\dfrac`, `\lim`, `\int`, `\alpha`, `\beta` o `\theta`.

El entrenamiento del checkpoint v7.0 se realizó durante 33 épocas con el planificador OneCycleLR y un tamaño de lote de 32, sobre 33.801 muestras de entrenamiento y 5.965 de validación (39.766 líneas en total), procedentes de recortes de líneas del currículo de matemáticas de MoEYS filtrados para eliminar ruido y equilibrados entre álgebra, cálculo, trigonometría y geometría. La pérdida de entrenamiento bajó de 0,6790 en la época 10 a 0,5484 en la época 33, mientras que el CER de validación pasó del 8,97 % al 4,42 % en la época 30. No se documentan fases de RLHF ni DPO; el modelo es un reconocedor supervisado, no un modelo generativo de propósito general.

## Capacidades

- Reconocimiento de líneas de texto jemer impreso, incluida la ortografía Chuon Nath y los numerales Unicode jemer.
- Reconocimiento de fórmulas matemáticas en LaTeX dentro de la misma línea: fracciones, matrices, casos, integrales, límites y símbolos griegos.
- Transcripción de símbolos matemáticos Unicode (`∈`, `∉`, `⊂`, `∪`, `∩`, `∫`, `√`, `∞`).
- Salida de texto mixto jemer-LaTeX en una sola secuencia, sin necesidad de segmentar la línea por tipo de contenido.
- Procesamiento de imágenes de una sola línea (image-to-text); no realiza detección de líneas por sí mismo, para lo que el autor ofrece un detector YOLO v3.1 independiente.
- Inferencia muy rápida por su tamaño reducido (31,4 M de parámetros) y su resolución de entrada baja (64 x 256).
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente ni procesamiento de audio o vídeo.

## Casos de uso

- Digitalización de libros de texto de matemáticas de Camboya: el modelo transcribe línea a línea los recortes de página producidos por el detector YOLO del autor, generando texto jemer con fórmulas LaTeX listas para maquetación o para un editor matemático.
- Construcción de corpus paralelos imagen-texto para entrenar modelos OCR mayores: su bajo coste de inferencia permite procesar grandes volúmenes de páginas escaneadas y producir pares de entrenamiento a escala.
- Accesibilidad para estudiantes con discapacidad visual: integrado en un pipeline de detección de líneas más síntesis de voz, permite convertir material didáctico jemer con fórmulas en audio o en texto ampliable.
- Indexación y búsqueda de contenido matemático: al emitir LaTeX, las transcripciones se pueden buscar por expresión (por ejemplo, localizar todas las integrales de un temario) en lugar de por coincidencia de imagen.
- Digitalización de exámenes y hojas de ejercicios: el modelo reconoce líneas con mezcla de enunciado jemer y fórmula, adecuado para archivar pruebas nacionales y reutilizarlas en plataformas de evaluación.
- Extracción de datos para investigación educativa: permite analizar la distribución de tipos de problemas (álgebra, trigonometría, geometría) en los libros de texto a partir de las transcripciones, con un CER del 5,59 % suficientemente bajo para estudios estadísticos.
- Preprocesado en sistemas de resolución automática de problemas: la salida LaTeX se puede pasar directamente a un motor de álgebra computacional o a un modelo de razonamiento matemático.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de validación:

| Version | Datos de entrenamiento | Entrada | Parametros | CER | WER |
|---|---|---|---|---|---|
| v7.0 (`best_khmer_parseq_model_v7.pt`) | 39.766 líneas (33,8K train / 5,96K val) | 64 x 256 | 31,4 M | 5,59 % | 16,99 % |
| v4.0 (`best_khmer_parseq_model_clean_data_V4.pt`) | 52.549 líneas limpias | 64 x 256 | 24,3 M | 11,11 % | 24,94 % |
| v3.0 (`..._101K_cer21.35%.pt`) | 101.463 líneas | 48 x 192 | 6,1 M | 21,35 % | 37,67 % |
| v2.0 (`..._60K_50epoch_cer_23.31%.pt`) | 66.259 líneas | 48 x 192 | 6,1 M | 23,31 % | ~42,0 % |
| v1.0 (`..._30epoch.pt`) | ~41.900 líneas | 48 x 192 | 6,1 M | ~34,8 % | ~54,0 % |

No se han publicado comparaciones con otros modelos de OCR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (120 MB de pesos más activaciones de una imagen de 64 x 256); cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para máximo throughput, una RTX 4090 o A100/H100 en lotes grandes. El modelo también funciona en CPU con latencia aceptable por su tamaño reducido.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (GTX 1650, RTX 3060, RTX 4090) e incluso en hardware integrado.
- Opciones de despliegue: al ser un checkpoint PyTorch `.pt` con arquitectura PARSeq personalizada, requiere el código del repositorio del autor para cargarlo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje. El despliegue típico es un script Python con PyTorch, opcionalmente empaquetado como servicio REST o en un Space de Hugging Face.
- Latencia y throughput estimados: no disponibles de forma explícita; por el tamaño (31,4 M de parámetros y 512 parches) se espera un throughput alto en GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Idiomas | Licencia |
|---|---|---|---|---|---|
| TinyOCRkhmer v7.0 | PARSeq (ViT + decoder) | 31,4 M | 64 x 256 px, 193 tokens | Jemer, ingles | Apache 2.0 |
| TrOCR (Microsoft) | ViT + transformer encoder-decoder | 62 M a 558 M | 384 x 384 px | Ingles principalmente | MIT |
| Donut | Swin Transformer + BART | ~200 M | 2560 x 1920 px (pagina completa) | Ingles y multilingue limitado | MIT |
| PaddleOCR (reconocedor) | CNN + CTC/attention | 4-12 M | variable | Multilingue (sin jemer matemático específico) | Apache 2.0 |

No se dispone de resultados de benchmarks comparativos directos entre TinyOCRkhmer y estos modelos en la información proporcionada; la comparación se limita a características arquitectónicas y de licencia.

## Limitaciones y advertencias

- Solo procesa recortes de una única línea de texto; no realiza detección ni segmentación de líneas, por lo que necesita un detector externo (el autor publica un YOLO v3.1).
- Dominio restringido a texto impreso de libros de texto de matemáticas de Camboya; el rendimiento en manuscritos, otras tipografías o documentos no curriculares no está documentado.
- El CER del 5,59 % y el WER del 16,99 % implican que aproximadamente una de cada seis palabras contiene algún error, lo que exige revisión humana en flujos de producción críticos.
- Riesgo de confusión entre glifos jemer visualmente similares y entre comandos LaTeX de estructura parecida; no se documentan análisis de errores por categoría.
- No se han publicado evaluaciones de sesgo; al ser un OCR, el riesgo principal es la degradación de precisión en variedades dialectales o en texto no representado en el corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de código de arquitectura PARSeq cuyo origen y licencia conviene verificar en el repositorio del autor.
- La carga del modelo requiere el código de definición de la arquitectura PARSeq personalizada; no es compatible directamente con cargadores genéricos de transformers.
- No dispone de versiones cuantizadas publicadas (GGUF, ONNX, etc.), lo que limita su uso en algunos entornos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krotreaksmey/TinyOCRkhmer
- Dataset de entrenamiento: https://huggingface.co/datasets/krotreaksmey/khmer-math-textbook
- Detector de líneas YOLO: https://huggingface.co/krotreaksmey/Yolo_Detect_khmer_math
- Demo interactiva (Space): https://huggingface.co/spaces/krotreaksmey/khmer-math-detector
- Checkpoint v4.0: https://huggingface.co/krotreaksmey/TinyOCRkhmer/blob/main/best_khmer_parseq_model_clean_data_V4.pt

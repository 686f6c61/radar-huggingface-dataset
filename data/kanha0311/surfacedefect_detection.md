# Kanha0311/SurfaceDefect_detection

## Resumen

SurfaceGuard AI (publicado en Hugging Face como `Kanha0311/SurfaceDefect_detection`) es un sistema de segmentación de defectos superficiales industriales desarrollado por el usuario Kanha0311 en el marco del proyecto de Deep Learning y GenAI del IITM BS (trimestre T3 2026), vinculado a la competición de Kaggle `industrial-surface-defect-detection`. No es un modelo de lenguaje, sino un ensemble de tres redes U-Net con codificadores preentrenados en ImageNet, orientado a la inspección visual automatizada de superficies metálicas o industriales.

El sistema recibe imágenes en escala de grises de 128 x 800 píxeles y devuelve máscaras de segmentación para cuatro tipos de defecto, además de la presencia por clase y la codificación run-length (RLE) exigida por la competición. La solución incluye un cabezal de presencia y un postprocesado ajustado por clase (umbral, área mínima y compuerta de presencia) calibrado sobre una partición de validación sin fuga de datos.

Su relevancia es fundamentalmente práctica y de nicho: demuestra cómo combinar ensembles de segmentación con postprocesado afinado para control de calidad industrial, y sirve como referencia reproducible para quien aborde tareas de inspección visual con imágenes alargadas y desbalanceadas. El repositorio ocupa 0,4 GB y contiene la interfaz Gradio, la arquitectura, el postprocesado y los pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres U-Nets con codificadores preentrenados en ImageNet (ConvNeXt-tiny, SE-ResNeXt50, ResNet-34), con upsampling de entrada 2x y cabezal de presencia |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen 128 x 800 en escala de grises |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; tarea de visión) |
| Licencia | no disponible |
| Formato de pesos | checkpoints en el directorio `weights/` del repositorio (formato exacto no especificado) |

## Arquitectura y entrenamiento

El modelo es un ensemble de segmentación semántica compuesto por tres U-Nets cuyos codificadores (ConvNeXt-tiny, SE-ResNeXt50 y ResNet-34) parten de pesos preentrenados en ImageNet. La entrada se somete a un upsampling 2x antes de entrar en la red, lo que permite trabajar con imágenes de 128 x 800 píxeles preservando detalle fino en una geometría muy alargada. Además de la salida de máscaras por píxel, el sistema incorpora un cabezal de presencia que predice qué clases de defecto están presentes en la imagen, información que se usa como compuerta en el postprocesado.

El postprocesado se ajustó sobre una partición de validación diseñada para evitar fuga de datos (leakage-safe), con umbrales por clase, áreas mínimas y compuertas de presencia calibradas de forma independiente. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, ni sobre el uso de técnicas de aumento de datos o funciones de pérdida específicas. Tampoco se documenta ningún proceso de RLHF, DPO o ajuste por preferencias, algo esperable en un modelo de visión de este tipo.

## Capacidades

- Segmentación semántica de defectos superficiales en imágenes industriales en escala de grises de 128 x 800 píxeles.
- Detección de cuatro tipos de defecto, con máscara por píxel para cada clase.
- Predicción de presencia por clase mediante un cabezal dedicado, usado como compuerta en el postprocesado.
- Generación de la codificación run-length (RLE) en el formato de la competición de Kaggle.
- Interfaz Gradio (`app.py`) para subir una imagen y visualizar máscaras, superposición y presencia por clase.
- Postprocesado configurable por clase (umbral, área mínima, compuerta de presencia) definido en `postproc.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Inspección de calidad en línea de producción: el ensemble segmenta defectos en imágenes de 128 x 800 capturadas por cámaras lineales, y el cabezal de presencia permite descartar piezas defectuosas de forma automática antes del empaquetado.
- Clasificación y localización de defectos en metales laminados: las máscaras por clase permiten distinguir entre los cuatro tipos de defecto y registrar su extensión y posición para análisis de causa raíz.
- Generación de datasets etiquetados: las máscaras y el RLE producidos pueden usarse como preetiquetado semi-automático para revisión humana, reduciendo el coste de anotación en nuevas líneas de producto.
- Control de calidad en textiles o superficies recubiertas: la arquitectura U-Net con codificadores preentrenados generaliza razonablemente a dominios visuales similares, siempre que se reentrene o ajuste con datos del nuevo dominio.
- Integración en pipelines de visión industrial: el código de inferencia (`app.py`, `model.py`, `postproc.py`) puede adaptarse a un servicio batch o a un endpoint HTTP que procese lotes de imágenes y devuelva máscaras y RLE.
- Análisis de tendencias de defectos: al agregar la presencia y el área de cada clase a lo largo de un turno, se pueden detectar derivas en el proceso de fabricación y activar alertas de mantenimiento.
- Docencia y reproducción de pipelines de segmentación: el repositorio sirve como ejemplo completo de ensemble, cabezal auxiliar y postprocesado afinado para competiciones de visión.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Public leaderboard (Kaggle, industrial-surface-defect-detection) | 0,745 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar, dado que no es un modelo de lenguaje. El único dato de rendimiento disponible es la puntuación de 0,745 en el leaderboard público de la competición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con tres U-Nets de codificadores ligeros (ConvNeXt-tiny, SE-ResNeXt50, ResNet-34) y entradas de 128 x 800, la huella es moderada y cabe previsiblemente en GPUs de consumo, aunque el dato no está confirmado.
- GPU recomendadas: no disponible; por el tamaño de los codificadores, una RTX 3060 o superior debería ser suficiente para inferencia en tiempo real, pero no hay cifras publicadas.
- Cabe en GPU de consumo: probablemente sí, aunque no se especifica en la información disponible.
- Opciones de despliegue: la aplicación se distribuye como app Gradio (`app.py`) con SDK 4.44.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SurfaceGuard AI (Kanha0311/SurfaceDefect_detection) | Ensemble de 3 U-Nets (ConvNeXt-tiny, SE-ResNeXt50, ResNet-34) | Imagen 128 x 800 en escala de grises | no disponible | Hugging Face, 0 descargas, 0 likes |
| U-Net estándar (Ronneberger et al., 2015) | U-Net con encoder desde cero | Variable | según implementación | Ampliamente disponible en repositorios públicos |
| Segment Anything (SAM) | Modelo fundacional de segmentación promptable | Imagen RGB de alta resolución | Apache 2.0 (versión original) | Meta AI, ampliamente disponible |
| Mask R-CNN | Detección y segmentación de instancias | Imagen RGB variable | según implementación (Detectron2, Apache 2.0) | Disponible en Detectron2 y torchvision |

No se dispone de datos comparativos de rendimiento entre SurfaceGuard AI y estas alternativas, más allá del 0,745 en el leaderboard de la competición. SAM y Mask R-CNN no están especializados en defectos superficiales y requerirían ajuste fino; el valor de SurfaceGuard AI reside en su especialización y en el postprocesado calibrado para esta tarea concreta.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución de los pesos; es imprescindible contactar con el autor antes de usarlo en producción.
- Modelo de propósito muy específico: entrenado para cuatro clases de defecto en imágenes de 128 x 800 en escala de grises; no generaliza a otras resoluciones, a color o a otros tipos de defecto sin reentrenamiento.
- Sin información sobre el dataset de entrenamiento: se desconocen el volumen, la procedencia y los posibles sesgos de los datos, lo que dificulta evaluar su robustez en dominios distintos.
- Riesgo de falsos negativos y positivos: el postprocesado con umbrales y áreas mínimas por clase puede omitir defectos pequeños o generar detecciones espurias; los umbrales están calibrados para una partición concreta y pueden no transferirse a otras cámaras o condiciones de iluminación.
- Puntuación de 0,745 en el leaderboard público: es un resultado de competición, no una validación en producción; el rendimiento real puede degradarse con distribución distinta.
- Sin documentación de benchmarks estándar ni de latencia: no se puede garantizar un throughput mínimo para inspección en línea.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento; el soporte del autor no está garantizado.
- No apto para tareas de texto, razonamiento, código o agentes: es exclusivamente un modelo de visión para segmentación.

## Enlaces

- Hugging Face: https://huggingface.co/Kanha0311/SurfaceDefect_detection
- Competición de Kaggle: https://www.kaggle.com/competitions/industrial-surface-defect-detection
- Aplicación Gradio: incluida en el repositorio (`app.py`, SDK 4.44.1), no se dispone de URL pública del Space.
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.

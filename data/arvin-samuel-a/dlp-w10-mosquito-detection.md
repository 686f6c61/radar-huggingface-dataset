# arvin-samuel-a/dlp-w10-mosquito-detection

## Resumen

El modelo `dlp-w10-mosquito-detection`, publicado por el usuario arvin-samuel-a en Hugging Face, es un sistema de visión por computador en dos etapas orientado a la detección y clasificación de mosquitos por especie. Se desarrolló para la tarea de la semana 10 del curso IITM DLP 26T3 en Kaggle, donde cada imagen contiene un único mosquito que debe asignarse a una de seis clases: *aegypti*, *albopictus*, *anopheles*, *culex*, *culiseta* y *japonicus/koreicus*.

La primera etapa emplea detectores Ultralytics YOLO11 de clase única (ficheros `detector_*.pt`) que trabajan con `imgsz` de 1024 y test-time augmentation, sobre imágenes redimensionadas a un lado máximo de 1536 píxeles. La segunda etapa aplica clasificadores basados en timm (ficheros `classifier_*.safetensors`) sobre recortes cuadrados alrededor de cada caja candidata, con TTA de cuatro volteos y corrección de priors de clase.

El modelo resulta relevante como ejemplo de pipeline compuesto detección-clasificación para entomología aplicada y vigilancia de vectores, y por su integración práctica con el ecosistema Ultralytics. El repositorio ocupa 1,0 GB y acumula 122 descargas en el momento de la consulta. No se dispone de información sobre arquitectura exacta de los clasificadores, número de parámetros ni longitud de contexto (no aplica en modelos de visión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: detector Ultralytics YOLO11 (clase única) + clasificador timm |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; tarea de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (detectores YOLO11) y `.safetensors` (clasificadores timm) |
| Tamano del repositorio | 1,0 GB |
| Resolucion de entrada (detector) | `imgsz` 1024, imagenes redimensionadas a lado maximo 1536 |
| Numero de clases | 6 especies de mosquito |
| Libreria | ultralytics |
| Pipeline declarado | image-classification |

## Arquitectura y entrenamiento

El sistema es un pipeline en cascada de dos etapas. La etapa de detección utiliza detectores Ultralytics YOLO11 de clase única (mosquito frente a fondo), configurados con `imgsz` de 1024 y test-time augmentation, sobre imágenes cuyo lado máximo se redimensiona a 1536 píxeles. De cada detector se extraen las tres cajas con mayor confianza como candidatas. La etapa de clasificación emplea uno o varios clasificadores timm que reciben recortes cuadrados centrados en cada caja candidata, con lado igual a 1,2 veces el máximo entre ancho y alto de la caja, redimensionados a la entrada del modelo; se aplica TTA de cuatro volteos y una corrección de priors de clase.

La selección final por imagen combina ambas etapas: se elige el candidato con mayor producto `det_conf × max_class_prob²`, se toma su clase argmax y se reporta una puntuación igual a la confianza del detector multiplicada por la probabilidad de clase. Todos los hiperparámetros y rutas están declarados en `config.json`, y el flujo completo se documenta en el `inference.ipynb` de la competición. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, ni sobre si se aplicaron técnicas de ajuste fino adicionales (RLHF/DPO no aplican en este dominio).

## Capacidades

- Detección de mosquitos en imágenes mediante YOLO11 de clase única.
- Clasificación de la especie detectada entre seis clases: *aegypti*, *albopictus*, *anopheles*, *culex*, *culiseta* y *japonicus/koreicus*.
- Generación de cajas delimitadoras con puntuación de confianza por candidato.
- Selección de la mejor caja y clase mediante fusión de confianza del detector y probabilidad del clasificador.
- Test-time augmentation en ambas etapas (TTA del detector y TTA de cuatro volteos en el clasificador).
- Corrección de priors de clase en la etapa de clasificación.
- Configuración externalizada en `config.json` para reproducir el pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Vigilancia entomológica en salud pública: procesar lotes de imágenes de trampas de mosquitos para identificar especies vectoras (*aegypti*, *anopheles*) y priorizar intervenciones de control.
- Monitorización automatizada de trampas con cámara: integrar el pipeline en estaciones de captura que envían imágenes periódicas y clasifican la especie para generar alertas tempranas.
- Investigación académica en ecología de vectores: etiquetar automáticamente grandes volúmenes de imágenes de campo y reducir el esfuerzo de anotación manual.
- Aplicaciones móviles de ciencia ciudadana: permitir a usuarios enviar fotos de mosquitos y obtener una identificación preliminar de especie con una puntuación de confianza.
- Control de plagas en entornos urbanos: analizar imágenes de trampas en ayuntamientos o empresas de control de plagas para estimar la composición de especies por zona.
- Docencia y formación: usar el pipeline como ejemplo práctico de detección más clasificación en cursos de visión por computador, con configuración reproducible en `config.json`.
- Evaluación comparativa de detectores y clasificadores: servir de base para experimentar con variantes de YOLO11 y modelos timm en tareas de clasificación fina de insectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 1,0 GB, por lo que la inferencia en FP32 requeriría al menos ese orden de magnitud, y en FP16 aproximadamente la mitad.
- GPU recomendadas: no disponibles; por el tamaño del pipeline (YOLO11 + clasificador timm), es probable que quepa en GPUs consumer, pero no se confirma en la información proporcionada.
- ¿Cabe en GPU consumer? No confirmado; el tamaño del repositorio (1,0 GB) sugiere que sí en GPUs con 8 GB o más, pero es una estimación no verificada.
- Opciones de despliegue: Ultralytics (librería declarada), con soporte para los formatos `.pt` y `.safetensors`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, podría compararse con detectores genéricos de objetos (por ejemplo, variantes de YOLO11 preentrenadas en COCO) y con clasificadores timm genéricos, pero no hay datos de rendimiento de este modelo que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dlp-w10-mosquito-detection | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado métricas de rendimiento (mAP, accuracy, F1) en la información disponible, lo que impide evaluar su calidad de forma objetiva.
- El modelo está entrenado para una tarea muy específica (seis especies de mosquito, una por imagen); no generaliza a otros insectos ni a escenas con múltiples mosquitos.
- La licencia AGPL-3.0 impone obligaciones copyleft: si se usa como servicio en red, puede requerir la publicación del código fuente del servicio; conviene revisar implicaciones antes de uso comercial.
- No se documentan sesgos conocidos, pero al ser un dataset de competición probablemente limitado geográficamente, puede tener sesgo hacia las especies y condiciones de captura del conjunto de entrenamiento.
- Riesgo de falsos positivos y confusiones entre especies morfológicamente similares; la puntuación combina confianza del detector y probabilidad del clasificador, pero no se ha validado su calibración.
- No se especifican requisitos de calidad de imagen (resolución, iluminación, fondo) para un funcionamiento fiable.
- El repositorio se actualizó por última vez en diciembre de 2026 según los metadatos; no hay garantía de mantenimiento.
- No aplica soporte multilingüe ni de texto; es exclusivamente un modelo de visión.

## Enlaces

- Hugging Face: https://huggingface.co/arvin-samuel-a/dlp-w10-mosquito-detection
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

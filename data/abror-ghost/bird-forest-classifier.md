# Abror-Ghost/bird-forest-classifier

## Resumen

`Abror-Ghost/bird-forest-classifier` es un clasificador de imágenes binario que distingue entre "pájaro" (bird) y "bosque" (forest), construido con TensorFlow/Keras sobre una base MobileNetV2 preentrenada y afinada mediante transfer learning. El autor es Abror-Ghost y el repositorio se publica en Hugging Face con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados.

El proyecto incluye no solo los pesos, sino todo el pipeline end-to-end: descarga de imágenes con `icrawler` (Bing con fallback a Google, objetivo de 250 imágenes por clase), limpieza y deduplicación (SHA-256 y hash perceptual con umbral de Hamming <= 5), partición 70/15/15 con semilla fija 42, entrenamiento en dos fases (MobileNetV2 congelado y luego fine-tuning de las últimas 30 capas), evaluación y un backend FastAPI con frontend HTML/CSS/JS que sirve la inferencia en `http://localhost:8000`.

Su relevancia es limitada: se trata de un proyecto educativo o de demostración de transfer learning y despliegue de un clasificador de dos clases, no de un modelo fundacional. La decisión de diseño más destacable es el estado "uncertain": si la confianza máxima es inferior al 70 %, la API devuelve `status: "uncertain"` en lugar de forzar una etiqueta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV2 (TensorFlow/Keras) con cabeza de clasificación |
| Parámetros totales | no disponible (no se especifica en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (se menciona exportación ONNX en los tags, sin detalle) |
| Idiomas soportados | no aplica (clasificación de imágenes); documentación en inglés y uzbeko |
| Licencia | no disponible |
| Formato de pesos | Keras (formato nativo de TensorFlow); tag `onnx` en Hugging Face |

## Arquitectura y entrenamiento

La arquitectura es una CNN de clasificación de imágenes basada en MobileNetV2. La cabeza del modelo es `GlobalAveragePooling2D -> Dropout(0.3) -> Dense(2, softmax)`, con una capa `Rescaling(1/127.5, -1.0)` que replica el preprocesamiento de `mobilenet_v2.preprocess_input`. El entrenamiento se realiza en dos fases: primero con la base MobileNetV2 congelada y después con fine-tuning de las últimas 30 capas.

El dataset se construye automáticamente descargando aproximadamente 250 imágenes por clase desde Bing (con fallback a Google) mediante `icrawler`. Antes de dividir, se aplica limpieza (comprobación RGB, tamaño mínimo de 64 px, deduplicación por SHA-256 y pHash con umbral de Hamming <= 5) para evitar fuga de datos. La partición es 70/15/15 con semilla 42. La aumentación (`RandomFlip`, `RandomRotation`, `RandomZoom`, `RandomTranslation`, `RandomBrightness`, `RandomContrast`) se aplica estrictamente al conjunto de entrenamiento. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación binaria de imágenes en dos clases: "bird" y "forest".
- Salida con probabilidad softmax y estado adicional "uncertain" cuando la confianza máxima es inferior al 70 %.
- API HTTP vía FastAPI que expone la inferencia en `http://localhost:8000`.
- Frontend web con carga de imagen y visualización del resultado.
- Validación de entrada: acepta `.jpg/.jpeg/.png/.webp`, tamaño máximo 8 MB y verificación de imagen con Pillow.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general más allá de la clasificación binaria, ni capacidades multilingües de texto.

## Casos de uso

- Demostración educativa de transfer learning: el proyecto sirve como ejemplo reproducible (semilla 42, pipeline por etapas) para enseñar a construir un clasificador de imágenes con MobileNetV2 y desplegarlo con FastAPI.
- Filtrado preliminar de contenido en aplicaciones de naturaleza: el modelo puede descartar rápidamente imágenes que no correspondan a aves o bosques antes de pasarlas a un clasificador más fino, usando el estado "uncertain" para derivar los casos dudosos a revisión humana.
- Prototipo de clasificación de fauna en cámaras trampa de bajo coste: al estar basado en MobileNetV2, es ligero y puede ejecutarse en CPU o en dispositivos embebidos para separar capturas de aves del resto del entorno forestal.
- Etiquetado asistido en proyectos de ciencia ciudadana: el modelo puede preetiquetar lotes de imágenes subidas por usuarios como "bird" o "forest", marcando como inciertas las que no superen el 70 % de confianza para revisión manual.
- Base para fine-tuning en dominios específicos: el pipeline de entrenamiento (descarga, limpieza, split, entrenamiento en dos fases) es reutilizable para adaptar el clasificador a otras especies o hábitats cambiando las carpetas `data/raw/{bird,forest}/`.
- Servicio interno de clasificación de imágenes vía API: el backend FastAPI permite integrar la inferencia en un flujo existente con una simple petición HTTP, con validación de formato y tamaño ya incorporada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la evaluación genera `metrics.json`, `confusion_matrix.png` y `classification_report.txt`, pero no se incluyen cifras concretas de precisión, recall, F1 ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de MobileNetV2 (modelo ligero de visión, del orden de unos pocos millones de parámetros), la inferencia cabe holgadamente en menos de 1 GB de VRAM en precisión FP32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo está pensado para ejecutarse incluso en CPU. No se especifican requisitos mínimos en la model card.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: el proyecto usa FastAPI + Uvicorn como servidor de inferencia; los tags de Hugging Face incluyen `onnx`, lo que sugiere exportación a ONNX para despliegue con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros clasificadores de imágenes ni con modelos de la misma categoría.

## Limitaciones y advertencias

- Clasificador binario de dos clases ("bird" y "forest"): no reconoce especies concretas ni otras categorías; cualquier imagen fuera de esas dos clases puede recibir una etiqueta forzada salvo que la confianza caiga por debajo del 70 %.
- Dataset de entrenamiento pequeño y ruidoso: aproximadamente 250 imágenes por clase descargadas automáticamente de buscadores web, lo que introduce sesgos de dominio y posibles etiquetas incorrectas.
- Sesgos conocidos: no documentados, pero al provenir de búsquedas web es probable que el modelo esté sesgado hacia estilos fotográficos comunes de Bing/Google.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes ambiguas o fuera de distribución.
- Licencia no disponible: no se declara licencia en el repositorio, por lo que el uso comercial queda sin marco legal claro y debe consultarse con el autor antes de emplearlo en producción.
- Estado del repositorio: 0 descargas y 0 likes, creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento ni de uso en producción.
- Sin métricas publicadas: no se han divulgado resultados de evaluación, por lo que no es posible valorar su precisión real sin ejecutar el pipeline de evaluación.
- Dependencia de un pipeline completo: el modelo se distribuye junto a scripts que descargan datos de terceros (Bing/Google), lo que plantea dudas sobre los términos de uso de esas fuentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Abror-Ghost/bird-forest-classifier
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.

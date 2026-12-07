# JoyIndustrial/JDI-decision-1.6

## Resumen

JDI Decision 1.6 es un modelo multimodal de decisión de 27.781 millones de parámetros desarrollado por JoyIndustrial. A diferencia de un modelo generativo convencional, su función es recibir texto, una o varias imágenes, una pregunta y un conjunto de respuestas candidatas, y devolver una elección junto con las probabilidades asociadas a cada candidata. Está orientado, por tanto, a tareas de clasificación y selección sobre entradas multimodales, no a la generación libre de texto.

La arquitectura se apoya en la familia Qwen3.5 (etiqueta `qwen3_5` en el repositorio) y se distribuye en formato safetensors con la librería transformers. El pipeline declarado es `image-text-to-text` y el modelo incorpora un componente de OCR (PaddleOCR) que se ejecuta en línea sobre cada imagen antes de la codificación visual, según describe la model card.

Su relevancia práctica radica en el enfoque: empaqueta un pipeline completo de OCR, codificación de imagen y decisión en un único servicio HTTP, con una suite de evaluación pública (Decision Index Vision 0.3) sobre la que el autor reporta una puntuación de 85,0962 en 12.210 peticiones. El repositorio ocupa 75,9 GB, lo que condiciona el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (etiqueta `qwen3_5`), con rama de visión y OCR externo en linea |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 75,9 GB |

## Arquitectura y entrenamiento

La información pública es muy limitada en este apartado. La etiqueta `qwen3_5` y la librería transformers apuntan a una arquitectura transformer multimodal derivada de la familia Qwen3.5, con una torre de visión que procesa las imágenes y un cabezal de decisión que puntúa respuestas candidatas. El modelo no genera texto libre: su salida es una elección entre candidatas más un vector de probabilidades.

El pipeline incorpora PP-OCRv6 medium ejecutándose en línea sobre cada imagen antes de la codificación visual; el servicio HTTP lanza el OCR y la codificación de imagen de forma concurrente para las peticiones con imágenes. No se han publicado datos sobre volumen de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). Tampoco se detalla si el cabezal de decisión se entrena por separado del backbone.

## Capacidades

- Decisión multimodal: recibe texto, imágenes, una pregunta y respuestas candidatas, y devuelve la opción elegida con probabilidades por candidata.
- Procesamiento de imagen con OCR integrado (PP-OCRv6 medium en línea) para extraer texto de las imágenes antes de razonar sobre ellas.
- Procesamiento concurrente de OCR y codificación de imagen en el servicio HTTP, orientado a latencia en peticiones con imagen.
- Interfaz conversacional declarada en los tags del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución como servicio HTTP mediante `inference/serve.py`, con puerto configurable.
- No se documentan capacidades de tool calling, agentes, matemáticas avanzadas ni audio.

## Casos de uso

- Clasificación documental con OCR: dado un conjunto de imágenes de documentos y un catálogo de tipos documentales como candidatas, el modelo selecciona el tipo más probable; el OCR en línea evita preprocesar las imágenes por separado.
- Enrutamiento de tickets de soporte con capturas: se envía la captura de pantalla del usuario, la pregunta "¿qué problema describe?" y las categorías candidatas, y el modelo devuelve la categoría con su probabilidad para priorizar la cola.
- Verificación de formularios y recibos: comparar la imagen de un recibo con varias hipótesis de importe o fecha y quedarse con la de mayor probabilidad, usando las probabilidades como umbral de confianza.
- Control de calidad en líneas de inspección visual: plantear preguntas cerradas sobre defectos ("¿qué tipo de defecto es?") con un conjunto acotado de respuestas y usar la distribución de probabilidad para decidir si se requiere revisión humana.
- Moderación de contenido con imagen y texto: evaluar publicaciones multimodales contra un conjunto de políticas candidatas y devolver la política aplicable con su probabilidad.
- Selección de respuesta en asistentes: integrar el modelo como reranker de decisiones en un pipeline mayor, donde un LLM genera candidatas y JDI Decision 1.6 elige la más adecuada a partir de texto e imágenes.
- Evaluación comparativa de sistemas OCR: gracias a la suite pública Decision Index Vision 0.3 y a los registros de predicción incluidos en `runs/vision-0.3-online-ocr/`, sirve como referencia reproducible para medir pipelines de OCR más decisión.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Decision Index Vision 0.3 (suite pública) | 85,0962 | 12.210 peticiones; configuración con PP-OCRv6 medium en línea por imagen |

El desglose por benchmark individual, los registros de predicción y la configuración de ejecución están en `runs/vision-0.3-online-ocr/` del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,8 B de parámetros en safetensors, en precisión completa (BF16/FP16) se requieren aproximadamente 55-56 GB solo para pesos, más overhead de activaciones y del codificador visual; en total, del orden de 60-70 GB. En cuantización de 8 bits, en torno a 28-30 GB; en 4 bits, unos 15-17 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 80 GB o H100 80 GB para precisión completa; A100 40 GB o L40S 48 GB con cuantización de 8 bits; GPUs consumer de 24 GB (RTX 4090) solo viables con cuantización de 4 bits y asumiendo riesgo de calidad.
- Cabe en GPU consumer: sí, únicamente con cuantización agresiva (4 bits) en tarjetas de 24 GB o superiores; no en tarjetas de 8-16 GB.
- Opciones de despliegue: el repositorio proporciona un servicio HTTP propio (`inference/serve.py`) con soporte de OCR en línea; la compatibilidad con vLLM, TGI, llama.cpp u Ollama no está documentada y, dado el cabezal de decisión y el pipeline OCR, es poco probable que funcionen sin adaptación.
- Latencia y throughput: no disponibles. El servicio ejecuta OCR y codificación de imagen en paralelo, lo que reduce la latencia en peticiones con imagen, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas. La categoría (modelos multimodales de decisión con OCR integrado y salida de probabilidades por candidata) es poco común; los VLM generativos de tamaño similar (por ejemplo, la familia Qwen2.5-VL o Qwen3-VL de ~30 B, o InternVL) resuelven tareas parecidas mediante generación libre, pero no se han proporcionado datos de benchmarks comparables para JDI Decision 1.6.

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JDI Decision 1.6 | ~27,8 B | no disponible | Decisión + probabilidades | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin contactar con el autor; tratar como restringido por defecto.
- Idiomas soportados no documentados: el rendimiento fuera del idioma de entrenamiento (presumiblemente chino e inglés) es incierto, y el OCR puede degradarse en alfabetos no cubiertos.
- Modelo de decisión cerrado: no genera texto libre; solo elige entre candidatas. No sirve para tareas generativas.
- Dependencia del OCR: los resultados dependen de la calidad de PP-OCRv6 medium; imágenes de baja resolución o manuscritos pueden degradar la decisión.
- Riesgo de calibración: las probabilidades por candidata no están validadas externamente; conviene calibrarlas antes de usarlas como umbrales en producción.
- Sesgos: no se ha publicado información sobre sesgos demográficos, culturales o de dominio.
- Alucinación: al ser un modelo de selección, el riesgo se traslada a elegir una candidata incorrecta con alta confianza, especialmente si la respuesta correcta no está entre las candidatas.
- Repositorio de 75,9 GB y sin cuantizaciones oficiales: el despliegue en producción exige infraestructura considerable.
- Sin datos de contexto máximo: no se puede planificar el truncado de entradas largas con seguridad.
- Fecha de creación futura (2026-12-06): verificar la procedencia y autenticidad del repositorio antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/JoyIndustrial/JDI-decision-1.6
- Reproducción y configuración de evaluación: `REPRODUCE.md` en el repositorio
- Registros de evaluación: `runs/vision-0.3-online-ocr/` en el repositorio
- Script de servicio: `inference/serve.py` en el repositorio
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.

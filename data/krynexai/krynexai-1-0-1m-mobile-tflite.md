# KrynexAI/KrynexAI-1.0-1M-Mobile-TFLite

## Resumen
KrynexAI 1.0 1M es un modelo de lenguaje ultracompacto de 1 millón de parámetros (~1M) desarrollado por KrynexLabs (repositorio KrynexAI) y distribuido en formato TFLite/LiteRT para inferencia on-device en dispositivos móviles y sistemas embebidos. Está etiquetado en el pipeline text-generation, con soporte declarado para ruso e inglés y licencia Apache 2.0. Su objetivo es ofrecer procesamiento de texto offline con una huella de memoria y tamaño de binario mínimos, sin necesidad de GPU ni conexión de red, en teléfonos de gama baja, IoT y plataformas Linux embebidas.

La propuesta resulta relevante como ejercicio de mínimos en la familia SLM (small language models) y como pieza de despliegue en Android (LiteRT/TFLite Interpreter o MediaPipe Tasks), iOS (API TFLite Objective-C/Swift) y microcontroladores mediante TFLite Micro. No obstante, el propio autor advierte en la model card de que 1M de parámetros implica un compromiso severo: el modelo solo es utilizable para clasificación, embeddings cortos, filtrado y etiquetado NLU ligero, y no para generación compleja ni contextos largos. El repositorio figura con 0 descargas y 0 likes, y el tamaño declarado del repo es de 0.0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (tags: gpt, tensorflow, tflite, litert; familia transformer no confirmada) |
| Parámetros totales | 1.000.000 (1M); se mencionan también variantes de 500k y 750k en los tags |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (distribución en TFLite/LiteRT; la cuantización int8/float16 no se detalla) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`model.tflite`), con soporte en TFLite Micro |
| Librería | litert (LiteRT / TensorFlow Lite) |
| Plataformas objetivo | Android, iOS, Linux embebido, microcontroladores (TFLite Micro) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura más allá de los tags `gpt`, `tensorflow`, `tflite`, `litert`, `tabular` y `regression`, que sugieren un modelo basado en TensorFlow optimizado para inferencia en LiteRT, posiblemente con componentes tabulares o de regresión. No se especifican el número de capas, la dimensión del modelo, el mecanismo de atención ni si emplea alguna variante híbrida o SSM.

Tampoco se publican datos sobre el corpus de entrenamiento: no consta el número de tokens, la composición del dataset, el idioma primario de los datos ni si se aplicaron fases de ajuste como RLHF, DPO o SFT. La ausencia de sección de entrenamiento en la model card impide reconstruir cómo se llegó a la configuración de 1M de parámetros.

## Capacidades
- Generación de texto muy corta, según el `pipeline_tag: text-generation` declarado por el autor.
- Clasificación de texto y etiquetado NLU ligero, según las limitaciones indicadas en la model card.
- Embeddings cortos y tareas de filtrado.
- Procesamiento offline en dispositivo, sin acceso a red.
- Compatibilidad con Android (LiteRT/TFLite Interpreter, MediaPipe Tasks), iOS (TFLite Objective-C/Swift) y sistemas embebidos (TFLite Micro).
- Idiomas: ruso e inglés según los metadatos.
- No hay evidencia publicada de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso
- Filtrado de spam o toxicidad en el propio dispositivo: el tamaño de 1M de parámetros permite incrustar el modelo en aplicaciones Android/iOS sin enviar datos del usuario a servidores, lo que encaja con las tareas de clasificación señaladas por el autor.
- Etiquetado NLU ligero en asistentes offline: detección de intenciones y extracción de entidades cortas en un primer paso de inferencia para enrutar comandos a reglas deterministas, dado que el modelo no admite generación compleja.
- Clasificación de mensajes en bandejas de entrada locales: categorización de correos o notificaciones en el dispositivo con coste energético mínimo y sin latencia de red.
- Embeddings cortos para búsqueda o recomendación en apps móviles: uso como extractor de características para similitud entre frases en aplicaciones sin conectividad.
- Filtrado de contenido en sistemas IoT o Linux embebido: primera capa de decisión sobre eventos textuales en pasarelas con recursos limitados usando TFLite Micro.
- Análisis tabular y regresión en el borde: los tags `tabular` y `regression` sugieren un uso en modelos predictivos ligeros dentro de pipelines de sensorización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplicable; inferencia pensada para CPU y dispositivos sin GPU dedicada.
- GPU recomendadas: no disponibles; el autor destaca que el modelo funciona sin GPU y con aceleración de arranque e inferencia.
- Compatibilidad con GPU de consumo: no aplica; el destino es móvil y embebido.
- Opciones de despliegue: TFLite/LiteRT Interpreter, MediaPipe Tasks, API TFLite para iOS (Objective-C/Swift), TFLite Micro.
- Latencia y throughput estimados: no disponibles; la model card solo afirma "arranque e inferencia rápidos sin GPU", sin cifras medidas.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables en el rango de 1M de parámetros orientados a TFLite/Mobile.

## Limitaciones y advertencias
- El propio autor califica el modelo en los tags con la palabra `useless` y advierte que 1M de parámetros es un compromiso: no está destinado a tareas generativas complejas ni a contextos largos.
- Riesgo elevado de alucinación y salidas incoherentes si se usa fuera de los casos previstos (clasificación, etiquetado, embeddings cortos).
- Vocabulario y conocimiento previsiblemente muy limitados por el tamaño del modelo.
- Idiomas restringidos a ruso e inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto no especificada y presumiblemente muy corta.
- Licencia Apache 2.0: permite uso comercial y modificación; no impone restricciones adicionales más allá de las obligaciones estándar (incluir aviso de licencia y evitar el uso de marcas).
- Verificar la compatibilidad del formato TFLite con la versión del runtime antes de desplegar en producción; el autor lo señala explícitamente.
- El repositorio presenta 0 descargas y 0 likes, por lo que no existe validación comunitaria ni evidencia de uso en producción.
- Sin benchmarks publicados, cualquier estimación de calidad sería especulativa.

## Enlaces
- Hugging Face: https://huggingface.co/KrynexAI/KrynexAI-1.0-1M-Mobile-TFLite
- LiteRT: https://ai.google.dev/edge/litert
- TensorFlow Lite: https://www.tensorflow.org/lite
- TFLite Micro: https://www.tensorflow.org/lite/microcontrollers
- MediaPipe Tasks: https://developers.google.com/mediapipe
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

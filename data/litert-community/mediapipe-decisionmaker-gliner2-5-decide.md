# litert-community/MediaPipe-DecisionMaker-GLiNER2.5-Decide

## Resumen

MediaPipe Decision Maker — GLiNER2.5-Decide es un paquete de clasificación de texto de tipo cross-encoder bidireccional, convertido al formato `.task` de MediaPipe para la tarea `DecisionMaker` (toma de decisiones por elección entre etiquetas). Está publicado por la comunidad `litert-community` y deriva del modelo original `fastino/GLiNER2.5-Decide`, un encoder DeBERTa-v3-large adaptado a clasificación zero-shot mediante el framework GLiNER2. La conversión la realiza LiteRT (antes TensorFlow Lite) para ejecución on-device en Android, iOS, web, Python y Flutter.

El modelo resuelve un problema muy concreto: dado un contexto de texto y hasta 32 etiquetas candidatas (marcadores `[L]`), decide cuál de ellas aplica, en una sola pasada de cross-attention. No genera texto libre; es un clasificador de elección múltiple pensado para enrutamiento, triaje y decisiones deterministas en el dispositivo, sin depender de la nube. Se distribuye en dos variantes según la ventana de contexto: 256 tokens (981,2 MB) y 512 tokens (1,08 GB).

Es relevante ahora porque empaqueta un encoder de 435 M de parámetros en FP16 dentro de un contenedor MediaPipe listo para producción móvil, con API unificada en cinco plataformas. La licencia Apache-2.0 y el soporte oficial de Google AI Edge lo hacen atractivo para integraciones comerciales que exigen privacidad y baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer bidireccional (DeBERTa-v3-large) con cabeza de clasificación y cross-attention sobre marcadores de etiqueta |
| Parametros totales | Aproximadamente 435 M (DeBERTa-v3-large); no se detalla desglose exacto en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`gliner_s256.task`) o 512 tokens (`gliner_s512.task`) |
| Tipos de cuantizacion | Pesos en FP16 (`wfp16`); tensores de entrada/salida en float32; no se listan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.task` de MediaPipe (contenedor con `model.tflite`, `tokenizer.json` y `token_embeddings_fp16.bin`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder bidireccional basado en DeBERTa-v3-large. En lugar de codificar contexto y etiquetas por separado, atiende conjuntamente el contexto de entrada y hasta 32 marcadores de etiqueta `[L]` en una única pasada de cross-attention, produciendo una puntuación por etiqueta. Las entradas del sub-modelo `model.tflite` son tres tensores: embeddings de tokens `[1, N, 1024]`, máscara de atención `[1, N]` y representación de etiquetas `[1, 32, N]`, con N = 256 o 512. La salida es `[1, 1, 1, 32]`, es decir, una puntuación por cada una de las 32 etiquetas.

La conversión a LiteRT mantiene los pesos del encoder en FP16 y separa los embeddings de tokens en un fichero `token_embeddings_fp16.bin` de 262,17 MB, lo que reduce el tamaño del grafo TFLite. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base `fastino/GLiNER2.5-Decide`, cuya model card no se ha incluido aquí. La innovación técnica destacable es el empaquetado on-device con atención conjunta contexto-etiquetas en una sola pasada, que evita ejecutar el encoder una vez por etiqueta.

## Capacidades

- Clasificación zero-shot de texto: asigna un texto de entrada a una de hasta 32 etiquetas definidas en tiempo de inferencia, sin reentrenamiento.
- Toma de decisiones por elección (`ChoiceQuestion`): selecciona la opción más probable entre un conjunto de criterios descritos en lenguaje natural.
- Enrutamiento y triaje: útil para decidir la categoría o el flujo de una consulta (por ejemplo, reembolso frente a soporte técnico).
- Ejecución on-device: inferencia local en Android, iOS, web, Python y Flutter mediante MediaPipe Tasks.
- Procesamiento por lotes de una sola muestra: los tensores tienen dimensión de batch fija igual a 1.
- Soporte de contexto de 256 o 512 tokens según la variante elegida.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de atención al cliente: clasificar cada mensaje entrante en categorías como reembolso, soporte técnico o facturación usando `ChoiceQuestion` con criterios en lenguaje natural; la ventana de 512 tokens permite incluir el historial reciente de la conversación.
- Enrutamiento de tickets en aplicaciones móviles: ejecutar el modelo en el propio dispositivo para decidir a qué cola interna enviar una incidencia antes de sincronizar con el backend, reduciendo llamadas de red y preservando la privacidad del texto.
- Moderación de contenido ligera: etiquetar mensajes de usuario como spam, ofensivo o válido en apps de mensajería, con latencia local y sin enviar contenido a servidores externos.
- Clasificación de intenciones en asistentes de voz o chatbots: mapear la transcripción del usuario a una intención predefinida (consulta de saldo, cambio de plan, cancelación) con hasta 32 intenciones simultáneas.
- Etiquetado de documentos y correos: asignar categorías a correos o formularios en aplicaciones de escritorio o web mediante la integración de MediaPipe para JavaScript.
- Filtrado previo en pipelines de datos: descartar o clasificar registros antes de un procesamiento más costoso, aprovechando que el modelo corre en el dispositivo y no requiere GPU dedicada.
- Aplicaciones Flutter multiplataforma: integrar la decisión en una única base de código para Android e iOS usando el paquete oficial `flutter-mediapipe`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo está pensado para ejecución on-device; en escritorio o servidor, el grafo TFLite de 710,72 MB (256 tokens) o 811,38 MB (512 tokens) más los embeddings FP16 de 262,17 MB requieren del orden de 1 a 2 GB de memoria, dependiendo del runtime y de si se mantienen copias en float32.
- GPU recomendadas: no se especifican; al ser LiteRT/TFLite, puede ejecutarse en CPU, GPU móvil (GPU delegate) o NPU según el backend disponible en cada plataforma.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de memoria libre, aunque el objetivo principal son dispositivos móviles.
- Opciones de despliegue: MediaPipe Tasks (`DecisionMaker`) en Python, Android, iOS, web y Flutter; el sub-modelo `model.tflite` puede ejecutarse con el intérprete LiteRT/TFLite directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del dispositivo y del delegado (CPU, GPU o NPU) empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato on-device |
|---|---|---|---|---|---|
| MediaPipe-DecisionMaker-GLiNER2.5-Decide | ~435 M (DeBERTa-v3-large) | 256 / 512 tokens | Clasificación zero-shot, hasta 32 etiquetas | Apache-2.0 | `.task` MediaPipe / TFLite |
| fastino/GLiNER2.5-Decide (modelo base) | ~435 M (DeBERTa-v3-large) | No disponible en la información | Clasificación zero-shot GLiNER2 | Apache-2.0 (según este repo) | Safetensors / PyTorch |
| litert-community/GLiNER2.5-Decide-LiteRT | ~435 M | No disponible en la información | Clasificación zero-shot | Apache-2.0 | LiteRT |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; el rendimiento en otros idiomas no está garantizado.
- Ventana de contexto limitada a 256 o 512 tokens; textos más largos deben truncarse o dividirse.
- Número máximo de etiquetas fijo en 32 por inferencia.
- No es un modelo generativo: no produce texto, no razona en varios pasos y no soporta tool calling.
- Riesgo de clasificación errónea en textos ambiguos o con etiquetas solapadas; conviene calibrar umbrales en producción.
- No se documentan sesgos específicos ni evaluación de robustez en la información disponible.
- El tamaño del paquete (aproximadamente 1 GB) puede ser elevado para aplicaciones móviles con restricciones de almacenamiento.
- Aunque la licencia es Apache-2.0, deben respetarse las atribuciones del fichero `NOTICE` y las condiciones del modelo base.
- La fecha de creación del repositorio (2026) y la ausencia de benchmarks publicados aconsejan validar el modelo con datos propios antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/MediaPipe-DecisionMaker-GLiNER2.5-Decide
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-Decide
- Conversión LiteRT: https://huggingface.co/litert-community/GLiNER2.5-Decide-LiteRT
- Documentación de MediaPipe Decision Maker: https://developers.google.com/edge/mediapipe/solutions/decision/decision_maker
- Ejemplo Android: https://github.com/google-ai-edge/mediapipe-samples/tree/main/examples/decision_maker/android
- Ejemplo iOS: https://github.com/google-ai-edge/mediapipe-samples/tree/main/examples/decision_maker/ios
- Cuaderno Python (Colab): https://colab.research.google.com/github/google-ai-edge/mediapipe-samples/blob/main/examples/decision_maker/python/decision_maker.ipynb
- Ejemplo web: https://github.com/google-ai-edge/mediapipe-samples-web/blob/main/src/tasks/decision-maker.ts
- Ejemplo Flutter: https://github.com/google/flutter-mediapipe/tree/main/samples/decision/decision_maker
- Demo web: https://google-ai-edge.github.io/mediapipe-samples-web/#/decision/decision_maker
- Paper de referencia (arXiv:2507.18546): https://arxiv.org/abs/2507.18546

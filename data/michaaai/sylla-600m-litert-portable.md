# MichaaAI/sylla-600m-litert-portable

## Resumen

Sylla 600M for LiteRT CPU es una exportación del modelo de alineación de letras y reconocimiento automático de voz Sylla 600M v1, desarrollado por radiant-lyrics y reempaquetado por MichaaAI en formato LiteRT (TFLite). El modelo original se ha dividido en cuatro grafos secuenciales que se ejecutan en cadena sobre CPU con cuantización dinámica INT8, lo que permite desplegarlo en dispositivos de borde sin acelerador dedicado. La tarea principal es la alineación forzada de letras sobre audio: recibe características acústicas y devuelve logits CTC por fotograma para localizar cada letra en la pista.

La relevancia de esta variante radica en el formato: los cuatro grafos LiteRT pliegan las conversiones de pesos constantes y usan cuantización dinámica INT8, con una única entrada y salida FP32 por etapa. El part 0 acepta ventanas de 599 fotogramas con 160 características y el part 3 devuelve logits CTC de 599 × 921 en el orden del vocabulario. Incluye además una exportación GPU separada con una matriz de proyección de posición relativa de forma [599, 73, 599].

El modelo tiene 600 millones de parámetros, licencia GPL-3.0 y un tamaño de repositorio de 3,0 GB. La model card solo reporta una validación de corrección limitada: 96,66 % de coincidencia top-1 frente a la referencia FP32 TFLite en una única ventana de audio real, sin evaluación sobre un corpus de letras más amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de posición relativa y salida CTC (según model card) |
| Parametros totales | 600M (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 599 fotogramas de audio, 160 características por fotograma |
| Tipos de cuantizacion | INT8 dinámica (grafos CPU LiteRT); FP32 en referencia y grafos GPU |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | LiteRT/TFLite (grafos CPU y GPU), matriz de posición FP32 little-endian |
| Modelo base | radiant-lyrics/sylla-600m-v1 |
| Tarea | automatic-speech-recognition / lyrics-alignment |
| Tamaño del repositorio | 3,0 GB |
| Librería | litert |

## Arquitectura y entrenamiento

La información disponible describe únicamente el proceso de exportación, no el entrenamiento. El modelo base Sylla 600M v1 es un transformer de 600M de parámetros orientado a alineación de letras y ASR, con salida CTC de vocabulario 921 (según la forma de los logits del part 3). La exportación LiteRT divide el modelo en cuatro grafos secuenciales: el part 0 procesa la entrada acústica (599 × 160) y los parts 1–3 consumen la activación 599 × 1.024 del paso anterior. Los grafos incorporan el indexado de posición relativa directamente, sin matriz separada, y pliegan las conversiones de pesos constantes con cuantización dinámica INT8.

La variante GPU en `gpu/` usa una multiplicación de matrices por lotes de rango tres para la proyección exacta de posición relativa: cada grafo toma el tensor de características o estado oculto FP32 junto con `gpu/position-matrix.fp32`, de forma [599, 73, 599] y padding a 64 bytes. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático de voz con salida CTC por fotograma (599 posiciones, vocabulario de 921 entradas).
- Alineación forzada de letras sobre audio: localización temporal de cada letra o token en la pista.
- Inferencia en CPU mediante cadena de cuatro grafos LiteRT con cuantización dinámica INT8.
- Inferencia en GPU mediante grafos separados con matriz de posición relativa FP32.
- Procesamiento por ventanas de 599 fotogramas con 160 características acústicas por fotograma.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Alineación de letras en reproductores móviles: la cadena LiteRT CPU permite sincronizar letras con audio en el propio dispositivo sin conexión, usando ventanas de 599 fotogramas y salida CTC para ubicar cada token.
- Karaoke y visualización sincronizada: los logits CTC por fotograma permiten derivar marcas de tiempo por letra, útiles en aplicaciones de karaoke o subtitulado musical.
- Transcripción ASR en dispositivos de borde: al ejecutarse en CPU con INT8 dinámica, encaja en móviles y sistemas embebidos donde no hay GPU o NPU disponible.
- Preprocesado de catálogos musicales: alinear letras de forma masiva sobre archivos de audio para generar metadatos temporales en pipelines de ingestión.
- Herramientas de accesibilidad: sincronización de letras para personas con discapacidad auditiva en apps de reproducción, ejecutando el modelo localmente.
- Prototipado de investigación en alineación forzada: la separación en cuatro grafos facilita medir el coste por etapa y comparar la variante CPU INT8 con la referencia FP32.
- Despliegue en Android vía LiteRT: integración directa en apps Android usando la API de LiteRT, con la variante GPU disponible para dispositivos con aceleración.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Coincidencia top-1 CPU INT8 vs FP32 TFLite | 96,66 % | Una ventana de audio real, comparación por fotograma |
| Coincidencia top-1 GPU export vs FP32 referencia | 100 % (todos los fotogramas) | Una ventana de audio, comprobación de corrección en CPU |
| Delegación de operadores GPU | 171 ops delegados | Control de una capa en Pixel 9 Pro |

No se han publicado resultados de benchmarks estándar (WER, alineación sobre corpus, MMLU, HumanEval, GSM8K) en la información disponible. La propia model card advierte que la comparación de 96,66 % mide salidas por fotograma y no establece precisión sobre un corpus de letras más amplio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,0 GB y la variante CPU está pensada para ejecución en CPU sin VRAM dedicada.
- GPU recomendadas: la variante GPU requiere un dispositivo con soporte LiteRT GPU; se reporta una medición en Pixel 9 Pro (control de una capa). No se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; la variante CPU está diseñada para ejecución en CPU de móvil.
- Opciones de despliegue: LiteRT/TFLite (CPU con INT8 dinámica y GPU con matriz de posición FP32). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; solo se reporta corrección numérica, no tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Sylla 600M LiteRT (este) | 600M | 599 fotogramas × 160 features | Alineación de letras / ASR CTC | GPL-3.0 | LiteRT CPU INT8 y GPU FP32 |
| radiant-lyrics/sylla-600m-v1 | 600M | no disponible | Alineación de letras / ASR CTC | no disponible en esta ficha | checkpoint original |
| Alternativas ASR/alineación de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de alineación de letras o ASR en la información proporcionada.

## Limitaciones y advertencias

- La validación reportada se limita a una única ventana de audio real; no hay evaluación sobre un corpus amplio de letras, por lo que la precisión real en producción es desconocida.
- La cuantización INT8 dinámica introduce una divergencia del 3,34 % en top-1 respecto a FP32 en la prueba realizada; puede afectar a la precisión de alineación en pasajes difíciles.
- La ventana está fija en 599 fotogramas y 160 características por fotograma; audios más largos requieren segmentación y gestión de solapamientos.
- El vocabulario de salida está fijado en 921 entradas según `vocab.json`; no se documentan idiomas soportados.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribución de derivados; revisar compatibilidad antes de integrar en productos propietarios.
- No se documentan sesgos conocidos ni tasas de alucinación para esta tarea.
- La variante GPU solo se validó con un control de una capa en Pixel 9 Pro; el rendimiento de la cadena completa en GPU no está confirmado.
- El modelo base y su entrenamiento no están documentados en esta ficha; la información sobre datos, idiomas y evaluación es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichaaAI/sylla-600m-litert-portable
- Checkpoint base y fuente: https://huggingface.co/radiant-lyrics/sylla-600m-v1/tree/0a228acf0c1351ad0e2734604ee921d497d861e8
- Modelo base en Hugging Face: https://huggingface.co/radiant-lyrics/sylla-600m-v1

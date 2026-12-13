# ciddwd/baberu-ocr-v1.2-vision-int8-pc

## Resumen

Baberu OCR v1.2 vision-int8-pc es una conversión independiente del codificador visual del modelo Baberu OCR, un sistema de reconocimiento óptico de caracteres especializado en manga. El modelo original lo desarrolla genshiai-daichi, mientras que esta conversión INT8 la publica el usuario ciddwd bajo licencia Apache 2.0. No se trata de un modelo completo: es únicamente el encoder visual en formato ONNX, cuantizado a INT8 con escalas por canal, y requiere los decodificadores prefill y step, así como el vocabulario, del repositorio upstream para funcionar.

La relevancia de esta conversión es práctica: reduce el peso del encoder visual a unos 89,4 MB y, según las mediciones del autor, acelera la inferencia en dispositivos móviles. En una prueba sobre un teléfono Android, el tiempo medio de inferencia visual por página bajó de 1.530 ms con el encoder INT4 upstream a 458 ms con este encoder INT8, aunque el autor advierte que ambos exports difieren en estructura de grafo y kernels de CPU, por lo que la medición no aísla el efecto de la precisión de pesos.

El modelo está pensado para el reconocimiento de texto en viñetas de manga en japonés, chino e inglés. Su interfaz es deliberadamente sencilla: recibe una imagen normalizada de forma `[1, 3, 224, 224]` y devuelve embeddings visuales de forma `[1, 256, 512]`. Es un componente de un pipeline mayor, no una solución autónoma de OCR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder visual transformer (componente del pipeline Baberu OCR); grafo ONNX con 74 nodos MatMulInteger |
| Parámetros totales | no disponible (el encoder pesa 89.440.239 bytes en INT8) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una imagen de 224x224 y produce 256 tokens visuales) |
| Tipos de cuantización | INT8 dinámica por canal (per-channel) sobre pesos; tensores promovidos a FP32 antes de cuantizar |
| Idiomas soportados | ja, zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`vision_int8.onnx`) |

## Arquitectura y entrenamiento

Esta publicación no entrena ningún modelo: es una conversión del archivo `onnx/vision_fp16.onnx` de la revisión `b9868433dbda3ed9ba1357d008599ff4ada873d5` del repositorio upstream. El proceso consistió en promover los tensores de punto flotante a FP32 y aplicar cuantización dinámica de pesos a INT8 con signo, con escalas por canal de salida, usando ONNX Runtime 1.32.0 y ONNX 1.23.2. El resultado son 74 nodos MatMulInteger. No hubo entrenamiento ni cambios en el vocabulario.

El encoder forma parte de un pipeline OCR con decodificadores separados (prefill decoder y step decoder) que no se incluyen en este repositorio. La imagen de entrada debe preprocesarse con el pipeline upstream y normalizarse a `[1, 3, 224, 224]`; la salida son embeddings visuales de `[1, 256, 512]` que alimentan a los decodificadores. El sufijo `pc` indica que el cuantizador asigna escalas distintas a los canales de salida de las matrices de pesos elegibles.

## Capacidades

- Extracción de características visuales de recortes de texto para su posterior decodificación por el pipeline Baberu OCR.
- Reconocimiento de texto en viñetas de manga en japonés, chino e inglés (a través del pipeline completo).
- Procesamiento de una región de texto por inferencia, con entrada fija de 224x224 píxeles.
- Ejecución en CPU mediante ONNX Runtime, incluida la experimentación en dispositivos Android.
- Integración con el script de inferencia upstream `onnx_infer.py` pasando `vision="vision_int8.onnx"` al constructor.
- No incluye tool calling, capacidades de agente, modo thinking, visión general ni audio: es exclusivamente un encoder visual de OCR.

## Casos de uso

- Digitalización de manga para traducción asistida: el encoder alimenta los decodificadores upstream para extraer el texto japonés de cada viñeta, que después puede pasarse a un sistema de traducción. Su reducido tamaño facilita integrarlo en herramientas de escritorio.
- OCR en dispositivos móviles: con 89,4 MB en INT8 y tiempos de 458 ms por página medidos en un Android, es adecuado para aplicaciones que escanean páginas de manga con la cámara del teléfono.
- Archivado y búsqueda de colecciones: procesar lotes de páginas escaneadas para generar índices de texto buscables, usando el pipeline completo con este encoder como primer estadio.
- Preprocesado en pipelines de publicación: extraer texto de originales en japonés o chino para maquetación, subtitulado o control de calidad editorial.
- Herramientas de accesibilidad: convertir el texto de viñetas en voz o en texto ampliado para lectores con dificultades visuales, ejecutando el pipeline en local sin GPU.
- Experimentación con cuantización en CPU: servir de referencia para comparar precisiones INT4 frente a INT8 en el mismo pipeline, aunque el autor advierte que los exports difieren en estructura de grafo.
- Prototipado de sistemas OCR multilingües en entornos sin GPU: al ser ONNX puro, se puede desplegar con ONNX Runtime en servidores modestos o en el navegador mediante runtimes compatibles.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Tiempo medio de inferencia visual por página (INT8) | 458 ms | Android, 6 hilos de visión, 4 de prefill, 2 de step, tras warm-up |
| Tiempo medio de inferencia visual por página (INT4 upstream) | 1.530 ms | Mismo dispositivo y configuración |
| Coincidencia de texto decodificado | 16/16 recortes sintéticos en japonés | Comparado con el pipeline INT4 original |

El autor advierte que estos datos provienen de un único dispositivo, que los dos exports difieren en estructura de grafo y kernels de CPU, y que la prueba de coincidencia se hizo sobre recortes sintéticos, no sobre páginas reales de manga. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el caso típico; el encoder está pensado para ejecutarse en CPU mediante ONNX Runtime. En GPU, el peso del encoder INT8 es de unos 89 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponibles; cualquier GPU con soporte de ONNX Runtime serviría, pero no hay datos publicados.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos móviles; el caso documentado es un teléfono Android.
- Despliegue: ONNX Runtime (versión usada en la conversión: 1.32.0), junto con los decodificadores y el vocabulario del repositorio upstream. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 458 ms por página en el dispositivo Android de prueba con 6 hilos de visión; el rendimiento depende del dispositivo y del runtime.

## Comparativa con modelos similares

| Modelo | Formato | Precisión | Tamaño | Idiomas | Licencia |
|---|---|---|---|---|---|
| Baberu OCR v1.2 vision INT8 (esta conversión) | ONNX | INT8 por canal | 89,4 MB (encoder) | ja, zh, en | Apache 2.0 |
| Baberu OCR v1.2 vision INT4 (upstream) | ONNX | INT4 | no disponible | ja, zh, en | Apache 2.0 (según upstream) |
| Baberu OCR v1.2 vision FP16 (upstream) | ONNX | FP16 | no disponible | ja, zh, en | Apache 2.0 (según upstream) |

No se dispone de información sobre otros modelos OCR de manga comparables en la documentación proporcionada, por lo que la comparación se limita a las variantes del mismo pipeline.

## Limitaciones y advertencias

- No es un modelo autónomo: sin los decodificadores prefill y step y el vocabulario upstream no produce texto.
- La validación de precisión es muy limitada: 16 recortes sintéticos en japonés, sin pruebas sobre páginas reales de manga ni sobre chino o inglés.
- Las mediciones de velocidad provienen de un único dispositivo Android y no aíslan el efecto de la precisión de pesos frente a diferencias de grafo y kernels.
- La conversión la realiza un tercero (ciddwd), no los autores originales; posibles desviaciones respecto al comportamiento upstream no están caracterizadas.
- Entrada fija de 224x224 y una región por inferencia: no procesa páginas completas de una vez.
- Riesgo de alucinación y errores de reconocimiento inherente al pipeline OCR subyacente; no se documentan sesgos específicos.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los archivos LICENSE y NOTICE con la atribución y las modificaciones.
- No hay datos publicados sobre rendimiento en GPU ni sobre latencia en otros entornos.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/ciddwd/baberu-ocr-v1.2-vision-int8-pc
- Modelo base: https://huggingface.co/genshiai-daichi/baberu-ocr
- Revisión upstream concreta: https://huggingface.co/genshiai-daichi/baberu-ocr/tree/b9868433dbda3ed9ba1357d008599ff4ada873d5
- Script de inferencia upstream: https://huggingface.co/genshiai-daichi/baberu-ocr/blob/b9868433dbda3ed9ba1357d008599ff4ada873d5/onnx_infer.py

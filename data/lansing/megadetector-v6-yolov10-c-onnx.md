# lansing/MegaDetector-V6-yolov10-c-ONNX

## Resumen

MegaDetector V6 en su variante YOLOv10-C, exportada a ONNX por el usuario lansing, es un modelo de detección de objetos especializado en fauna salvaje, personas y vehículos en imágenes de cámaras trampa (camera traps). La versión original procede del proyecto `microsoft/megadetector`, y esta publicación ofrece convertidores a ONNX a partir del checkpoint de PyTorch upstream mediante la herramienta `megadetector-v6-engine`.

El modelo resuelve el filtrado automático de imágenes en estudios de ecología y conservación: identifica de forma rápida si una captura contiene un animal, una persona o un vehículo, permitiendo descartar las imágenes vacías que suelen representar la mayoría de los disparos en este tipo de despliegues. La exportación a ONNX en formato FP32 con tres resoluciones fijas (320, 448 y 640 píxeles) facilita su despliegue en entornos sin PyTorch, como aplicaciones en C++, ONNX Runtime o servicios ligeros en el borde.

La ficha se publica el 23 de diciembre de 2026, con cero descargas y cero "likes" en el momento de la consulta, y el repositorio indica un tamaño de 0.0 GB, por lo que los pesos pueden no estar todavía disponibles o el repositorio puede estar vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10-C (detector de objetos de una etapa) exportado a ONNX, opset 18 |
| Parametros totales | no disponible (variante "C" del backbone YOLOv10; cifra exacta no publicada en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen fija: 320x320, 448x448 o 640x640) |
| Tipos de cuantizacion | FP32 exclusivamente en esta release (no se ofrecen INT8, FP16 ni QDQ) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidad de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 18), con ficheros `.contract.json` de procedencia y `manifest.json` con tamaños y SHA-256 |

## Arquitectura y entrenamiento

El modelo es una exportación del detector YOLOv10-C de MegaDetector v6, generado a partir del checkpoint upstream en PyTorch. La arquitectura subyacente es YOLOv10, un detector de una etapa con diseño sin NMS (non-maximum suppression) entrenable de extremo a extremo, aunque en esta conversión se mantiene el formato de salida de 300 filas fijas por imagen (`[x_min, y_min, x_max, y_max, confidence, class]`) con coordenadas normalizadas.

La entrada acepta un tensor `uint8` en formato NHWC escalado internamente por 1/255, lo que simplifica la integración con pipelines de imagen estándar. La salida es un `float32` de forma `[1, 300, 6]`. Las clases son tres: `0 = animal`, `1 = person`, `2 = vehicle`. No se documentan en la model card datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF, DPO o técnicas de ajuste fino; la información del entrenamiento pertenece al proyecto upstream `microsoft/megadetector` y no se reproduce aquí. Tampoco se describe decodificación especulativa, atención lineal ni innovaciones técnicas adicionales.

## Capacidades

- Detección de objetos en imágenes de cámaras trampa con tres clases: animal, persona y vehículo.
- Salida de hasta 300 detecciones por imagen con coordenadas normalizadas, confianza y clase.
- Inferencia con resoluciones configurables mediante ficheros separados: 320x320, 448x448 y 640x640.
- Funciona sin PyTorch mediante ONNX Runtime u otros motores compatibles con ONNX opset 18.
- Metadatos de procedencia verificables mediante `.contract.json` y SHA-256 en `manifest.json`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión-lenguaje, tool calling ni capacidades multilingües.

## Casos de uso

- Filtrado automático de fotografías en estudios de fauna: procesar lotes masivos de imágenes de cámaras trampa para descartar las que no contienen animal, persona ni vehículo y priorizar la revisión humana sobre las relevantes.
- Monitorización de corredores ecológicos: desplegar el modelo en estaciones de campo con hardware modesto (por ejemplo, Raspberry Pi o Jetson) usando el fichero `model_320.onnx` para menor coste computacional y detectar paso de fauna en tiempo casi real.
- Detección de intrusión humana en áreas protegidas: usar la clase `person` para alertar sobre presencia de personas en zonas restringidas y la clase `vehicle` para registrar accesos rodados.
- Auditoría de calidad de datasets: aplicar el modelo sobre colecciones existentes para estimar la proporción de disparos vacíos, detectar etiquetado erróneo o seleccionar subconjuntos de interés para anotación manual.
- Integración en pipelines de C++ o servicios sin PyTorch: los ficheros ONNX permiten ejecutar el detector desde aplicaciones nativas o desde ONNX Runtime en servidores ligeros, reduciendo la dependencia del ecosistema Python.
- Investigación ecológica replicable: el `manifest.json` con SHA-256 y el `contract.json` permiten citar una versión inequívoca de los pesos en publicaciones y reproducir resultados.
- Análisis de tráfico en zonas naturales: aprovechar la clase `vehicle` para cuantificar paso de vehículos en caminos rurales y detectar episodios de mayor actividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ser un modelo de visión con entradas de 320 a 640 píxeles y salida de 300x6, los requisitos de memoria son reducidos, pero no se publican cifras exactas de VRAM ni de tamaño de los ficheros `.onnx`.
- Ejecución en CPU posible mediante ONNX Runtime; no se documentan latencias ni throughput para CPU.
- GPU recomendadas: no disponible (no hay datos publicados en la model card).
- Cabe en GPU consumer por el perfil típico de un YOLOv10-C en FP32, aunque la model card no lo confirma con mediciones concretas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), servicios basados en Triton o integraciones personalizadas; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| MegaDetector V6 YOLOv10-C ONNX (este) | no disponible | no disponible (entrada 320/448/640) | AGPL-3.0 | Hugging Face `lansing/MegaDetector-V6-yolov10-c-ONNX` | Exportación ONNX FP32 de un modelo upstream de Microsoft |
| MegaDetector upstream (PyTorch) | no disponible aquí | no disponible | no disponible en la informacion proporcionada | GitHub `microsoft/megadetector` | Modelo original; requiere PyTorch |
| Otras variantes de MegaDetector v6 | no disponible | no disponible | no disponible en la informacion proporcionada | repos de Microsoft | Variantes de tamaño distinto (p. ej. otras letras del backbone), sin datos detallados en esta fuente |
| Detectores genéricos COCO (p. ej. YOLOv10 estándar) | variable | no aplica | variable | múltiples repositorios | No están entrenados para la tarea específica de camera traps |

Las alternativas detalladas con números concretos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión sin capacidad de generación de texto ni razonamiento; no aplica a tareas tipo LLM.
- Salida fija de 300 detecciones por imagen; objetos adicionales podrían no reportarse si se supera ese límite.
- Esta release es exclusivamente FP32: no hay pesos cuantizados, lo que implica mayor tamaño y consumo que versiones INT8 o FP16.
- Licencia AGPL-3.0: presenta obligaciones copyleft fuertes; distribuir el modelo o software derivado puede requerir liberar código fuente, algo crítico para uso comercial en productos propietarios.
- No se documentan sesgos por escenarios de cámara, condiciones de iluminación o tipos de fauna específicos; el rendimiento depende de la cercanía de las imágenes al dominio de entrenamiento upstream.
- Riesgo de falsos positivos y falsos negativos característico de un detector de objetos; la confianza por detección debe umbralizarse adecuadamente en producción.
- Repositorio con 0 descargas y 0 likes y tamaño 0.0 GB en el momento de la consulta, lo que sugiere que los pesos podrían no estar completos o que la publicación es muy reciente; conviene verificar disponibilidad antes de integrar.
- No se detallan versiones mínimas de ONNX Runtime ni compatibilidades verificadas por hardware.
- Al no haber benchmarks publicados, no es posible garantizar mejoras frente a MegaDetector v5 u otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/lansing/MegaDetector-V6-yolov10-c-ONNX
- Repositorio upstream de MegaDetector: https://github.com/microsoft/megadetector
- Exportador utilizado: https://github.com/lansing/megadetector-v6-engine

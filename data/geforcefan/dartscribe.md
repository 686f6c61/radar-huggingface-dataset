# geforcefan/dartscribe

## Resumen

dartscribe es un conjunto de tres redes neuronales de visión por computador publicadas por el usuario geforcefan en Hugging Face, orientadas específicamente a la lectura automática de dianas de dardos. No es un modelo de lenguaje ni un modelo generativo: se trata de detectores y un clasificador basados en la arquitectura YOLO11n de Ultralytics, exportados a formato ONNX para su despliegue en producción. El paquete resuelve un problema muy concreto y bien delimitado: a partir de una fotografía de una diana, localizar el centro (bull) y los anillos de doble y triple, determinar la orientación de la diana (dónde está el 20) y localizar las puntas de los dardos clavados.

La relevancia del proyecto es de nicho: aplicaciones de puntuación automática en dardos, análisis deportivo, sistemas de entrenamiento o integración en hardware de captura. El repositorio es de tamaño prácticamente nulo (0,0 GB según Hugging Face), lo que sugiere que los pesos ONNX no están alojados en el repo o que el tamaño reportado no refleja su contenido real; no hay información disponible que permita confirmarlo.

El modelo se distribuye bajo licencia AGPL-3.0, lo que condiciona su uso en productos propietarios. No cuenta con descargas ni likes en el momento de la consulta y no declara idiomas soportados, algo esperable al no ser un modelo lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), tres redes independientes: dos de detección y una de clasificación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX |

Entradas y salidas por red:

| Fichero | Red | Entrada | Salida |
|---|---|---|---|
| `crossings.onnx` | YOLO11n detect | 1×3×960×960 | 1×9×18900 |
| `orientation.onnx` | YOLO11n classify | 1×3×512×512 | 1×20 |
| `darts.onnx` | YOLO11n detect | 1×3×1280×1280 | 1×5×33600 |

Preprocesado común: RGB, valores divididos por 255, formato NCHW, sin NMS incluido en el grafo ONNX. Letterbox con relleno gris (114) manteniendo la relación de aspecto, convención de YOLO.

## Arquitectura y entrenamiento

Las tres redes emplean la arquitectura YOLO11n de Ultralytics, la variante más pequeña de la familia YOLO11, adecuada para inferencia de baja latencia. Dos son cabezas de detección de objetos y una es una cabeza de clasificación de 20 clases. La red de cruces (`crossings`) predice, por cada caja candidata, ocho valores además de las coordenadas: bull, borde exterior de doble, borde interior de doble, borde exterior de triple y borde interior de triple. Las clases no nombran el cruce concreto porque la diana es simétrica; la asignación de puntuación se resuelve combinando esta salida con la orientación.

La red de orientación (`orientation`) recibe la diana deformada (warp) a un cuadrado de 512×512 con el centro del tablero en el medio y 1,6 radios de doble exterior hasta el borde, y devuelve 20 logits: la clase k indica que el 20 está k segmentos en sentido horario desde arriba. La red de dardos (`darts`) detecta las puntas de los dardos con una caja por candidato y una fila de punta. No se documentan en la información disponible el número de tokens, la composición del dataset, ni si hubo aumentación de datos, destilación o entrenamiento con refuerzo. El dataset asociado es `geforcefan/dartscribe`.

## Capacidades

- Detección del centro de la diana (bull) y de los cuatro anillos de doble y triple a partir de una imagen.
- Clasificación de la orientación de la diana en 20 clases (posición del 20).
- Detección de puntas de dardos clavados en la diana.
- Cálculo implícito de la puntuación al combinar posición de la punta, geometría de los anillos y orientación.
- Inferencia en formato ONNX, ejecutable con ONNX Runtime y otros runtimes compatibles.
- Entrada de imagen RGB normalizada, sin dependencias de texto ni de tokenizador.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Puntuación automática en partidas de dardos: capturar una imagen tras cada turno, ejecutar `darts.onnx` para localizar las puntas y `crossings.onnx` para los anillos, y calcular la puntuación con la orientación de `orientation.onnx`. Adecuado por la separación clara de tareas en tres redes.
- Sistemas de entrenamiento deportivo: registrar la dispersión de los impactos y generar estadísticas de precisión por sector, usando las coordenadas de las puntas detectadas.
- Integración en hardware de captura (cámara fija sobre la diana): el formato ONNX y las resoluciones fijas (960, 512, 1280) permiten desplegar en dispositivos con runtime ONNX y aceleración por GPU o NPU.
- Aplicaciones móviles o de escritorio de ocio: el tamaño reducido de YOLO11n facilita la ejecución en equipos de consumo, aunque no se dispone de datos de latencia.
- Análisis post-partido: procesar lotes de imágenes archivadas para reconstruir la secuencia de tiradas y validar árbitros o jugadores.
- Calibración de cámaras y verificación de encuadre: usar `crossings.onnx` y `orientation.onnx` para comprobar que la diana está correctamente centrada y orientada antes de capturar las tiradas.
- Control de calidad en fabricación de dianas: detectar la geometría de los anillos y la orientación impresa en unidades fabricadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser tres redes YOLO11n, el consumo esperado es bajo (del orden de cientos de MB a pocos GB según resolución y precisión), pero no hay cifras publicadas que lo confirmen.
- GPU recomendadas: no disponibles. Por el tamaño de las redes, cabría esperar compatibilidad con GPU de consumo (RTX 3060, RTX 4090) y con aceleradores integrados, pero no se documenta.
- Cabe en GPU de consumo: probablemente sí, al tratarse de YOLO11n, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: ONNX Runtime, y cualquier runtime compatible con ONNX (TensorRT, OpenVINO, etc.). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dartscribe | YOLO11n (3 redes) | Detección de diana y dardos | 960×960, 512×512, 1280×1280 | AGPL-3.0 | Hugging Face |
| YOLO11n estándar (Ultralytics) | YOLO11n | Detección genérica | configurable | AGPL-3.0 | Ultralytics / Hugging Face |
| Modelos de detección de dianas específicos | no disponible | Detección de dianas | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas específicas para lectura automática de dianas de dardos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso en productos o servicios propietarios exige cumplir las obligaciones de copyleft de la AGPL, lo que puede ser incompatible con despliegues comerciales cerrados.
- No se documentan sesgos, pero al ser un modelo entrenado sobre un dataset propio (`geforcefan/dartscribe`) su generalización a otras dianas, iluminaciones, ángulos de cámara o tipos de dardo es incierta.
- Riesgo de falsos positivos y negativos en la detección de puntas y cruces, especialmente con oclusión entre dardos o imágenes borrosas; no se publican métricas de precisión o recall.
- Las salidas no incluyen NMS: el consumidor debe aplicar supresión de no máximos y umbrales propios.
- La resolución de entrada está fijada por red, lo que obliga a un preprocesado de letterbox y warp coherente con el usado en entrenamiento.
- No hay información sobre idiomas ni sobre capacidades textuales, al no ser un modelo de lenguaje.
- El tamaño del repositorio reportado (0,0 GB) no permite verificar que los pesos estén efectivamente alojados; conviene comprobar la disponibilidad de los ficheros ONNX antes de integrarlo.
- Sin descargas ni likes: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geforcefan/dartscribe
- Repositorio del proyecto: https://github.com/geforcefan/dartscribe
- Dataset asociado: https://huggingface.co/datasets/geforcefan/dartscribe
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/

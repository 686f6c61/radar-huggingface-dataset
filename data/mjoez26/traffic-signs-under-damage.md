# mjoez26/traffic-signs-under-damage

## Resumen

`mjoez26/traffic-signs-under-damage` es un paquete de pesos de demostración para un sistema de detección y clasificación de señales de tráfico en condiciones de degradación de imagen (desenfoque, ruido, suciedad, etc.). Lo publica el autor Mibienpan Joseph PARE (usuario `mjoez26`) como artefacto complementario de una aplicación local (`app.py`) y de un informe técnico alojado en GitHub. No es un modelo de lenguaje, sino un conjunto de modelos de visión por computador orientados a clasificación de imágenes (`image-classification`) y detección de objetos.

El paquete contiene tres componentes entrenados sobre datos GTSRB (clasificación) y GTSDB (detección): una CNN pequeña de unos 75 000 parámetros entrenada sobre recortes limpios a 64 px, una versión "adaptada" de la misma red entrenada con daño aleatorio en la mitad de los recortes, y un detector Faster R-CNN con backbone MobileNetV3-Large FPN de torchvision afinado sobre 480 fotografías de entrenamiento de GTSDB. Además incluye un detector clásico (propuestas por color y forma, verificación con HOG + SVM lineal) como línea base de comparación y ficheros JSON con umbrales de decisión y temperaturas de calibración.

Su interés radica en que aborda de forma explícita el problema de la degradación de imagen en señales de tráfico, un escenario habitual en conducción real (lluvia, polvo, sensores sucios) donde los clasificadores entrenados solo con datos limpios pierden rendimiento de forma acusada. El paquete es pequeño (0,1 GB de repositorio) y está pensado para ejecutarse localmente en una demo, no como servicio de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequeña (clasificador, ~75 000 parámetros) + Faster R-CNN con backbone MobileNetV3-Large FPN (detector, torchvision) + detector clásico HOG + SVM lineal (línea base) |
| Parametros totales | ~75 000 en el clasificador CNN; no disponible para el detector Faster R-CNN |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas son clases de señales de tráfico) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible explícitamente; el repositorio usa `pytorch` como librería y contiene `verifier.pkl`, `temperature.json`, `proposals.json` y `detector.json` |

## Arquitectura y entrenamiento

El clasificador es una CNN pequeña de aproximadamente 75 000 parámetros entrenada sobre recortes de GTSRB a 64 px de resolución. Existen dos variantes: `clean/`, entrenada solo con recortes limpios, y `adapted/`, entrenada con daño aleatorio aplicado a la mitad de los recortes. La variante adaptada incluye un fichero `temperature.json` con la temperatura de validación para calibrar las probabilidades de salida.

El detector (`learned/`) es un Faster R-CNN de torchvision con backbone MobileNetV3-Large FPN, inicializado con pesos COCO y afinado sobre 480 fotografías de entrenamiento de GTSDB para la tarea binaria señal/fondo, con la mitad de ellas dañadas aleatoriamente. Los recortes detectados se pasan a la CNN pequeña para nombrar la clase. Como línea base se incluye un detector clásico de propuestas por color y forma con verificación HOG + SVM lineal (`verifier.pkl`, `proposals.json`). El repositorio también incluye `detector.json` con los umbrales de puntuación de ambos detectores elegidos por mejor F1 sobre las fotografías de validación de GTSDB.

Según la model card, la receta `adapted/` obtiene, promediando 3 semillas, un 94,5 % en limpio y un 76,7 % bajo daño, frente al 60,6 % de `clean/`, evaluando sobre los ocho tipos de daño y cinco severidades usados en entrenamiento. Cuando se deja fuera del entrenamiento una familia de daño, el desenfoque y el ruido conservan parte de la mejora, mientras que la neblina de polvo no conserva ninguna. No se especifican en la información disponible el número de épocas, el optimizador, la tasa de aprendizaje ni la composición detallada del conjunto de daños.

## Capacidades

- Clasificación de imágenes de señales de tráfico en 43 clases de GTSRB (implícito en el uso de GTSRB; el número de clases no se detalla en la model card).
- Detección de señales de tráfico en fotografías de escena completa (detección binaria señal/fondo) mediante Faster R-CNN.
- Clasificación robusta bajo degradación de imagen: ocho tipos de daño (incluidos desenfoque, ruido y neblina de polvo) y cinco severidades.
- Calibración de probabilidades mediante temperatura de validación (`temperature.json`).
- Detección clásica de línea base con propuestas por color y forma y verificación HOG + SVM.
- Ajuste de umbrales de decisión por F1 sobre validación (`detector.json`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No se mencionan capacidades de visión general fuera del dominio de señales de tráfico.

## Casos de uso

- Evaluación de robustez de clasificadores de señales: usar `clean/` y `adapted/` como pareja de referencia para medir cuánto cae un clasificador bajo degradación y cuánto recupera con aumento de datos por daño.
- Demo local de conducción asistida: la aplicación `app.py` carga los pesos y ejecuta detección más clasificación sobre imágenes de GTSDB para ilustrar el pipeline completo en un portátil.
- Investigación en aumento de datos: reproducir el experimento de dejar una familia de daño fuera del entrenamiento para estudiar la generalización a degradaciones no vistas (los resultados indican que desenfoque y ruido transfieren parcialmente y la neblina de polvo no).
- Línea base para comparativas de detección: el detector clásico (`verifier.pkl`, AP 0,614) sirve como referencia frente al detector aprendido (AP 0,982) en el mismo conjunto de prueba.
- Prototipado de sistemas de inventario de señalización: el detector Faster R-CNN afinado sobre GTSDB puede usarse para localizar señales en fotografías de carretera y etiquetarlas con la CNN pequeña.
- Docencia y formación en visión por computador: el paquete es pequeño (0,1 GB) y contiene pesos, umbrales y calibración, lo que facilita reproducir un pipeline completo de detección y clasificación con métricas publicadas.
- Selección de umbrales operativos: `detector.json` permite ajustar el punto de operación (precisión frente a exhaustividad) según el coste de falsos positivos y falsos negativos en una aplicación concreta.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y del informe técnico enlazado; se presentan tal cual, sin cifras adicionales.

| Metrica | clean/ | adapted/ | Detector clasico | Detector aprendido |
|---|---|---|---|---|
| Exactitud en limpio (GTSRB, media de 3 semillas) | no disponible | 94,5 % | no disponible | no disponible |
| Exactitud bajo daño (8 tipos, 5 severidades) | 60,6 % | 76,7 % | no disponible | no disponible |
| AP en GTSDB test (cualquier señal) | no disponible | no disponible | 0,614 | 0,982 |
| Señales nombradas correctamente (GTSDB test) | no disponible | 95,3 % | 59,3 % | no disponible |
| Señales nombradas correctamente bajo daño (8 tipos, severidades 1, 3 y 5) | no disponible | 73,8 % (una ejecución) | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño de los modelos (CNN de ~75 000 parámetros y Faster R-CNN con backbone MobileNetV3-Large), la inferencia cabe holgadamente en cualquier GPU consumer; el repositorio ocupa 0,1 GB.
- GPU recomendadas: no se especifican. Cualquier GPU con soporte CUDA es suficiente; también es viable la ejecución en CPU para la demo local.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño reducido de los pesos y del backbone; no se detalla un modelo concreto.
- Opciones de despliegue: la model card indica ejecución local mediante `app.py` en el repositorio de código; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La única comparación interna es entre las variantes del propio paquete (`clean/` frente a `adapted/`) y entre el detector clásico y el detector aprendido, con los resultados recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Los pesos son de demostración ("demo weights") según la propia model card; no están pensados como servicio de producción.
- El rendimiento bajo daño cae de forma notable: 76,7 % de exactitud media en `adapted/` frente a 94,5 % en limpio, y 73,8 % de señales nombradas correctamente bajo daño en el pipeline completo (una sola ejecución).
- La generalización a degradaciones no vistas es limitada: al dejar fuera una familia de daño, la neblina de polvo no conserva ninguna mejora y el desenfoque y el ruido solo conservan parte.
- `verifier.pkl` es un fichero pickle: solo debe cargarse si se confía en el repositorio, por el riesgo de ejecución de código arbitrario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validación por terceros.
- No se detallan sesgos conocidos ni riesgos de alucinación (no aplica a un modelo de visión), pero tampoco se documenta la composición del conjunto de daños ni la distribución de clases.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se documentan restricciones adicionales.
- No se especifican requisitos de hardware, latencias ni formatos de exportación (ONNX, TorchScript, etc.), lo que dificulta su integración directa en pipelines de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mjoez26/traffic-signs-under-damage
- Repositorio de código y evaluación: https://github.com/mibienpanjoe/traffic-signs-under-degradation
- Informe técnico (PDF): https://github.com/mibienpanjoe/traffic-signs-under-degradation/blob/main/report/report.pdf

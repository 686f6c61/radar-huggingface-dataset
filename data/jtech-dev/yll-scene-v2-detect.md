# JTech-Dev/yll-scene-v2-detect

## Resumen

YLL Scene v2 es un detector de objetos ligeros basado en la familia YOLO (etiquetado por el autor como "yolo26") distribuido por JTech-Dev. Está pensado para despliegue en Raspberry Pi 4B como parte del proyecto YLL (YOLO–LiDAR–Lightweight AI), un sistema que combina detección visual RGB con medición de distancia mediante LiDAR. El modelo detecta 16 clases de objetos cotidianos y de tráfico en imágenes RGB y devuelve cajas delimitadoras, identificadores de clase y puntuaciones de confianza.

El artefacto publicado en este repositorio no es un checkpoint entrenable, sino una exportación concreta a NCNN en FP32 con resolución de entrada de 320 × 320, derivada del `best.pt` seleccionado en la ejecución de entrenamiento `detect_train50k01`. El modelo parte de un detector base entrenado sobre Open Images V7 durante 100 épocas y se afina durante 20 épocas adicionales sobre un subconjunto de COCO 2017 con anotaciones de cajas para las 16 clases.

Su relevancia es acotada pero concreta: es un ejemplo de flujo completo de extremo a extremo (entrenamiento en Colab con Tesla T4, exportación a NCNN y verificación en Raspberry Pi 4B) para visión en el borde. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se reporta como 0.0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo YOLO (familia Ultralytics, etiquetado "yolo26") |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | FP32 (exportación NCNN publicada); no se documentan otras |
| Idiomas soportados | no disponible (entrada visual; las etiquetas de clase están en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NCNN (`model.ncnn.bin`, `model.ncnn.param`) más `metadata.yaml` y `model_ncnn.py` |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia YOLO gestionado con la librería Ultralytics. No se proporcionan en la información disponible detalles de la arquitectura interna (número de capas, canales, mecanismo de atención o cabeza de detección). La resolución de entrada declarada para el artefacto publicado es de 320 × 320 en FP32 sobre NCNN, y el entrenamiento se realizó con entrada RGB con letterbox a 512 píxeles.

El procedimiento de entrenamiento documentado es en dos fases: primero, un detector base YLL entrenado sobre Open Images V7 durante 100 épocas; segundo, un ajuste fino de 20 épocas sobre un subconjunto de COCO 2017 con anotaciones de cajas restringidas a las 16 clases objetivo. Se usaron 50 000 imágenes de entrenamiento y 2 000 de validación pública. El entorno fue Google Colab con una Tesla T4, Ultralytics 8.4.218, PyTorch 2.14.1+cu130 y semilla 42. El repositorio incluye un `export_manifest.json` con los hashes SHA-256 del checkpoint original y de los archivos convertidos. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Detección de objetos en imágenes RGB con salida de cajas delimitadoras, identificador de clase y confianza.
- 16 clases: `person`, `bicycle`, `car`, `motorcycle`, `bus`, `truck`, `bench`, `backpack`, `bottle`, `chair`, `potted_plant`, `suitcase`, `dining_table`, `traffic_light`, `stop_sign` y `dog`.
- Inferencia en CPU mediante NCNN, orientada a dispositivos de borde como Raspberry Pi 4B.
- Integración con la API de Ultralytics (`YOLO(...).predict(...)`) con parámetros de tamaño de imagen y umbral de confianza.
- No es un modelo de lenguaje: no tiene generación de texto, tool calling, razonamiento multi-paso, agentes ni capacidades multilingües.
- No se documentan capacidades de segmentación, pose, clasificación ni detección con profundidad; la distancia en el sistema YLL se obtiene por separado con LiDAR.

## Casos de uso

- Vigilancia de escena en el borde con Raspberry Pi 4B: el modelo se ejecuta en CPU con NCNN a 320 × 320 y devuelve cajas y clases, lo que permite montar un nodo de detección de bajo consumo sin GPU. Es el escenario para el que fue diseñado y verificado en el dashboard de la Pi el 14 de diciembre de 2026.
- Detección de personas y vehículos en entornos de tráfico controlado: las clases `person`, `car`, `bus`, `truck`, `motorcycle`, `bicycle`, `traffic_light` y `stop_sign` cubren los elementos básicos de una escena viaria, útil para conteo o alertas en intersecciones.
- Fusión con LiDAR en robótica o prototipos de vehículo: el detector aporta la caja 2D en RGB y el sistema YLL obtiene la distancia real mediante observaciones LiDAR y correspondencia entre sensores; el modelo actúa como etapa de percepción visual.
- Prototipado de sistemas de asistencia en interiores: las clases `chair`, `dining_table`, `bottle`, `backpack`, `suitcase`, `potted_plant` y `bench` permiten construir demostraciones de navegación o inventario en espacios cerrados.
- Monitorización de presencia de mascotas: la clase `dog` permite alertas simples en cámaras domésticas de bajo coste.
- Pipeline de investigación reproducible: el repositorio incluye manifiesto de exportación con SHA-256, notebook de ajuste fino y registros de evaluación, lo que sirve como plantilla para reproducir un flujo Colab → NCNN → Raspberry Pi.
- Evaluación comparativa de exportaciones: al estar el modelo en NCNN FP32 a 320 × 320, se puede usar como referencia para medir el impacto de cuantizaciones posteriores o de cambios de resolución en la precisión.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint PyTorch `best.pt` evaluado sobre 2 000 imágenes de validación pública. No se reportan métricas del artefacto NCNN publicado.

| Entrada de evaluación | mAP50 | mAP50–95 |
|---|---:|---:|
| 512 px | 0.4740 | 0.3240 |
| 320 px | 0.3867 | 0.2617 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, latencia o throughput en Raspberry Pi) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto publicado es NCNN en FP32 y está pensado para ejecución en CPU; no se indica el tamaño en memoria del modelo.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en una Tesla T4 de Google Colab.
- Compatibilidad con GPU de consumo: no documentada. El despliegue verificado es en Raspberry Pi 4B.
- Opciones de despliegue: NCNN mediante la API de Ultralytics (`YOLO("detect_best_320_ncnn_model", task="detect")`) con `ultralytics==8.4.218` y el paquete `ncnn`. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles. La verificación en Raspberry Pi 4B se limita a confirmar la salida de cajas en el dashboard; no se publican cifras de rendimiento.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros detectores. Como referencia estructural, el modelo pertenece a la misma familia que los detectores YOLO de Ultralytics, pero no se aportan datos de parámetros, contexto ni rendimiento de esos modelos para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YLL Scene v2 detect | no disponible | no aplica | mAP50 0.4740 (512 px, PyTorch) | AGPL-3.0 | Hugging Face, repo de 0.0 GB |
| Alternativas YOLO de Ultralytics | no disponible | no aplica | no disponible | AGPL-3.0 / comercial | no disponible |
| Otros detectores de borde | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto publicado es una exportación NCNN FP32 a 320 × 320; no se publican métricas de precisión de esa exportación concreta, solo del `best.pt` en PyTorch.
- En una reproducción de escena fija, las cajas pequeñas y los objetivos bajos no se detectaron en ninguno de los 15 fotogramas de muestra; la precisión en campo general y el rendimiento en ejecuciones prolongadas no están verificados.
- El modelo solo procesa imágenes RGB; la distancia no se obtiene del modelo, sino de LiDAR y de la correspondencia entre sensores en el sistema YLL.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el código derivado y puede resultar incompatible con productos propietarios; además, Ultralytics mantiene su propia licencia comercial para usos no cubiertos por AGPL.
- El modelo está entrenado para 16 clases concretas; cualquier objeto fuera de ese conjunto no se detectará correctamente.
- No se documentan sesgos, riesgos de alucinación (no aplica a un detector) ni comportamiento multilingüe, ya que las etiquetas de clase están en inglés y no hay procesamiento de texto.
- El repositorio presenta 0 descargas y 0 likes, y el tamaño reportado es de 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o que el repositorio es muy reciente; conviene verificar la integridad de los archivos frente al manifiesto SHA-256 antes de usarlo en producción.
- No se documenta el número de parámetros ni el consumo de memoria, por lo que no es posible estimar requisitos de despliegue más allá de la verificación puntual en Raspberry Pi 4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JTech-Dev/yll-scene-v2-detect
- Repositorio YLL: https://github.com/Protocol314/YLL
- Repositorio YLL-Python-Code: https://github.com/Protocol314/YLL-Python-Code
- Archivo público en Cloudflare: https://yll-code.jtech-co.workers.dev/
- Registro de entrenamiento y evaluación en Colab: https://github.com/Protocol314/YLL/blob/main/docs/11_COLAB_HANDOFF.md
- Registro de pruebas de campo en Raspberry Pi: https://github.com/Protocol314/YLL/blob/main/docs/23_PI_FIELD_RESULTS.md
- Notebook de ajuste fino: https://github.com/Protocol314/YLL/blob/main/notebooks/YLL_colab_yolo26n_scene_finetune.ipynb
- Licencia de Ultralytics: https://www.ultralytics.com/license

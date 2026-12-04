# kornitsovivan/max5

## Resumen

max5 es un detector de objetos publicado en Hugging Face por el usuario kornitsovivan bajo el identificador `kornitsovivan/max5`. El modelo está orientado a la detección de elementos propios de una estación de servicio: surtidores de combustible (petrol pump), mangueras de combustible (petrol hose), marquesina (roof canopy) y panel de precios (price board). Se distribuye en formato ONNX, lo que facilita su despliegue en entornos de inferencia ligeros sin necesidad de frameworks de deep learning completos.

La información pública disponible es muy escasa: el repositorio tiene un tamaño de 0.0 GB, no registra descargas ni interacciones, y la model card se limita a enumerar las cuatro clases detectadas y los tres ficheros que componen el artefacto (`weights.onnx`, `miner.py` y `chute_config.yml`). No se especifican la arquitectura de red, el número de parámetros, la resolución de entrada ni el conjunto de datos de entrenamiento.

Por su naturaleza de detector de objetos especializado en un dominio muy concreto (estaciones de servicio), resulta relevante únicamente para pipelines de visión por computador que necesiten localizar estos elementos en imágenes, por ejemplo en tareas de inventario, mantenimiento o análisis de precios. No es un modelo de propósito general ni compite con detectores genéricos tipo YOLO o DETR en cobertura de clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuye directamente en ONNX) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`weights.onnx`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura de la red neuronal que compone `weights.onnx`. Por el pipeline declarado (`object-detection`) y el formato de exportación (ONNX), se trata presumiblemente de un detector de una etapa o dos etapas exportado para inferencia portable, pero no hay datos que confirmen si es una familia YOLO, un detector basado en ResNet/Faster R-CNN, un modelo tipo DETR u otra variante. Tampoco se indica el número de parámetros, la resolución de entrada esperada ni el mecanismo de post-procesado (NMS, anchors, etc.).

Respecto al entrenamiento, la model card no documenta el volumen de datos, la composición del dataset, el número de épocas ni si se aplicaron técnicas de aumento de datos o ajuste fino. Las únicas pistas son las cuatro clases objetivo (petrol pump, petrol hose, roof canopy, price board), lo que sugiere un dataset de imágenes de estaciones de servicio anotado específicamente para este caso de uso. El fichero `miner.py` expone una API de inferencia por lotes (`Miner(path).predict_batch(batch_images, offset, n_keypoints)`), lo que indica que el autor incluye su propio wrapper de pre/post-procesado junto a los pesos.

## Capacidades

- Detección de objetos en imágenes para cuatro clases: surtidor de combustible, manguera de combustible, marquesina y panel de precios.
- Inferencia por lotes mediante la API `predict_batch` del módulo `miner.py`.
- Ejecución sobre runtime ONNX, lo que permite despliegue en CPU, GPU o aceleradores compatibles sin dependencia de PyTorch.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la detección visual especializada.

## Casos de uso

- Inventario de estaciones de servicio: el modelo permite localizar surtidores, mangueras, marquesinas y paneles de precios en fotografías aéreas o terrestres, facilitando el recuento automatizado de activos en una red de estaciones.
- Monitorización de precios: la detección del panel de precios (price board) sirve como paso previo a un OCR que extraiga los importes y permita comparar precios entre estaciones de forma automatizada.
- Mantenimiento predictivo de mangueras: al detectar mangueras de combustible en imágenes de inspección, se puede integrar en un pipeline que evalúe su estado visual y priorice revisiones.
- Verificación de cumplimiento de imagen corporativa: la detección de marquesinas y surtidores permite comprobar que la señalética y los elementos de marca están presentes y en la posición esperada.
- Análisis de competencia con imágenes de satélite o street view: el detector puede aplicarse a capturas de terceros para identificar estaciones y sus elementos característicos en estudios de mercado.
- Automatización de anotación: las detecciones pueden usarse como pre-anotaciones en herramientas de etiquetado para acelerar la creación de nuevos datasets del mismo dominio.
- Despliegue en dispositivos de borde: al estar en ONNX, puede ejecutarse en cámaras o gateways industriales con runtime ONNX Runtime, sin GPU dedicada, para inspección en tiempo real en la propia estación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del modelo es de 0.0 GB según el repositorio, lo que sugiere un artefacto muy ligero, pero no se confirma el número de parámetros).
- GPU recomendadas: no disponible; al ser un modelo ONNX de detección, probablemente funciona en GPU consumer (RTX 3060, RTX 4090) y en CPU, pero no hay datos oficiales.
- Compatibilidad con GPU consumer: no confirmada, aunque el formato ONNX y el tamaño del repositorio apuntan a que sí cabría en GPUs de gama media.
- Opciones de despliegue: ONNX Runtime es el runtime natural; también podría cargarse en TensorRT, OpenVINO o mediante el wrapper `miner.py` incluido por el autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar max5 con alternativas concretas, ya que no se conocen sus parámetros, resolución de entrada ni métricas de precisión. Como referencia cualitativa, se podría comparar con detectores genéricos del ecosistema ONNX (por ejemplo, exportaciones de YOLOv8 o YOLOv5), pero la comparación no sería significativa sin datos de rendimiento del modelo. Se indica por tanto: no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| max5 | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: si el modelo se usa como parte de un servicio en red, el código que lo integra podría quedar sujeto a la obligación de liberar el código fuente. Es un caveat crítico para uso comercial en productos propietarios.
- No hay información sobre sesgos del dataset de entrenamiento; al ser un dominio tan específico, el modelo probablemente fallará ante estaciones con diseños atípicos, condiciones de iluminación adversas o ángulos no representados en el conjunto de entrenamiento.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: sin métricas publicadas (mAP, precisión, recall) no es posible calibrar el umbral de confianza ni evaluar su fiabilidad en producción.
- El repositorio no registra descargas ni interacciones y el tamaño es de 0.0 GB, lo que puede indicar que los pesos no están efectivamente subidos o que el artefacto es extremadamente pequeño; conviene verificar la integridad de `weights.onnx` antes de usarlo.
- No se documentan los idiomas ni la resolución de entrada esperada, lo que dificulta la integración sin inspeccionar el código de `miner.py`.
- La ausencia de model card detallada y de benchmarks hace desaconsejable su uso en producción sin una validación propia sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/kornitsovivan/max5
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

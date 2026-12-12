# kroya2006/dirty-room

## Resumen

Dirty-room es un detector de objetos en formato ONNX publicado por el usuario kroya2006 bajo el identificador `kroya2006/dirty-room`. Se trata de un modelo de visión por computador orientado a la detección de suciedad en interiores, con cinco clases definidas: derrames de líquido, cubos de basura, residuos, moho y manchas. El modelo se enmarca en el ecosistema de Bittensor, concretamente como minero del track público de la subred 44 (Score), y está pensado para servirse en la plataforma Chutes.

El repositorio incluye un script `miner.py` que implementa la clase `Miner` que carga la plantilla de chute de Score, utilizando únicamente onnxruntime, OpenCV y NumPy como dependencias. Los pesos se distribuyen como `weights.onnx`, y la configuración de despliegue en `chute_config.yml`. El modelo se evalúa según una métrica compuesta de 0,6·mAP50 + 0,4·tasa de falsos positivos, con un límite de latencia p95 de 100 ms.

La información pública disponible es muy limitada: el repositorio tiene 0 GB de tamaño reportado, sin descargas ni likes, y no se especifican licencia, idiomas ni arquitectura base. Esta ficha refleja exclusivamente los datos verificables en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de detección de objetos; backbone no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`weights.onnx`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del detector: la model card únicamente indica que se sirve como modelo ONNX y que la inferencia se realiza con onnxruntime, OpenCV y NumPy. No se especifica el backbone (por ejemplo, YOLO, Faster R-CNN, DETR u otro), el número de parámetros, la resolución de entrada ni el tamaño del dataset de entrenamiento.

Tampoco se documentan los datos de entrenamiento, la composición del dataset, el número de imágenes por clase ni si se aplicaron técnicas de aumento de datos o ajuste fino. El modelo forma parte de un pipeline de minería de Bittensor (subred 44, Score), donde los mineros compiten por la métrica compuesta 0,6·mAP50 + 0,4·tasa de falsos positivos bajo un límite de latencia p95 de 100 ms, lo que sugiere un diseño orientado a inferencia rápida y baja tasa de falsos positivos, aunque no se detallan las decisiones de arquitectura que lo permiten.

## Capacidades

- Detección de objetos en imágenes de interiores con cinco clases: derrame de líquido (0), cubo de basura (1), residuos (2), moho (3) y mancha (4).
- Salida de detecciones con cajas delimitadoras y puntuaciones de confianza (formato estándar de detección de objetos ONNX).
- Inferencia optimizada para latencia: el modelo se evalúa con un límite de p95 de 100 ms, lo que implica un diseño orientado a tiempo real.
- Despliegue como servicio en Chutes mediante la clase `Miner` y `chute_config.yml`.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento (no aplicables a un detector de objetos).
- No se documentan capacidades de segmentación, visión-lenguaje ni audio.

## Casos de uso

- Inspección automatizada de limpieza en instalaciones: el modelo puede analizar imágenes de habitaciones u oficinas para detectar derrames, residuos o manchas, permitiendo priorizar tareas de limpieza según la clase detectada.
- Monitorización de higiene en entornos sanitarios o alimentarios: la detección de moho y manchas permite alertar sobre condiciones que requieren intervención, con la ventaja de un límite de latencia de 100 ms que facilita el procesamiento en tiempo casi real.
- Gestión de residuos en edificios: la clase "cubo de basura" y "residuos" permite inventariar y localizar contenedores y acumulaciones de basura en imágenes de pasillos o zonas comunes.
- Integración en robots de limpieza o drones de inspección: al ser un modelo ONNX ligero servido con onnxruntime, puede embeberse en pipelines de percepción que requieren inferencia rápida y dependencias mínimas (OpenCV y NumPy).
- Auditoría de calidad en alquiler turístico o inmobiliario: análisis automático de fotografías de habitaciones para verificar condiciones de limpieza antes de la entrega, usando las cinco clases como checklist visual.
- Participación en la subred 44 de Bittensor: el modelo está diseñado como minero del track público de Score, por lo que puede desplegarse directamente en Chutes para competir en la métrica 0,6·mAP50 + 0,4·tasa de falsos positivos.
- Detección de derrames en entornos industriales: la clase "derrame de líquido" permite alertar sobre vertidos en suelos de naves o almacenes a partir de cámaras fijas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe la métrica de evaluación de la competición (0,6·mAP50 + 0,4·tasa de falsos positivos, con p95 de latencia de 100 ms) sin aportar valores numéricos obtenidos por este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo ni el número de parámetros).
- GPU recomendadas: no disponible; al ser un modelo ONNX servido con onnxruntime, puede ejecutarse tanto en CPU como en GPU compatibles con ONNX Runtime.
- Cabe en GPU de consumo: no se puede confirmar sin conocer el tamaño del modelo; el repositorio reporta 0 GB, lo que sugiere un artefacto de tamaño reducido, pero no es un dato fiable.
- Opciones de despliegue: onnxruntime (CPU o GPU), OpenCV y NumPy según `miner.py`; despliegue gestionado en Chutes mediante `chute_config.yml`.
- Latencia y throughput estimados: el objetivo de diseño es p95 ≤ 100 ms, pero no se publican mediciones reales de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de detección de suciedad en interiores con las mismas cinco clases ni con el mismo marco de evaluación (subred 44 de Bittensor). Tampoco se dispone de datos de arquitectura o parámetros que permitan una comparación rigurosa con detectores genéricos como YOLO u otros.

## Limitaciones y advertencias

- Información muy escasa: no se documentan arquitectura, parámetros, dataset ni proceso de entrenamiento, lo que impide evaluar la robustez del modelo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor antes de usarlo en producción.
- Riesgo de alucinación y falsos positivos: la propia métrica de la competición penaliza la tasa de falsos positivos, lo que indica que este es un punto crítico; no se publican valores de precisión o recall por clase.
- Dominio restringido: el modelo está entrenado para cinco clases concretas de suciedad en interiores; su uso fuera de ese dominio no está validado.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje, por lo que no aplica para tareas de generación o razonamiento.
- Dependencia de la plataforma: el despliegue documentado está ligado a Chutes y a la plantilla de la subred 44 de Bittensor; fuera de ese entorno requiere adaptación manual.
- Sin métricas de latencia publicadas: aunque el objetivo es p95 ≤ 100 ms, no hay evidencia empírica del cumplimiento en hardware concreto.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroya2006/dirty-room
- Repositorio de Bittensor: no disponible en la información proporcionada
- Documentación de la subred 44 (Score): no disponible en la información proporcionada
- Documentación de Chutes: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada

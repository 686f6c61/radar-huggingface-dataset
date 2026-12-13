# manako/Detect-petrol-station-1-0-winner

## Resumen

Detect-petrol-station-1-0-winner es un modelo de detección de objetos en formato ONNX publicado por el usuario manako en Hugging Face. No se trata de un modelo de lenguaje, sino de un detector visual especializado en cuatro clases concretas del dominio de las estaciones de servicio: surtidor de gasolina (petrol pump), manguera de combustible (petrol hose), marquesina (roof canopy) y panel de precios (price board). El repositorio ocupa 0,3 GB y el artefacto principal pesa aproximadamente 9,89 MB, lo que sugiere una red de detección compacta optimizada para inferencia en tiempo real.

El modelo se presenta como "winning miner converted into a library element", es decir, un artefacto ganador de un proceso competitivo (miner) dentro de una subred, convertido posteriormente en un elemento de biblioteca reutilizable mediante un puente (bridge) identificado por un SHA concreto. La model card referencia un repositorio de origen (`Sasori-Sama/stop`) y una revisión concreta, lo que indica que el modelo se publica como instantánea reproducible de ese origen. La puntuación declarada en el manifiesto es un mAP50 de 0,9324 sobre un benchmark sintético fijo ejecutado el 12 de diciembre de 2026.

Su relevancia es acotada pero clara: cubre una tarea de visión por computador muy específica (inventario y localización de elementos de una gasolinera) con un formato de despliegue ligero (ONNX Runtime) y un tamaño que permite ejecución en CPU o GPU de gama baja. No hay información sobre arquitectura interna, datos de entrenamiento ni licencia, por lo que su adopción en producción exige verificación adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos; runtime ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como artefacto ONNX de ~9,89 MB) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | ONNX (runtime: onnxruntime) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del detector. Los metadatos indican únicamente el tipo de elemento (`element_type:detect`), el runtime (`model:onnxruntime`) y el rol dentro del proceso de selección (`subnet:winner`). El tamaño del artefacto (9,89 MB) es compatible con detectores ligeros de una etapa, pero no se confirma la familia concreta (YOLO, SSD, RT-DETR u otra), ni el backbone, ni la resolución de entrada.

Tampoco se documentan los datos de entrenamiento: no consta el número de imágenes, la composición del dataset, el origen de las anotaciones ni si hubo aumento de datos o ajuste fino posterior. La única métrica declarada es el resultado de un benchmark sintético fijo (`synthetic_fixed`) con mAP50 de 0,9324 y un valor E de 0,0943, ejecutado el 12 de diciembre de 2026. No se describe el procedimiento de evaluación ni el conjunto de validación, por lo que la cifra debe interpretarse como referencia interna del proceso de selección y no como validación independiente.

## Capacidades

- Detección de objetos en imágenes con cuatro clases: surtidor de gasolina, manguera de combustible, marquesina y panel de precios.
- Salida de cajas delimitadoras con puntuación de confianza por clase (formato estándar de detección, inferido del tipo de elemento).
- Ejecución mediante ONNX Runtime, lo que permite despliegue en entornos con Python, C++, C# o JavaScript sin dependencias de frameworks de entrenamiento.
- Inferencia ligera apta para CPU y GPU de gama baja gracias al tamaño reducido del artefacto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think; no procesa texto.

## Casos de uso

- Inventario automatizado de estaciones de servicio: procesar imágenes de satélite o street view para contar surtidores, mangueras, marquesinas y paneles de precios, y construir un censo geoespacial de instalaciones.
- Verificación de cumplimiento de imagen de marca: comprobar en fotografías de campo que la marquesina y el panel de precios están presentes y correctamente instalados tras una reforma.
- Mantenimiento predictivo visual: detectar mangueras y surtidores en imágenes tomadas por operarios para señalizar elementos que requieren inspección, integrando el detector en una app móvil con ONNX Runtime.
- Automatización de auditorías de seguros: localizar y recortar los elementos relevantes de una gasolinera en siniestros para facilitar la revisión documental por parte de un ajustador.
- Análisis de competencia y expansión: procesar lotes de imágenes de ubicaciones candidatas y extraer la presencia de marquesinas y paneles de precios como señal de actividad comercial.
- Preprocesado para pipelines de visión mayores: usar el detector como etapa de recorte (ROI) antes de un OCR que lea los precios del panel o de un clasificador de estado de la instalación.
- Monitorización de obra y reforma: comparar detecciones entre imágenes fechadas para verificar la instalación progresiva de marquesina y surtidores.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| mAP50 | 0,9324 | Benchmark sintético fijo (`synthetic_fixed`), 2026-12-12 |
| E | 0,0943 | Métrica declarada en el manifiesto, sin definición disponible |
| Tamano del artefacto | 9,89 MB | Peso del modelo publicado |

No se han publicado resultados de benchmarks en la informacion disponible más allá de la métrica interna del manifiesto. No hay comparación con otros detectores ni evaluación sobre conjuntos públicos (COCO, Open Images u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la mayoría de configuraciones, dado el tamaño del artefacto (9,89 MB) y la ausencia de pesos en precisión completa documentados.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime (T4, L4, A10, RTX 3060 en adelante); el modelo también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript), integración en servidores de inferencia compatibles con ONNX, o exportación a TensorRT para aceleración en NVIDIA.
- Latencia y throughput: no disponibles. El tamaño reducido sugiere latencias de milisegundos por imagen en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Detect-petrol-station-1-0-winner | Detector ONNX (4 clases) | no disponible | no aplica | 0,9324 (sintetico) | no disponible | Hugging Face |
| YOLOv8n | Detector ONNX/PyTorch (80 clases COCO) | ~3,2 M | no aplica | ~37,3 mAP50-95 (COCO) | AGPL-3.0 | Ultralytics |
| YOLOv5n | Detector PyTorch/ONNX (80 clases COCO) | ~1,9 M | no aplica | ~28,0 mAP50-95 (COCO) | GPL-3.0 | Ultralytics |
| RT-DETR-l | Detector transformer (80 clases COCO) | ~32 M | no aplica | ~53,0 mAP50-95 (COCO) | Apache-2.0 | PaddleDetection |

La comparación es aproximada: los detectores genéricos cubren 80 clases de COCO y no incluyen las cuatro clases específicas de gasolinera, por lo que no son intercambiables sin reentrenamiento. La ventaja del modelo de manako es la especialización y el tamaño mínimo; su desventaja es la ausencia de licencia declarada y de documentación sobre el entrenamiento.

## Limitaciones y advertencias

- No se declara licencia: no hay autorización explícita para uso comercial, redistribución ni modificación. Es imprescindible contactar con el autor antes de integrarlo en producción.
- El benchmark es sintético y fijo, generado por el propio pipeline de publicación; no equivale a una validación sobre datos reales.
- No se documentan sesgos, dominio de entrenamiento, condiciones de iluminación, ángulos de cámara ni diversidad geográfica; el rendimiento fuera del dominio de entrenamiento es desconocido.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, marquesinas parciales o paneles de precios de otros comercios.
- Solo cubre cuatro clases; cualquier otro elemento de la gasolinera requiere un detector adicional.
- No procesa texto ni lenguaje: no puede leer los precios del panel, solo localizarlo.
- El origen es un proceso de minería en subred, con posible sobreajuste a las condiciones del benchmark de selección.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.
- La fecha de creación (2026-04-27) y la de actualización (2026-12-12) son posteriores a la fecha habitual de referencia; verificar la integridad del artefacto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manako/Detect-petrol-station-1-0-winner
- Repositorio de origen del ganador: https://huggingface.co/Sasori-Sama/stop (referenciado en la model card, revisión 111ddaa2c729273a45b6acfc3ce454e6e8326358)
- Manifiesto del elemento: manak0/Detect-petrol-station-1-0 (referenciado en la model card)
- Puente de publicación: SHA 5cad999e904319e33944e83e7bc28ea6c1e7b14d (referenciado en la model card)

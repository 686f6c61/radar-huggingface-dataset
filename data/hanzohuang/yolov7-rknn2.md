# HanzoHuang/YOLOv7-RKNN2

## Resumen

YOLOv7-RKNN2 es un repositorio de artefactos de inferencia del detector de objetos YOLOv7 convertidos al formato RKNN para su ejecución sobre NPU de Rockchip, concretamente en las plataformas RK3576 y RK3588. Lo publica el usuario HanzoHuang dentro de una colección más amplia de exportaciones RKNN de modelos Ultralytics y del Rockchip Model Zoo, y no introduce un modelo nuevo: su valor está en distribuir pesos ya compilados y listos para desplegar en placas con NPU Rockchip, evitando al desarrollador el paso de conversión desde ONNX.

El repositorio está organizado por versión de toolkit, tarea, variante, chip y precisión, con compilaciones generadas mediante RKNN Toolkit2 2.5.0 y 2.3.2. Cada artefacto incluye una "conversion receipt" que identifica el grafo ONNX de origen y el compilador empleado, lo que facilita la trazabilidad y la reproducción del build.

Es relevante para quienes despliegan visión por computador en hardware de borde de bajo consumo: la NPU de RK3588 ofrece aceleración de detección de objetos con un consumo muy inferior al de una GPU, y disponer de artefactos RKNN ya validados sobre placa reduce el riesgo de integración. El repositorio ocupa 0,6 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv7 (detector de objetos, red convolucional de una etapa) compilado a RKNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (la ruta incluye un nivel de precisión por artefacto, pero no se detalla) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other, "upstream-terms-by-artifact" (términos heredados de cada artefacto de origen; ver LICENSES.md) |
| Formato de pesos | RKNN (compilado para NPU Rockchip); el origen es ONNX |
| Plataformas objetivo | Rockchip RK3576 y RK3588 |
| Versiones de toolkit | RKNN Toolkit2 2.5.0 y 2.3.2 |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

YOLOv7 es un detector de objetos de una sola etapa basado en una red convolucional con módulos de agregación de características tipo E-ELAN y cabeceras de detección multi-escala. Este repositorio no entrena el modelo: parte de builds de YOLOv7 del Rockchip Model Zoo y los convierte a RKNN mediante RKNN Toolkit2, generando artefactos específicos por chip y precisión.

No se proporciona en la información disponible el número de parámetros, los datos de entrenamiento, el número de tokens ni si hubo ajuste posterior. La innovación técnica del repositorio es de despliegue: la organización jerárquica por versión de toolkit, tarea, variante, chip y precisión, junto con recibos de conversión que documentan el grafo ONNX de origen y el compilador utilizado. Las builds de la versión 2.3.2 se validaron sobre su placa objetivo.

## Capacidades

- Detección de objetos en imágenes mediante YOLOv7, con salidas de cajas delimitadoras y clases.
- Inferencia acelerada en NPU Rockchip RK3576 y RK3588.
- Artefactos separados por chip y por nivel de precisión, lo que permite elegir el equilibrio entre velocidad y exactitud.
- Trazabilidad de build mediante recibos de conversión que identifican el ONNX de origen y el compilador.
- Compatibilidad con dos versiones de RKNN Toolkit2 (2.5.0 y 2.3.2) para adaptarse a distintos entornos de placa.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Vigilancia perimetral en dispositivos de borde: desplegar el artefacto RKNN en una placa RK3588 para detectar intrusiones en tiempo real sin enviar vídeo a la nube, aprovechando la NPU de bajo consumo.
- Inspección industrial en línea de producción: integrar la detección en una cámara conectada a un RK3576 para identificar defectos o piezas fuera de posición en la cadena.
- Análisis de tráfico en cámaras urbanas: contar vehículos y peatones localmente en farolas o armarios de comunicaciones con RK3588, reduciendo el ancho de banda necesario.
- Robótica y drones: incorporar el detector en un vehículo autónomo ligero para evitar obstáculos, donde el consumo y el peso de la NPU son críticos.
- Retail y análisis de afluencia: detectar personas y carros en cámaras de tienda con procesamiento local para cumplir con la normativa de protección de datos.
- Automatización agrícola: detección de frutos o plagas en equipos de campo alimentados por batería, usando la versión de toolkit validada sobre la placa concreta.
- Prototipado rápido en placas Rockchip: usar los recibos de conversión para reproducir el build y adaptar la variante o la precisión a un caso concreto sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en Rockchip RK3576 y RK3588; no está pensado para GPU ni CPU de propósito general.
- VRAM: no aplica; el modelo se ejecuta sobre la NPU y la memoria del sistema de la placa.
- GPU recomendadas: no aplica. Para el flujo de conversión se requiere un entorno con RKNN Toolkit2 (2.5.0 o 2.3.2), habitualmente sobre Linux x86.
- Cabe en hardware de consumo: sí, en el sentido de que las placas RK3588 y RK3576 son plataformas de bajo coste y bajo consumo, no GPUs de escritorio.
- Opciones de despliegue: RKNN Runtime sobre la placa objetivo; el flujo de conversión parte de ONNX y se realiza con RKNN Toolkit2.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la variante, el chip y la precisión elegidos.

## Comparativa con modelos similares

| Modelo | Formato | Plataforma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv7-RKNN2 (este repo) | RKNN | RK3576, RK3588 | Detección de objetos | other, términos por artefacto | Hugging Face, 0 descargas |
| Exportaciones Ultralytics RKNN (colección del mismo autor) | RKNN | Rockchip | Detección y otras tareas | según modelo Ultralytics | Colección en Hugging Face |
| YOLOv7 original | PyTorch / ONNX | GPU / CPU | Detección de objetos | GPL-3.0 (según el proyecto original) | Repositorio oficial de YOLOv7 |

La comparación con alternativas de la misma categoría en formato RKNN se limita a la colección del propio autor, ya que no se dispone de datos de rendimiento de otros artefactos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- No se han publicado métricas de precisión (mAP) ni de latencia para estos artefactos en la información disponible.
- La licencia es "other" con términos heredados por artefacto; es imprescindible revisar LICENSES.md antes de cualquier uso comercial, ya que las condiciones pueden variar entre builds y depender del modelo de origen.
- Los artefactos están atados a versiones concretas de RKNN Toolkit2 y a chips específicos; un artefacto para RK3588 no es portable a RK3576 ni a otras NPU.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de validación por parte de la comunidad.
- Las builds de la versión 2.3.2 solo se validaron sobre su placa objetivo según la model card; otras combinaciones de placa y toolkit pueden requerir reconversión.
- Riesgo de sesgos y alucinaciones: no aplica en el sentido de lenguaje, pero el detector hereda los sesgos y limitaciones del dataset de entrenamiento original de YOLOv7, no documentados aquí.
- No se especifican los idiomas ni la composición del dataset de entrenamiento original en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/YOLOv7-RKNN2
- Avisos de licencia y procedencia: https://huggingface.co/HanzoHuang/YOLOv7-RKNN2/blob/main/LICENSES.md
- Builds con Toolkit 2.5.0: https://huggingface.co/HanzoHuang/YOLOv7-RKNN2/tree/main/models/v2.5.0
- Builds con Toolkit 2.3.2: https://huggingface.co/HanzoHuang/YOLOv7-RKNN2/tree/main/models/v2.3.2
- Colección de exportaciones RKNN de Ultralytics: https://huggingface.co/collections/HanzoHuang/ultralytics-rknn-exports-6af1d088ba04ccf2dcbf81c2

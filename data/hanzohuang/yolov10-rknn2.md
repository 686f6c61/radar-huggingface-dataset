# HanzoHuang/YOLOv10-RKNN2

## Resumen

YOLOv10-RKNN2 es un repositorio de modelos YOLOv10 exportados al formato RKNN2 para su ejecución sobre NPUs de Rockchip, concretamente en los SoCs RK3576 y RK3588. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos oficiales de YOLOv10 (Ultralytics) a un formato propietario optimizado para inferencia en hardware embebido de bajo consumo. El autor, HanzoHuang, publica estos artefactos junto con manifiestos de checksums y trazabilidad del proceso de conversión.

La relevancia de este repositorio radica en que facilita el despliegue de detección de objetos en placas Rockchip sin necesidad de repetir el pipeline de conversión con RKNN Toolkit2. Los modelos están compilados con la versión 2.3.2 del toolkit y organizados por versión de toolkit, tarea, variante, chip y precisión, lo que permite seleccionar el artefacto adecuado según el hardware objetivo.

El repositorio ocupa aproximadamente 1 GB e incluye únicamente la tarea de detección. No se publican métricas de rendimiento propias ni información sobre el proceso de entrenamiento, ya que el modelo subyacente es YOLOv10, cuyos detalles arquitectónicos y de entrenamiento pertenecen al proyecto original de Ultralytics y al paper de YOLOv10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de objetos de una etapa, CNN) exportado a RKNN2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | precisión variable por directorio; el manifiesto organiza por `<precision>` (valores concretos no disponibles) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | RKNN (`model.rknn`), con ONNX de origen en `source/onnx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv10, un detector de objetos de una sola etapa basado en CNN que introduce la predicción consistente dual (NMS-free) para eliminar la necesidad de supresión no máxima en post-proceso. El repositorio no entrena ningún modelo: toma grafos ONNX proporcionados por el Rockchip Model Zoo y los convierte a RKNN2 mediante RKNN Toolkit2 2.3.2, ejecutado en un dispositivo Seeed-Dev. Los grafos ONNX declaran la versión del exportador de Ultralytics y la licencia AGPL-3.0.

El proceso de conversión queda documentado en `manifest.json`, que registra checksums de entrada (ONNX) y salida (RKNN), y en `source/weights.json`, que recoge la procedencia de los checkpoints. No se dispone de información sobre el número de tokens, composición del dataset ni técnicas de alineación, ya que estos datos corresponden al modelo original y no se reproducen en la model card.

## Capacidades

- Detección de objetos en imágenes: única tarea soportada según la model card.
- Ejecución sobre NPU de Rockchip RK3576 y RK3588 mediante el runtime RKNN2.
- Inferencia sin NMS en post-proceso, gracias al diseño NMS-free de YOLOv10.
- Selección de artefacto por chip y precisión, con checksums verificables para integridad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión-lenguaje ni modos de pensamiento; es exclusivamente un detector visual.

## Casos de uso

- Vigilancia perimetral en dispositivos embebidos: el modelo se ejecuta en la NPU del RK3588 para detectar intrusiones en tiempo real sin depender de la nube, aprovechando el bajo consumo del SoC.
- Control de calidad industrial en línea de producción: integración en cámaras con RK3576 para inspeccionar piezas y detectar defectos visuales a pie de línea.
- Análisis de tráfico en cámaras IP: detección de vehículos y peatones en el propio dispositivo, reduciendo el ancho de banda necesario al enviar solo metadatos.
- Robótica móvil: percepción visual a bordo para evitar obstáculos, usando la NPU del RK3588 para liberar la CPU.
- Sistemas de conteo de personas en comercios: despliegue en placas de bajo coste con RKNN2 para estimar aforo sin infraestructura de servidores.
- Drones y dispositivos de vuelo: detección de objetos con latencia baja y consumo reducido, adecuada para plataformas con presupuesto energético limitado.
- Prototipado rápido en el ecosistema Rockchip: uso del manifiesto y los checksums para validar pipelines de conversión y comparar precisiones en distintas variantes de YOLOv10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3576 y RK3588 (no se soportan otras plataformas según la model card).
- VRAM estimada: no disponible; la inferencia se realiza en NPU con memoria compartida del SoC, no en GPU dedicada.
- GPU recomendadas: no aplica; el formato RKNN2 no se ejecuta en GPU de escritorio.
- Compatibilidad con GPU de consumo: no; requiere el runtime RKNN2 y el hardware Rockchip correspondiente.
- Opciones de despliegue: runtime RKNN2 sobre RK3576/RK3588; el ONNX de origen puede ejecutarse con otros runtimes, pero no forma parte del artefacto publicado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv10-RKNN2 (este) | RKNN2 | RK3576, RK3588 | Detección | AGPL-3.0 | Hugging Face |
| YOLOv10-RKNN2-Ultralytics | RKNN2 | Rockchip (según model card) | Detección | AGPL-3.0 | Hugging Face |
| YOLOv10 original (Ultralytics) | PyTorch, ONNX | GPU/CPU genérica | Detección | AGPL-3.0 | GitHub, Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre la tarea de detección; no incluye segmentación, pose ni clasificación.
- Compatibilidad restringida a RK3576 y RK3588; no funciona en otras NPU ni en GPU convencionales.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso comercial en servicios en red puede requerir liberar el código fuente derivado.
- No se publican métricas de precisión (mAP) ni latencias para las variantes cuantizadas, por lo que el rendimiento real debe validarse en el hardware objetivo.
- Riesgo de degradación por cuantización: al no especificarse los niveles de precisión exactos en la model card, conviene verificar el manifiesto antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- No se ofrece soporte ni garantías por parte del autor; la trazabilidad depende de los checksums del manifiesto.
- Al ser una conversión de pesos de terceros, los sesgos y limitaciones del detector YOLOv10 original se heredan sin cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HanzoHuang/YOLOv10-RKNN2
- Variante Ultralytics: https://huggingface.co/HanzoHuang/YOLOv10-RKNN2-Ultralytics
- Manifiesto de modelos: https://huggingface.co/HanzoHuang/YOLOv10-RKNN2/blob/main/manifest.json
- Grafos ONNX de origen: https://huggingface.co/HanzoHuang/YOLOv10-RKNN2/tree/main/source/onnx
- Procedencia de checkpoints: https://huggingface.co/HanzoHuang/YOLOv10-RKNN2/blob/main/source/weights.json
- Licencia: https://huggingface.co/HanzoHuang/YOLOv10-RKNN2/blob/main/LICENSE

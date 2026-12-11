# HanzoHuang/YOLO11-RKNN2

## Resumen

YOLO11-RKNN2 es una colección de exportaciones en formato RKNN2 del detector YOLO11 de Ultralytics, compiladas específicamente para los SoC Rockchip RK3576 y RK3588 mediante RKNN Toolkit2 2.3.2. El autor, HanzoHuang, publica los binarios ya convertidos junto con los grafos ONNX intermedios, los scripts de conversión y los metadatos de procedencia, de modo que un desarrollador de sistemas embebidos pueda desplegar detección de objetos en hardware Rockchip sin tener que reproducir el pipeline de conversión.

El repositorio no contiene pesos en formato PyTorch ni un modelo entrenado desde cero: es un artefacto de despliegue que traduce los checkpoints oficiales de YOLO11 (variantes n, s y m para detección, con cabecera RKOPT de Rockchip) a un formato ejecutable en la NPU integrada de los chips mencionados. Cubre cinco tareas: detección, clasificación, cajas orientadas (OBB), pose y segmentación de instancias, y ofrece precisión FP16 e INT8 para ambas plataformas.

Su relevancia es práctica: el ecosistema RKNN2 tiene requisitos de versión de toolkit y de cabecera de detección que no siempre coinciden con los exports estándar de Ultralytics, y disponer de binarios verificados con checksums y manifiesto reduce el trabajo de integración en dispositivos de borde con recursos limitados. El tamaño del repositorio (1,6 GB) refleja la acumulación de múltiples variantes por tarea, chip y precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11 (CNN de detección de una etapa) exportada a RKNN2; cabecera RKOPT en las variantes de detección |
| Parámetros totales | no disponible (depende de la variante: n, s o m; no se publican recuentos) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no generativo) |
| Tipos de cuantización | FP16 e INT8 |
| Idiomas soportados | no disponible (no aplica; tareas de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | RKNN2 (`model.rknn`) con `metadata.yaml`; grafos ONNX de origen en `source/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11, una red convolucional de detección de una sola etapa de Ultralytics que emplea un backbone con bloques C3k2 y un cuello de agregación de características multi-escala, con cabeceras específicas por tarea (detección, segmentación, pose, OBB, clasificación). En este repositorio no se reentrena el modelo: se parte de los checkpoints oficiales y se aplica el pipeline de conversión de Rockchip, que en las variantes de detección sustituye la cabecera por el detector RKOPT y compila el grafo con el conversor del Model Zoo.

Los detalles de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF o DPO) no son aplicables ni están documentados en la información disponible: el autor solo publica URLs de checkpoints, commits del exportador, scripts y grafos ONNX en el directorio `source`, junto con `weights.json` para la trazabilidad de los pesos originales. La innovación técnica relevante no está en la arquitectura sino en la cadena de conversión: exportación guiada por Rockchip, cuantización INT8 calibrada y compilación con RKNN Toolkit2 2.3.2 para dos generaciones de NPU distintas.

## Capacidades

- Detección de objetos en imágenes, con variantes n, s y m en FP16 e INT8 para RK3576 y RK3588.
- Clasificación de imágenes.
- Detección con cajas orientadas (OBB), útil para objetos rotados en imágenes aéreas o de satélite.
- Estimación de pose (puntos clave sobre personas u objetos).
- Segmentación de instancias.
- Ejecución en NPU integrada de Rockchip mediante el runtime RKNN2, sin necesidad de GPU dedicada.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente perceptivo.
- Capacidades multilingües: no aplica.

## Casos de uso

- Visión artificial en dispositivos de borde: desplegar detección de objetos en una placa con RK3588 dentro de una cámara IP o un dron, usando la variante INT8 para maximizar la eficiencia energética de la NPU.
- Inspección industrial en línea de producción: la variante de segmentación de instancias permite separar piezas solapadas en la cinta transportadora y clasificar defectos con latencia de milisegundos en hardware embebido.
- Análisis de imágenes aéreas: la tarea OBB detecta vehículos, barcos o edificios con orientación arbitraria en ortomosaicos, un caso donde las cajas alineadas a los ejes pierden precisión.
- Control de aforo y seguridad: la variante de pose estima esqueletos para analizar posturas o caídas en entornos de vigilancia, ejecutándose localmente sin enviar vídeo a la nube.
- Robótica móvil y AGV: la detección en tiempo real sobre RK3576 permite a un robot identificar obstáculos y personas con un consumo reducido, integrándose en el bucle de navegación.
- Prototipado rápido en placas Rockchip: al incluir los ONNX de origen y los scripts, el equipo puede validar el modelo en placa antes de decidir si necesita una variante mayor (s o m) o un reentrenamiento propio.
- Clasificación de imágenes en kioscos o electrodomésticos inteligentes: la tarea de clasificación en FP16 ofrece un equilibrio entre precisión y uso de memoria para dispositivos con NPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de mAP, latencia ni throughput para ninguna de las variantes.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3576 y RK3588 con NPU integrada; el modelo no está pensado para GPU de escritorio ni para CPU convencional.
- VRAM: no aplica; el consumo es de memoria del sistema compartida con la NPU. No se publican cifras de memoria por variante.
- GPU recomendadas: no aplica. Para ejecutar los ONNX de origen fuera de Rockchip haría falta una GPU convencional, pero el repositorio no documenta ese flujo.
- ¿Cabe en GPU de consumo? No es el caso de uso; el artefacto desplegable es el binario RKNN2.
- Opciones de despliegue: runtime RKNN2 de Rockchip (librería `librknnrt`), con los ejemplos del Model Zoo de Rockchip; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11-RKNN2 (este) | RKNN2 | RK3576, RK3588 | Detección, clasificación, OBB, pose, segmentación | AGPL-3.0 | Hugging Face |
| YOLO11-RKNN2-Ultralytics | RKNN2 | Rockchip | Exportaciones estándar de Ultralytics | AGPL-3.0 | Hugging Face (mismo autor) |
| YOLO11 oficial (Ultralytics) | PyTorch, ONNX, TensorRT | GPU/CPU genéricas | Las mismas cinco tareas | AGPL-3.0 | GitHub y Hugging Face |
| YOLOv8 RKNN (exportaciones de la comunidad) | RKNN2 | Rockchip | Detección principalmente | AGPL-3.0 | Repositorios de la comunidad |

La diferencia principal frente a las exportaciones estándar de Ultralytics es la cabecera RKOPT y la compilación con RKNN Toolkit2 2.3.2, que el autor separa deliberadamente en un repositorio distinto. Frente a YOLOv8, YOLO11 incorpora bloques C3k2 y una cabecera más ligera, pero no se dispone de métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- No se publican métricas de precisión (mAP, exactitud) ni de latencia; no es posible evaluar la pérdida por cuantización INT8 sin medirla en placa.
- Dependencia estricta de la versión de RKNN Toolkit2 (2.3.2) y del runtime de Rockchip; una versión distinta puede requerir recompilación.
- Solo cubre dos chips concretos (RK3576 y RK3588); no es portable a otras NPU sin reconversión.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en un producto distribuido o en un servicio de red puede obligar a liberar el código que lo integra. Conviene revisarlo con asesoría legal antes de producción.
- Riesgo de sesgo y alucinación inherente a los checkpoints originales de YOLO11: el modelo hereda los sesgos de su dataset de entrenamiento (COCO u otros), con posible peor rendimiento en dominios no representados.
- No hay información sobre el proceso de calibración INT8 ni sobre el conjunto de calibración usado, lo que dificulta anticipar la degradación en clases poco frecuentes.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- No se documentan limitaciones de idioma porque no aplican, pero tampoco se documenta el rendimiento en condiciones de poca luz, oclusión o imágenes de alta resolución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/YOLO11-RKNN2
- Variante con exportaciones estándar de Ultralytics: https://huggingface.co/HanzoHuang/YOLO11-RKNN2-Ultralytics
- Manifiesto de modelos y checksums: https://huggingface.co/HanzoHuang/YOLO11-RKNN2/blob/main/manifest.json
- Directorio de origen (scripts, ONNX, procedencia): https://huggingface.co/HanzoHuang/YOLO11-RKNN2/tree/main/source
- Detalles de checkpoints: https://huggingface.co/HanzoHuang/YOLO11-RKNN2/blob/main/source/weights.json
- Licencia: https://huggingface.co/HanzoHuang/YOLO11-RKNN2/blob/main/LICENSE
- YOLO11 de Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
- RKNN Toolkit2 y Model Zoo de Rockchip: https://github.com/airockchip/rknn-toolkit2

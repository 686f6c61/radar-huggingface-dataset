# HanzoHuang/YOLO26-RKNN2

## Resumen

YOLO26-RKNN2 es una colección de exportaciones en formato RKNN del modelo YOLO26, compiladas específicamente para los SoC Rockchip RK3576 y RK3588 mediante RKNN Toolkit2 2.3.2. Lo publica el usuario HanzoHuang en Hugging Face y su propósito no es entrenar un modelo nuevo, sino ofrecer artefactos listos para ejecutar inferencia acelerada por NPU en placas basadas en esos dos chips, evitando al desarrollador el proceso de conversión desde ONNX.

El repositorio cubre siete tareas de visión por computador: detección de objetos, clasificación, estimación de profundidad, cajas orientadas (OBB), pose, segmentación de instancias y segmentación semántica. Los artefactos se organizan por versión de toolkit, tarea, variante, chip objetivo y precisión, de modo que cada combinación tiene su propio directorio con el fichero `model.rknn` y un `metadata.yaml` asociado.

La relevancia actual es práctica: RK3576 y RK3588 son plataformas habituales en dispositivos de borde (edge computing) y robótica de bajo consumo, y disponer de pesos ya convertidos y verificados con sumas de comprobación ahorra tiempo y evita errores de conversión. Conviene subrayar que no se trata de un modelo de lenguaje ni de un transformer: no hay parámetros en el sentido habitual, ni contexto, ni capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales de la familia YOLO26 (Ultralytics), exportadas a RKNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (la precisión se codifica por directorio; el autor no detalla los modos en la información disponible) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | RKNN (`model.rknn`), con ONNX de origen en `source/onnx`; metadatos en `metadata.yaml` y `manifest.json` |

## Arquitectura y entrenamiento

La ficha describe artefactos de despliegue, no un entrenamiento propio. Los modelos originales pertenecen a la familia YOLO26 de Ultralytics y fueron entrenados por dicho proyecto; este repositorio solo contiene el resultado de la conversión a RKNN. La conversión de los modelos de detección se realizó en un dispositivo Seeed-Dev con RKNN Toolkit2 2.3.2, partiendo de entradas ONNX suministradas por el Rockchip Model Zoo.

Los grafos ONNX de origen están en el directorio `source/onnx` y declaran sus versiones de exportador de Ultralytics y la licencia AGPL-3.0. El `manifest.json` registra las sumas de comprobación tanto de los ONNX de entrada como de los RKNN de salida, lo que permite verificar la integridad y la trazabilidad de cada artefacto. Los checkpoints originales, los scripts de conversión y la procedencia se recogen en `source`, con detalles adicionales en `source/weights.json`. No se documentan en la información disponible datos sobre el conjunto de entrenamiento, número de tokens (no aplica), ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Detección de objetos: localización y clasificación de instancias en imágenes.
- Clasificación de imágenes: asignación de una clase a la imagen completa.
- Estimación de profundidad: predicción de mapas de profundidad por píxel.
- Cajas orientadas (oriented bounding boxes): detección con rotación, útil para objetos inclinados o vistas aéreas.
- Estimación de pose: localización de puntos clave sobre personas u objetos.
- Segmentación de instancias: máscaras por objeto individual.
- Segmentación semántica: máscaras por clase a nivel de píxel.
- Ejecución acelerada por NPU en RK3576 y RK3588 mediante RKNN Toolkit2.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Vigilancia y conteo de personas en dispositivos de borde: usando la variante de detección para RK3588, el modelo corre sobre la NPU de la placa sin necesidad de GPU dedicada, lo que permite desplegar cámaras inteligentes con consumo reducido.
- Control de calidad industrial: la variante de segmentación de instancias permite aislar piezas defectuosas en una línea de producción; al ejecutarse en RK3576 se puede integrar en el propio puesto de inspección.
- Robótica móvil y navegación: la estimación de profundidad y la detección de obstáculos sobre RK3588 aportan percepción en tiempo real a robots de servicio o AGV con presupuesto térmico y energético limitado.
- Análisis de imágenes aéreas o satelitales: las cajas orientadas (OBB) permiten detectar vehículos, barcos o edificios con rotación arbitraria en tomas cenitales procesadas a borde.
- Análisis deportivo y biomecánica: la variante de pose extrae puntos clave de personas para evaluar posturas o movimientos, ejecutándose localmente sin enviar vídeo a la nube.
- Segmentación de escenas para realidad aumentada o vehículos: la segmentación semántica por clase facilita separar cielo, carretera o vegetación en tiempo real sobre hardware Rockchip.
- Clasificación rápida en dispositivos de bajo coste: la variante de clasificación sirve para filtrar o etiquetar imágenes en puertas de acceso o sistemas de archivo fotográfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3576 y RK3588 con NPU integrada; no se contempla ejecución en GPU convencional.
- VRAM estimada: no aplica; el modelo consume memoria del sistema y de la NPU del SoC, no VRAM de GPU.
- GPU recomendadas: no aplica. El despliegue está pensado para la NPU del RK3576/RK3588.
- Compatibilidad con GPU de consumo: no; el formato RKNN es específico de Rockchip y no se ejecuta en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: runtime RKNN de Rockchip con RKNN Toolkit2 2.3.2; los ONNX de origen en `source/onnx` podrían ejecutarse con otros runtimes, pero no es el propósito del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26-RKNN2 (este) | RKNN | RK3576, RK3588 | Detección, clasificación, profundidad, OBB, pose, segmentación de instancias y semántica | AGPL-3.0 | Hugging Face |
| YOLO26-RKNN2-Ultralytics | RKNN | RK3576, RK3588 | Exportaciones RKNN de Ultralytics (detalle no disponible) | AGPL-3.0 (según model card) | Hugging Face |
| YOLO26 (Ultralytics, original) | PyTorch / ONNX | GPU y CPU genéricas | Detección y tareas asociadas de la familia | AGPL-3.0 | Repositorio de Ultralytics |
| Rockchip Model Zoo (ONNX de origen) | ONNX | Conversión a RKNN | Modelos base usados para la conversión | Según cada modelo | Rockchip |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Dependencia estricta del hardware: los ficheros RKNN solo funcionan en las NPU de RK3576 y RK3588 con la versión de toolkit adecuada; no son portables a otras plataformas sin reconversión.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere evaluar con cuidado la distribución del código fuente derivado.
- Trazabilidad limitada: el autor no publica métricas de precisión ni comparativas frente a los ONNX originales, por lo que la pérdida por cuantización no está cuantificada.
- Riesgo de alucinación: no aplica en el sentido de los modelos generativos, pero sí existen falsos positivos y negativos propios de la detección visual.
- Sesgos: no documentados; al heredar los datos de entrenamiento de Ultralytics, arrastra los sesgos de ese conjunto, no descritos en esta ficha.
- Idiomas: no aplica; el modelo no procesa texto.
- Verificación recomendada: comprobar las sumas de comprobación del `manifest.json` antes de desplegar, y validar `metadata.yaml` junto con `model.rknn` del mismo directorio.

## Enlaces

- Hugging Face: https://huggingface.co/HanzoHuang/YOLO26-RKNN2
- Exportaciones de Ultralytics: https://huggingface.co/HanzoHuang/YOLO26-RKNN2-Ultralytics
- Manifiesto de modelos: https://huggingface.co/HanzoHuang/YOLO26-RKNN2/blob/main/manifest.json
- Grafos ONNX de origen: https://huggingface.co/HanzoHuang/YOLO26-RKNN2/tree/main/source/onnx
- Procedencia y scripts: https://huggingface.co/HanzoHuang/YOLO26-RKNN2/tree/main/source
- Detalles de checkpoints: https://huggingface.co/HanzoHuang/YOLO26-RKNN2/blob/main/source/weights.json
- Licencia: https://huggingface.co/HanzoHuang/YOLO26-RKNN2/blob/main/LICENSE

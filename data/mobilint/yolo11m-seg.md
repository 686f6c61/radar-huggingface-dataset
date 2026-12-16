# mobilint/YOLO11m-seg

## Resumen

YOLO11m-seg es una variante cuantizada del modelo Ultralytics YOLO11m de segmentación de instancias, publicada por Mobilint como parte de su catálogo de modelos optimizados para su toolchain ARIES-RB. El modelo toma la arquitectura YOLO11m original de Ultralytics y la convierte al formato propietario MXQv7 (MXQ), pensado para su despliegue en hardware y runtime de Mobilint, con soporte para distintos modos de ejecución (single, multi, global4 y global8).

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de despliegue derivado de un detector/segmentador de instancias ampliamente conocido. Su interés radica en que documenta la cuantización (variante identificada como c0923-gptq) y el rendimiento retenido tras la compresión: un mAP50-95 de 0,40842 sobre COCO val2017 (5000 muestras), con una retención del 99,86 % respecto al modelo base.

No se trata de un modelo para desarrollo general en Hugging Face: la librería declarada es `mobilint`, el formato de pesos es MXQv7 (no safetensors ni GGUF) y el repositorio ocupa 0,4 GB, incluyendo el artefacto compilado de aproximadamente 26 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m-seg (Ultralytics YOLO11, rama medium de segmentación de instancias), cuantizada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | GPTQ (variante c0923-gptq); formato MXQv7 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo incluye también artefacto ONNX según los tags |

## Arquitectura y entrenamiento

El modelo base es YOLO11m-seg de Ultralytics, un segmentador de instancias de la familia YOLO11 en su variante medium. YOLO11 emplea una arquitectura de red convolucional con cuello y cabeza de detección/segmentación, con mejoras respecto a YOLOv8 en eficiencia y precisión. La variante `seg` añade una rama de predicción de máscaras para segmentación de instancias, produciendo simultáneamente cajas delimitadoras y máscaras por objeto.

Sobre ese modelo base, Mobilint aplica una cuantización identificada como GPTQ (variante `c0923-gptq`) y lo compila al formato MXQv7 para su runtime ARIES-RB. La model card no detalla el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de ajuste adicionales; el único dato de evaluación es el release check 1.5.1 ejecutado sobre COCO val2017 con 5000 muestras, que reporta mAP50-95 de 0,40842 y una retención del 99,86 % respecto al modelo sin cuantizar. Se soportan cuatro modos de ejecución: single, multi, global4 y global8.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto además de cajas delimitadoras, sobre imágenes RGB.
- Detección de objetos: capacidad implícita de la cabeza YOLO11-seg, con clases del conjunto COCO.
- Inferencia en cuatro modos de ejecución (single, multi, global4, global8) según el esquema de compilación `all`.
- Ejecución en el runtime ARIES-RB de Mobilint mediante el formato MXQv7.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión-lenguaje, audio ni modo de razonamiento.

## Casos de uso

- Segmentación de instancias en pipelines de visión por computador: el modelo produce máscaras y cajas sobre imágenes COCO-like, adecuado para tareas de conteo, medición de áreas o separación de objetos solapados.
- Despliegue en hardware Mobilint: al estar compilado en MXQv7 para ARIES-RB, encaja en flujos de inferencia acelerada sobre la plataforma del fabricante, con modos single/multi/global4/global8 para ajustar el esquema de ejecución.
- Automatización industrial y control de calidad: segmentación de piezas o defectos en imágenes de inspección, aprovechando la salida de máscaras para medir geometría y área.
- Análisis de imágenes médicas o científicas de uso general: separación de regiones de interés cuando las clases coinciden con el vocabulario COCO o tras ajuste fino.
- Prototipado de aplicaciones de visión en edge: el artefacto compilado de ~26 MB permite integrarlo en dispositivos con recursos limitados dentro del ecosistema Mobilint.
- Evaluación comparativa de cuantización: sirve como referencia para medir la retención de precisión (99,86 % de mAP50-95) al aplicar GPTQ sobre YOLO11m-seg en el toolchain de Mobilint.
- Integración en pipelines de anotación automática: generar máscaras preliminares para acelerar el etiquetado de datasets de segmentación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Modelo base / referencia |
|---|---|---|---|
| COCO val2017 (5000 muestras) | mAP50-95 (máscara) | 0,40842 | Retención del 99,86 % respecto al modelo sin cuantizar |
| COCO val2017 | Protocolo | coco/coco-mask-map@1 | Release check 1.5.1, run 20261205T091500Z-e8fca421, toolchain 2ce0bc8a4676 |

No se han publicado en la información disponible resultados adicionales (mAP50, mAP75, latencia o throughput) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto MXQv7 pesa 25 957 046 bytes (~26 MB) y el repositorio completo 0,4 GB, lo que sugiere requisitos de memoria muy reducidos para el modelo compilado.
- GPU recomendadas: no disponibles; el modelo está orientado al runtime ARIES-RB de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no documentada; no se indica soporte para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: runtime ARIES-RB de Mobilint con formato MXQv7; los tags mencionan ONNX, por lo que podría existir un artefacto ONNX para ejecución genérica, aunque no se detalla en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO11m-seg | no disponible | no aplica | mAP50-95 0,40842 en COCO val2017 | AGPL-3.0 | Hugging Face (10 descargas) |
| Ultralytics/YOLO11 (m-seg, base) | no disponible | no aplica | Referencia de retención del 99,86 % | AGPL-3.0 | Hugging Face / GitHub Ultralytics |
| Otras variantes YOLO11-seg (n/s/l/x) | no disponible | no aplica | no disponible en la información | AGPL-3.0 | Hugging Face / GitHub Ultralytics |

No se dispone de datos comparativos de rendimiento con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos requiere evaluar el cumplimiento o adquirir licencia comercial de Ultralytics.
- Es un artefacto cuantizado y compilado para un runtime concreto (ARIES-RB/MXQv7); su portabilidad fuera del ecosistema Mobilint no está garantizada.
- El vocabulario de clases está limitado al conjunto COCO; para dominios específicos requiere ajuste fino.
- Riesgo de alucinación de máscaras en objetos ocluidos o de clases no representadas en el entrenamiento, como en cualquier detector de instancias.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre el proceso de cuantización más allá de la etiqueta GPTQ.
- La documentación es mínima (10 descargas, 0 likes) y no incluye detalles de parámetros, latencia ni requisitos de hardware.
- El modelo base es de Ultralytics; cualquier restricción adicional de uso derivada de su licencia aplica también a esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11m-seg
- Repositorio de artefactos Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLO11m_seg
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: Ultralytics/YOLO11 (referenciado en la model card, sin URL directa en la información disponible)

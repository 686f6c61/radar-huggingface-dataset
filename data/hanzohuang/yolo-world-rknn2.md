# HanzoHuang/YOLO-World-RKNN2

## Resumen

YOLO-World-RKNN2 es un conjunto de artefactos de compilación del modelo de detección de objetos de vocabulario abierto YOLO-World, convertidos al formato RKNN propietario de Rockchip para su ejecución en las NPU de los SoC RK3576 y RK3588. Lo publica el usuario HanzoHuang como parte de una colección más amplia de exportaciones de modelos Ultralytics para Rockchip. No es un modelo entrenado desde cero ni un ajuste fino: es un empaquetado de pesos ya existentes traducidos a un formato de despliegue embebido.

El problema que resuelve es práctico: llevar un detector de objetos de vocabulario abierto a placas de bajo consumo con acelerador neuronal integrado, evitando al desarrollador tener que reproducir el pipeline de conversión ONNX a RKNN y la integración del codificador de texto CLIP asociado. YOLO-World combina un detector tipo YOLO con un codificador de texto CLIP, de modo que las clases a detectar se especifican mediante prompts de texto en lugar de estar fijadas en el entrenamiento.

El repositorio ocupa 1,1 GB y contiene builds organizados por versión de toolkit (2.5.0 y 2.3.2), tarea, variante, chip y precisión. La información publicada no detalla el número de parámetros, la arquitectura interna de la variante concreta ni los datos de entrenamiento originales de YOLO-World, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO-World (detección de vocabulario abierto con codificador de texto CLIP emparejado); compilado a RKNN para NPU Rockchip |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto generativo) |
| Tipos de cuantizacion | Builds separados por precisión (carpeta `<precision>` en la ruta); los valores concretos no están detallados en la información disponible |
| Idiomas soportados | no disponible (el codificador CLIP subyacente es multilingüe en algunas variantes, pero no se especifica) |
| Licencia | other, `upstream-terms-by-artifact` (términos heredados de cada artefacto de origen; ver LICENSES.md) |
| Formato de pesos | RKNN (compilado con RKNN Toolkit2 2.5.0 y 2.3.2); se incluyen recibos de conversión que identifican el ONNX de origen |
| Chips objetivo | RK3576 y RK3588 |
| Tamano del repositorio | 1,1 GB |
| Pipeline declarado | object-detection |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de YOLO-World ni sus datos de entrenamiento; el repositorio es un artefacto de conversión, no una model card de entrenamiento. Lo que sí se documenta es el proceso de compilación: los modelos se agrupan en `models/v<toolkit-version>/<task>/<variant>/<chip>/<precision>/`, con builds para RKNN Toolkit2 2.5.0 (convertidos desde un ONNX de origen identificado en el recibo de conversión) y para RKNN Toolkit2 2.3.2 (probados en la placa objetivo, con el grafo fuente y el compilador anotados en cada recibo).

Un requisito operativo destacable es que YOLO-World necesita su codificador de texto CLIP emparejado y la demo de Rockchip para funcionar; el paquete RKNN por sí solo no es autosuficiente. Esta dependencia del codificador de texto es la que permite la detección de vocabulario abierto: las categorías se definen en tiempo de inferencia mediante texto, no están cerradas a un conjunto fijo de clases.

## Capacidades

- Detección de objetos de vocabulario abierto: las clases se especifican mediante prompts de texto procesados por el codificador CLIP emparejado.
- Inferencia acelerada en NPU Rockchip RK3576 y RK3588 mediante el runtime RKNN.
- Builds separados por precisión, lo que permite elegir el compromiso entre exactitud y coste computacional en la placa.
- Trazabilidad de conversión: cada build incluye un recibo que identifica el ONNX de origen y el compilador utilizado.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes; no es un modelo de lenguaje.
- No se documentan capacidades multimodales adicionales (audio, vídeo, segmentación) en la información disponible.

## Casos de uso

- Vigilancia perimetral en dispositivos embebidos: desplegar el build RKNN en una placa RK3588 para detectar intrusiones, definiendo las clases relevantes por prompt de texto sin reentrenar el detector.
- Inspección industrial en línea de producción: usar la NPU del RK3576 para detectar defectos o piezas concretas en tiempo real, ajustando las categorías según el lote mediante el codificador de texto.
- Analítica de vídeo en el borde (edge): procesar flujos de cámara localmente sin enviar vídeo a la nube, aprovechando el bajo consumo del SoC y la aceleración NPU.
- Robótica y vehículos autónomos de bajo coste: integrar la detección de obstáculos o marcas en un pipeline de percepción sobre RK3588, con clases configurables por misión.
- Comercio minorista y logística: conteo y clasificación de productos o paquetes en cintas transportadoras, donde la flexibilidad de vocabulario abierto evita reentrenar por cada nueva referencia.
- Prototipado rápido de aplicaciones de visión: validar un caso de uso de detección sobre hardware Rockchip usando los builds de toolkit 2.3.2 ya probados en placa, antes de invertir en un pipeline de conversión propio.
- Investigación en despliegue embebido: comparar precisión y latencia entre los builds de toolkit 2.5.0 y 2.3.2 sobre el mismo hardware como base para estudiar el impacto de la compilación RKNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de mAP, latencia ni throughput para los builds RKNN, ni comparaciones con otras exportaciones.

## Requisitos de hardware

- Hardware objetivo: NPU integrada de los SoC Rockchip RK3576 y RK3588; no está pensado para GPU de escritorio ni para inferencia en CPU convencional.
- VRAM estimada: no aplica; el modelo se ejecuta sobre la NPU y la memoria del sistema del SoC, no sobre VRAM de GPU.
- GPU recomendadas: no aplica para este artefacto (los builds son específicos de NPU Rockchip).
- Compatibilidad con GPU de consumo: no; requiere el runtime RKNN y el hardware Rockchip correspondiente.
- Opciones de despliegue: runtime RKNN de Rockchip junto con el codificador de texto CLIP emparejado y la demo de Rockchip; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-World-RKNN2 (este) | RKNN | NPU RK3576 / RK3588 | Abierto (prompts de texto vía CLIP) | other, upstream-terms-by-artifact | Hugging Face, 0 descargas |
| Otras exportaciones Ultralytics RKNN de la colección del mismo autor | RKNN | NPU Rockchip | Cerrado (clases fijas del modelo base) | Según artefacto de origen | Hugging Face (colección del autor) |
| YOLO-World en formato original (ONNX/PyTorch) | ONNX / PyTorch | GPU o CPU | Abierto (prompts de texto vía CLIP) | Según el proyecto de origen | Repositorios del proyecto original |
| Detectores YOLO clásicos en RKNN | RKNN | NPU Rockchip | Cerrado | Según artefacto de origen | Repositorios de terceros |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia es `other` con términos heredados por artefacto (`upstream-terms-by-artifact`); es imprescindible revisar LICENSES.md antes de cualquier uso comercial, ya que las condiciones dependen del modelo de origen de cada build.
- El modelo no es autosuficiente: requiere el codificador de texto CLIP emparejado y la demo de Rockchip, lo que añade dependencias y complejidad de integración.
- Los builds están atados a versiones concretas del toolkit (2.5.0 y 2.3.2) y a chips específicos (RK3576, RK3588); no son portables a otro hardware sin reconversión.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en dominios alejados de los datos de entrenamiento originales de YOLO-World.
- No se documentan métricas de precisión ni de latencia, por lo que no es posible evaluar la pérdida de exactitud introducida por la cuantización sin medirla en placa.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria conocida; conviene verificar los recibos de conversión y probar en el hardware objetivo antes de usarlo en producción.
- No se especifican los idiomas soportados por el codificador de texto, lo que afecta a la fiabilidad de los prompts en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/YOLO-World-RKNN2
- Avisos de licencia y procedencia: https://huggingface.co/HanzoHuang/YOLO-World-RKNN2/blob/main/LICENSES.md
- Builds toolkit 2.5.0: https://huggingface.co/HanzoHuang/YOLO-World-RKNN2/tree/main/models/v2.5.0
- Builds toolkit 2.3.2: https://huggingface.co/HanzoHuang/YOLO-World-RKNN2/tree/main/models/v2.3.2
- Colección de exportaciones Ultralytics RKNN del autor: https://huggingface.co/collections/HanzoHuang/ultralytics-rknn-exports-6af1d088ba04ccf2dcbf81c2

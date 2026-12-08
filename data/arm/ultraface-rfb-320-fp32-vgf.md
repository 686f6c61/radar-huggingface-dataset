# Arm/ultraface-rfb-320-fp32-vgf

## Resumen

UltraFace RFB-320 FP32 VGF es una conversión del detector facial UltraFace RFB-320 original de Linzaer al formato Vulkan Graph Format (VGF), publicada por Arm. No se trata de un modelo nuevo ni reentrenado: es el mismo artefacto ONNX en FP32, convertido mediante Torch-MLIR y TOSA para ejecutarse sobre Scenario Runner con una implementación de Vulkan ML, en lugar de ONNX Runtime. El objetivo es permitir a desarrolladores explorar la ejecución de modelos de visión en sistemas compatibles con Vulkan, especialmente en el entorno edge-linux de Arm.

El modelo resuelve detección de rostros en imágenes con una arquitectura SSD ligera basada en bloques RFB (Receptive Field Block), con una entrada fija de `[1, 3, 240, 320]` y un tamano de pesos de solo 1,137 MiB. Es relevante en el contexto de despliegue en dispositivos de borde con aceleración gráfica, donde el stack Vulkan ML de Arm busca ofrecer una alternativa a los runtimes de inferencia tradicionales.

La ficha describe un artefacto experimental: la precisión sobre datasets y el rendimiento en hardware no han sido medidos para esta exportación concreta, y el autor remite a las métricas del repositorio ONNX original. Cualquier uso en producción requiere reevaluación sobre datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSD con bloques RFB (Receptive Field Block), basada en UltraFace RFB-320 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 únicamente en este export; el repositorio origen ofrece también un artefacto INT8 optimizado |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | VGF (`.vgf`), FP32 |
| Forma de entrada | `[1, 3, 240, 320]` |
| Tamano del modelo | 1,137 MiB |
| Backend de ejecución | Scenario Runner con Vulkan ML (o capa de emulación) |
| Modelo base | ultraface-rfb-320 (Linzaer) |

## Arquitectura y entrenamiento

El modelo subyacente es UltraFace RFB-320, un detector de rostros de tipo single-shot detector (SSD) con backbone ligero y bloques RFB que amplían el campo receptivo efectivo sin incrementar sustancialmente el coste computacional. La entrada es una imagen RGB de 240x320 píxeles y la salida son cajas delimitadoras con puntuaciones de clase, que el host decodifica aplicando los offsets SSD y supresión no máxima (NMS).

Esta exportación no implica reentrenamiento ni cuantización: los pesos FP32 originales se mantienen intactos. La conversión sigue la ruta ONNX FP32 → Torch-MLIR → TOSA → VGF, realizada con model-converter 0.11.0, Torch-MLIR 20260401.769 y ONNX 1.23.2. El grafo VGF incorpora correcciones de softmax de clase y de centrado de anclas para que la decodificación SSD en el host sea correcta. El autor reporta una reconstrucción byte a byte idéntica de la conversión el 2026-10-21, con SHA-256 del origen `360f8c2d...75cd4a` y del VGF `665e3f0e...dba471`. No se dispone de información sobre el dataset de entrenamiento original en la documentación proporcionada.

## Capacidades

- Detección de rostros en imágenes RGB con resolución de entrada fija de 240x320.
- Salida de cajas delimitadoras con puntuaciones de confianza, decodificadas en el host mediante offsets SSD y NMS.
- Ejecución sobre Vulkan ML a través de Scenario Runner, orientada a sistemas edge-linux de Arm.
- Inclusión de softmax de clase y corrección de centro de anclas dentro del grafo VGF.
- Paquete autocontenido con ejemplo de preprocesado, ejecución, postprocesado y visualización (`example.py`), contrato de tensores (`config.yaml`) y metadatos de catálogo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la detección facial.

## Casos de uso

- Detección de rostros en dispositivos de borde con GPU compatible con Vulkan: el modelo puede integrarse en pipelines de captura y análisis en tiempo real en placas Arm con soporte Vulkan ML, aprovechando su tamano reducido de 1,137 MiB.
- Preprocesado para sistemas de reconocimiento facial: las cajas detectadas sirven como etapa previa de recorte y alineación antes de un modelo de embeddings faciales, con la ventaja de que la decodificación SSD y NMS se ejecutan en el host de forma controlada.
- Analítica de presencia en cámaras de bajo consumo: adecuado para contar o localizar rostros en fotogramas de 240x320, un compromiso razonable entre coste y precisión para despliegues masivos en edge.
- Prototipado y evaluación de la cadena Vulkan ML de Arm: el paquete incluye ejemplo ejecutable, contrato de tensores y checksums, lo que facilita validar la integración de Scenario Runner en un proyecto antes de adoptar modelos mayores.
- Automatización de recortes en galerías de imágenes: procesado por lotes de fotografías para generar miniaturas centradas en rostros, usando la salida de detecciones en JSON que acompaña al paquete.
- Verificación de pipelines de conversión: útil como caso de referencia para equipos que necesiten reproducir la ruta ONNX → Torch-MLIR → TOSA → VGF con sus propios modelos, dado que el autor publica recetas Docker y resultados verificados.
- Control de calidad en aplicaciones de videollamada: detección de rostro para encuadre automático o comprobación de presencia, siempre que el hardware destino disponga de un driver Vulkan ML compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta exportación VGF. El autor indica explícitamente que no se han medido latencia, throughput, memoria ni aceleración para este artefacto, y que las mediciones del repositorio ONNX original (FP32 e INT8 sobre Raspberry Pi 5) no son aplicables como métricas de este export. Tampoco se reporta precisión sobre dataset: solo se realizaron comprobaciones numéricas de humo (foto/negro/foto) frente a la entrada ONNX FP32 original.

| Metrica | Resultado |
|---|---|
| Precision sobre dataset | no medida para este export |
| Latencia | no medida para este export |
| Throughput | no medida para este export |
| Uso de memoria | no medido para este export |
| Aceleración frente a ONNX | no medida para este export |
| Validacion numerica | smoke tests foto/negro/foto reportados por el proveedor |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo pesa 1,137 MiB en FP32 y la entrada es de 240x320, por lo que la huella debería ser muy reducida, pero no se han publicado mediciones.
- GPU recomendadas: no disponible; el requisito real es un sistema con implementación compatible de Vulkan ML o la capa de emulación de Arm.
- Compatibilidad con GPU de consumo: no confirmada; depende de que el driver Vulkan ML del sistema esté soportado por Scenario Runner.
- Opciones de despliegue: Scenario Runner (`scenario_runner` o `scenario_runner_py`) sobre Vulkan ML; el paquete incluye `pyproject.toml`, `uv.lock` y `.python-version` (Python 3.12) para reproducir el entorno.
- Latencia y throughput: no disponibles para este export; el autor advierte que las mediciones sobre emulación Vulkan no establecerían el rendimiento en hardware objetivo.
- Reproducción de la conversión: recetas Docker incluidas (`sh conversion/convert.sh ultraface`), con código de conversión bajo Apache-2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| UltraFace RFB-320 FP32 VGF (este) | no disponible (1,137 MiB en FP32) | 240x320 | no aplica | MIT | VGF | Hugging Face, experimental |
| UltraFace RFB-320 ONNX (Arm) | mismo modelo base | 240x320 | no aplica | MIT | ONNX FP32 e INT8 | Hugging Face, con benchmarks en Raspberry Pi 5 |
| UltraFace RFB-320 original (Linzaer) | mismo modelo base | 240x320 | no aplica | MIT | PyTorch/ONNX | GitHub |
| Otros detectores faciales ligeros (p. ej. RetinaFace mobile, BlazeFace) | no disponible en la informacion proporcionada | variable | no aplica | variable | variable | no disponible |

La comparación relevante es entre el export VGF y el ONNX del mismo modelo base: comparten pesos y licencia, pero difieren en backend de ejecución y en la disponibilidad de métricas publicadas, que solo existen para el ONNX.

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta como experimental y orientado a exploración de VGF, no a producción sin validación previa.
- Sin métricas de precisión sobre dataset para este export; solo hay smoke tests numéricos frente al ONNX FP32 original.
- Sin mediciones de latencia, throughput ni memoria en hardware objetivo; las cifras del repositorio ONNX no son trasladables.
- Dependencia de un driver Vulkan ML compatible o de la capa de emulación de Arm; la emulación no refleja el rendimiento real.
- Resolución de entrada fija de 240x320: rostros pequenos o muy alejados pueden no detectarse; no admite entradas de mayor resolución sin cambios en el pipeline.
- Posibles sesgos heredados del dataset de entrenamiento original de UltraFace, no documentados en la información disponible.
- Riesgo de falsos positivos y negativos inherente a un detector SSD ligero; requiere ajuste de umbrales y NMS sobre datos propios.
- Licencia MIT permite uso comercial, pero el código de conversión se distribuye bajo Apache-2.0 y el modelo conserva la licencia MIT del origen; conviene conservar la atribución.
- No apto para tareas de lenguaje, razonamiento, agentes ni procesamiento multilingüe.
- El paquete incluye una imagen de muestra de Getty Images con atribución; su uso fuera del paquete puede estar sujeto a condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Arm/ultraface-rfb-320-fp32-vgf
- Repositorio origen ONNX de Arm: https://huggingface.co/Arm/ultraface-rfb-320-onnx-raspberry
- Modelo original de Linzaer: https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB
- Licencia del modelo original: https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB/blob/master/LICENSE
- Documentación de instalación del SDK de Arm para Vulkan: https://arm.github.io/ai-ml-sdk-for-vulkan/installing.html
- Benchmarks del repositorio ONNX: https://huggingface.co/Arm/ultraface-rfb-320-onnx-raspberry/tree/dd894b3db6ac5ac2bcff20e5cab96b40a4402855/benchmarks

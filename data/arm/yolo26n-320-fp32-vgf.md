# Arm/yolo26n-320-fp32-vgf

## Resumen

YOLO26n-320-fp32-vgf es una conversión al formato VGF (Vulkan Graph Format) del artefacto ONNX FP32 original del detector de objetos YOLO26n de Ultralytics, a resolución de entrada 320x320. Lo publica Arm como parte de su línea de artefactos optimizados para ejecución en edge Linux mediante Scenario Runner y una implementación compatible de ML sobre Vulkan. No se ha reentrenado ni cuantizado el modelo: los pesos, activaciones, entradas y salidas permanecen en FP32.

El interés del paquete es puramente de despliegue: permite a desarrolladores explorar la ejecución de un detector YOLO de referencia sobre la pila Vulkan ML de Arm sin depender de ONNX Runtime. El grafo expone la cabeza antes del TopK, de modo que el ejemplo realiza el TopK en dos etapas en el host; las predicciones siguen siendo libres de NMS (NMS-free), una característica del diseño de la familia YOLO26.

Se trata de un artefacto experimental (tag `experimental`) de 14,551 MiB, con licencia AGPL-3.0 heredada del modelo base, y sin métricas de precisión sobre dataset ni de rendimiento medidas para este export concreto. La model card remite explícitamente al repositorio ONNX de origen para cualquier cifra de latencia, throughput o precisión, y advierte que las mediciones sobre emulación Vulkan no establecerían el rendimiento en hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección de objetos de una etapa (familia YOLO26 de Ultralytics), exportada como grafo VGF |
| Parametros totales | no disponible (variante "n" de la familia YOLO26; cifra no publicada en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 únicamente en este export; el repositorio de origen incluye además un artefacto INT8 optimizado que no se usó aquí |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | VGF (`.vgf`), FP32; el origen es un ONNX FP32 |
| Forma de entrada | `[1, 3, 320, 320]` |
| Tamaño del modelo | 14,551 MiB |
| Backend de ejecución | Scenario Runner con implementación o capa de emulación Vulkan ML compatible |
| Versiones de conversión | model-converter 0.11.0, Torch-MLIR 20260401.769, ONNX 1.23.2 |
| SHA-256 origen (ONNX) | `d38ee776e79832560a35875d8962e8ff737f9ea1274d54b785fda2861d7b8ef2` |
| SHA-256 VGF | `c0c23b17e78ba2698c80c7558e470cc57376519b2e5a8ef0d50e5f881d0955b1` |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO26n, un detector de objetos de una etapa de Ultralytics. La conversión sigue la ruta ONNX FP32 original → Torch-MLIR → TOSA → VGF, sin reentrenamiento ni cuantización: los pesos originales se conservan intactos. El grafo resultante expone la cabeza antes de la operación TopK, por lo que el ejemplo incluido ejecuta el TopK en dos etapas en el host y replica de forma exacta el redondeo nearest-floor 2×. Las predicciones permanecen NMS-free, tal como en el modelo fuente.

No se dispone de información sobre el dataset de entrenamiento original (número de tokens no aplica; composición del dataset, número de imágenes, técnicas de aumento de datos o ajuste fino no se detallan en la información proporcionada). El proveedor reporta una reconstrucción byte-idéntica de la conversión el 2026-10-21 y pruebas de humo numéricas sobre casos foto/negro/foto, pero no una evaluación de precisión sobre dataset para este export. La validación numérica es, por tanto, de tipo smoke test y no sustituye a una evaluación completa.

## Capacidades

- Detección de objetos en imágenes con entrada fija de 320x320 píxeles y salida NMS-free.
- Ejecución sobre Vulkan ML mediante Scenario Runner, orientada a sistemas edge Linux compatibles con Vulkan.
- Preprocesado de imagen, ejecución del grafo, postprocesado de detecciones y visualización incluidos en `example.py`.
- Contrato de tensores, preprocesado y postprocesado definido en `config.yaml`.
- TopK en dos etapas ejecutado en el host (el grafo no incluye el TopK final).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye visión multimodal ni audio; es un detector visual puro.

## Casos de uso

- Detección de objetos en dispositivos edge con GPU compatible Vulkan: el modelo se ejecuta a través de Scenario Runner sobre la pila Vulkan ML de Arm, adecuado para placas y SoCs edge Linux donde no se quiere arrastrar ONNX Runtime.
- Prototipado de pipelines de visión en Vulkan: el paquete incluye `example.py` autocontenido con preprocesado, ejecución y postprocesado, lo que permite validar rápidamente la cadena completa antes de integrarla en una aplicación mayor.
- Evaluación de la ruta de conversión Torch-MLIR → TOSA → VGF: útil para equipos que quieran reproducir la conversión con el contenedor Docker compartido y verificar la paridad numérica frente al ONNX FP32 original.
- Sistemas de conteo o presencia de objetos en tiempo real a baja resolución: la entrada 320x320 reduce coste computacional y encaja en escenarios de vigilancia ligera o domótica donde la latencia prima sobre la precisión fina.
- Referencia base para comparar exports INT8 frente a FP32: al conservar los pesos originales sin cuantizar, sirve como línea base de precisión para medir la degradación de variantes cuantizadas del mismo modelo.
- Integración en aplicaciones de robótica o automoción ligera sobre Linux embebido: la ejecución vía Vulkan permite compartir la GPU con otras tareas gráficas o de cómputo en el mismo SoC.
- Validación de portabilidad de modelos Ultralytics a backends no ONNX: útil para equipos que quieran desacoplarse de ONNX Runtime en su cadena de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este export VGF. La model card indica explícitamente que no se han medido latencia, throughput, memoria ni speedup para este artefacto, y que las mediciones sobre emulación Vulkan no establecerían el rendimiento en hardware objetivo. Las cifras de rendimiento y precisión del repositorio ONNX de origen (Raspberry Pi 5, FP32 e INT8) no son mediciones de este export y no se reproducen aquí.

| Benchmark | Resultado |
|---|---|
| Latencia / throughput | no medido para este export |
| Precisión sobre dataset (mAP u otras) | no medida para este export |
| Comparación numérica | smoke tests foto/negro/foto frente al ONNX FP32 de origen |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el artefacto pesa 14,551 MiB en FP32, por lo que se requiere al menos esa cantidad de memoria para los pesos, más overhead de activaciones y buffers del runtime Vulkan.
- GPU recomendadas: no se especifican modelos concretos; se requiere una implementación compatible de ML sobre Vulkan o la capa de emulación del AI/ML SDK for Vulkan de Arm.
- GPU de consumo: no confirmado; el tamaño FP32 (más de 14 GiB solo en pesos) hace inviable su carga completa en GPUs de consumo con 8-12 GB de VRAM, salvo que el runtime permita particionado o el modelo se ejecute en una variante cuantizada.
- Opciones de despliegue: Scenario Runner con backend Vulkan ML; el paquete incluye `pyproject.toml` y `uv.lock` para reproducir el entorno Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card remite a los registros de benchmark del repositorio ONNX de origen, que describen el baseline FP32 y el INT8 optimizado en Raspberry Pi 5, no este VGF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-320-fp32-vgf (este) | no disponible (variante n) | imagen 320x320 | VGF FP32 | AGPL-3.0 | Hugging Face, experimental |
| YOLO26n-320 INT8 ONNX (Arm, mismo origen) | misma familia | imagen 320x320 | ONNX INT8 | AGPL-3.0 | Hugging Face, con benchmarks en Raspberry Pi 5 |
| YOLO26n ONNX FP32 original (Ultralytics) | misma familia | imagen 320x320 | ONNX FP32 | AGPL-3.0 | Hugging Face, referencia base |
| UltraFace RFB-320 FP32 VGF (Arm) | no disponible | imagen 320x320 | VGF FP32 | no disponible en la información | Hugging Face, mismo pipeline de conversión |

La comparación relevante es frente a los artefactos ONNX del mismo modelo base: este export VGF no aporta mejoras de precisión ni de tamaño, sino un formato alternativo para ejecución Vulkan. Frente a otros detectores de la misma categoría (por ejemplo, variantes YOLOv8n o SSD MobileNet), no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto marcado como experimental; no apto para producción sin validación propia.
- Sin evaluación de precisión sobre dataset para este export: solo se reportan smoke tests numéricos foto/negro/foto, insuficientes para caracterizar el comportamiento real.
- Sin mediciones de rendimiento en hardware objetivo; las cifras del repositorio ONNX de origen no son extrapolables a este VGF.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios de red requiere liberar el código fuente correspondiente. Revisar con asesoría legal antes de integrarlo en productos propietarios.
- Dependencia de una implementación compatible de ML sobre Vulkan o de la capa de emulación; la disponibilidad y madurez de drivers condicionan el despliegue.
- El TopK se ejecuta en el host, lo que añade latencia y complejidad de integración frente a un grafo autocontenido.
- Entrada fija de 320x320: objetos pequeños o escenas de alta resolución pueden degradar la detección; no hay soporte de resolución dinámica documentado.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí de falsos positivos y falsos negativos propios de un detector de una etapa a baja resolución.
- Sin información sobre sesgos del dataset de entrenamiento original ni sobre su composición demográfica o geográfica.
- El repositorio tiene 0.0 GB reportados y 23 descargas, lo que sugiere un artefacto de nicho con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arm/yolo26n-320-fp32-vgf
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Repositorio ONNX de origen (referencia FP32/INT8, benchmarks): https://huggingface.co/Arm/yolo26n-320-int8-onnx-raspberrypi5
- ONNX FP32 original (revisión fijada): https://huggingface.co/Arm/yolo26n-320-int8-onnx-raspberrypi5/blob/d85636720c31b6bc65d91b2c785d24fbdb283a61/yolo26n_raspberry_onnx_original.onnx
- Registros de benchmark del origen: https://huggingface.co/Arm/yolo26n-320-int8-onnx-raspberrypi5/tree/d85636720c31b6bc65d91b2c785d24fbdb283a61/benchmarks
- Contenedor Docker de conversión compartido: https://huggingface.co/Arm/ultraface-rfb-320-fp32-vgf/tree/5e67c7c709d4c405bcf8ea6b72eee382ae4517f2/conversion
- Documentación del AI/ML SDK for Vulkan de Arm (capa de emulación): https://arm.github.io/ai-ml-sdk-for-vulkan/installing.html
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html

# mobilint/VGG19

## Resumen

VGG19 es un modelo clásico de clasificación de imágenes publicado originalmente por el Visual Geometry Group de la Universidad de Oxford y reempaquetado aquí por Mobilint como artefacto cuantizado en formato propietario MXQ para su acelerador ARIES-RB. Se trata de una red convolucional profunda de 19 capas con pesos (aproximadamente 143,7 millones de parámetros en su variante estándar de ImageNet-1K) entrenada sobre ImageNet-1K y adaptada al pipeline de compilación de Mobilint.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia actual es acotada: no es un modelo generativo ni un transformer, sino una CNN de referencia que Mobilint distribuye como artefacto de validación de su toolchain de cuantización y compilación para hardware NPU. La model card reporta una precisión top-1 de 0,72362 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,95 % respecto al modelo base sin cuantizar.

Este repositorio no contiene pesos en safetensors ni GGUF, sino un fichero MXQv7 de 144.327.613 bytes (unos 137,6 MiB) destinado a ejecutarse en el runtime de Mobilint, con soporte para los modos de núcleo `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN VGG-19 (19 capas con pesos, bloques convolucionales 3x3 + capas fully connected) |
| Parametros totales | 143.667.240 (variante estándar VGG-19 con clasificador de 1.000 clases; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Cuantización asimétrica GPTQ-like (`c0923-asym-gptaq`) empaquetada en MXQv7 |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el modelo base `timm/vgg19.tv_in1k` está en safetensors/PyTorch |

## Arquitectura y entrenamiento

VGG-19 es una red neuronal convolucional feed-forward compuesta por 16 capas convolucionales de filtros 3x3 con activación ReLU, intercaladas con max-pooling 2x2, seguidas de tres capas fully connected (4.096, 4.096 y 1.000 unidades) y softmax. El modelo base es `timm/vgg19.tv_in1k`, la implementación de PyTorch Vision / timm entrenada sobre ImageNet-1K (1,28 millones de imágenes de entrenamiento, 50.000 de validación, 1.000 clases).

La versión distribuida por Mobilint aplica una cuantización asimétrica con técnica tipo GPTAQ (variante `c0923-asym-gptaq`) y se compila a MXQv7 mediante el toolchain de Mobilint (hash `2ce0bc8a4676`, release 1.5.1). El artefacto resultante ocupa 144.327.613 bytes, frente a los aproximadamente 548 MB de los pesos fp32 originales, lo que indica una reducción cercana a 4x compatible con cuantización de 8 bits. La retención de precisión top-1 respecto al modelo base es del 99,95 %, es decir, la cuantización degrada la precisión en torno a 0,04 puntos porcentuales.

No se documenta en la información disponible el uso de técnicas de entrenamiento adicionales como RLHF, DPO, destilación ni aumento de datos posterior al entrenamiento original de ImageNet-1K.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K (top-1 y top-5).
- Extracción de características visuales mediante las capas convolucionales intermedias (útil como backbone congelado).
- Inferencia compilada para el acelerador ARIES-RB de Mobilint en cuatro modos de núcleo: `single`, `multi`, `global4` y `global8`.
- Ejecución determinista y de baja latencia sobre NPU, orientada a despliegue en producción.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión generativa, audio ni modo de razonamiento extendido.

## Casos de uso

- Validación de toolchain de cuantización: este repositorio sirve como caso de referencia para verificar que el compilador de Mobilint (release 1.5.1) produce artefactos MXQv7 con retención de precisión superior al 99,9 % sobre ImageNet-1K, lo que permite certificar nuevas versiones del compilador antes de desplegar modelos más complejos.
- Clasificación de imágenes en el borde con NPU ARIES-RB: el modelo se ejecuta en los modos `single`/`multi`/`global4`/`global8` del acelerador, adecuado para tareas de inspección visual en dispositivos con presupuesto energético reducido donde una CNN de 137 MiB compilada es viable en memoria.
- Benchmark de latencia y throughput del hardware ARIES-RB: al ser una arquitectura convolucional bien conocida, permite comparar el rendimiento del chip frente a implementaciones en GPU o CPU con la misma topología y los mismos pesos cuantizados.
- Detección de deriva en pipelines de visión: la precisión top-1 de 0,72362 sobre las 50.000 muestras de validación de ImageNet actúa como línea base reproducible (con SHA-256 de anotaciones y de la lista de muestras documentados) para detectar regresiones tras actualizaciones del runtime.
- Extracción de características para clasificación downstream: las activaciones de las capas convolucionales finales (antes de las fully connected) pueden alimentar clasificadores lineales o SVM en tareas específicas de dominio, aprovechando que el modelo está cuantizado y compilado para NPU.
- Investigación en cuantización asimétrica: la variante `c0923-asym-gptaq` y sus métricas de retención publicadas permiten estudiar el impacto de la cuantización asimétrica sobre una CNN clásica sin necesidad de reentrenar el modelo base.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Modelo base de referencia |
|---|---|---|---|
| ImageNet-1K (50.000 muestras, val) | Top-1 accuracy | 0,72362 | 0,72398 (retención 99,95 %) |
| ImageNet-1K | Retención top-1 tras cuantización | 99,95027486947154 % | — |

Los datos provienen del release check 1.5.1 con run ID `20261205T091501Z-19d2e429` y toolchain `2ce0bc8a4676`. No se han publicado resultados de top-5, latencia ni throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto MXQv7 ocupa 144.327.613 bytes (unos 137,6 MiB), por lo que la huella de pesos en memoria es de aproximadamente 138 MiB; el modelo base en fp32 requiere unos 548 MB y en fp16 unos 274 MB.
- GPU recomendadas: no aplica de forma nativa, ya que el artefacto está compilado para el acelerador NPU ARIES-RB de Mobilint. El modelo base `timm/vgg19.tv_in1k` puede ejecutarse en cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, tanto la versión MXQ (en ARIES-RB) como el modelo base en PyTorch caben holgadamente en cualquier GPU consumer con 2 GB o más de VRAM.
- Opciones de despliegue: runtime de Mobilint para MXQv7 en ARIES-RB; para el modelo base, PyTorch, timm, ONNX Runtime, TensorRT o cualquier framework que soporte CNN estándar. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/VGG19 (MXQv7) | ~143,7 M | Imagen 224x224 | 0,72362 | BSD-3-Clause | Hugging Face, runtime Mobilint |
| timm/vgg19.tv_in1k | ~143,7 M | Imagen 224x224 | ~0,724 | BSD-3-Clause | Hugging Face, PyTorch/timm |
| VGG16 (timm/vgg16.tv_in1k) | ~138,4 M | Imagen 224x224 | ~0,717 | BSD-3-Clause | Hugging Face, PyTorch/timm |
| ResNet-50 (timm/resnet50.a1_in1k) | ~25,6 M | Imagen 224x224 | ~0,80 | BSD-3-Clause | Hugging Face, PyTorch/timm |

VGG19 mantiene precisión competitiva frente a VGG16 con un coste de parámetros ligeramente superior, pero queda por detrás de arquitecturas más modernas como ResNet-50 en precisión top-1 con una fracción de los parámetros. Su ventaja en este repositorio es la disponibilidad de un artefacto MXQv7 compilado y verificado para el acelerador ARIES-RB.

## Limitaciones y advertencias

- Modelo de visión puro: no procesa texto, no genera contenido y no soporta instrucciones en lenguaje natural.
- Solo reconoce las 1.000 clases de ImageNet-1K; cualquier uso fuera de ese vocabulario requiere reentrenamiento o fine-tuning.
- El artefacto MXQv7 es específico del runtime y del hardware ARIES-RB de Mobilint; no es portable a GPU, CPU u otros aceleradores sin recompilación.
- La cuantización asimétrica introduce una degradación mínima (0,04 puntos de top-1), pero puede afectar de forma desigual a clases poco representadas en ImageNet.
- Riesgo de sesgo heredado del dataset ImageNet-1K: desequilibrios entre clases, sesgos geográficos y culturales en la anotación original.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de dominio; VGG19 no calibra bien la incertidumbre.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero el formato MXQ y el toolchain de Mobilint pueden estar sujetos a condiciones adicionales no detalladas en la model card.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, lo que sugiere un uso limitado y poca validación comunitaria.
- No se documentan métricas de latencia, throughput ni consumo energético en ARIES-RB, datos críticos para planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/VGG19
- Modelo base en timm: https://huggingface.co/timm/vgg19.tv_in1k
- Código fuente original (PyTorch Vision): https://github.com/pytorch/vision
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/VGG19_IMAGENET1K_V1
- Paper original de VGG: https://arxiv.org/abs/1409.1556

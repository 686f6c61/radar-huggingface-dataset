# mobilint/EfficientNet_B7_IMAGENET1K_V1

## Resumen

EfficientNet_B7_IMAGENET1K_V1 es una conversión del modelo de clasificación de imágenes EfficientNet-B7 de torchvision, publicada por Mobilint en su formato propietario MXQ (MXQv7) para su plataforma de aceleración Aries. El modelo original, desarrollado por Google Research y empaquetado en torchvision, resuelve la tarea de clasificación de imágenes en 1.000 categorías de ImageNet y se caracteriza por su escalado compuesto de profundidad, anchura y resolución, que le permite alcanzar alta precisión con un coste computacional contenido frente a arquitecturas más masivas.

La relevancia de esta ficha concreta es que no se trata del checkpoint canónico de EfficientNet-B7, sino de una versión cuantizada (variante `c0923-gptq`) y compilada para el runtime de Mobilint, con métricas verificadas mediante un protocolo de release check reproducible (run `20261205T091501Z-d8a203b0`, toolchain `2ce0bc8a4676`). Sobre las 50.000 imágenes de validación de ImageNet, el modelo reporta una top-1 accuracy de 0,83492, con una retención del 99,26 % respecto al modelo de referencia.

El repositorio ocupa aproximadamente 0,1 GB y el artefacto principal pesa 79.978.270 bytes (SHA-256 `68b1407ec93b1a41131239b4f346b6bdf8cc4d49fcb3db2311bb27942387b22a`). Está pensado para despliegue en hardware Mobilint, no para inferencia genérica en PyTorch o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B7 (CNN con escalado compuesto, MBConv + Squeeze-and-Excitation) |
| Parametros totales | No disponible en la informacion proporcionada (el EfficientNet-B7 canónico de torchvision tiene ~66,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | Variante `c0923-gptq` (cuantizacion GPTQ reportada en el campo `variant`); no se detallan esquemas adicionales |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo tambien se etiqueta como `onnx` |
| Tarea | Image classification (1.000 clases ImageNet) |
| Modos de nucleo soportados | `single`, `multi`, `global4`, `global8` |
| Tamano del artefacto | 79.978.270 bytes (~76,3 MiB) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

EfficientNet-B7 es una red neuronal convolucional que aplica escalado compuesto: en lugar de escalar solo la profundidad o la anchura, ajusta simultáneamente profundidad, anchura y resolución de entrada mediante un coeficiente φ. La arquitectura base está formada por bloques MBConv (Mobile Inverted Bottleneck Convolution) con conexiones residuales y módulos Squeeze-and-Excitation, e incluye cabezales de clasificación con dropout y activación Swish. En el caso de B7, la resolución de entrada canónica es 600×600 píxeles.

Los datos de entrenamiento del modelo original no se detallan en la información proporcionada; el checkpoint de torchvision se entrenó sobre ImageNet-1K, pero no se especifican el número de épocas, la composición exacta del dataset ni si hubo fases de refinamiento o regularización específicas. Tampoco se documenta el proceso de cuantización GPTQ aplicado por Mobilint (calibración, número de bits, granularidad) más allá del identificador de variante `c0923-gptq`. La innovación técnica destacable en esta ficha es el pipeline de release check reproducible: el modelo se evalúa con un protocolo fijo (`imagenet/imagenet-top1@1` sobre `imagenet/val/all-50000`), con hashes de anotaciones y de la lista de muestras, lo que permite verificar la retención de precisión tras la cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1, top-5).
- Inferencia optimizada para el runtime MXQv7 de Mobilint sobre hardware Aries.
- Ejecución en cuatro modos de núcleo (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el paralelismo según el dispositivo.
- No soporta generación de texto, razonamiento, código ni matemáticas: es un modelo exclusivamente de visión.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingües (no procesa texto).
- No incluye modo de razonamiento extendido ni procesamiento de audio.

## Casos de uso

- Clasificación automática de imágenes en pipelines de visión por computador: el modelo asigna una de las 1.000 clases ImageNet a cada imagen, con una top-1 de 0,83492 sobre validación, adecuado para tareas de etiquetado genérico donde no se requiere un dominio especializado.
- Filtrado y moderación de contenido visual: como etapa previa a un clasificador específico, se usa para descartar o enrutar imágenes por categoría (por ejemplo, detectar contenido no deseado antes de un análisis más fino), aprovechando su coste contenido (~76 MiB de pesos).
- Indexación y búsqueda de activos multimedia: generar etiquetas de clase para catálogos de imágenes en un motor de búsqueda o DAM (Digital Asset Management), de modo que las consultas puedan filtrar por categoría sin metadatos manuales.
- Preprocesado en sistemas de visión embebidos sobre hardware Mobilint: al estar compilado en MXQv7 para Aries, el modelo se integra en dispositivos de borde donde no es viable ejecutar un backbone grande en GPU genérica.
- Clasificación en lotes para analítica de inventario o retail: procesar grandes volúmenes de imágenes de producto y agregar estadísticas por categoría, con la ventaja de que el modelo es pequeño y determinista en su salida.
- Componente de un ensemble o de un pipeline de destilación: usar EfficientNet-B7 como profesor o como miembro de un conjunto para tareas de clasificación general, aprovechando su precisión y su licencia BSD-3-Clause permisiva.
- Validación de calidad de datasets: comprobar que las imágenes de un corpus corresponden a las etiquetas esperadas, usando la salida del modelo como señal de verificación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,83492 | `imagenet/imagenet-top1@1` |
| ImageNet (val, 50.000 muestras) | Retencion top-1 | 99,2605 % | Respecto al modelo de referencia |
| ImageNet (val, 50.000 muestras) | Top-5 accuracy | No disponible | — |

Los datos provienen del release check 1.5.1, run `20261205T091501Z-d8a203b0`, toolchain `2ce0bc8a4676`, sobre el conjunto `imagenet/val/all-50000`. No se han publicado resultados de benchmarks adicionales (por ejemplo, latencia, throughput o comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa ~76,3 MiB, pero el consumo en el acelerador depende del runtime y del modo de núcleo elegido.
- GPU recomendadas: el modelo está compilado para la plataforma Aries de Mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con aceleradores genéricos.
- Cabe en GPU de consumo: no disponible. Al ser un formato propietario MXQv7, no se garantiza su ejecución en GPUs de consumo estándar.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`) sobre hardware Aries; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imágenes en este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet_B7_IMAGENET1K_V1 (Mobilint, MXQv7) | No disponible (~66,3 M en el canónico) | 600×600 (entrada canónica) | 0,83492 (reportado) | BSD-3-Clause | Hugging Face (mobilint) |
| EfficientNet-B7 (torchvision, PyTorch) | ~66,3 M | 600×600 | ~0,841 (referencia canónica) | BSD-3-Clause | torchvision |
| EfficientNet-B4 (torchvision) | ~19 M | 380×380 | ~0,828 | BSD-3-Clause | torchvision |
| ResNet-50 (torchvision) | ~25,6 M | 224×224 | ~0,761 | BSD-3-Clause | torchvision |

Nota: los valores de los modelos de referencia son los publicados habitualmente por torchvision y no provienen de la información proporcionada; se incluyen solo como contexto orientativo. La cifra de 0,83492 es la única verificada en esta ficha.

## Limitaciones y advertencias

- Formato propietario MXQv7: no es un checkpoint estándar de PyTorch ni de ONNX ejecutable directamente; requiere el runtime de Mobilint y hardware Aries compatible.
- Variante cuantizada (`c0923-gptq`): la cuantización introduce una pérdida de precisión (retención del 99,26 % en top-1), por lo que el modelo no reproduce exactamente el comportamiento del EfficientNet-B7 original.
- Sesgos conocidos: al entrenarse sobre ImageNet-1K, hereda los sesgos de ese dataset (clases desbalanceadas, sesgos geográficos y culturales en las categorías).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar con alta confianza una clase incorrecta en imágenes fuera de distribución o ambiguas.
- Limitaciones de dominio: solo reconoce las 1.000 clases de ImageNet; no detecta objetos, no segmenta y no responde a texto.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin respaldo; conviene revisar los términos del runtime de Mobilint, que no se detallan en la información disponible.
- Caveat de producción: no se documentan latencias, throughput ni requisitos de memoria en el acelerador, por lo que la planificación de capacidad debe validarse empíricamente en el hardware objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-15; se trata de una publicación reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EfficientNet_B7_IMAGENET1K_V1
- Repositorio de modelos Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/EfficientNet_B7_IMAGENET1K_V1
- Fuente original del modelo (torchvision): https://github.com/pytorch/vision
- Paper de EfficientNet (referencia de la arquitectura): no disponible en la información proporcionada.

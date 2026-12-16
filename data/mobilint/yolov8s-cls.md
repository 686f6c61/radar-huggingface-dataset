# mobilint/YOLOv8s-cls

## Resumen

YOLOv8s-cls es una versión cuantizada del modelo de clasificación de imágenes YOLOv8s-cls de Ultralytics, publicada por Mobilint para su plataforma de aceleración ARIES-RB. El modelo original es una red convolucional de la familia YOLOv8 en su variante "small" adaptada a la tarea de clasificación de imágenes (no detección), y esta publicación la distribuye en formato MXQv7, un formato propietario de Mobilint pensado para compilar y ejecutar la red sobre su hardware.

El repositorio incluye el artefacto compilado (`aries-rb/`) junto con los metadatos de la release check 1.5.1, que reporta una precisión top-1 de 0,73494 sobre las 50 000 imágenes de validación de ImageNet, con una retención del 99,69 % respecto al modelo de referencia. El peso del artefacto es de 6 894 950 bytes (aproximadamente 6,9 MB), lo que refleja la cuantización aplicada.

Su relevancia es acotada: no es un modelo para uso general en inferencia estándar (PyTorch, ONNX Runtime, llama.cpp), sino un artefacto de despliegue específico para el SDK de Mobilint y sus modos de ejecución `single`, `multi`, `global4` y `global8`. Resulta útil para quienes integran clasificación de imágenes en dispositivos con aceleradores ARIES-RB y necesitan una referencia validada de precisión tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (familia YOLOv8, variante small, cabeza de clasificación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | Cuantización asimétrica GPTAQ (variante `c0923-asym-gptaq`), formato MXQv7 |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES-RB); modelo base en Ultralytics/YOLOv8 |

## Arquitectura y entrenamiento

El modelo deriva de YOLOv8s-cls de Ultralytics, una red convolucional de la familia YOLOv8 configurada para clasificación de imágenes en lugar de detección. La variante "s" (small) reduce el número de canales y bloques respecto a las variantes m, l y x, lo que da lugar a un modelo compacto adecuado para inferencia en el borde. La model card no detalla la composición del dataset de entrenamiento original ni el número de épocas o tokens; esa información corresponde al repositorio de Ultralytics.

La aportación de Mobilint es la cuantización y compilación del modelo al formato MXQv7, con la variante `c0923-asym-gptaq` (cuantización asimétrica con GPTAQ). El artefacto compilado ocupa 6 894 950 bytes y soporta cuatro modos de ejecución del core: `single`, `multi`, `global4` y `global8`. La release check 1.5.1 (run `20261205T101902Z-77304798`, toolchain `2ce0bc8a4676`) valida el modelo sobre ImageNet con 50 000 muestras y reporta una retención de precisión top-1 del 99,69 % respecto al modelo sin cuantizar, lo que indica una degradación mínima por la cuantización.

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet (top-1 reportado de 0,73494).
- Inferencia optimizada para el acelerador ARIES-RB de Mobilint mediante el SDK `mobilint`.
- Ejecución en cuatro modos de core (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el reparto de cómputo entre núcleos.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión y clasificación.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos con acelerador ARIES-RB: el artefacto MXQv7 está compilado para ese hardware y se ejecuta mediante el SDK `mobilint`, por lo que es adecuado para sistemas embebidos donde no se quiere desplegar un runtime genérico.
- Filtrado previo en pipelines de visión: usar la clasificación top-1/top-k para descartar o etiquetar imágenes antes de enviarlas a un modelo de detección o a un VLM, reduciendo el coste computacional aguas abajo.
- Organización automática de bibliotecas de imágenes: etiquetado masivo de fotografías en las 1 000 clases de ImageNet para indexación y búsqueda.
- Control de calidad en línea de producción: clasificación de piezas o productos en cámara industrial cuando las categorías de interés coinciden con las clases de ImageNet o se ha reentrenado la cabeza.
- Moderación de contenido basada en categorías visuales: primera pasada de clasificación para marcar imágenes que requieren revisión humana o un modelo más específico.
- Benchmark de cuantización en hardware Mobilint: el modelo sirve como referencia validada (retención del 99,69 %) para comparar el impacto de distintas configuraciones de cuantización y modos de core en ARIES-RB.
- Prototipado de clasificación de bajo consumo: al ocupar menos de 7 MB el artefacto compilado, es viable en dispositivos con memoria muy limitada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet (val, 50 000 muestras) | Top-1 accuracy | 0,73494 |
| ImageNet (val, 50 000 muestras) | Retencion top-1 vs. modelo base | 99,69 % |

Datos de la release check 1.5.1 (run `20261205T101902Z-77304798`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de otros benchmarks ni comparativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 ocupa 6,9 MB, pero el consumo real depende del acelerador ARIES-RB y del modo de core seleccionado.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está compilado para el acelerador ARIES-RB de Mobilint, no para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 no es ejecutable en GPUs estándar sin el toolchain de Mobilint.
- Opciones de despliegue: SDK `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se indica soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8s-cls | no disponible | no aplica | Top-1 ImageNet 0,73494 | AGPL-3.0 | Hugging Face (formato MXQv7) |
| Ultralytics/YOLOv8s-cls (base) | no disponible | no aplica | no disponible en la información | AGPL-3.0 | Ultralytics / Hugging Face |
| Otras variantes YOLOv8-cls (m, l, x) | no disponible | no aplica | no disponible en la información | AGPL-3.0 | Ultralytics |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de clasificación de imágenes (ResNet, EfficientNet, ViT). La comparación más directa es con el propio modelo base de Ultralytics, del que esta publicación es una versión cuantizada con una retención del 99,69 % en top-1.

## Limitaciones y advertencias

- El formato MXQv7 es propietario de Mobilint y requiere el SDK `mobilint` y hardware ARIES-RB; no es portable a runtimes estándar como ONNX Runtime, PyTorch o TensorFlow.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios de red puede requerir la publicación del código fuente del servicio que integra el modelo. Es un caveat importante para uso comercial cerrado.
- El modelo clasifica únicamente en las 1 000 clases de ImageNet; no cubre categorías fuera de ese conjunto sin reentrenamiento.
- No se documentan sesgos específicos, pero al derivar de ImageNet hereda los sesgos de etiquetado y de distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La información sobre parámetros, latencia y throughput no está disponible en la model card, lo que dificulta planificar despliegues sin probar el artefacto en el hardware objetivo.
- El repositorio tiene 25 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8s-cls
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLOv8s_cls
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics

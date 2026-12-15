# mobilint/spnasnet_100_rmsp_in1k

## Resumen

`mobilint/spnasnet_100_rmsp_in1k` es una conversión y validación del conocido clasificador de imágenes SPNASNet-100 (Single-Path NAS, familia EfficientNet-like) originalmente publicado por `timm` (Hugging Face pytorch-image-models) y entrenado sobre ImageNet-1k. El repositorio lo publica Mobilint como artefacto empaquetado en su formato propietario MXQv7 (`aries-rb/`) para su toolchain de compilación de modelos y aceleradores, no como pesos estándar de PyTorch.

El modelo resuelve clasificación de imágenes a 1.000 clases con un backbone convolucional muy ligero (unos 5,4 MB de pesos en el artefacto empaquetado), lo que lo hace adecuado para inferencia en el borde. La relevancia de esta ficha es que documenta la reproducibilidad: incluye un release check con precisión top-1 de 0,73826 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,65 % respecto al checkpoint original, y un SHA-256 verificable.

No aporta innovaciones de arquitectura propias; su valor está en la validación numérica y en la disponibilidad de modos de ejecución (`single`, `multi`, `global4`, `global8`) para distintos esquemas de paralelismo o cuantización en hardware Mobilint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN de búsqueda neuronal (SPNASNet-100, Single-Path NAS, familia EfficientNet-like) |
| Parámetros totales | no disponible en la información proporcionada (artefacto MXQ de 5.423.722 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen única) |
| Tipos de cuantización | no disponible (formato MXQv7 propietario; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (etiquetas de clase en inglés, derivadas de ImageNet-1k) |
| Licencia | Apache-2.0 (código timm Apache-2.0; model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); el checkpoint upstream es PyTorch/timm |

## Arquitectura y entrenamiento

SPNASNet-100 es una red convolucional descubierta mediante Single-Path NAS, una técnica de búsqueda de arquitectura que colapsa el espacio de búsqueda en una única superred y reduce el coste de búsqueda frente a métodos como DARTS. La arquitectura resultante sigue el patrón de EfficientNet: bloques MBConv con expansión, depthwise separable convolutions, squeeze-and-excitation y conexiones residuales, con escalado compuesto de profundidad, ancho y resolución. El modelo original se entrenó con recetas de `timm` sobre ImageNet-1k (1,28 millones de imágenes de entrenamiento, 1.000 clases), con aumentos estándar (RandAugment, Mixup/CutMix según receta) y sin datos adicionales.

La contribución de este repositorio no es el entrenamiento sino la conversión: el checkpoint de `timm` se compila a MXQv7 mediante el toolchain de Mobilint (hash `2ce0bc8a4676`, release 1.5.1) y se reevalúa sobre el conjunto de validación completo de ImageNet. El release check reporta top-1 = 0,73826 con 50.000 muestras, lo que supone una retención del 99,65 % frente al modelo de referencia, es decir, una degradación de aproximadamente 0,26 puntos porcentuales atribuible al pipeline de compilación y cuantización.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 = 0,73826 en validación).
- Inferencia de imagen única (no hay procesamiento de vídeo, texto ni audio).
- Ejecución en cuatro modos declarados: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de agregación o paralelismo en el runtime de Mobilint.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento ni etiquetas think.
- No incluye visión generativa, detección de objetos ni segmentación; únicamente etiquetado de clase a nivel de imagen.

## Casos de uso

- Filtrado y moderación de imágenes en el borde: el modelo clasifica cada imagen en una de las 1.000 clases de ImageNet con un artefacto de 5,4 MB, lo que permite descartar o etiquetar contenido en dispositivos con recursos limitados antes de enviarlo a un servidor.
- Clasificación en cámaras inteligentes y dispositivos IoT: al ser un CNN ligero con modos `single`/`multi`, encaja en SoCs con acelerador NPU donde no cabe un ViT o un ResNet-50 completo.
- Etiquetado automático de datasets: se puede usar como preetiquetador para generar clases iniciales sobre grandes colecciones de imágenes antes de una revisión humana, aprovechando la ventana de 1.000 clases de ImageNet.
- Control de calidad en líneas de producción: clasificación de piezas o productos en categorías visuales predefinidas, con latencia baja y sin dependencia de GPU de servidor.
- Búsqueda y organización de bibliotecas de imágenes: indexación por clase para ordenar o recuperar fotos en aplicaciones de gestión documental o archivos fotográficos.
- Componente de pipeline de visión en sistemas embebidos: como extractor o clasificador previo en una cadena mayor (por ejemplo, filtrar imágenes candidatas antes de un modelo más pesado de detección o captioning).
- Validación de despliegues en hardware Mobilint: el repositorio sirve como referencia reproducible (SHA-256 y release check) para verificar que el toolchain de compilación MXQv7 produce resultados consistentes en un modelo conocido.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,73826 | 50.000 muestras (val) | Release check 1.5.1, run `20261205T111608Z-9c9e15c0` |
| ImageNet-1k | Retención top-1 | 99,6517 % | 50.000 muestras | Respecto al checkpoint upstream |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 5.423.722 bytes (unos 5,4 MB), por lo que el peso en memoria es mínimo.
- GPU recomendadas: no disponible. El formato MXQv7 y la librería `mobilint` apuntan a aceleradores Mobilint (familia `aries-rb`), no a GPU de propósito general.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio no publica pesos en GGUF, safetensors ni ONNX utilizable directamente, solo el artefacto MXQv7.
- Opciones de despliegue: runtime y toolchain de Mobilint (librería `mobilint`, formato MXQv7). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/spnasnet_100_rmsp_in1k | no disponible (artefacto 5,4 MB) | imagen 224×224 (receta timm) | 0,73826 (medido en este repo) | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/spnasnet_100.rmsp_in1k | ~2,4 M (referencia SPNASNet-100) | imagen 224×224 | no disponible en la información | Apache-2.0 | Hugging Face, PyTorch |
| EfficientNet-B0 | ~5,3 M | imagen 224×224 | no disponible en la información | Apache-2.0 (timm) | Hugging Face, PyTorch |
| MobileNetV3-Small | ~2,5 M | imagen 224×224 | no disponible en la información | Apache-2.0 (timm) | Hugging Face, PyTorch |

Nota: los recuentos de parámetros de las alternativas son valores de referencia de la literatura y no se han verificado en la información proporcionada; la precisión de las alternativas no se incluye para no inventar cifras.

## Limitaciones y advertencias

- El artefacto está en formato propietario MXQv7 y depende de la librería `mobilint`; no es directamente cargable con PyTorch, ONNX Runtime o TensorFlow. Para uso fuera del ecosistema Mobilint hay que recurrir al checkpoint original de `timm`.
- La precisión reportada (0,73826) corresponde a un release check concreto (toolchain `2ce0bc8a4676`, release 1.5.1); cambios de versión del toolchain pueden alterar el resultado.
- El modelo está limitado a las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario ni detecta múltiples objetos por imagen.
- Riesgo de sesgo heredado de ImageNet-1k: desequilibrios de clase, sesgos geográficos y culturales en las etiquetas.
- Riesgo de alucinación en el sentido de clasificaciones erróneas confiadas: al ser un clasificador cerrado, siempre asigna una de las 1.000 clases aunque la imagen no pertenezca a ninguna.
- La model card no registra términos de uso del dataset de entrenamiento (ImageNet-1k); para uso comercial conviene revisar las condiciones de ImageNet además de la licencia Apache-2.0 del código y del checkpoint.
- No se documentan métricas de calibración, robustez ante corrupción ni rendimiento en dominios distintos de ImageNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño de repo reportado es 0.0 GB, lo que sugiere que el artefacto puede no estar materializado en el repositorio de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/spnasnet_100_rmsp_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/spnasnet_100.rmsp_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/spnasnet_100_rmsp_in1k

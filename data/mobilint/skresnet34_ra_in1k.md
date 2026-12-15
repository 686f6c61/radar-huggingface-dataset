# mobilint/skresnet34_ra_in1k

## Resumen

`skresnet34_ra_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes `skresnet34.ra_in1k` del repositorio `timm` (pytorch-image-models), publicado por Mobilint en formato MXQv7 para su plataforma de inferencia Aries-RB. Se trata de una red convolucional ResNet-34 con atención selectiva por kernel (Selective Kernel, SK), entrenada sobre ImageNet-1k con el esquema de entrenamiento `ra_in1k` (RandAugment, receta estándar de timm) y sin cabeza de clasificación reentrenada para otra tarea.

El modelo no es un modelo generativo ni un transformer: es un clasificador de imágenes de 1.000 clases de ImageNet, pensado para ejecutarse en el hardware/acelerador de Mobilint mediante su toolchain. Su relevancia es acotada: sirve como referencia reproducible de un backbone CNN clásico con precisión top-1 de 0,7652 sobre las 50.000 imágenes de validación de ImageNet, empaquetado con verificación de integridad (SHA-256) y modos de ejecución predefinidos.

La ficha se limita a los datos publicados en la model card y en el JSON de release check; cualquier dato no presente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-34 con atención selectiva por kernel (SK-ResNet34), familia `skresnet` de timm |
| Parametros totales | no disponible (el tamaño del artefacto empaquetado es de 33.795.162 bytes, no equivale al número de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el formato de artefacto es MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el tag de la ficha incluye `onnx` |
| Tarea | Clasificación de imágenes (ImageNet-1k, 1.000 clases) |
| Resolución de entrada | no disponible en la información proporcionada |
| Tamaño del repositorio | 0.0 GB (según la ficha de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura corresponde a una ResNet-34 modificada con bloques de atención selectiva por kernel (Selective Kernel Convolution), que aplican múltiples ramas convolucionales de distinto tamaño de kernel y fusionan sus salidas mediante un mecanismo de atención. El modelo procede del zoo de `timm` bajo el identificador `skresnet34.ra_in1k`, donde `ra_in1k` indica entrenamiento sobre ImageNet-1k con la receta RandAugment de timm.

El dataset de entrenamiento declarado en la model card es ImageNet-1k. No se especifican el número de épocas, el tamaño de lote, la composición exacta del dataset ni si hubo técnicas de regularización adicionales (mixup, cutmix, etc.) más allá de lo implícito en la receta `ra_in1k`. Tampoco se documenta el proceso de conversión a MXQv7 ni las transformaciones aplicadas al grafo para los modos `single`, `multi`, `global4` y `global8`.

La publicación incluye verificación de release: release check 1.5.1, run `20261205T111608Z-0c6c1b89`, toolchain `2ce0bc8a4676`, con SHA-256 `b78c7972dcfbb3b04cecac251dcc1974547a3759a8b4d872a2c7e8bd68d4bbd6` y un tamaño de artefacto de 33.795.162 bytes. Se reporta una retención de precisión top-1 del 99,47 % respecto al modelo de referencia, lo que indica que la conversión introduce una pérdida mínima de exactitud.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales (backbone CNN) si se usa sin la cabeza de clasificación, aunque la model card no documenta explícitamente esta modalidad.
- Ejecución en la plataforma Aries-RB de Mobilint con cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de capacidades de audio o vídeo.
- No se documentan capacidades de detección, segmentación ni visión-lenguaje.

## Casos de uso

- Clasificación de imágenes en el borde (edge): el modelo, con 33,8 MB de artefacto, es adecuado para dispositivos con memoria limitada donde se necesita etiquetar imágenes en 1.000 categorías sin conexión a la nube.
- Filtrado y moderación de contenido visual: como clasificador ImageNet puede usarse como primera etapa para descartar o etiquetar imágenes en pipelines de moderación, combinado con un clasificador específico de contenido sensible.
- Etiquetado automático de conjuntos de datos: generación de etiquetas ImageNet para preentrenar o curar datasets internos antes de un ajuste fino posterior.
- Benchmark de hardware y toolchain: el modelo sirve como referencia reproducible (top-1 0,7652 sobre 50.000 muestras) para validar el rendimiento de la plataforma Aries-RB y comparar los modos `single`, `multi`, `global4` y `global8`.
- Extracción de características para búsqueda visual: usar las activaciones del backbone como embedding para recuperación de imágenes por similitud, aunque requiere validar la capa de salida elegida.
- Clasificación en aplicaciones de inventario o control de calidad: categorización de productos o piezas en las clases genéricas de ImageNet como paso previo a un clasificador especializado.
- Prototipado de visión por computador: punto de partida para transferencia de aprendizaje en tareas downstream con datasets propios.

## Benchmarks y rendimiento

Los únicos datos publicados en la información proporcionada son los del release check de Mobilint sobre ImageNet (50.000 muestras de validación):

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,7652 |
| Protocolo | `imagenet/imagenet-top1@1` |
| Conjunto de evaluación | `imagenet/val/all-50000` |
| Retención de top-1 respecto al modelo de referencia | 99,4748 % |
| Release check | 1.5.1, run `20261205T111608Z-0c6c1b89`, toolchain `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 33.795.162 bytes (aproximadamente 32,2 MiB), lo que sugiere un requisito de memoria muy bajo, pero no se documenta el consumo real en ejecución.
- GPU recomendadas: no disponible. El modelo está empaquetado para la plataforma Aries-RB de Mobilint; no se indica compatibilidad con GPUs convencionales (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: toolchain de Mobilint para Aries-RB con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, aunque la ficha incluye el tag `onnx`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información proporcionada. Como referencia de categoría, el modelo pertenece a la familia de backbones CNN de timm para clasificación ImageNet-1k (ResNet, SK-ResNet, EfficientNet, ConvNeXt), pero no se dispone de cifras de esos modelos en esta ficha para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skresnet34_ra_in1k (Mobilint, MXQv7) | no disponible | no aplica | 0,7652 | Apache-2.0 | Hugging Face (mobilint/skresnet34_ra_in1k) |
| skresnet34.ra_in1k (timm, referencia) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm/skresnet34.ra_in1k) |
| Alternativas CNN de timm | no disponible | no aplica | no disponible | variable | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y representación de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el clasificador puede asignar una de las 1.000 clases con alta confianza a imágenes fuera de distribución; no se documenta calibración ni umbral de rechazo.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de timm sigue siendo aplicable y la publicación no concede derechos adicionales. No se registró un análisis de los términos del dataset ImageNet-1k en el onboarding.
- Caveat para producción: el modelo está empaquetado en formato MXQv7 para la plataforma Aries-RB; no se garantiza su ejecución fuera de ese toolchain. La ficha de Hugging Face muestra 0 descargas y 0 likes, y el tamaño del repositorio es 0.0 GB, lo que sugiere que el artefacto puede no estar alojado íntegramente en el repo o que la ficha es reciente.
- No se documenta la resolución de entrada, las transformaciones de preprocesado ni el mapeo exacto de índices a nombres de clase; para producción habría que recuperarlos del repositorio de timm.
- El campo `variant` del JSON (`vision-preset-reeval-a1-setcal`) sugiere una revaluación con calibración de conjunto, pero no se detalla el procedimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/skresnet34_ra_in1k
- Modelo upstream en timm: https://huggingface.co/timm/skresnet34.ra_in1k/blob/d2a81d9e9e1770dadf562bd93dfc579414b000dc/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/skresnet34_ra_in1k

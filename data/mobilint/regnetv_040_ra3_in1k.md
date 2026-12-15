# mobilint/regnetv_040_ra3_in1k

## Resumen

`regnetv_040_ra3_in1k` es un modelo de clasificación de imágenes basado en la familia RegNetV (RegNet con convoluciones invertidas y atención de canal) publicado por Mobilint en formato ONNX/MXQ para su runtime `mobilint` y sus aceleradores Aries-RB. El modelo procede del checkpoint `timm/regnetv_040.ra3_in1k` de la librería `pytorch-image-models` (timm), reempaquetado y validado por Mobilint para su despliegue en inferencia.

Se trata de un clasificador de 1000 clases entrenado sobre ImageNet-1k con receta de aumento de datos y regularización `ra3` (RandAugment, mixup, cutmix y otras). La publicación incluye una verificación de release (release check 1.5.1) con precisión top-1 de 0,82536 sobre las 50 000 imágenes de validación de ImageNet, y una retención del 99,2 % respecto al modelo de referencia.

Su relevancia es práctica: no es un modelo de propósito general ni un LLM, sino un artefacto de inferencia optimizado y verificado, pensado para integración en pipelines de visión por computador sobre hardware específico. El repositorio ocupa unos 0,1 GB y el binario MXQ pesa 69 748 717 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetV (familia RegNet con convoluciones invertidas y atención de canal), variante `040` con receta `ra3` |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | No disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (runtime `mobilint`); origen en timm/ONNX |
| Tarea | Clasificacion de imagenes (ImageNet-1k, 1000 clases) |
| Tamano del binario | 69 748 717 bytes (~0,1 GB) |
| SHA-256 | `5448fe39f55e92b2fac367df968e6a48e41c9f0a188594962806f5f9f9af5483` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia RegNetV, una variante de RegNet que introduce convoluciones invertidas y mecanismos de atención de canal, manteniendo el diseño parametrizado por ancho y profundidad característico de RegNet. La variante `040` indica el tamaño dentro de la familia, y la receta `ra3` corresponde al esquema de entrenamiento con aumentos de datos agresivos y regularización empleado en timm (RandAugment, mixup, cutmix y label smoothing, entre otros).

El entrenamiento se realizó sobre ImageNet-1k según la model card de origen. No se dispone en la informacion proporcionada del número exacto de épocas, del número de tokens (no aplica) ni de detalles sobre el dataset más allá de la referencia a ImageNet-1k. Tampoco se documenta el uso de RLHF o DPO, que no son habituales en modelos de clasificación de imágenes.

La innovación destacable de esta publicación no es arquitectónica, sino de despliegue: Mobilint reempaqueta el checkpoint en formato MXQv7 y lo valida con su toolchain (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T111608Z-720ef4e4`) sobre las 50 000 muestras de validación de ImageNet, reportando una retención del 99,2043 % en top-1 respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Inferencia en modo `single`, `multi`, `global4` y `global8`, según el esquema de compilación `all`.
- Ejecución sobre runtime `mobilint` y aceleradores Aries-RB.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo se carga en formato MXQv7 y se ejecuta con el runtime `mobilint`, aprovechando los modos `single`/`multi`/`global4`/`global8` para ajustar el paralelismo según el número de aceleradores disponibles.
- Etiquetado automático de catálogos de producto: con 1000 clases de ImageNet, puede preclasificar imágenes de inventario y reducir el trabajo manual de anotación antes de un reetiquetado fino.
- Filtrado y moderación de contenido visual: como primera etapa de un pipeline, descarta o marca imágenes por categoría antes de pasar a modelos más costosos.
- Sistemas de visión embebidos: el tamaño reducido del binario (~70 MB) y la orientación a aceleradores específicos lo hacen adecuado para dispositivos con presupuesto de memoria limitado.
- Benchmark de referencia para validación de toolchains: al incluir métricas de release check y hashes de datos de evaluación, sirve para verificar que una nueva versión del compilador o runtime no degrada la precisión.
- Componente de extracción de características en pipelines de búsqueda visual: la salida del backbone puede reutilizarse como representación para indexación y recuperación de imágenes.
- Pruebas de regresión en CI: el par (SHA-256 del binario, top-1 de 0,82536 sobre ImageNet val) permite comparar ejecuciones y detectar regresiones numéricas tras cambios en el runtime.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,82536 | ImageNet val | 50 000 |
| Retencion top-1 | 99,2043 % | ImageNet val | 50 000 |

Los datos provienen del release check 1.5.1 (run `20261205T111608Z-720ef4e4`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El binario MXQv7 ocupa ~70 MB, por lo que el peso en memoria es reducido, pero no se documenta el pico de memoria de activaciones.
- GPU recomendadas: el modelo está orientado a aceleradores Aries-RB de Mobilint a través del runtime `mobilint`. No se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: no disponible; la publicación no declara soporte para CUDA ni para GPUs de consumo.
- Opciones de despliegue: runtime `mobilint` con formato MXQv7 y modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/regnetv_040_ra3_in1k` | No disponible | No aplica | 0,82536 (release check) | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/regnetv_040.ra3_in1k` | No disponible en esta ficha | No aplica | No disponible en esta ficha | Apache-2.0 | Hugging Face, timm |
| Otras variantes RegNet de timm | No disponible | No aplica | No disponible | Apache-2.0 | Hugging Face, timm |

La comparativa se limita al modelo de origen en timm, ya que la informacion proporcionada no incluye métricas de alternativas como ResNet, EfficientNet o ConvNeXt. No se dispone de datos suficientes para establecer comparaciones numéricas con esos modelos.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1000 clases de ImageNet-1k: no generaliza a categorías fuera de ese conjunto sin reentrenamiento o ajuste fino.
- Riesgo de sesgo heredado de ImageNet-1k: la distribución del dataset condiciona el rendimiento en dominios alejados (imágenes médicas, satelitales, etc.).
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de timm sigue siendo aplicable y esta publicación no concede derechos adicionales.
- No se registraron términos de dataset en el onboarding; el entrenamiento se realizó sobre ImageNet-1k según la model card, pero no consta una revisión de términos del dataset.
- El despliegue está atado al runtime `mobilint` y al formato MXQv7; no se documenta compatibilidad con ONNX Runtime, PyTorch o TensorRT en esta publicación.
- No se documentan métricas de calibración, robustez ante corrupción ni comportamiento fuera de distribución.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetv_040_ra3_in1k
- Checkpoint de origen en timm: https://huggingface.co/timm/regnetv_040.ra3_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetv_040_ra3_in1k

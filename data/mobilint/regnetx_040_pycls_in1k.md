# mobilint/regnetx_040_pycls_in1k

## Resumen

`regnetx_040_pycls_in1k` es un modelo de clasificación de imágenes basado en la arquitectura RegNetX, originalmente entrenado en ImageNet-1k y publicado por el equipo de `timm` (PyTorch Image Models). Esta ficha corresponde a la versión redistribuida por Mobilint, que empaqueta el checkpoint en formato ONNX/MXQ para su despliegue en aceleradores NPU de la familia Aries-RB.

El modelo resuelve la tarea de clasificación de imágenes a nivel de imagen completa (top-1/top-5 sobre las 1000 clases de ImageNet). RegNetX-400MF es una variante compacta del diseño RegNet, que sistematiza el diseño de redes neuronales mediante un espacio de búsqueda paramétrico basado en anchura, profundidad y resolución.

Su relevancia radica en que Mobilint publica una versión optimizada y verificada (release check 1.5.1) con precisión top-1 de 0,785 en el conjunto de validación completo de ImageNet (50 000 muestras), junto con hashes SHA-256 y modos de ejecución documentados para su toolchain de compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (variante 400MF, familia RegNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (checkpoint); codigo de timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX empaquetado por Mobilint); tamano 101 426 173 bytes (~96,7 MiB) |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

RegNetX es una familia de redes convolucionales definida mediante un espacio de diseño paramétrico: en lugar de buscar manualmente profundidad y anchura, se parametriza la red con un conjunto reducido de hiperparámetros (anchura inicial, pendiente de crecimiento, profundidad total y tamaño de grupo). RegNetX-400MF corresponde a la variante de ~400 megaflops (~6,7M parámetros en la versión estándar de timm, aunque el dato exacto no se declara en esta ficha).

El entrenamiento se realizó sobre ImageNet-1k con el pipeline estándar de `timm` (preprocesado con recorte aleatorio, aumento de datos y optimizador SGD/AdamW según la receta de `pycls`). No se documentan en la información proporcionada detalles sobre número de épocas, composición exacta del dataset, uso de RLHF/DPO (no aplica en clasificación) ni innovaciones técnicas específicas de esta redistribución.

La versión de Mobilint añade un proceso de compilación (`compile.inference_scheme: all`) y verificación de release con toolchain hash `2ce0bc8a4676`, orientado a ejecución en NPU Aries-RB.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet (top-1 y top-5).
- Inferencia optimizada para aceleradores NPU Aries-RB de Mobilint.
- Modos de ejecución configurables: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).
- No dispone de visión generativa ni de descripción de imágenes; solo etiquetado clasificatorio.

## Casos de uso

- Clasificación de imágenes en producción con NPU: el modelo se despliega en aceleradores Aries-RB mediante el toolchain de Mobilint, con modos `single`/`multi` para ajustar el paralelismo según el hardware disponible.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes en pipelines de ingesta para detectar categorías (por ejemplo, objetos o escenas) antes de un análisis más costoso.
- Etiquetado automático de datasets: generación de etiquetas top-1/top-5 sobre grandes volúmenes de imágenes para preanotación en proyectos de visión por computador.
- Sistemas de recuperación visual: uso del clasificador como extractor de etiquetas para indexar imágenes en motores de búsqueda o catálogos.
- Edge computing y dispositivos embebidos: al ser un modelo compacto (~97 MiB en MXQv7) y con modos de ejecución ligeros, es adecuado para inferencia en dispositivos con recursos limitados.
- Validación de pipelines de compilación: el modelo sirve como referencia (release check) para verificar que el toolchain de Mobilint produce resultados correctos (top-1 0,78502 sobre ImageNet val).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,78502 | ImageNet val | 50 000 |
| Retention top-1 accuracy | 100,015 % | ImageNet val | 50 000 |

Datos procedentes del release check 1.5.1 (run `20261205T111608Z-8c81b1a4`, toolchain `2ce0bc8a4676`). No se han publicado resultados adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el checkpoint MXQv7 ocupa ~97 MiB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el modelo está orientado a NPU Aries-RB de Mobilint.
- Compatibilidad con GPU consumer: no confirmada en la información proporcionada (el formato MXQv7 es propietario; la versión original de timm en PyTorch sí puede ejecutarse en GPU consumer).
- Opciones de despliegue: toolchain de Mobilint (modos `single`, `multi`, `global4`, `global8`); la versión upstream de timm puede desplegarse con PyTorch, ONNX Runtime o TensorRT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnetx_040_pycls_in1k (Mobilint) | no disponible | imagen 224x224 (estándar ImageNet) | top-1 0,78502 (ImageNet val) | MIT (checkpoint) / Apache-2.0 (timm) | Hugging Face (mobilint) |
| regnetx_040.pycls_in1k (timm upstream) | ~6,7M (referencia timm) | imagen 224x224 | top-1 ~0,768 (referencia timm, no verificado en esta ficha) | MIT | Hugging Face (timm) |
| ResNet-50 (referencia clásica) | ~25,6M | imagen 224x224 | top-1 ~0,76-0,80 | BSD/Apache según versión | Amplia disponibilidad |

Nota: los datos de los modelos comparativos son referencias generales y no se han verificado en la información proporcionada; solo el resultado de `regnetx_040_pycls_in1k` (0,78502) está documentado en esta ficha.

## Limitaciones y advertencias

- Es un modelo de clasificación cerrado a las 1000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase, sesgos culturales y de representación).
- No disponible información sobre robustez ante perturbaciones, imágenes fuera de distribución o dominios distintos al de entrenamiento.
- El formato MXQv7 es propietario de Mobilint; la portabilidad a otros runtimes requiere conversión o uso de la versión upstream de timm.
- La licencia del checkpoint es MIT, pero el código de timm es Apache-2.0; para uso comercial conviene revisar ambas condiciones y los términos del dataset ImageNet-1k (no se registró finding de términos del dataset en el onboarding).
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- El modelo no incluye cabecera de detección, segmentación ni generación; su uso queda restringido a clasificación.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetx_040_pycls_in1k
- Repositorio de modelos Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetx_040_pycls_in1k
- Upstream timm (checkpoint original): https://huggingface.co/timm/regnetx_040.pycls_in1k/tree/d3daf9cd2636c1ceca290e0ca3ce6108b84f2e35
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE

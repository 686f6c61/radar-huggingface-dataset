# mobilint/resnet50_gn_a1h_in1k

## Resumen

`mobilint/resnet50_gn_a1h_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes ResNet-50 con Group Normalization y receta de entrenamiento A1H sobre ImageNet-1k, originalmente publicado por el proyecto `timm` (PyTorch Image Models) de Hugging Face. Mobilint lo redistribuye en su formato propietario MXQv7, orientado a su toolchain de compilación y a su acelerador Aries-RB, con modos de ejecución `single`, `multi`, `global4` y `global8`.

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia es de tipo práctico: no es un modelo nuevo, sino un artefacto de despliegue verificado (release check 1.5.1) que permite ejecutar un backbone CNN estándar en hardware de Mobilint con métricas reproducibles. En la evaluación de 50.000 muestras de ImageNet val reporta una top-1 accuracy de 0,79704, con una retención del 98,14 % respecto al checkpoint de referencia.

El repositorio ocupa 0,1 GB y el fichero MXQ pesa 87.970.654 bytes (SHA-256 `c7a41025e6facc096fa608445fbb7810a36b2f190af5651f953679f20e022a66`). No hay información sobre idiomas, ya que la tarea no es lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 con Group Normalization (CNN residual) |
| Parametros totales | no disponible (ResNet-50 estándar, del orden de 25 M, no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 compilado; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); origen timm en PyTorch |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50, red neuronal convolucional residual con bloques bottleneck y conexiones de identidad. La variante `gn` sustituye las Batch Normalization por Group Normalization, lo que reduce la dependencia del tamaño de batch y mejora la estabilidad en entrenamiento y en inferencia con lotes pequeños. La receta `a1h_in1k` corresponde a un conjunto de hiperparámetros de augmentación y regularización de la familia `timm` entrenado sobre ImageNet-1k.

No se dispone en la información proporcionada del número exacto de tokens o épocas, de la composición detallada del dataset (más allá de ImageNet-1k) ni de si hubo fases de ajuste adicionales. Tampoco se documentan innovaciones técnicas propias de Mobilint más allá de la compilación al formato MXQv7 con los cuatro modos de ejecución soportados. El artefacto se generó con el toolchain `2ce0bc8a4676` en el release check 1.5.1, ejecución `20261205T111608Z-94d69561`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales a partir de un backbone CNN estándar.
- Inferencia en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- Ejecución sobre el acelerador Aries-RB mediante la librería `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de visión generativo ni de salida en lenguaje natural: la salida es una distribución de probabilidad sobre clases.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo compilado en MXQv7 se ejecuta con la librería `mobilint` y devuelve la clase predicha entre 1.000 categorías, adecuado para escenarios de borde con acelerador dedicado.
- Etiquetado automático de catálogos de producto: se usa como clasificador previo para asignar categorías ImageNet a imágenes de inventario antes de un refinamiento con un modelo específico de dominio.
- Filtrado y moderación de contenido visual: como primera etapa de un pipeline, descartando o marcando imágenes por clase antes de enviarlas a un modelo más costoso.
- Extracción de features para búsqueda visual: las activaciones del backbone sirven como embedding para indexar y recuperar imágenes similares.
- Validación de pipelines de despliegue: el release check con 50.000 muestras y top-1 de 0,79704 permite verificar que la compilación y el runtime reproducen el rendimiento esperado tras cambios de toolchain.
- Benchmark de hardware: al ser un CNN bien conocido y con métrica pública, sirve para medir throughput y latencia del acelerador Aries-RB en los distintos modos (`single`, `multi`, `global4`, `global8`).
- Prototipado de visión en investigación: punto de partida reproducible con licencia Apache-2.0 para comparar variantes de normalización y recetas de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet | top-1 accuracy | 0,79704 | val, 50.000 muestras |
| ImageNet | retencion top-1 | 98,14 % | respecto al checkpoint de referencia |

No se han publicado resultados adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; el fichero MXQ ocupa 87,97 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: el artefacto está orientado al acelerador Aries-RB de Mobilint; no se documenta soporte para GPU convencionales en este repositorio.
- GPU de consumo: no disponible; no se indica compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: librería `mobilint` con el runtime de Aries-RB y los modos `single`, `multi`, `global4`, `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador CNN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet50_gn_a1h_in1k | no disponible (ResNet-50) | no aplica | top-1 0,79704 en ImageNet val | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/resnet50_gn.a1h_in1k | no disponible (ResNet-50) | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face, PyTorch |
| Otras variantes ResNet-50 de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint de origen de `timm`, del que este repositorio es una conversión. No se dispone de datos de benchmarks de los alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin reentrenamiento o ajuste.
- Riesgo de error en clases visualmente próximas y en imágenes con dominio distinto al de ImageNet (iluminación, ángulo, oclusión).
- No se documentan sesgos específicos, pero hereda los sesgos de ImageNet-1k en cuanto a distribución de clases y representación de escenarios.
- La licencia Apache-2.0 permite uso comercial; el README indica que la licencia upstream de `timm` sigue siendo aplicable y que la publicación no concede derechos adicionales.
- El formato MXQv7 es propietario de Mobilint: la portabilidad a otros runtimes no está garantizada.
- No se registraron términos de uso del dataset en el onboarding, lo que conviene verificar antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet50_gn_a1h_in1k
- Checkpoint de origen en timm: https://huggingface.co/timm/resnet50_gn.a1h_in1k
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet50_gn_a1h_in1k

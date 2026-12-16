# mobilint/YOLO26m-cls

## Resumen

YOLO26m-cls es una variante cuantizada y compilada para el acelerador ARIES-RB de Mobilint del modelo de clasificación de imágenes YOLO26m, desarrollado originalmente por Ultralytics. El repositorio publica los artefactos en formato MXQ (MXQv7) junto con los metadatos de la comprobación de release, que reporta una precisión top-1 de 0,7794 sobre el conjunto de validación completo de ImageNet (50 000 muestras).

El modelo no es un checkpoint entrenable en sentido tradicional: es un artefacto de despliegue orientado a la inferencia sobre hardware específico de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`. Su relevancia práctica reside en que permite ejecutar clasificación de imágenes con un modelo de la familia YOLO26 sobre el acelerador ARIES-RB con una retención de precisión del 99,81 % respecto al modelo de referencia, según los datos del propio autor.

La información pública disponible es limitada: no se detallan el número de parámetros, la arquitectura interna de la red, el conjunto de datos de entrenamiento ni los idiomas (no aplica, al ser un modelo de visión). Esta ficha recoge únicamente los datos verificables publicados en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificación de imágenes derivada de Ultralytics YOLO26 (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | Cuantización integrada en el formato MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQ (MXQv7) para el acelerador ARIES-RB; el repositorio incluye además artefactos ONNX según las etiquetas |

## Arquitectura y entrenamiento

El modelo base es Ultralytics/YOLO26, una red de la familia YOLO orientada a tareas de visión por computador, en este caso la cabeza de clasificación de imágenes (`-cls`). Mobilint publica una versión cuantizada y compilada para su acelerador ARIES-RB, con el artefacto principal en formato MXQv7 de 12 798 629 bytes (aproximadamente 12,2 MB) y hash SHA-256 `0609fa4ec47522e01abd15b069c4e6d244567030589b80a89d758c006d1295d5`.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, el uso de técnicas de ajuste fino o destilación, ni sobre innovaciones técnicas específicas de la variante cuantizada. La model card únicamente documenta el proceso de compilación (`inference_scheme: all`) y la evaluación posterior mediante la comprobación de release 1.5.1 (run `20261205T091500Z-74d6b70c`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificación de imágenes: asigna una clase a una imagen de entrada; evaluado sobre ImageNet con precisión top-1 de 0,7794.
- Ejecución en hardware ARIES-RB de Mobilint mediante el runtime `mobilint` y el formato MXQv7.
- Modos de ejecución configurables: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelización o reparto de carga en el acelerador.
- Compatibilidad con el ecosistema Ultralytics YOLO26 como modelo base.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe.
- No se documentan capacidades de detección, segmentación ni visión multimodal; la tarea declarada es exclusivamente `image-classification`.

## Casos de uso

- Clasificación de imágenes en el borde sobre ARIES-RB: el modelo está compilado específicamente para el acelerador de Mobilint, por lo que su uso principal es la inferencia de bajo consumo en dispositivos con ese hardware, aprovechando un artefacto de 12,2 MB.
- Filtrado y triaje de imágenes en pipelines de visión: clasificar imágenes entrantes por categoría antes de pasarlas a etapas más costosas (detección, OCR o revisión humana), con una precisión top-1 de 0,7794 en ImageNet como referencia.
- Control de calidad industrial: clasificar piezas o productos en categorías predefinidas mediante un modelo YOLO26 reentrenado y recompilado con el mismo flujo de release check que documenta Mobilint.
- Moderación de contenido visual: clasificación rápida de imágenes en categorías de contenido para decidir si requieren revisión adicional, aprovechando la latencia reducida de la inferencia sobre acelerador dedicado.
- Clasificación de especies, productos o escenas en aplicaciones móviles o embebidas: el tamaño reducido del artefacto (12,2 MB) facilita su despliegue en dispositivos con memoria limitada que integren ARIES-RB.
- Evaluación y validación de toolchains de cuantización: el repositorio sirve como referencia reproducible (hash de toolchain, run_id y conjunto de evaluación con hashes de anotaciones) para comparar la retención de precisión de nuevas versiones del compilador de Mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet | Top-1 accuracy | 0,7794 | ImageNet val, 50 000 muestras | Release check 1.5.1, run `20261205T091500Z-74d6b70c` |
| ImageNet | Retencion de top-1 | 99,81 % | ImageNet val, 50 000 muestras | Respecto al modelo de referencia, según `retention_percent` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- Hardware objetivo: acelerador ARIES-RB de Mobilint, con runtime `mobilint` y formato MXQv7.
- VRAM estimada: no disponible; el artefacto MXQ ocupa 12 798 629 bytes, pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: no aplica para el artefacto MXQ, que requiere ARIES-RB; para el modelo base YOLO26m-cls en GPU convencional no hay datos publicados en esta ficha.
- Compatibilidad con GPU de consumo: no disponible para el artefacto MXQ; el modelo base Ultralytics YOLO26 puede ejecutarse en GPU convencionales según la documentación de Ultralytics, pero no se detalla aquí.
- Opciones de despliegue: librería `mobilint` con los modos `single`, `multi`, `global4` y `global8`; el repositorio incluye artefactos ONNX según las etiquetas, lo que permitiría despliegue con runtimes ONNX estándar, aunque no se documenta el flujo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26m-cls | no disponible | no aplica | Top-1 ImageNet 0,7794 | AGPL-3.0 | Hugging Face, formato MXQ para ARIES-RB |
| Ultralytics/YOLO26 (modelo base) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Repositorio Ultralytics |
| Otras variantes YOLO26m-cls | no disponible | no aplica | no disponible | AGPL-3.0 | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría (por ejemplo, ResNet, EfficientNet o ViT de tamaño similar), ya que la información proporcionada no incluye sus métricas ni las de este modelo en un marco común.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o como servicio en red requiere analizar el cumplimiento de la licencia y, en su caso, obtener una licencia comercial de Ultralytics.
- Dependencia de hardware: el artefacto principal está compilado para ARIES-RB; no es directamente ejecutable en GPU o CPU convencionales sin recurrir a los artefactos ONNX o al modelo base.
- Precisión limitada: un top-1 de 0,7794 en ImageNet es inferior al de modelos de visión de mayor tamaño; puede no ser adecuado para tareas con requisitos estrictos de exactitud.
- Sesgos: no se documenta el conjunto de entrenamiento ni análisis de sesgos; al derivar de YOLO26 y evaluarse en ImageNet, hereda los sesgos de clase y dominio de esos datos.
- Riesgo de error en dominios fuera de distribución: no hay datos sobre robustez ante imágenes corruptas, dominios médicos, satelitales o de baja calidad.
- Documentación escasa: no se publican parámetros, arquitectura detallada, latencias ni curvas de cuantización, lo que dificulta la planificación de capacidad en producción.
- Advertencia de reproducibilidad: los resultados dependen de la versión del toolchain (`2ce0bc8a4676`) y del release check 1.5.1; versiones distintas del compilador pueden alterar la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26m-cls
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLO26m_cls
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLO26

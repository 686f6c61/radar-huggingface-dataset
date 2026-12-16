# mobilint/ConvFormer_B36

## Resumen

ConvFormer_B36 es una versión cuantizada y compilada del modelo de clasificación de imágenes ConvFormer-B36 de la librería `timm` (PyTorch Image Models), publicada por Mobilint. El modelo original es un híbrido de convoluciones y mecanismos de atención (arquitectura ConvFormer, derivada de la familia MetaFormer) entrenado sobre ImageNet-1k, y esta ficha corresponde a su empaquetado en formato MXQv7 para su despliegue en el runtime `aries-rb` de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia radica en que ofrece una versión ya cuantizada y verificada (release check 1.5.1) con una precisión top-1 de 0,84584 sobre las 50.000 muestras de validación de ImageNet, lo que supone una retención del 99,72 % respecto al modelo base. El repositorio ocupa 1,3 GB e incluye los artefactos ONNX/MXQ necesarios para inferencia en hardware compatible con el toolchain de Mobilint.

Al tratarse de un artefacto de despliegue derivado de un backbone de visión, no es un modelo generativo: no dispone de contexto textual, capacidades multilingües ni tool calling. Su uso está orientado a pipelines de visión por computador en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvFormer (hibrido convolucional + atencion, familia MetaFormer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modelo base cuantizado respecto a `timm/convformer_b36.sail_in1k` |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida textual) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), con artefactos ONNX; tamano del fichero MXQ 113.953.229 bytes |

## Arquitectura y entrenamiento

ConvFormer-B36 pertenece a la familia ConvFormer, una variante de MetaFormer en la que el token mixer combina operaciones convolucionales con mecanismos de atención. El modelo base `timm/convformer_b36.sail_in1k` fue entrenado sobre ImageNet-1k con la receta `sail_in1k` de `timm`, que emplea aumento de datos y regularización propios de esa configuración. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset de entrenamiento ni si hubo fases de ajuste adicionales.

La versión publicada por Mobilint no reentrena el modelo, sino que lo cuantiza y lo compila para el runtime `aries-rb`. El artefacto MXQv7 admite cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que corresponden a esquemas de compilación con distinto grado de paralelismo o agregación de operaciones. La verificación de release 1.5.1 (run `20261205T091501Z-0ab9d08e`, toolchain `2ce0bc8a4676`) reporta una retención de precisión top-1 del 99,72 % frente al modelo base, lo que indica una degradación mínima por cuantización.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) según el esquema de ejecución del runtime `aries-rb`.
- Ejecución mediante artefactos ONNX/MXQv7, orientada a despliegue en hardware compatible con el toolchain de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de salidas multimodales más allá de la etiqueta de clase predicha.

## Casos de uso

- Clasificación de imágenes en producción con hardware Mobilint: el artefacto MXQv7 está compilado para el runtime `aries-rb`, por lo que se integra directamente en pipelines de inferencia sobre aceleradores compatibles sin necesidad de reconvertir el modelo.
- Moderación de contenido visual: clasificar imágenes entrantes en categorías de ImageNet para filtrar o etiquetar contenido antes de su publicación en plataformas.
- Etiquetado automático de catálogos de producto: usar las predicciones top-1/top-k para asignar categorías a imágenes de inventario en comercio electrónico.
- Sistemas de búsqueda visual: emplear el backbone ConvFormer-B36 como extractor de características para indexar imágenes y recuperar resultados por similitud.
- Monitorización industrial: clasificar imágenes de cámaras en líneas de producción para detectar categorías de piezas o estados conocidos.
- Filtrado previo en datasets de entrenamiento: clasificar y depurar grandes volúmenes de imágenes antes de usarlas en el entrenamiento de otros modelos.
- Evaluación comparativa de cuantización: servir como referencia reproducible (release check 1.5.1, precisión top-1 0,84584 sobre 50.000 muestras) para medir la pérdida de precisión de distintas configuraciones de compilación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,84584 | Release check 1.5.1, run `20261205T091501Z-0ab9d08e` |
| Retencion frente al modelo base | Top-1 accuracy retention | 99,72 % | Respecto a `timm/convformer_b36.sail_in1k` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero MXQ ocupa 113.953.229 bytes (aproximadamente 114 MB), por lo que el peso en memoria del artefacto compilado es reducido, pero no se especifica el consumo total del runtime.
- GPU recomendadas: no disponibles; el modelo está orientado al runtime `aries-rb` de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con artefactos MXQv7; también se incluyen artefactos ONNX, lo que permitiría ejecución mediante runtimes ONNX estándar (ONNX Runtime), aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvFormer_B36 (esta ficha) | no disponible | no aplica | Top-1 0,84584 en ImageNet (50.000 muestras) | apache-2.0 | Hugging Face (`mobilint/ConvFormer_B36`) |
| `timm/convformer_b36.sail_in1k` (modelo base) | no disponible | no aplica | No disponible en la información proporcionada | apache-2.0 | Hugging Face / `timm` |
| Otras variantes ConvFormer de `timm` (p. ej. B18, B24) | no disponible | no aplica | No disponible | apache-2.0 | Hugging Face / `timm` |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas de otras familias (por ejemplo, ViT o Swin) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto ni responde a instrucciones; no debe emplearse en tareas de lenguaje.
- La precisión reportada (0,84584 top-1) corresponde a un único protocolo de evaluación (ImageNet val, 50.000 muestras); no hay datos de robustez ante dominios desplazados, imágenes corruptas o clases fuera de ImageNet.
- Los sesgos del modelo base `timm/convformer_b36.sail_in1k` (sesgos de clase, género, etnia o contexto presentes en ImageNet) se heredan y no se documentan en la ficha.
- Riesgo de clasificación errónea en imágenes ambiguas o fuera de distribución; no se documenta calibración de confianza ni umbrales recomendados.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto MXQv7 está ligado al runtime `aries-rb` de Mobilint; la portabilidad a otros entornos depende de los artefactos ONNX incluidos y no está documentada.
- El modelo está cuantizado: aunque la retención de precisión es del 99,72 %, puede haber degradación en casos límite no reflejada en la métrica agregada.
- No se especifican los requisitos de hardware ni el soporte de los cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) en cada dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ConvFormer_B36
- Repositorio de artefactos de Mobilint (model-arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ConvFormer_B36
- Modelo base en `timm` (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models

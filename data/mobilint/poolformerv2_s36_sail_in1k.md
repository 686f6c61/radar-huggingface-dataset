# mobilint/poolformerv2_s36_sail_in1k

## Resumen

`mobilint/poolformerv2_s36_sail_in1k` es una conversión al formato MXQv7 del checkpoint `timm/poolformerv2_s36.sail_in1k`, un clasificador de imágenes basado en la arquitectura PoolFormerV2 (variante S36) entrenada sobre ImageNet-1k. Lo publica Mobilint dentro de su colección `mblt-model-arxiv`, cuyo objetivo es distribuir pesos ya compilados y verificados para su toolchain de inferencia (release check 1.5.1, toolchain `2ce0bc8a4676`).

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet con una precisión top-1 de 0,81204 medida sobre las 50.000 muestras del conjunto de validación, y una retención de precisión del 99,56 % respecto al checkpoint original tras la conversión. Es relevante porque permite desplegar un backbone de visión con licencia Apache-2.0 en el runtime de Mobilint sin reentrenar, y porque PoolFormerV2 sustituye la autoatención por operaciones de pooling, lo que reduce el coste computacional frente a transformers de visión equivalentes.

El repositorio ocupa 0,1 GB y el artefacto principal pesa 52.735.249 bytes (SHA-256 `68f634b645104805152dd4c285ba944395f4def93adcd02710c287837345e53b`). No se trata de un modelo generativo: no procesa texto ni mantiene contexto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PoolFormerV2, variante S36 (metaformer con pooling como token mixer) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el checkpoint original de timm se distribuye en safetensors |

## Arquitectura y entrenamiento

PoolFormerV2 es una arquitectura de la familia MetaFormer en la que el bloque de mezcla de tokens no usa autoatención, sino una operación de pooling espacial (media sobre vecindad local) seguida de una MLP por canal. La variante S36 corresponde a la configuración grande de la familia, con mayor profundidad y número de canales que las variantes S12, S24 y S48. Al eliminar el mecanismo de atención, el coste por token es lineal con la resolución y no requiere matrices de atención cuadráticas, lo que simplifica la compilación a aceleradores dedicados.

El entrenamiento se realizó sobre ImageNet-1k (el sufijo `sail_in1k` indica el protocolo de entrenamiento de timm con destilación y recetas de aumento de datos de esa familia de checkpoints). No se dispone de información en la documentación proporcionada sobre el número exacto de épocas, el optimizador, el uso de destilación ni de ajuste por preferencias. La conversión a MXQv7 se validó con el release check 1.5.1 sobre las 50.000 muestras de validación de ImageNet, obteniendo top-1 de 0,81204 y una retención del 99,56 % frente al modelo de referencia.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales como backbone congelado para tareas posteriores (detección, segmentación, recuperación de imágenes).
- Inferencia en cuatro modos de ejecución del runtime de Mobilint: `single`, `multi`, `global4` y `global8`, que permiten ajustar el reparto de cómputo entre núcleos.
- Ejecución compilada para el hardware Aries-RB de Mobilint, según la etiqueta `aries-rb` del repositorio.
- No soporta generación de texto, tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Moderación de contenido visual: clasificar imágenes subidas por usuarios en las 1.000 categorías de ImageNet para filtrar contenido no permitido antes de almacenarlo, aprovechando la inferencia compilada en Aries-RB.
- Etiquetado automático de catálogos de producto: asignar categorías gruesas a fotografías de inventario en pipelines de comercio electrónico, usando el modelo como primera etapa de un clasificador jerárquico.
- Preprocesado para búsqueda visual: extraer características del backbone y alimentar un índice vectorial para recuperación de imágenes por similitud en aplicaciones de archivo fotográfico.
- Backbone congelado en transfer learning: congelar las capas convolucionales de pooling y entrenar una cabeza ligera para tareas específicas de dominio (detección de defectos en línea de producción, clasificación de cultivos).
- Filtrado previo en pipelines de visión documental: descartar o enrutar imágenes que no corresponden al tipo esperado (por ejemplo, separar fotografías de documentos escaneados) antes de pasarlas a un OCR o a un modelo mayor.
- Evaluación comparativa de aceleradores: usar el modelo como carga de referencia reproducible (top-1 0,81204 sobre 50.000 muestras) para medir latencia y throughput de distintas configuraciones de hardware y modos de ejecución.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,81204 | validación completa, 50.000 muestras |
| ImageNet-1k | retención top-1 tras conversión | 99,556 % | respecto al checkpoint original |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 52.735.249 bytes (aproximadamente 50 MiB), por lo que el peso en memoria es reducido.
- GPU recomendadas: el modelo está compilado para el acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU de propósito general (A100, H100, RTX 4090).
- Ejecución en GPU de consumo: no disponible; el formato MXQv7 no es directamente ejecutable en CUDA sin el toolchain de Mobilint.
- Opciones de despliegue: runtime de Mobilint con los modos `single`, `multi`, `global4` y `global8`; para el checkpoint original de timm puede usarse PyTorch o exportarse a ONNX, aunque la conversión a MXQv7 es la vía soportada en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poolformerv2_s36_sail_in1k (este) | no disponible | no aplica | 0,81204 | apache-2.0 | MXQv7 en HF; original en timm |
| poolformerv2_s24_sail_in1k | no disponible | no aplica | no disponible | apache-2.0 | timm / HF |
| poolformerv2_s12_sail_in1k | no disponible | no aplica | no disponible | apache-2.0 | timm / HF |
| DeiT-III / ViT de tamaño comparable | no disponible | no aplica | no disponible | apache-2.0 en varias variantes | timm / HF |

Los datos de parámetros y precisión de las alternativas no están en la información proporcionada; la comparación se limita a la familia PoolFormerV2 y a la disponibilidad de checkpoints de timm bajo licencia Apache-2.0.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1k; cualquier categoría fuera de ese vocabulario se fuerza a la clase más cercana, con riesgo de etiquetas incorrectas.
- No hay información sobre sesgos del conjunto de entrenamiento; ImageNet-1k presenta desequilibrios conocidos de representación por clase y por origen geográfico de las imágenes.
- La precisión top-1 de 0,81204 implica una tasa de error del 18,8 %, insuficiente para decisiones automáticas sin revisión humana en dominios sensibles.
- El formato MXQv7 y el runtime asociado son específicos de Mobilint; la portabilidad a otros stacks requiere reconvertir desde el checkpoint original de timm.
- La licencia Apache-2.0 permite uso comercial, pero el README advierte de que la publicación no concede derechos adicionales sobre el código de timm ni sobre los términos del dataset de entrenamiento, que no se registraron en el onboarding.
- No se documentan requisitos de resolución de entrada ni normalización; deben tomarse del checkpoint original `timm/poolformerv2_s36.sail_in1k`.
- El repositorio no registra descargas ni valoraciones, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/poolformerv2_s36_sail_in1k
- Checkpoint original en timm: https://huggingface.co/timm/poolformerv2_s36.sail_in1k/tree/aebefe4f45e7d6b3569290abac5c3f1a7be72cc4
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/poolformerv2_s36_sail_in1k
- README del checkpoint original: https://huggingface.co/timm/poolformerv2_s36.sail_in1k/blob/aebefe4f45e7d6b3569290abac5c3f1a7be72cc4/README.md

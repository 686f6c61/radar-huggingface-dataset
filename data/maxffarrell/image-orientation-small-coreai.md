# maxffarrell/image-orientation-small-coreai

## Resumen

`maxffarrell/image-orientation-small-coreai` es una conversión no oficial del clasificador `tinylens/image-orientation-small` al formato Apple Core AI (`.aimodel`), pensada para ejecutarse en el runtime de Apple Core AI en macOS. El modelo original es un ViT-S/14 de DINOv2 con 21,6 millones de parámetros que recibe una única imagen RGB y estima su rotación en sentido horario respecto a la vertical, devolviendo cuatro puntuaciones correspondientes a 0, 90, 180 y 270 grados. No modifica la imagen: solo predice la orientación.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue derivado de un modelo pequeño de clasificación, no de un modelo generativo. La conversión no incluye reentrenamiento ni cuantización; añade normalización ImageNet y softmax dentro del grafo exportado, fija la forma de entrada y elimina trazas locales. El repositorio ocupa 0,1 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/14 (DINOv2, vía timm), clasificador de 4 clases |
| Parametros totales | 21,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 224x224) |
| Tipos de cuantizacion | no disponible (la conversión declara no aplicar cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Apple Core AI (`.aimodel`), exportado a forma fija |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer Small con parches de 14x14 (ViT-S/14) procedente del backbone DINOv2 de Meta AI, cargado a través de `timm/vit_small_patch14_dinov2.lvd142m`. Sobre ese backbone se añade una cabeza de clasificación de cuatro clases que representan los ángulos 0, 90, 180 y 270 grados en sentido horario desde la vertical. La entrada es un tensor float32 de forma `[1, 3, 224, 224]` en RGB con valores en `[0, 1]`, con relación de aspecto preservada mediante redimensionado bicúbico y relleno centrado con RGB (128, 128, 128). La normalización ImageNet y la softmax están integradas dentro del grafo convertido.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo ajuste fino supervisado, RLHF o DPO; la model card remite a la ficha del modelo original para esos detalles. La conversión se realizó con `coreai-torch` 0.4.4, `torch` 2.16.0, `torchvision` 0.29.2 y `timm` 1.0.32, y el conversor advierte de que la versión de torch es más reciente que su rango probado. La validación numérica se hizo con 32 entradas sintéticas que cubren las cuatro rotaciones: la predicción top coincidió en 32/32 casos y la diferencia máxima absoluta de probabilidad fue de 0,00000108 o menos. Esa validación comprueba únicamente equivalencia numérica frente al checkpoint PyTorch fijado, no rendimiento de la tarea.

## Capacidades

- Clasificación de orientación de imagen: devuelve cuatro puntuaciones para 0, 90, 180 y 270 grados en sentido horario respecto a la vertical.
- Entrada de una sola imagen RGB, con preprocesado fijo (224x224, relleno centrado, normalización ImageNet interna).
- No modifica la imagen de entrada; solo estima la rotación. La corrección debe aplicarse rotando en sentido antihorario el ángulo predicho.
- No detecta espejado (mirroring) ni inclinaciones arbitrarias distintas de múltiplos de 90 grados.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo.
- Ejecución restringida al runtime de Apple Core AI en macOS (probado en macOS 27.3.1 con Python 3.12 y `coreai-core` 1.0.0).

## Casos de uso

- Normalización de orientación en pipelines de ingestión de fotos: antes de generar miniaturas o aplicar recortes, el modelo predice la rotación y el sistema rota la imagen en sentido antihorario según el ángulo estimado, evitando miniaturas giradas en galerías y visores.
- Preprocesado previo a modelos de visión de mayor tamaño: en un pipeline de clasificación o detección, se corrige la orientación para que el modelo posterior reciba imágenes en posición canónica y reduzca errores por rotación.
- Escaneo de documentos y fotos de papel: cuando el usuario sube una captura o foto de una página, el clasificador indica si está a 90, 180 o 270 grados y el sistema la endereza antes del OCR.
- Aplicaciones de escritorio en macOS con Core AI: integración en apps nativas que ya usan el runtime de Apple, aprovechando el formato `.aimodel` y la ejecución local sin depender de servicios en la nube.
- Revisión asistida en herramientas de gestión de activos digitales: el modelo marca imágenes con orientación dudosa para revisión humana, dado que la propia ficha advierte de errores incluso con confianza alta.
- Filtrado de calidad en lotes de imágenes de cámaras o móviles: detección de fotos tomadas en vertical u horizontal para organizar colecciones por orientación antes de un procesado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la validación numérica de la conversión: coincidencia top-1 en 32/32 entradas sintéticas y diferencia máxima absoluta de probabilidad de 0,00000108 o menos frente al checkpoint PyTorch. La model card remite a la ficha del modelo original para benchmarks de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 21,6 M de parámetros en float32 el peso ronda los 86 MB, y el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no aplica en el sentido habitual; el artefacto está orientado al runtime Apple Core AI en macOS y requiere un sistema Apple compatible.
- Cabe en hardware de consumo: sí, por tamaño (decenas de MB de pesos), aunque la ejecución depende del soporte de Core AI en el sistema Apple, no de una GPU NVIDIA.
- Opciones de despliegue: runtime Apple Core AI (`coreai-core` 1.0.0) con Python 3.12; el script `predict.py` debe mantenerse junto al directorio `Orientation.aimodel`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maxffarrell/image-orientation-small-coreai` | 21,6 M | Imagen fija 224x224 | Clasificación de orientación (4 clases) | Apache 2.0 | Core AI (`.aimodel`), macOS |
| `tinylens/image-orientation-small` | 21,6 M | Imagen fija 224x224 | Clasificación de orientación (4 clases) | Apache 2.0 | PyTorch / Hugging Face |
| `timm/vit_small_patch14_dinov2.lvd142m` | ~21,6 M | Imagen | Backbone DINOv2 ViT-S/14 | Apache 2.0 | timm / Hugging Face |

La comparativa se limita al modelo original y al backbone del que deriva, ya que no se dispone de información sobre otros clasificadores de orientación comparables. La diferencia principal entre esta conversión y el original es el formato de despliegue (Core AI frente a PyTorch) y la integración de normalización y softmax en el grafo.

## Limitaciones y advertencias

- Conversión no oficial: no ha sido validada por el autor del modelo original ni por Apple.
- Las predicciones pueden ser erróneas incluso con confianza alta, especialmente en escenas abstractas, texto rotado, tomas cenitales y personas tumbadas.
- No detecta espejado ni inclinaciones arbitrarias; solo distingue múltiplos de 90 grados.
- La validación reportada cubre únicamente equivalencia numérica con 32 entradas sintéticas, no rendimiento real en datos de producción.
- Requiere un sistema Apple compatible y el runtime `coreai-core` 1.0.0; no es portable a entornos Linux o Windows sin reconversión.
- El conversor advierte de que la versión de torch utilizada (2.16.0) es más reciente que su rango probado, lo que introduce un riesgo de reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución a tinylens y a Meta AI (DINOv2) según indica la propia ficha.
- El modelo no modifica imágenes: cualquier corrección debe aplicarla el sistema que lo invoca, rotando en sentido antihorario el ángulo predicho.

## Enlaces

- Hugging Face: https://huggingface.co/maxffarrell/image-orientation-small-coreai
- Modelo original: https://huggingface.co/tinylens/image-orientation-small
- Atribución y licencia del original: https://huggingface.co/tinylens/image-orientation-small#license-and-attribution
- Backbone DINOv2 en timm: https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m

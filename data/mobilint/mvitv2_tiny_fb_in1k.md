# mobilint/mvitv2_tiny_fb_in1k

## Resumen

`mobilint/mvitv2_tiny_fb_in1k` es una conversión del modelo de clasificación de imágenes MVITv2 Tiny del repositorio `timm` (PyTorch Image Models) de Hugging Face, publicada por Mobilint en formato MXQv7 para su despliegue sobre la plataforma de aceleración Aries-RB. El modelo original es una red de visión jerárquica basada en transformers (Multiscale Vision Transformer v2) entrenada sobre ImageNet-1K, con una arquitectura diseñada para equilibrio entre precisión y coste computacional en tareas de visión por computador.

La publicación no es un modelo nuevo entrenado por Mobilint, sino un artefacto compilado y verificado: el repositorio incluye únicamente el fichero MXQ (41.318.720 bytes, SHA-256 `76dbff16...f85a78e7e`) junto con metadatos de la ejecución de verificación de release 1.5.1. La relevancia práctica es que permite ejecutar un backbone de clasificación de imágenes con precisión top-1 del 82,366 % sobre las 50.000 muestras de validación de ImageNet en hardware Aries-RB, con cuatro modos de ejecución soportados (`single`, `multi`, `global4`, `global8`).

El modelo se distribuye bajo licencia Apache-2.0 heredada del checkpoint original de `timm`, lo que facilita su uso comercial y su integración en pipelines de visión. No incluye pesos en safetensors ni GGUF: el único formato disponible es MXQv7, específico del toolchain de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MVITv2 (Multiscale Vision Transformer v2), transformer jerárquico de visión |
| Parametros totales | no disponible (el repositorio no declara el recuento; el artefacto MXQ ocupa 41.318.720 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint; no se publican safetensors ni GGUF) |

## Arquitectura y entrenamiento

MVITv2 (Multiscale Vision Transformer v2) es una arquitectura de transformer de visión jerárquica que aplica atención multi-escala sobre representaciones de imagen a resoluciones decrecientes, combinando mecanismos de pooling por atención con bloques transformer. La variante `tiny` es la de menor tamaño de la familia MVITv2 y está pensada para inferencia de bajo coste. El modelo original fue entrenado sobre ImageNet-1K (1.000 clases) dentro del ecosistema `timm`, y la model card upstream declara explícitamente que el checkpoint se distribuye bajo Apache-2.0.

Mobilint no ha reentrenado el modelo: ha compilado el checkpoint de `timm` al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`) y ha ejecutado una verificación de release (release 1.5.1, run `20261205T111608Z-c073ebf1`) sobre el conjunto de validación completo de ImageNet (50.000 muestras). El esquema de inferencia compilado es `all` y se soportan cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`. La retención de precisión top-1 tras la compilación es del 99,956 %, lo que indica que la conversión a MXQv7 no degrada de forma apreciable el rendimiento del checkpoint original. No se documentan detalles de aumento de datos, schedule de entrenamiento ni técnicas de regularización en la información disponible.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K (top-1 del 82,366 % sobre 50.000 muestras de validación).
- Extracción de características visuales mediante un backbone transformer jerárquico, reutilizable en tareas downstream de visión (detección, segmentación, recuperación) si se expone la representación intermedia.
- Ejecución en hardware Aries-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el paralelismo o el reparto de cómputo según el despliegue.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No procesa audio ni vídeo de forma nativa; la entrada es una imagen.

## Casos de uso

- Clasificación de imágenes en producción sobre Aries-RB: el artefacto MXQv7 está compilado y verificado para este acelerador, por lo que puede desplegarse directamente sin conversión adicional y con una precisión top-1 medida de 0,82366 sobre ImageNet.
- Filtrado y moderación de contenido visual: usar el modelo como clasificador de primer nivel para etiquetar imágenes entrantes en 1.000 categorías y derivar reglas de moderación o enrutado antes de un modelo más costoso.
- Etiquetado automático de catálogos de producto: clasificación de imágenes de inventario en categorías ImageNet como paso previo a un sistema de búsqueda o recomendación.
- Backbone para transfer learning en visión: al ser un checkpoint `timm` con licencia Apache-2.0, puede servir como inicialización para fine-tuning en dominios específicos (médico, industrial, satelital) cuando se disponga de los pesos originales en PyTorch.
- Monitorización de cámaras y sistemas de inspección: clasificación de fotogramas en el borde con un modelo `tiny` de bajo coste computacional, adecuado para dispositivos con presupuesto energético limitado.
- Benchmarking y validación de toolchains de compilación: el repositorio incluye metadatos de release check (run, toolchain hash, SHA-256, retención de precisión) que permiten reproducir y auditar el proceso de compilación a MXQv7 en pipelines de CI.
- Componente de un pipeline de visión en dos etapas: usar MVITv2 Tiny como clasificador rápido de cribado y delegar en un modelo mayor solo las muestras con baja confianza.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1K | Top-1 accuracy | 0,82366 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-c073ebf1` |
| ImageNet-1K | Retención top-1 tras compilación | 99,956 % | 50.000 muestras | Respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 41.318.720 bytes (aproximadamente 39,4 MiB), por lo que el peso en memoria es reducido y cabe holgadamente en cualquier acelerador moderno.
- GPU recomendadas: el artefacto está compilado para la plataforma Aries-RB de Mobilint; no se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU convencionales en la información proporcionada.
- Cabe en GPU de consumo: no disponible (no se declara soporte para GPU consumer; el formato MXQv7 es específico del toolchain de Mobilint).
- Opciones de despliegue: librería `mobilint` con el artefacto MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/mvitv2_tiny_fb_in1k | no disponible | imagen (clasificación) | Top-1 ImageNet 0,82366 | Apache-2.0 | MXQv7, plataforma Aries-RB |
| timm/mvitv2_tiny.fb_in1k | no disponible | imagen (clasificación) | checkpoint de referencia upstream | Apache-2.0 | PyTorch (safetensors/pth) en Hugging Face |
| Otras variantes MVITv2 (small, base) | no disponible | imagen (clasificación) | no disponible en esta ficha | Apache-2.0 (timm) | PyTorch en Hugging Face |

La comparativa se limita al checkpoint upstream de `timm` del que deriva este artefacto y a las demás variantes de la familia MVITv2. No se dispone de datos numéricos de modelos alternativos de la misma categoría (por ejemplo, ResNet o ViT pequeños) en la información proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- El artefacto es un MXQv7 compilado para Aries-RB: no es portable a GPU convencionales ni a frameworks estándar sin el toolchain de Mobilint.
- No se publican pesos en safetensors, GGUF ni PyTorch; para fine-tuning o uso fuera de Aries-RB debe recurrirse al checkpoint original `timm/mvitv2_tiny.fb_in1k`.
- La licencia Apache-2.0 se hereda del checkpoint upstream; la model card advierte de que la publicación no otorga derechos adicionales y que los términos del dataset de entrenamiento (ImageNet-1K) no quedaron registrados en el onboarding, lo que puede afectar a usos comerciales concretos.
- Riesgo de sesgo: el modelo se entrenó sobre ImageNet-1K, con las clases y la distribución de ese dataset; puede presentar sesgos de representación en categorías poco frecuentes o en dominios visuales alejados de ImageNet.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas con alta confianza a imágenes fuera de distribución; se recomienda umbral de confianza y validación con datos propios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es 0.0 GB según la API de Hugging Face, lo que sugiere que el artefacto puede no estar correctamente indexado o que la publicación es muy reciente.
- No se documentan limitaciones de resolución de entrada, normalización ni preprocesado en la información disponible; deben tomarse del checkpoint upstream de `timm`.
- La fecha de creación del repositorio (2026-12-15) y el identificador de release check (`20261205T111608Z-c073ebf1`) son posteriores a la fecha habitual de publicación de modelos; conviene verificar la vigencia de los artefactos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/mvitv2_tiny_fb_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/mvitv2_tiny.fb_in1k/blob/1610625231dc9186521dd80f5196085f22cc6bd5/README.md
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mvitv2_tiny_fb_in1k

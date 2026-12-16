# mobilint/EfficientFormer_L7

## Resumen

EfficientFormer_L7 es un modelo de clasificación de imágenes publicado por Mobilint como una versión cuantizada y empaquetada en formato MXQ del modelo original `timm/efficientformer_l7.snap_dist_in1k` de la librería PyTorch Image Models (timm). Está pensado para ejecutarse en el runtime de Mobilint (Aries-RB), con soporte explícito para los modos de núcleo `single`, `multi`, `global4` y `global8`.

El modelo resuelve el problema de clasificación de imagen a nivel ImageNet (1000 clases) con un coste computacional reducido, ya que EfficientFormer está diseñado para obtener precisión de nivel transformer con latencias propias de redes convolucionales. La versión publicada por Mobilint mantiene un top-1 accuracy de 0,83244 sobre las 50.000 muestras de validación de ImageNet, lo que supone una retención del 99,84 % respecto al modelo original en precisión top-1.

Es relevante ahora porque demuestra un flujo de cuantización y empaquetado reproducible (con hash de toolchain, run_id y SHA-256 documentados) orientado a despliegue en hardware de borde, un aspecto cada vez más demandado frente a modelos de visión de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer (transformer eficiente con embeddings tipo conv, según el modelo base timm) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no textual) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); cuantización del modelo base timm |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQ (carpeta `aries-rb/`), modelo base en safetensors según timm |

## Arquitectura y entrenamiento

La arquitectura corresponde a EfficientFormer-L7, un modelo de visión de la familia EfficientFormer que combina etapas con operaciones de embedding tipo convolución y bloques de atención para reducir el coste respecto a un ViT estándar. El modelo base es `timm/efficientformer_l7.snap_dist_in1k`, entrenado en ImageNet-1k con destilación (sufijo `snap_dist` en timm).

La versión de Mobilint es una conversión cuantizada del modelo base, no un reentrenamiento. El proceso de release check (versión 1.5.1, run_id `20261205T091501Z-9486893a`, toolchain `2ce0bc8a4676`) generó un artefacto MXQv7 de 90.657.522 bytes con SHA-256 `837f0615cd71bde4c7881474aafe5071dfc9455bd3a73e5db6606e7d03ee7b62`. Se soportan los modos de núcleo `single`, `multi`, `global4` y `global8`, lo que sugiere distintas configuraciones de paralelismo o agregación en el runtime de Mobilint. No se documentan detalles sobre el dataset de calibración de la cuantización ni sobre el esquema exacto de cuantización (bits, granularidad).

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet.
- Inferencia cuantizada optimizada para el runtime Aries-RB de Mobilint.
- Soporte de varios modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo cuantizado en MXQ está pensado para ejecutarse en el runtime Aries-RB de Mobilint, adecuado para hardware con recursos limitados donde no cabe un ViT grande.
- Filtrado y etiquetado automático de imágenes en pipelines de datos: usar la salida top-1 para preetiquetar grandes volúmenes de imágenes antes de una revisión humana.
- Moderación de contenido basada en categorías visuales: clasificar imágenes entrantes en las clases de ImageNet como primera capa de un sistema de moderación.
- Búsqueda y organización de catálogos visuales: indexar imágenes por clase predicha para facilitar búsqueda y agrupación.
- Validación de pipelines de cuantización: el artefacto incluye métricas de retención (99,84 % en top-1) y hashes reproducibles, útil como referencia para comparar esquemas de cuantización en hardware Mobilint.
- Prototipado de visión en producción con bajo coste: sustituir un backbone más pesado por EfficientFormer-L7 cuantizado cuando la precisión de 0,83244 top-1 en ImageNet sea suficiente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 accuracy (ImageNet, 50.000 muestras) | 0,83244 |
| Retención top-1 respecto al modelo base | 99,84 % |
| Protocolo | imagenet/imagenet-top1@1 |
| Release check | 1.5.1, run_id 20261205T091501Z-9486893a |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto MXQ ocupa 90.657.522 bytes (aproximadamente 86,5 MiB), lo que sugiere un requisito de memoria muy reducido en inferencia.
- GPU recomendadas: no disponible; el modelo está orientado al runtime Aries-RB de Mobilint, no a GPUs de propósito general documentadas.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el formato MXQ es propietario y requiere el runtime de Mobilint.
- Opciones de despliegue: runtime `mobilint` (librería declarada en la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientFormer_L7 (Mobilint, MXQ) | no disponible | Clasificación ImageNet | Top-1 0,83244 | Apache 2.0 | Hugging Face (mobilint/EfficientFormer_L7) |
| timm/efficientformer_l7.snap_dist_in1k | no disponible | Clasificación ImageNet | No disponible en esta ficha | Apache 2.0 (timm) | Hugging Face / timm |
| Otras variantes EfficientFormer (L1-L3) | no disponible | Clasificación ImageNet | No disponible | Apache 2.0 (timm) | Hugging Face / timm |

No se dispone de datos suficientes para comparar con alternativas de otros autores (por ejemplo, ViT o ConvNeXt) en términos de precisión y latencia.

## Limitaciones y advertencias

- Es un clasificador cerrado a las 1000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- El formato MXQv7 y el runtime Aries-RB son propietarios de Mobilint; la portabilidad a otros frameworks o hardware no está garantizada.
- No se documenta el esquema de cuantización (bits, calibración), lo que dificulta evaluar posibles pérdidas de precisión fuera de ImageNet.
- Riesgo de sesgos heredados del dataset ImageNet (desequilibrios de clase, sesgos culturales y de representación).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del runtime y del modelo base timm.
- El modelo tiene muy pocas descargas (3) y ningún like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No apto para tareas generativas, de razonamiento ni de procesamiento de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EfficientFormer_L7
- Repositorio de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/EfficientFormer_L7
- Modelo base (timm): https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face: https://huggingface.co/timm/efficientformer_l7.snap_dist_in1k

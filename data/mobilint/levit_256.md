# mobilint/LeViT_256

## Resumen

LeViT_256 es un modelo de clasificación de imágenes publicado por Mobilint en Hugging Face, derivado del modelo base `timm/levit_256.fb_dist_in1k` de la librería PyTorch Image Models (timm). Se trata de una versión cuantizada y compilada del LeViT original, empaquetada en el formato propietario MXQv7 y orientada a la inferencia en el acelerador ARIES-RB de Mobilint mediante la librería `mobilint`.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet, con una precisión top-1 de 0,81354 medida sobre las 50.000 muestras de validación. Su relevancia radica en que permite desplegar una arquitectura LeViT —un transformer híbrido diseñado para ser rápido en CPU y GPU— sobre hardware específico de Mobilint, con soporte para varios modos de ejecución (`single`, `multi`, `global4`, `global8`) y una retención de precisión del 99,79 % respecto al modelo sin cuantizar.

El repositorio ocupa aproximadamente 0,1 GB y el artefacto principal tiene un tamaño de 23.637.660 bytes. No se dispone de información sobre número de parámetros, longitud de contexto ni idiomas, ya que no aplican o no están publicados para un modelo de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeViT (transformer híbrido de visión, base `timm/levit_256.fb_dist_in1k`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes, no de texto) |
| Tipos de cuantizacion | Cuantización incluida en el formato MXQv7; esquema exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (artefacto `aries-rb/`, 23.637.660 bytes); exportación ONNX mencionada en los tags |

## Arquitectura y entrenamiento

El modelo deriva de `timm/levit_256.fb_dist_in1k`, una variante LeViT de la familia de transformers de visión híbridos de Facebook Research. La arquitectura LeViT combina capas convolucionales para la extracción inicial de características con bloques de atención tipo transformer, lo que reduce el coste computacional frente a un ViT puro. El sufijo `fb_dist_in1k` indica que el modelo base fue entrenado con destilación sobre ImageNet-1k.

Mobilint ha tomado ese modelo base y lo ha cuantizado y compilado para su acelerador ARIES-RB, generando el artefacto MXQv7 incluido en la carpeta `aries-rb/`. La model card documenta una verificación de release (versión 1.5.1, run `20261205T102258Z-b04b543f`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de ImageNet, con una precisión top-1 de 0,81354 y una retención del 99,79 % respecto al modelo de referencia. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste adicionales.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet.
- Inferencia compilada para el acelerador ARIES-RB con cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- Exportación en formato MXQv7 y referencia a ONNX en los tags del repositorio.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe, al ser un modelo exclusivamente de visión para clasificación.

## Casos de uso

- Clasificación automática de imágenes en producción sobre hardware ARIES-RB: el modelo permite etiquetar imágenes en 1.000 categorías con una precisión top-1 de 0,8135, adecuada para pipelines de moderación de contenido o etiquetado masivo.
- Sistemas de búsqueda visual: usar las predicciones de clase como característica para indexar y recuperar imágenes por categoría en catálogos o archivos fotográficos.
- Control de calidad en líneas de fabricación: clasificar piezas o productos en categorías predefinidas para detectar defectos o verificar tipos, aprovechando la baja latencia esperada de un modelo LeViT compilado.
- Filtrado previo en pipelines de visión más complejos: actuar como clasificador rápido de primera etapa que descarte o enrute imágenes antes de pasar por modelos más costosos.
- Clasificación de imágenes en dispositivos de borde con acelerador ARIES-RB: el tamaño reducido del artefacto (unos 23,6 MB) y la cuantización lo hacen apto para despliegues con recursos limitados.
- Benchmarking y validación de toolchains: el repositorio incluye hashes SHA-256, identificadores de run y métricas de retención que permiten reproducir y auditar el proceso de compilación y cuantización.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (50.000 muestras de validación) |
| Top-1 accuracy | 0,81354 |
| Retención de top-1 respecto al modelo base | 99,79 % |
| Release check | 1.5.1, run `20261205T102258Z-b04b543f` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador ARIES-RB de Mobilint, con la librería `mobilint` y los modos `single`, `multi`, `global4` y `global8`.
- VRAM estimada para inferencia: no disponible; el artefacto MXQv7 ocupa 23.637.660 bytes.
- GPU recomendadas: no disponible; el modelo está compilado para ARIES-RB, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX, A100, H100 ni similares.
- Opciones de despliegue: librería `mobilint` sobre ARIES-RB; se menciona ONNX en los tags, pero no se detallan herramientas de despliegue como vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/LeViT_256 | no disponible | no aplica | Top-1 ImageNet 0,81354 | Apache 2.0 | Hugging Face (formato MXQv7 para ARIES-RB) |
| timm/levit_256.fb_dist_in1k | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 (según timm) | Hugging Face / timm |
| Otras variantes LeViT de timm (p. ej. levit_128) | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 (según timm) | Hugging Face / timm |

La comparativa se limita al modelo base y a otras variantes de la familia LeViT; no se dispone de datos de benchmarks de los alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en las 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- No se documentan sesgos concretos, pero hereda los sesgos del dataset ImageNet-1k y del modelo base `timm/levit_256.fb_dist_in1k`.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede asignar una clase incorrecta con alta confianza en imágenes fuera de distribución.
- La cuantización reduce la precisión en un 0,21 % (retención del 99,79 %), según la verificación de release.
- El artefacto está compilado para el acelerador ARIES-RB; no se garantiza su ejecución en otras plataformas sin recompilación.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- No se especifican requisitos de preprocesado (resolución de entrada, normalización) en la información disponible; habrá que consultar el modelo base de timm.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/LeViT_256
- Modelo base: https://huggingface.co/timm/levit_256.fb_dist_in1k
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/LeViT_256

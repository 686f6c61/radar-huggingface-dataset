# mobilint/mnasnet_100_rmsp_in1k

## Resumen

`mobilint/mnasnet_100_rmsp_in1k` es una conversión y empaquetado del clasificador de imágenes MnasNet-100 (variante RMSP, entrenada en ImageNet-1k) publicado por Mobilint para su acelerador NPU Aries-RB. El modelo original procede de la biblioteca `timm` de Hugging Face (checkpoint `timm/mnasnet_100.rmsp_in1k`), una red neuronal convolucional ligera diseñada mediante búsqueda de arquitecturas neuronales orientada a eficiencia en dispositivos móviles.

El repositorio no contiene los pesos en formato PyTorch ni safetensors, sino un artefacto MXQv7 específico para el runtime de Mobilint, con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`. Según la verificación de release 1.5.1 sobre las 50.000 imágenes de validación de ImageNet, el modelo alcanza un top-1 de 0,74558 (74,558 %), con una retención del 99,858 % respecto al modelo de referencia.

Su relevancia es acotada pero concreta: sirve como pieza de clasificación de imágenes de bajo coste computacional para despliegues en hardware de borde compatible con Mobilint, y como referencia reproducible de compilación y validación de un backbone CNN clásico en un formato propietario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN MnasNet-100 (variante RMSP), procedente de `timm` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades de texto) |
| Licencia | Apache-2.0 (código de `timm` y model card del checkpoint) |
| Formato de pesos | MXQv7 (runtime Mobilint); sin safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

MnasNet es una red neuronal convolucional de tipo mobile-friendly obtenida mediante búsqueda de arquitecturas neuronales (NAS) con un objetivo multiobjetivo que combina precisión y latencia real en dispositivos móviles. La variante `mnasnet_100` corresponde al modelo base con factor de profundidad 1,0 y anchura 1,0; el sufijo `rmsp` indica el esquema de entrenamiento utilizado en `timm` (receta de augmentación y regularización estándar del proyecto, con pesos preentrenados en ImageNet-1k). No se dispone de detalles adicionales sobre hiperparámetros, número exacto de tokens o épocas en la documentación proporcionada.

El artefacto publicado por Mobilint no es un entrenamiento nuevo, sino una compilación del checkpoint original de `timm` al formato MXQv7 para el acelerador Aries-RB. La model card documenta la verificación de release 1.5.1 (run `20261205T111608Z-c9fdeb03`, toolchain `2ce0bc8a4676`), el hash SHA-256 del artefacto (`8d316469a99f94507032c7d59a59a93a33e15d96309c9d32a68997d6b9a08dd4`) y un tamaño de 5.292.136 bytes.

## Capacidades

- Clasificación de imágenes en un conjunto cerrado de 1.000 clases de ImageNet-1k.
- Inferencia de baja latencia orientada a hardware de borde (NPU Aries-RB de Mobilint).
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`, pensados para distintos esquemas de paralelismo o agregación en el runtime.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Aries-RB: el modelo se integra en el runtime de Mobilint y ejecuta inferencia local con un artefacto de ~5 MB, adecuado para escenarios con restricciones de memoria y consumo.
- Filtrado previo en pipelines de visión: usar la salida top-1/top-k como etapa de descarte rápido antes de modelos más costosos (detección, segmentación o reconocimiento fino).
- Indexación y etiquetado automático de catálogos de imágenes: clasificación masiva de fotografías en 1.000 categorías para organización o búsqueda aproximada.
- Monitorización de contenido en cámaras: clasificación de fotogramas en categorías genéricas para alertas simples (presencia de personas, vehículos, animales, objetos cotidianos).
- Validación de pipelines de compilación: el repositorio incluye el JSON de release check con precisión y retención, útil como test de regresión al actualizar toolchain o runtime.
- Prototipado de clasificación en investigación: punto de partida reproducible para comparar recetas de cuantización o modos de ejecución (`single` frente a `global4`/`global8`) sobre un backbone CNN conocido.
- Docencia y experimentación con modelos ligeros: ejemplo compacto de despliegue de un modelo `timm` en un formato propietario con métricas verificadas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k (validación) | Top-1 accuracy | 0,74558 (74,558 %) | 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-c9fdeb03` |
| ImageNet-1k (validación) | Retención top-1 | 99,858 % | 50.000 muestras | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la documentación; el artefacto MXQv7 ocupa 5.292.136 bytes (~5,05 MB), por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no aplica; el formato MXQv7 está orientado al acelerador NPU Aries-RB de Mobilint, no a GPU convencionales.
- Cabe en GPU consumer: no se documenta soporte para GPU consumer en este repositorio; para ejecutar el modelo original de `timm` en GPU sería necesario obtener el checkpoint PyTorch upstream (`timm/mnasnet_100.rmsp_in1k`), no incluido aquí.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (modos `single`, `multi`, `global4`, `global8`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un clasificador CNN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `mobilint/mnasnet_100_rmsp_in1k` | no disponible | no aplica | 74,558 % (verificado en release check) | Apache-2.0 | MXQv7 para Aries-RB |
| `timm/mnasnet_100.rmsp_in1k` (upstream) | no disponible | no aplica | no disponible en la información | Apache-2.0 | PyTorch vía `timm` |
| Otras CNN ligeras de `timm` (p. ej. MobileNetV2/V3, EfficientNet-B0) | no disponible | no aplica | no disponible en la información | Apache-2.0 (según checkpoint) | PyTorch vía `timm` |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la única cifra verificada es el top-1 del propio artefacto.

## Limitaciones y advertencias

- Modelo de clasificación cerrada en 1.000 clases de ImageNet-1k: no reconoce categorías fuera de ese vocabulario ni proporciona localización (bounding boxes).
- Riesgo de error en clases visualmente próximas y en dominios alejados de ImageNet (imágenes médicas, industriales, satelitales, etc.); no hay datos de calibración ni de robustez frente a corrupción.
- Sesgos heredados del dataset ImageNet-1k y de la receta de entrenamiento de `timm`; no se documenta análisis de sesgo.
- El artefacto está acoplado al runtime y al hardware de Mobilint (Aries-RB, formato MXQv7); no es portable a PyTorch, ONNX Runtime, TensorRT ni otras plataformas sin reconversión.
- La licencia Apache-2.0 cubre el código de `timm` y el checkpoint según la model card; no se registró una finding sobre los términos del dataset de entrenamiento (ImageNet-1k), por lo que conviene revisar las condiciones de uso de ImageNet para usos comerciales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; se trata de una publicación reciente y poco validada por la comunidad.
- No se documentan métricas de latencia, throughput ni consumo energético, datos relevantes para justificar el despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/mnasnet_100_rmsp_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/mnasnet_100.rmsp_in1k
- README upstream (commit referenciado): https://huggingface.co/timm/mnasnet_100.rmsp_in1k/blob/a30af72360c7a4871b0156cc11d7b767208273d7/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mnasnet_100_rmsp_in1k

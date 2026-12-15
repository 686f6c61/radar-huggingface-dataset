# mobilint/mixnet_s_ft_in1k

## Resumen

`mixnet_s_ft_in1k` es un modelo de clasificación de imágenes basado en la arquitectura MixNet-S, publicado por Mobilint como artefacto compilado para su plataforma ARIES-RB. El modelo original procede del repositorio `timm` (huggingface/pytorch-image-models) y ha sido afinado sobre ImageNet-1k (`ft_in1k`), con 50.000 muestras de validación evaluadas y una precisión top-1 de 0,75502.

Mobilint redistribuye el checkpoint en formato MXQv7 (un contenedor propietario para su toolchain de compilación e inferencia en hardware NPU), no en safetensors ni GGUF. El paquete ocupa aproximadamente 10,5 MB (10.475.714 bytes) y soporta cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de despliegue para inferencia de clasificación de imágenes en el acelerador ARIES-RB de Mobilint. Resulta útil para desarrolladores que integren el toolchain de Mobilint y necesiten una referencia de precisión (retención del 99,36 % respecto al modelo original) sobre ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixNet-S (CNN con convoluciones separables en profundidad de kernel mixto), según el origen `timm` |
| Parametros totales | no disponible (no declarado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye compilado en formato MXQv7 |
| Idiomas soportados | no disponible (tarea de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 (checkpoint y código `timm`) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); no se distribuyen safetensors ni GGUF en este repositorio |
| Entrada / salida | Imagen RGB → vector de probabilidades sobre 1.000 clases de ImageNet-1k |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Tamano del artefacto | 10.475.714 bytes (~10,5 MB) |
| SHA-256 | `643ca3ac7be77db2a49906c3cae7625af3275a20a34c76de36e80019cf339f8c` |
| Libreria | `mobilint` |
| Pipeline | `image-classification` |

## Arquitectura y entrenamiento

MixNet-S es una red convolucional diseñada por Google Research (familia MixNet, publicada en 2019) que sustituye las convoluciones separables en profundidad de kernel fijo por convoluciones con kernel mixto: dentro de cada capa se combinan varios tamaños de kernel (por ejemplo 3x3, 5x5 y 7x7) en grupos de canales separados. El objetivo es capturar información a múltiples escalas sin incrementar de forma significativa el coste computacional. El modelo base de `timm` se preentrena en ImageNet-1k y posteriormente se afina con recetas de `timm` (`ft_in1k`), que incluyen aumento de datos y ajuste fino de hiperparámetros.

No se dispone de información sobre el número exacto de tokens de entrenamiento (no aplica, es visión), la composición detallada del dataset más allá de ImageNet-1k, ni si se emplearon técnicas de regularización específicas como label smoothing, mixup o cutmix en el afinado. La model card tampoco documenta detalles del proceso de compilación a MXQv7 más allá del release check 1.5.1 (run `20261205T111608Z-e944cf9f`, toolchain `2ce0bc8a4676`). Como innovación destacable, el artefacto incluye modos de ejecución `global4` y `global8`, que presumiblemente habilitan procesamiento por lotes o agregación de resultados a nivel global en el runtime de Mobilint; la model card no detalla su semántica.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,75502 sobre las 50.000 muestras de validación).
- Inferencia optimizada para el acelerador ARIES-RB de Mobilint mediante el toolchain propietario (release 1.5.1).
- Ejecución en cuatro modos (`single`, `multi`, `global4`, `global8`) que permiten distintos esquemas de paralelismo o agregación según el runtime.
- Retención de precisión del 99,36 % respecto al modelo original de `timm`, lo que indica que la compilación a MXQv7 introduce una degradación mínima.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión generativa, audio ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware ARIES-RB: el modelo se integra en el runtime de Mobilint y devuelve la clase ImageNet más probable para cada imagen, con un coste de ~10,5 MB de artefacto y precisión top-1 del 75,5 %.
- Etiquetado automático de datasets de imágenes: se puede usar como preetiquetador para acelerar la anotación de grandes volúmenes de imágenes antes de una revisión humana, aprovechando los modos `multi` y `global4`/`global8` para procesar lotes.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en pipelines de subida para detectar categorías no permitidas (por ejemplo, contenido sensible dentro de las clases de ImageNet) antes de un análisis más profundo.
- Sistemas de búsqueda visual por similitud: usar las representaciones internas del modelo (si el runtime las expone) como embedding para indexar imágenes y recuperar vecinos cercanos en un catálogo.
- Control de calidad en líneas de fabricación: clasificación de piezas o productos en categorías predefinidas cuando las clases de interés se mapean a las de ImageNet o se reentrena el modelo base.
- Validación de pipelines de despliegue en NPU: el artefacto sirve como referencia para verificar que el toolchain de Mobilint compila y ejecuta correctamente modelos de visión, comparando la precisión obtenida con la reportada (0,75502).
- Benchmarking de hardware: medición de latencia y throughput del acelerador ARIES-RB con una carga de trabajo de clasificación estándar y bien caracterizada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Protocolo |
|---|---|---|---|
| ImageNet-1k (validación) | Top-1 accuracy | 0,75502 | `imagenet/imagenet-top1@1`, 50.000 muestras |
| Retención respecto al original | Top-1 retention | 99,355 % | Calculado sobre el release check 1.5.1 |

El release check se ejecutó con el toolchain `2ce0bc8a4676` (run `20261205T111608Z-e944cf9f`) sobre el conjunto `imagenet/val/all-50000`. No se publican resultados de otros benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa ~10,5 MB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier acelerador moderno.
- GPU recomendadas: el artefacto está compilado para el acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPU NVIDIA/AMD en la model card.
- Cabe en GPU de consumo: no disponible (el formato MXQv7 es específico del runtime de Mobilint; no se distribuye versión en safetensors ni ONNX en este repositorio, pese a la etiqueta `onnx`).
- Opciones de despliegue: librería `mobilint` con el toolchain release 1.5.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precisión top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/mixnet_s_ft_in1k` | no disponible | Imagen (224x224 típico en MixNet-S) | 0,75502 (reportado) | Apache-2.0 | MXQv7 para ARIES-RB |
| `timm/mixnet_s.ft_in1k` | ~4,1 M (según `timm`, no verificado en la card) | Imagen | no disponible en la información | Apache-2.0 | safetensors / PyTorch en HF |
| `timm/mixnet_m.ft_in1k` | no disponible | Imagen | no disponible en la información | Apache-2.0 | safetensors / PyTorch en HF |
| MobileNetV3-Small (referencia de la misma familia de eficiencia) | no disponible en la información | Imagen | no disponible en la información | Apache-2.0 (según implementación) | Múltiples formatos |

La comparativa se limita a señalar que el modelo de Mobilint es una recompilación del checkpoint de `timm`; no se dispone de datos de precisión de los modelos alternativos en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa fiable más allá de la retención del 99,36 % frente al original.

## Limitaciones y advertencias

- El modelo solo clasifica imágenes en las 1.000 clases de ImageNet-1k; no es un modelo de propósito general ni un LLM.
- La model card no documenta sesgos específicos, pero hereda los sesgos del dataset ImageNet-1k (desequilibrio de clases, sesgos geográficos y culturales en las anotaciones).
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea en imágenes fuera de dominio o con clases ambiguas; la precisión top-1 del 75,5 % implica un 24,5 % de errores en validación.
- El formato MXQv7 es propietario y requiere el runtime de Mobilint; no es portable a PyTorch, ONNX Runtime ni TensorRT sin reconversión.
- La etiqueta `onnx` aparece en los tags del repositorio, pero la model card solo documenta el formato MXQv7; conviene verificar si existe un artefacto ONNX adicional.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales más allá de la licencia upstream de `timm`.
- No se registraron términos de uso del dataset (ImageNet-1k) en el onboarding; para uso comercial conviene revisar las condiciones de ImageNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y poca validación comunitaria.
- No se dispone de información sobre latencia, throughput ni requisitos de memoria en el acelerador ARIES-RB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/mixnet_s_ft_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/mixnet_s.ft_in1k
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mixnet_s_ft_in1k

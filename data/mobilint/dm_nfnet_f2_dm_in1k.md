# mobilint/dm_nfnet_f2_dm_in1k

## Resumen

`mobilint/dm_nfnet_f2_dm_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes NFNet-F2 (`dm_nfnet_f2.dm_in1k`) de la librería `timm`, publicado por Mobilint en su formato propietario MXQ (MXQv7) para su toolchain de compilación e inferencia sobre aceleradores Aries-RB. No es un modelo nuevo: es un artefacto derivado del checkpoint original de Ross Wightman, recompilado y verificado con el release check 1.5.1 de Mobilint.

El modelo resuelve clasificación de imágenes en ImageNet-1k (1000 clases) con una arquitectura NFNet (Normalization-Free Network) con bloqueo de gradiente escalado y sin capas de normalización por lotes. En la verificación de release alcanza un top-1 de 0,8512 sobre las 50 000 imágenes de validación de ImageNet, con una retención del 99,93 % respecto al checkpoint de referencia.

Su relevancia es acotada: interesa a quien vaya a desplegar modelos de visión sobre hardware Aries-RB de Mobilint, no a quien busque un modelo de propósito general. El repositorio ocupa 0,4 GB y contiene los ficheros MXQ en la carpeta `aries-rb/`, con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NFNet-F2 (Normalization-Free Network, familia ResNet con scaled gradient clipping y sin BatchNorm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada de tamaño fijo según preprocesado de timm) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en formato MXQv7; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ (MXQv7) en `aries-rb/`; el checkpoint original de timm está en formato PyTorch |

## Arquitectura y entrenamiento

NFNet-F2 es una red convolucional de la familia Normalization-Free Network, propuesta por DeepMind, que elimina las capas de normalización por lotes y las sustituye por normalización de pesos escalada y un mecanismo de recorte de gradientes escalado (Adaptive Gradient Clipping). Este diseño permite entrenar con lotes grandes y tasas de aprendizaje altas sin la inestabilidad típica de las redes sin BatchNorm, y mantiene el rendimiento en inferencia sin depender de estadísticas de lote.

El checkpoint de origen (`timm/dm_nfnet_f2.dm_in1k`) se entrenó sobre ImageNet-1k según indica la model card. No se documentan en la información disponible el número de tokens o épocas, la composición exacta del dataset, ni si hubo fases de ajuste fino adicionales. La versión publicada por Mobilint no reentrena el modelo: aplica su toolchain de compilación (`2ce0bc8a4676`, release 1.5.1) para generar el artefacto MXQ y verifica la precisión resultante frente al original.

La innovación técnica destacable en este artefacto no está en la arquitectura, sino en el empaquetado: el formato MXQv7 y los cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) permiten distintas estrategias de reparto de cómputo sobre el acelerador Aries-RB. La retención de precisión del 99,93 % indica que la compilación introduce una pérdida mínima de exactitud.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales mediante los mapas de activación intermedios de la red (uso como backbone, no documentado explícitamente en la model card).
- Inferencia sobre hardware Aries-RB de Mobilint mediante el toolchain propietario.
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Aries-RB: el artefacto MXQ está compilado y verificado para ese hardware, con un top-1 de 0,8512 en ImageNet, lo que permite desplegar un clasificador de 1000 clases sin recompilar desde PyTorch.
- Etiquetado automático de catálogos de producto: el modelo asigna una de las 1000 clases de ImageNet a cada imagen, útil como primer filtro en pipelines de inventario o moderación de contenido.
- Filtrado previo en pipelines de visión: usar el clasificador como etapa de descarte rápido antes de modelos más costosos (detección, segmentación o modelos multimodales), aprovechando los modos `global4`/`global8` para ajustar el reparto de cómputo.
- Benchmarking de la toolchain de Mobilint: el repositorio incluye el JSON de release check con hashes de datos de evaluación y toolchain, lo que permite reproducir la verificación y comparar versiones del compilador.
- Extracción de características para búsqueda visual: las activaciones de la red pueden alimentar índices de similitud para recuperación de imágenes por contenido, aunque la model card no documenta explícitamente la capa de salida recomendada.
- Validación de despliegues en borde: al ser un modelo convolucional sin BatchNorm, la inferencia es determinista respecto al lote y adecuada para entornos con lotes de tamaño 1 o variable.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,8512 | 50 000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-ae0ffd0a` |
| ImageNet-1k | Retención de top-1 | 99,93 % | — | Respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ pesa 442 733 525 bytes (aproximadamente 422 MiB) y está pensado para ejecutarse sobre aceleradores Aries-RB de Mobilint, no sobre GPU convencionales.
- GPU recomendadas: no aplica para el artefacto MXQ; requiere el runtime de Mobilint y hardware Aries-RB. Para el checkpoint original de timm en PyTorch, se necesitaría una GPU con memoria suficiente para un modelo de la familia NFNet-F2 (el dato exacto de VRAM no está en la información disponible).
- Cabe en GPU de consumo: no disponible para el formato MXQ; para el checkpoint PyTorch original, no se documenta.
- Opciones de despliegue: toolchain de Mobilint con los modos `single`, `multi`, `global4` y `global8`; para el checkpoint original, `timm` sobre PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/dm_nfnet_f2_dm_in1k | no disponible | Clasificación de imágenes (tamaño fijo de timm) | Top-1 0,8512 en ImageNet-1k (release check) | Apache-2.0 | Hugging Face, formato MXQ para Aries-RB |
| timm/dm_nfnet_f2.dm_in1k | no disponible | Clasificación de imágenes | Checkpoint de referencia del anterior | Apache-2.0 | Hugging Face, PyTorch |
| Otras variantes NFNet de timm (F0, F1, F3, F4) | no disponible | Clasificación de imágenes | no disponible en la información proporcionada | Apache-2.0 | Hugging Face, PyTorch |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otras familias (EfficientNet, ConvNeXt, ViT) en términos de precisión, parámetros o latencia.

## Limitaciones y advertencias

- Es un artefacto derivado: no es un modelo nuevo ni ha sido reentrenado por Mobilint; cualquier limitación del checkpoint original `timm/dm_nfnet_f2.dm_in1k` se hereda.
- El formato MXQv7 es propietario y solo es utilizable con el toolchain y el hardware de Mobilint; no es portable a PyTorch, ONNX Runtime, vLLM, llama.cpp u otros runtimes estándar.
- La model card no documenta sesgos, tasas de alucinación ni comportamiento fuera de la distribución de ImageNet-1k; el modelo solo predice entre 1000 clases y no puede rechazar entradas fuera de dominio.
- La licencia Apache-2.0 cubre el código de timm y el checkpoint declara apache-2.0, pero la model card advierte de que no se registró un hallazgo sobre los términos del dataset de entrenamiento (ImageNet-1k); conviene revisar los términos de uso de ImageNet antes de un despliegue comercial.
- No se documentan niveles de cuantización ni precisión numérica del artefacto MXQ; la retención del 99,93 % es el único dato de fidelidad disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dm_nfnet_f2_dm_in1k
- Checkpoint original de timm: https://huggingface.co/timm/dm_nfnet_f2.dm_in1k/blob/e175f0ccf6bbedfeb50bf5b498fa58cf4ae6c55c/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dm_nfnet_f2_dm_in1k

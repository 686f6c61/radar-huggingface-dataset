# mobilint/fbnetc_100_rmsp_in1k

## Resumen

`mobilint/fbnetc_100_rmsp_in1k` es una conversión del modelo de clasificación de imágenes FBNet-C (variante `rmsp_in1k` del repositorio timm) publicada por Mobilint en formato MXQv7 para su toolchain de compilación e inferencia. Se trata de una red convolucional ligera diseñada para clasificación de imágenes en ImageNet-1k, con un tamaño de checkpoint de apenas 6,96 MB, lo que la sitúa en la categoría de modelos de visión extremadamente compactos.

El modelo no es una creación original de Mobilint: es un artefacto derivado del checkpoint `timm/fbnetc_100.rmsp_in1k`, reempaquetado y validado con su toolchain (release 1.5.1, run `20261205T111608Z-651421dd`). El interés práctico está en que ofrece un punto de partida ya compilado y verificado para despliegue en hardware o runtimes soportados por Mobilint (etiqueta `aries-rb`), con modos de ejecución `single`, `multi`, `global4` y `global8`.

La relevancia es acotada: no es un modelo de propósito general ni un modelo de lenguaje, sino un clasificador de imágenes pequeño con precisión top-1 de 0,71246 sobre las 50.000 muestras de validación de ImageNet. Su utilidad se limita a pipelines de visión embebidos o de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional FBNet-C (familia FBNet, búsqueda de arquitectura neural); no disponible el detalle de capas en la información proporcionada |
| Parametros totales | no disponible (checkpoint MXQ de 6.957.328 bytes, ~6,96 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); el upstream es un checkpoint de timm en PyTorch |

## Arquitectura y entrenamiento

FBNet-C pertenece a la familia FBNet, redes convolucionales obtenidas mediante búsqueda de arquitectura neural (NAS) con el objetivo de optimizar el equilibrio entre precisión y coste computacional. La variante `rmsp_in1k` corresponde al checkpoint de timm entrenado sobre ImageNet-1k. La información proporcionada no detalla el número de capas, los canales, el número exacto de parámetros ni la receta de entrenamiento (épocas, aumentos de datos, optimizador o regularización).

El artefacto publicado por Mobilint es una compilación a MXQv7 con `inference_scheme: "all"` y soporte para los modos `single`, `multi`, `global4` y `global8`. La validación se realizó con la toolchain hash `2ce0bc8a4676` (release check 1.5.1) sobre el conjunto de validación completo de ImageNet (50.000 muestras), obteniendo una top-1 accuracy de 0,71246. El campo `retention_percent` reporta 100,4597 % respecto a la referencia, lo que indica que la compilación no degrada la precisión del checkpoint original (incluso la supera ligeramente en la medición). No se documenta en la información disponible si hubo destilación, poda o cuantización adicional durante la conversión.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 accuracy de 0,71246 sobre 50.000 muestras de validación).
- Inferencia compilada para los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- Ejecución en el entorno `aries-rb` según las etiquetas del repositorio.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No se documentan capacidades de detección, segmentación ni extracción de características reutilizables (aunque un backbone convolucional podría emplearse como tal, no está declarado).

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos: el checkpoint ocupa ~6,96 MB, por lo que cabe en memoria muy reducida y es adecuado para inferencia en hardware con recursos limitados dentro del ecosistema Mobilint (`aries-rb`).
- Filtrado y moderación de contenido en pipelines de visión: clasificar imágenes entrantes en categorías de ImageNet para descartar o etiquetar contenido antes de etapas más costosas.
- Preetiquetado en procesos de anotación: usar la salida top-1 como sugerencia inicial para acelerar el etiquetado humano de grandes volúmenes de imágenes.
- Clasificación de productos en catálogos: mapear imágenes de producto a categorías gruesas de ImageNet como paso previo a un clasificador específico de dominio.
- Prototipado rápido de pipelines de visión: al ser un artefacto ya compilado y verificado, sirve para validar el flujo de despliegue de Mobilint antes de integrar modelos mayores.
- Monitorización de cámaras o sensores con presupuesto computacional mínimo: clasificación continua de fotogramas en aplicaciones donde el consumo energético o la latencia son críticos.
- Benchmark de referencia para comparar el rendimiento de la toolchain MXQ frente al checkpoint original de timm (retención del 100,46 % en top-1).

## Benchmarks y rendimiento

| Benchmark | Conjunto | Metrica | Resultado |
|---|---|---|---|
| ImageNet top-1 | imagenet/val/all-50000 (50.000 muestras) | top1_accuracy | 0,71246 |
| Retencion frente a referencia | mismo conjunto | retention_percent | 100,4597 % |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto pesa 6.957.328 bytes (~6,96 MB), por lo que el peso en memoria es inferior a 10 MB en el formato MXQv7, más las activaciones intermedias (no cuantificadas en la información).
- GPU recomendadas: no disponibles; el modelo está etiquetado para `aries-rb`, el entorno de Mobilint, y no se especifican GPU de consumo general (A100, H100, RTX 4090) en la documentación proporcionada.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay confirmación en la información disponible sobre compatibilidad con CUDA o GPUs comerciales.
- Opciones de despliegue: runtime de Mobilint con los modos `single`, `multi`, `global4` y `global8`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican aquí). El upstream timm puede ejecutarse en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/fbnetc_100_rmsp_in1k | no disponible (~6,96 MB en MXQv7) | Clasificacion ImageNet-1k | top-1 0,71246 (val 50k) | Apache-2.0 | Hugging Face (repo mobilint) |
| timm/fbnetc_100.rmsp_in1k | no disponible | Clasificacion ImageNet-1k | no disponible en la informacion | Apache-2.0 | Hugging Face (repo timm) |
| Otras variantes FBNet de timm | no disponible | Clasificacion ImageNet-1k | no disponible en la informacion | Apache-2.0 | Hugging Face (repo timm) |

La información proporcionada no incluye datos de rendimiento de los modelos comparables, por lo que la comparativa numérica queda limitada al resultado del artefacto de Mobilint. No se dispone de alternativas de otros proveedores con métricas verificables en esta ficha.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin reentrenamiento o ajuste fino.
- Precisión top-1 de 0,71246: aproximadamente un 28,8 % de las imágenes de validación se clasifican incorrectamente en primera opción. No es adecuado para tareas donde un error de clasificación tenga consecuencias críticas sin una etapa de verificación.
- Sesgos: no se documentan análisis de sesgo, robustez a dominios desplazados, ni evaluación por subgrupos. Los sesgos heredados de ImageNet-1k (desequilibrio de clases, sesgos geográficos y culturales en las anotaciones) son aplicables.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de confianza excesiva en predicciones erróneas; se recomienda umbralizar la probabilidad top-1.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin componente lingüístico).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; la model card advierte de que la publicación no otorga derechos adicionales y que la licencia upstream de timm sigue siendo aplicable. No se registró una comprobación de términos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene revisar antes de un uso comercial.
- Dependencia del runtime de Mobilint: el artefacto MXQv7 está compilado para su toolchain y el entorno `aries-rb`; la portabilidad a otros runtimes no está documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni comunidad que valide el artefacto más allá del release check.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/fbnetc_100_rmsp_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/fbnetc_100.rmsp_in1k/blob/d48d5c1d41488815cf985be3aebeb2641f5ca280/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/fbnetc_100_rmsp_in1k

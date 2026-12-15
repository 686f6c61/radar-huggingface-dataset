# mobilint/resnetaa101d_sw_in12k_ft_in1k

## Resumen

`mobilint/resnetaa101d_sw_in12k_ft_in1k` es una conversión del checkpoint de visión por computador `resnetaa101d.sw_in12k_ft_in1k` de la librería `timm` (Hugging Face), empaquetado en formato MXQv7 para su despliegue sobre el acelerador ARIES-RB de Mobilint. Se trata de una red convolucional ResNet-Aa de 101 capas con atención, preentrenada en ImageNet-12k y ajustada fina en ImageNet-1k, orientada a clasificación de imágenes (1.000 clases).

El modelo no es un modelo generativo ni un LLM: es un clasificador de imágenes de propósito general que Mobilint publica como artefacto compilado y verificado para su hardware. Su relevancia radica en que permite ejecutar un backbone de visión de alta precisión (84,072 % top-1 en ImageNet-1k) sobre un acelerador de borde, con modos de ejecución configurables (`single`, `multi`, `global4`, `global8`) y una retención de precisión del 99,95 % respecto al modelo de referencia.

La ficha se centra en los datos disponibles en la model card y en el JSON de release check; buena parte de las especificaciones típicas de un LLM (contexto, cuantización, idiomas) no aplican o no están documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-Aa (ResNet con atención), 101 capas, backbone convolucional de clasificación de imágenes |
| Parametros totales | no disponible (el artefacto MXQv7 ocupa 46.885.508 bytes, unos 44,7 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye como MXQv7 compilado para ARIES-RB |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (checkpoint y código timm) |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); el checkpoint original de timm es PyTorch |
| Pipeline | image-classification |
| Libreria | mobilint |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Esquema de inferencia | all |
| SHA-256 | f682068cafef1644a297e059c4f91df0ec258e6fe2951f4c0a4cae2b82f75fc2 |
| Version de release check | 1.5.1, run 20261205T111608Z-7b878215, toolchain 2ce0bc8a4676 |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-Aa (ResNet with Attention), una variante de ResNet que incorpora bloques de atención en las etapas de la red para mejorar la agregación de características espaciales. El checkpoint procede de `timm/resnetaa101d.sw_in12k_ft_in1k`, es decir, un backbone de 101 capas preentrenado en ImageNet-12k y posteriormente ajustado finamente en ImageNet-1k (1.000 clases). El modelo card indica que los datos de entrenamiento registrados son ImageNet-1k tras el ajuste fino.

La versión publicada por Mobilint no es el checkpoint original en PyTorch, sino una compilación a formato MXQv7 realizada con su toolchain (hash `2ce0bc8a4676`) y verificada mediante un release check (versión 1.5.1). El artefacto soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que corresponden a distintas configuraciones de paralelismo o reparto de trabajo sobre el acelerador ARIES-RB. No se documenta en la información disponible el detalle de datos de entrenamiento (número de tokens o imágenes, composición del dataset más allá de ImageNet-12k e ImageNet-1k) ni si hubo técnicas de aumento o regularización específicas.

## Capacidades

- Clasificación de imágenes en 1.000 clases (ImageNet-1k).
- Extracción de características visuales como backbone convolucional.
- Ejecución sobre el acelerador ARIES-RB de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- Inferencia compilada en formato MXQv7 con verificación de retención de precisión (99,95 % de top-1 respecto al modelo de referencia).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware de borde: el modelo puede desplegarse en el acelerador ARIES-RB para etiquetar imágenes en 1.000 categorías con una precisión top-1 del 84,072 %, adecuado para cámaras industriales o dispositivos con recursos limitados.
- Filtrado y organización automática de catálogos de imágenes: usar el clasificador para asignar categorías ImageNet a grandes volúmenes de imágenes y facilitar el etiquetado previo o la indexación.
- Backbone para tareas downstream: extraer características con la red ResNet-Aa y entrenar cabezas específicas (detección, segmentación, clasificación fine-grained) sobre dominios propios.
- Control de calidad visual en líneas de fabricación: clasificar piezas o defectos en categorías predefinidas, aprovechando los modos `global4`/`global8` para repartir la carga entre varios aceleradores.
- Moderación de contenido basada en categorías visuales: clasificación rápida de imágenes entrantes en un conjunto cerrado de clases para disparar revisiones posteriores.
- Prototipado de pipelines de visión en entornos Mobilint: validar la integración del toolchain MXQv7 y el release check antes de portar modelos propios al acelerador.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Protocolo |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | top-1 accuracy | 0,84072 (84,072 %) | imagenet/imagenet-top1@1 |
| Retencion respecto al modelo de referencia | top-1 accuracy | 99,9548 % | release check 1.5.1 |

Datos del release check 1.5.1 (run `20261205T111608Z-7b878215`, toolchain `2ce0bc8a4676`) sobre el conjunto de validación completo de ImageNet (50.000 muestras). No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto MXQv7 ocupa 46.885.508 bytes (aproximadamente 44,7 MiB), por lo que el modelo es muy ligero.
- GPU recomendadas: el artefacto está compilado para el acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU convencionales en la información disponible.
- Cabe en GPU consumer: no disponible (el formato MXQv7 está orientado al hardware ARIES-RB; para GPU convencionales habría que usar el checkpoint original de timm en PyTorch).
- Opciones de despliegue: toolchain de Mobilint con formato MXQv7 y modos `single`, `multi`, `global4`, `global8`; para el checkpoint original, la librería `timm` (PyTorch). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnetaa101d_sw_in12k_ft_in1k | no disponible (44,7 MiB en MXQv7) | no aplica | 84,072 % top-1 ImageNet-1k | Apache-2.0 | Hugging Face (Mobilint) |
| timm/resnetaa101d.sw_in12k_ft_in1k | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes ResNet-Aa de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al checkpoint original de timm del que deriva este artefacto, ya que no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador de imágenes con un conjunto cerrado de 1.000 clases ImageNet; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, tool calling ni agentes.
- El artefacto MXQv7 está compilado para el acelerador ARIES-RB; su uso en otro hardware no está documentado y probablemente requiera reconversión desde el checkpoint original de timm.
- La licencia Apache-2.0 del checkpoint y del código timm se mantiene; la publicación por parte de Mobilint no concede derechos adicionales.
- No se registraron términos específicos del dataset de entrenamiento en el onboarding (solo se indica ImageNet-1k); conviene revisar los términos de uso de ImageNet para usos comerciales.
- Riesgo de sesgo heredado del dataset ImageNet-1k (clases desbalanceadas, sesgos de representación) y de alucinación en el sentido de clasificaciones erróneas en imágenes fuera de distribución.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-15) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnetaa101d_sw_in12k_ft_in1k
- Checkpoint original de timm: https://huggingface.co/timm/resnetaa101d.sw_in12k_ft_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetaa101d_sw_in12k_ft_in1k

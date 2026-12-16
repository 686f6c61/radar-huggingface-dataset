# mobilint/tf_efficientnetv2_b0_in1k

## Resumen

`mobilint/tf_efficientnetv2_b0_in1k` es una conversión del modelo de clasificación de imágenes EfficientNetV2-B0 de la familia `timm` (PyTorch Image Models), publicada por Mobilint en formato MXQv7 para su toolchain de compilación y despliegue en hardware propio (etiqueta `aries-rb`). No es un modelo de lenguaje: es una red convolucional entrenada sobre ImageNet-1k para clasificación de imágenes en 1.000 clases.

El checkpoint original proviene de `timm/tf_efficientnetv2_b0.in1k`, con arquitectura EfficientNetV2-B0 (familia de CNNs con convoluciones fusionadas MBConv/Fused-MBConv y escalado compuesto). El repo de Mobilint incluye el artefacto compilado (`aries-rb/`, 9.434.174 bytes, SHA-256 `63cbce28803691284e40bd2da8c1da2108c32dd6cd1a7aedc149f403d03dcc91`) y los resultados de su release check 1.5.1: 77,944 % de top-1 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,45 % respecto al modelo de referencia.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de despliegue de un clasificador EfficientNetV2-B0 en el stack de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`, y licencia Apache-2.0 tanto en código como en checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-B0 (CNN, convoluciones fusionadas MBConv/Fused-MBConv) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es MXQv7 (formato compilado de Mobilint) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 (codigo timm y checkpoint) |
| Formato de pesos | MXQv7 (artefacto compilado `aries-rb/`); checkpoint upstream en timm/PyTorch |
| Entrada | Imagen RGB (resolucion de inferencia no especificada en la ficha) |
| Salida | 1.000 clases de ImageNet-1k |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| Tamano del artefacto | 9.434.174 bytes (SHA-256 `63cbce28803691284e40bd2da8c1da2108c32dd6cd1a7aedc149f403d03dcc91`) |

## Arquitectura y entrenamiento

EfficientNetV2-B0 es una red convolucional de la familia EfficientNetV2, que introduce bloques Fused-MBConv en las primeras etapas para acelerar el entrenamiento y el rendimiento en hardware moderno, junto con escalado compuesto de profundidad, anchura y resolución. El checkpoint original (`tf_efficientnetv2_b0.in1k`) fue entrenado sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento) dentro del proyecto `timm` de Hugging Face.

La publicación de Mobilint no reentrena el modelo: lo compila a su formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T111608Z-5cfe8157`) con esquema de inferencia `all` y modos de ejecución `single`, `multi`, `global4` y `global8`. No se documentan en la información disponible detalles sobre aumentos de datos, recetas de entrenamiento, regularización ni técnicas de destilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 77,944 % en validación).
- Extracción de características visuales (representaciones intermedias) si se usa el checkpoint upstream de timm.
- Ejecución compilada en el stack de Mobilint (etiqueta `aries-rb`) con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.
- No se documentan capacidades de detección, segmentación, visión-lenguaje ni modo de razonamiento.

## Casos de uso

- Clasificación de imágenes en producción con el stack de Mobilint: el artefacto MXQv7 está compilado para `aries-rb` y permite desplegar el clasificador directamente en el runtime del fabricante sin reconvertir pesos, con modos `single`/`multi`/`global4`/`global8` según el presupuesto de cómputo.
- Filtrado previo en pipelines de datos: usar el modelo como clasificador rápido para etiquetar o descartar imágenes en un corpus antes de pasarlas a un modelo mayor o a un anotador humano, aprovechando su tamaño reducido (9,4 MB compilado).
- Moderación y triaje de contenido visual: clasificar imágenes entrantes en categorías de ImageNet para enrutar revisiones o activar reglas de negocio, dado que el modelo cubre clases de objetos, animales, escenas y alimentos.
- Clasificación en el borde (edge): el tamaño del artefacto y la arquitectura B0 (la variante más pequeña de EfficientNetV2) lo hacen adecuado para dispositivos con recursos limitados donde no cabe un modelo de visión de mayor tamaño.
- Verificación de integridad de despliegue: el repo publica SHA-256 del artefacto y los hashes de anotaciones y lista de muestras del conjunto de evaluación, lo que permite reproducir la medición de 77,944 % de top-1 y auditar que el binario desplegado es el evaluado.
- Línea base de referencia para comparativas: usar el top-1 de 77,944 % y la retención del 99,45 % como referencia al evaluar cuantizaciones o modos de ejecución alternativos del mismo modelo en el toolchain de Mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet (validacion) | Top-1 accuracy | 0,77944 (77,944 %) | 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-5cfe8157`, toolchain `2ce0bc8a4676` |
| ImageNet (validacion) | Retencion top-1 | 99,45388659215027 % | 50.000 muestras | Respecto al modelo de referencia |
| ImageNet (validacion) | Top-5 accuracy | no disponible | - | No publicado en la informacion disponible |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, throughput, latencia o comparativas con otras variantes de EfficientNetV2).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto compilado ocupa 9.434.174 bytes (aproximadamente 9 MB), por lo que el modelo es muy pequeno en memoria; el consumo real depende del runtime y del modo de ejecucion.
- GPU recomendadas: no disponible. El artefacto esta etiquetado con `aries-rb`, el identificador de hardware/runtime de Mobilint; no se documentan GPU comerciales compatibles.
- Cabe en GPU de consumo: no disponible. Por tamano (arquitectura B0, ~9 MB compilado) es plausible en cualquier GPU de consumo, pero la informacion proporcionada no lo confirma ni indica el runtime necesario.
- Opciones de despliegue: runtime de Mobilint para MXQv7 (`single`, `multi`, `global4`, `global8`); el checkpoint upstream de timm puede ejecutarse en PyTorch, pero no se documenta en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/tf_efficientnetv2_b0_in1k | no disponible | imagen | 77,944 % (medido en release check) | Apache-2.0 | MXQv7 | Hugging Face (0 descargas, 0 likes en la informacion dada) |
| timm/tf_efficientnetv2_b0.in1k | no disponible | imagen | no disponible en la informacion | Apache-2.0 (checkpoint) | PyTorch/timm | Hugging Face (upstream) |
| Otras variantes EfficientNetV2 (B1, B2, B3, S) | no disponible | imagen | no disponible | Apache-2.0 (timm) | PyTorch/timm | Hugging Face |

No se dispone en la informacion proporcionada de datos de parametros ni de top-1 de los modelos comparables; la comparativa se limita a origen, licencia y formato.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes en 1.000 clases de ImageNet-1k: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de sesgo y de error en clases fuera de la distribucion de ImageNet-1k; no se documentan analisis de sesgo ni evaluaciones por subgrupo.
- La metrica de 77,944 % de top-1 corresponde a un unico release check (1.5.1) sobre el conjunto de validacion estandar; no hay intervalos de confianza ni evaluaciones independientes en la informacion disponible.
- El artefacto publicado es MXQv7 para el runtime de Mobilint (`aries-rb`); no es directamente cargable en PyTorch, ONNX Runtime ni llama.cpp sin el toolchain del fabricante.
- La model card no documenta terminos del dataset de entrenamiento (ImageNet-1k): "No dataset terms finding was recorded at onboarding". Para uso comercial conviene revisar los terminos de ImageNet-1k ademas de la licencia Apache-2.0.
- La licencia Apache-2.0 del codigo timm y la declaracion Apache-2.0 del checkpoint se heredan; la publicacion de Mobilint no concede derechos adicionales.
- El repo tiene 0 descargas y 0 likes en la informacion proporcionada, lo que indica una adopcion practicamente nula y ausencia de validacion comunitaria.
- No se especifica la resolucion de entrada de inferencia ni el preprocesado exacto (media/desviacion, recorte central), datos necesarios para reproducir el 77,944 %.
- Fecha de creacion del repo: 2026-12-16; el modelo es muy reciente y no hay historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnetv2_b0_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/tf_efficientnetv2_b0.in1k/blob/30b1df5883752d711e047538d9b01db797782818/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnetv2_b0_in1k

# mobilint/tf_efficientnetv2_b3_in21k_ft_in1k

## Resumen

`tf_efficientnetv2_b3_in21k_ft_in1k` es una conversión a formato MXQ del conocido modelo de clasificación de imágenes EfficientNetV2-B3 de la familia timm, publicada por mobilint dentro de su colección de modelos compilados para su plataforma de aceleración (etiqueta `aries-rb`). El modelo original se entrena en dos fases: preentrenamiento en ImageNet-21k (14 millones de imágenes, más de 21.000 clases) y ajuste fino en ImageNet-1k (1.000 clases), lo que le permite ofrecer una precisión top-1 del 81,856 % sobre el conjunto de validación completo de ImageNet.

El modelo resuelve el problema de clasificación de imágenes a nivel de imagen completa (image classification) con un coste computacional moderado, gracias al diseño de EfficientNetV2, que combina convoluciones con bloques de atención y entrenamiento progresivo. La relevancia de esta publicación concreta reside en que mobilint distribuye el checkpoint ya compilado en MXQv7 para su runtime y hardware asociado, con modos de ejecución `single`, `multi`, `global4` y `global8`, lo que facilita el despliegue en entornos de inferencia optimizados sin necesidad de recompilar el grafo.

Se trata de un modelo de visión por computador, no de un modelo de lenguaje: no tiene parámetros de lenguaje, ni ventana de contexto, ni capacidades multilingües en el sentido habitual. El repositorio ocupa 0,0 GB según la ficha de Hugging Face, y el artefacto MXQ pesa 19.367.750 bytes (unos 19,4 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-B3 (CNN con bloques de atención, familia EfficientNetV2) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin componente linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de 19.367.750 bytes); el checkpoint upstream de timm esta en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

EfficientNetV2-B3 es una red neuronal convolucional de la familia EfficientNetV2, que introduce bloques Fused-MBConv en las primeras etapas, un factor de expansión reducido y entrenamiento progresivo con regularización adaptativa. El checkpoint original de timm se preentrena en ImageNet-21k y se ajusta fino en ImageNet-1k, tal como indica la model card. La conversión publicada por mobilint conserva el grafo y lo compila a MXQv7 para su runtime, con soporte de los modos `single`, `multi`, `global4` y `global8` (modos de ejecución del compilador de mobilint, no descritos en detalle en la información disponible).

No se dispone de datos sobre el número exacto de tokens de entrenamiento (no aplica, es visión), la composición detallada del dataset más allá de ImageNet-21k e ImageNet-1k, ni sobre el uso de técnicas de RLHF/DPO (no aplican en clasificación de imágenes). La innovación técnica destacable de esta publicación es la compilación a MXQv7 con verificación de release (release check 1.5.1, run `20261205T111608Z-cf557db3`, toolchain `2ce0bc8a4676`) y la retención de precisión del 99,056 % respecto al modelo original.

## Capacidades

- Clasificación de imágenes a nivel de imagen completa (1.000 clases de ImageNet-1k en el ajuste fino).
- Extracción de características visuales intermedias (el backbone es reutilizable para tareas downstream, aunque la model card no lo detalla).
- Inferencia optimizada mediante el runtime de mobilint en formato MXQv7.
- Modos de ejecución `single`, `multi`, `global4` y `global8` para adaptar el despliegue al hardware.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción: el modelo ofrece un 81,856 % de top-1 en ImageNet-1k, adecuado para etiquetado automático de catálogos, moderación de contenido o filtrado de imágenes en lotes.
- Clasificación en el borde (edge) con hardware de mobilint: al estar compilado a MXQv7 y pesar unos 19,4 MB, es viable ejecutarlo en dispositivos con recursos limitados usando el runtime de mobilint y los modos `single`/`multi`.
- Preetiquetado para anotación humana: se usa como primer paso para generar etiquetas candidatas sobre grandes volúmenes de imágenes y reducir el coste de anotación manual.
- Extracción de características para búsqueda visual: el backbone de EfficientNetV2-B3 puede alimentar índices de similitud de imágenes en sistemas de recuperación.
- Control de calidad industrial: clasificación de imágenes de producto o de defectos en líneas de fabricación, siempre que las clases de interés se mapeen a las 1.000 clases de ImageNet-1k o se reentrene el modelo.
- Evaluación comparativa de runtimes: al publicarse con un release check y métricas de retención, sirve como referencia para medir el rendimiento del runtime de mobilint frente al checkpoint original de timm.
- Filtrado previo en pipelines de visión más complejos: descartar o priorizar imágenes antes de pasarlas a modelos más costosos (detección, segmentación, VLM).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet | top-1 accuracy | 0,81856 (81,856 %) | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-cf557db3` |
| Retencion respecto al original | top-1 accuracy | 99,056 % | ImageNet val | Calculado por mobilint |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQ pesa 19,4 MB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; el modelo está orientado al runtime y hardware de mobilint (etiqueta `aries-rb`).
- Cabe en GPU de consumo: previsiblemente sí por tamaño (19,4 MB), pero no se confirma compatibilidad con GPUs consumer en la información disponible.
- Opciones de despliegue: runtime de mobilint con formato MXQv7 (modos `single`, `multi`, `global4`, `global8`); el checkpoint original de timm puede ejecutarse con PyTorch/timm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tf_efficientnetv2_b3_in21k_ft_in1k (esta ficha) | no disponible | no aplica | 81,856 % top-1 en ImageNet-1k | apache-2.0 | Hugging Face (mobilint), MXQv7 |
| EfficientNetV2-B3 original (timm) | no disponible en la informacion | no aplica | referencia upstream (retencion 99,056 %) | apache-2.0 | Hugging Face (timm), PyTorch |
| Otras variantes EfficientNetV2 (B0-B2, S, M, L) | no disponible en la informacion | no aplica | no disponible | apache-2.0 (timm) | Hugging Face (timm) |

No se dispone de datos suficientes para comparar con alternativas de otras familias (ResNet, ConvNeXt, ViT) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto ni mantiene conversaciones; no debe evaluarse con criterios de modelos de lenguaje.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: como todo clasificador, puede asignar etiquetas incorrectas con alta confianza, especialmente en clases poco representadas o imágenes fuera de dominio.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; hereda los sesgos de ImageNet-21k e ImageNet-1k.
- Limitación de clases: el ajuste fino cubre 1.000 clases de ImageNet-1k; para otras taxonomías es necesario reentrenar o adaptar el modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; la model card indica que la licencia upstream sigue siendo aplicable y que la publicación no concede derechos adicionales.
- Caveat de producción: el artefacto MXQv7 está ligado al runtime de mobilint; su uso fuera de ese ecosistema requiere el checkpoint original de timm.
- No se registraron términos de dataset en el onboarding; conviene revisar las condiciones de ImageNet-21k e ImageNet-1k para usos comerciales.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicación reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnetv2_b3_in21k_ft_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/tf_efficientnetv2_b3.in21k_ft_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mobilint-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnetv2_b3_in21k_ft_in1k

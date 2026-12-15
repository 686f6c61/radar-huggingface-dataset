# mobilint/resnet32ts_ra2_in1k

## Resumen

`mobilint/resnet32ts_ra2_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes ResNet-32 con bloques de cuello de botella y "ResNet-D" (variante `resnet32ts.ra2_in1k`) del repositorio `pytorch-image-models` (timm). El autor del repositorio es Mobilint, que lo publica en formato MXQv7 (extensión propia de su toolchain, orientada a sus aceleradores Aries-RB) junto con pesos ONNX, para su uso en pipelines de clasificación de imágenes sobre ImageNet-1k.

El interés de esta ficha es doble: por un lado, documenta un checkpoint compacto (18,8 MB) con una precisión top-1 verificada de 0,78796 sobre las 50.000 muestras de validación de ImageNet; por otro, sirve como ejemplo de publicación de pesos en un formato de compilación específico de hardware (MXQ) con modos de ejecución definidos (`single`, `multi`, `global4`, `global8`). No es un modelo generativo ni multimodal: es un clasificador de imágenes puro, sin capacidades de texto, tool calling ni agentes.

La licencia declarada es Apache-2.0, heredada del código de timm y de la model card del checkpoint original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado del repo es 0,0 GB (el artefacto MXQ ocupa 18.815.338 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-32 con bloques bottleneck y variante ResNet-D (familia `resnet32ts`, `ra2` en timm) |
| Parametros totales | no disponible (el tamaño del artefacto MXQ es 18.815.338 bytes; no se declara el recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 y se menciona ONNX en los tags |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (toolchain de Mobilint) y ONNX (según tags) |
| Entrada | imagen (clasificación ImageNet-1k, 1.000 clases) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `35882d5dc21da47515834c1d7a55a05678ccc66c5785e3a1961d1e8dc7863ab7` |
| Toolchain de release | 1.5.1, hash `2ce0bc8a4676`, run `20261205T111608Z-21085b63` |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet de 32 capas en la variante "ts" (tiered/stage-based) con bloques bottleneck y mejoras del tipo ResNet-D (`ra2`), tal como se implementa en `timm`. Es una CNN convolucional clásica, sin mecanismos de atención ni componentes transformer; su función es producir un vector de logits sobre las 1.000 clases de ImageNet-1k a partir de una imagen de entrada.

Los datos de entrenamiento declarados en la model card original son ImageNet-1k. No se documenta en la información disponible el número de épocas, el esquema de aumento de datos, el optimizador, ni si hubo técnicas de regularización específicas (por ejemplo, mixup, cutmix o label smoothing). Tampoco se documenta ningún proceso de ajuste por preferencias (RLHF/DPO), algo esperable en un clasificador discriminativo. La innovación relevante de esta publicación no está en el entrenamiento, sino en el empaquetado: la conversión a MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8`, y la verificación de retención de precisión tras la compilación (99,27 % de retención de top-1 respecto al modelo de referencia).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 verificado de 0,78796 sobre 50.000 muestras).
- Inferencia en cuatro modos de ejecución precompilados (`single`, `multi`, `global4`, `global8`), pensados para distintos esquemas de paralelismo o lote en el acelerador Aries-RB.
- Exportación a ONNX, según los tags del repositorio.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, audio ni vídeo.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingües: no procesa lenguaje.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores Aries-RB: el artefacto MXQv7 está compilado para el toolchain de Mobilint y ofrece modos `single`, `multi`, `global4` y `global8`, lo que permite desplegar el mismo checkpoint con distintos esquemas de paralelismo según el número de dispositivos disponibles.
- Etiquetado automático de conjuntos de datos de imágenes: con una top-1 de 0,78796 sobre ImageNet, el modelo sirve para preetiquetar imágenes en pipelines de curación de datos, dejando la revisión humana para los casos de baja confianza.
- Filtrado y moderación de contenido visual en servidores de bajo consumo: al tratarse de una CNN de 18,8 MB, puede ejecutarse en entornos con presupuesto de memoria muy reducido para descartar categorías concretas antes de un modelo más costoso.
- Clasificación en el borde (edge) o en dispositivos embebidos: el tamaño del artefacto (menos de 19 MB) y la ausencia de dependencias de atención lo hacen adecuado para inferencia local en hardware con recursos limitados.
- Línea base de referencia en experimentos de visión: al ser un checkpoint de timm con precisión documentada y hash verificable, es útil como baseline reproducible en comparativas de modelos de clasificación.
- Verificación de pipelines de compilación: el repositorio incluye el JSON de release check con hashes de anotaciones y de la lista de muestras, lo que permite reproducir la evaluación y validar que una nueva compilación no degrada la precisión (retención declarada del 99,27 %).
- Preprocesado en cadenas de visión más complejas: como primer filtro de categorías antes de un detector o de un modelo multimodal, reduciendo el coste computacional de las etapas posteriores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto de evaluacion | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,78796 | `imagenet/val/all-50000` (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-21085b63` |
| ImageNet-1k | retencion de top-1 | 99,2743 % | mismo conjunto | Retención tras la compilación respecto al modelo de referencia |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 18.815.338 bytes (aproximadamente 18 MB), por lo que el peso en memoria es muy reducido.
- GPU recomendadas: el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8` apuntan a los aceleradores Aries-RB de Mobilint; no se documenta compatibilidad con GPU convencionales en la información disponible.
- Cabe en GPU de consumo: no disponible; no se declara soporte para RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: toolchain de Mobilint (formato MXQv7); exportación a ONNX según los tags, lo que permitiría usar runtimes ONNX (ONNX Runtime, TensorRT) si el grafo exportado es compatible, aunque esto no se confirma en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet32ts_ra2_in1k | no disponible (artefacto de 18,8 MB) | Imagen, 1.000 clases | top-1 0,78796 en ImageNet-1k | Apache-2.0 | Hugging Face (0 descargas) |
| timm/resnet32ts.ra2_in1k | no disponible | Imagen, 1.000 clases | no disponible en esta ficha | Apache-2.0 | Hugging Face (checkpoint original) |
| Otras ResNet de timm (por ejemplo, resnet34) | no disponible | Imagen, 1.000 clases | no disponible | Apache-2.0 | Hugging Face |

La comparativa numérica con alternativas no está disponible en la información proporcionada: solo se dispone de la métrica del checkpoint de Mobilint y de la referencia al checkpoint original de timm, sin cifras de este último en la model card consultada.

## Limitaciones y advertencias

- Es un clasificador cerrado a las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario.
- Riesgo de alucinación en el sentido de falsos positivos: como todo clasificador, puede asignar una clase con alta confianza a imágenes ambiguas o fuera de dominio; no se documentan curvas de calibración ni umbrales recomendados.
- Sesgos conocidos: no se documenta ningún análisis de sesgos; los sesgos de ImageNet-1k (desequilibrio de clases, sesgo geográfico y cultural en las anotaciones) son aplicables al modelo.
- Limitaciones de idioma: no aplica, pero tampoco hay componente lingüístico que permita etiquetas en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; la model card advierte de que la licencia upstream de timm sigue siendo aplicable y que la publicación no concede derechos adicionales.
- El formato MXQv7 es específico del toolchain de Mobilint (release 1.5.1, hash de toolchain `2ce0bc8a4676`); no hay garantía de compatibilidad con versiones distintas del toolchain.
- No se registró una comprobación de términos del conjunto de datos (ImageNet-1k) en el onboarding, según la propia model card; conviene revisar los términos de uso de ImageNet antes de un despliegue comercial.
- El repositorio no tiene descargas ni likes, y el tamaño declarado del repo es 0,0 GB, lo que sugiere una publicación reciente o de baja difusión; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/resnet32ts_ra2_in1k
- Checkpoint original en timm: https://huggingface.co/timm/resnet32ts.ra2_in1k/blob/44519489551b0923b16e600e0356c50a0f1db5c3/README.md
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet32ts_ra2_in1k

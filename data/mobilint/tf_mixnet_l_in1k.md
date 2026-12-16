# mobilint/tf_mixnet_l_in1k

## Resumen

`mobilint/tf_mixnet_l_in1k` es un modelo de clasificación de imágenes basado en la arquitectura MixNet-L, redistribuido por Mobilint en formato compilado MXQv7 para su acelerador Aries-RB. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face y ha sido entrenado sobre ImageNet-1k, por lo que su dominio de aplicación es la clasificación de imágenes en las 1.000 clases estándar de ImageNet.

El modelo se publica como artefacto de despliegue para el hardware de Mobilint, no como pesos PyTorch o safetensors convencionales. La model card documenta una verificación de release (versión 1.5.1) con una precisión top-1 de 0,784 sobre las 50.000 imágenes de validación de ImageNet, lo que supone una retención del 99,52 % respecto al rendimiento de referencia. El checkpoint ocupa aproximadamente 20,5 MB y se distribuye bajo licencia Apache-2.0.

Es relevante para desarrolladores que integran modelos de visión en el acelerador Aries-RB de Mobilint, ya que proporciona un binario ya compilado con modos de ejecución definidos (`single`, `multi`, `global4`, `global8`) y un hash SHA-256 verificable para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixNet-L (red convolucional con convoluciones de profundidad separables mixtas, familia MixNet de timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 compilado; no se detallan esquemas de cuantización) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el modelo upstream en timm está en formato PyTorch |

## Arquitectura y entrenamiento

MixNet-L es una red neuronal convolucional de la familia MixNet, diseñada para reducir el coste computacional mediante convoluciones de profundidad separables con kernels de distintos tamaños combinados en paralelo (mixed depthwise convolutions). El modelo original se entrena sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento) y se distribuye en el repositorio `pytorch-image-models` de Hugging Face.

La versión publicada por Mobilint no incluye los pesos originales en PyTorch, sino un artefacto compilado en formato MXQv7 generado por su toolchain (hash `2ce0bc8a4676`) dentro de la release check 1.5.1. El artefacto soporta los modos de ejecución `single`, `multi`, `global4` y `global8`, que corresponden a distintas configuraciones de paralelismo o agregación en el acelerador Aries-RB. No se documentan en la información disponible detalles sobre el proceso de entrenamiento (número de épocas, aumentos de datos, uso de RLHF/DPO, etc.), más allá de que el dataset de entrenamiento es ImageNet-1k según la model card upstream.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Ejecución en cuatro modos predefinidos: `single`, `multi`, `global4` y `global8`.
- Verificación de integridad mediante SHA-256 (`07094a34fdd803e17bd6d6f9d7506bd95f1dff26ed0d4859b312c7985489353c`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No se documentan capacidades de detección, segmentación ni visión-lenguaje.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el artefacto MXQv7 está compilado específicamente para este acelerador, por lo que se puede desplegar directamente sin conversión adicional y con los modos `single`/`multi`/`global4`/`global8` según el presupuesto de latencia y throughput.
- Filtrado y moderación de contenido visual: con una precisión top-1 de 0,784 sobre ImageNet, el modelo permite clasificar imágenes entrantes en categorías amplias (objetos, animales, escenas) para triaje previo antes de un modelo más costoso.
- Etiquetado automático de imágenes en pipelines de datos: útil para preclasificar grandes volúmenes de imágenes en conjuntos de 1.000 clases antes de un etiquetado fino o de un modelo de visión-lenguaje.
- Verificación de releases y reproducibilidad: el hash SHA-256 y los metadatos de release check (run `20261205T111608Z-b9884e0e`) permiten auditar que el binario desplegado coincide con el evaluado.
- Prototipado de aplicaciones de visión en el ecosistema Mobilint: al ser un modelo pequeño (~20,5 MB) y con licencia Apache-2.0, es adecuado para pruebas de integración en el SDK de Mobilint antes de pasar a modelos mayores.
- Clasificación en dispositivos con recursos limitados: el tamaño reducido del artefacto y la naturaleza convolucional de MixNet-L lo hacen apto para entornos edge donde no cabe un modelo de visión de mayor tamaño.
- Benchmarking interno del acelerador Aries-RB: el modelo sirve como referencia de rendimiento (top-1 0,784) para comparar configuraciones de compilación y modos de ejecución del toolchain.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,784 | Release check 1.5.1, run `20261205T111608Z-b9884e0e` |
| ImageNet-1k (val) | Retencion top-1 | 99,52 % | Respecto al rendimiento de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 está destinado al acelerador Aries-RB de Mobilint, no a GPU convencionales.
- GPU recomendadas: no aplica; el modelo se ejecuta sobre el acelerador Aries-RB. No se documenta compatibilidad con A100, H100, RTX 4090 ni otras GPU.
- Cabe en consumer GPU: no disponible; el formato MXQv7 es específico del hardware de Mobilint.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/tf_mixnet_l_in1k | no disponible | no aplica | 0,784 | Apache-2.0 | Hugging Face (MXQv7 para Aries-RB) |
| timm/tf_mixnet_l.in1k | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (PyTorch) |
| Otras variantes MixNet de timm (mixnet_s, mixnet_m) | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (PyTorch) |

La comparativa se limita a la familia MixNet de timm, ya que no se dispone de datos de rendimiento de alternativas en la información proporcionada. El modelo de Mobilint es una redistribución compilada del checkpoint `timm/tf_mixnet_l.in1k`, por lo que su precisión debería ser equivalente a la del original en el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes únicamente: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Dominio restringido a las 1.000 clases de ImageNet-1k; no cubre categorías fuera de ese conjunto.
- La precisión top-1 de 0,784 implica una tasa de error del 21,6 % en ImageNet-1k, con el consiguiente riesgo de clasificaciones incorrectas en producción.
- Sesgos conocidos: no se documentan en la información disponible, pero hereda los sesgos del dataset ImageNet-1k (desequilibrio de clases, sesgos demográficos y culturales en las anotaciones).
- El artefacto está compilado para el acelerador Aries-RB de Mobilint; no es portable a GPU convencionales sin el toolchain correspondiente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de timm sigue siendo aplicable y la publicación no otorga derechos adicionales. No se registró un análisis de términos del dataset ImageNet-1k en el onboarding, lo que puede ser relevante para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan esquemas de cuantización ni precisión numérica del artefacto MXQv7, lo que dificulta estimar el impacto en precisión respecto al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/tf_mixnet_l_in1k
- Modelo upstream en timm: https://huggingface.co/timm/tf_mixnet_l.in1k/blob/33f944781dc32676d8b8aa553fb6715ce6fd4f31/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_mixnet_l_in1k

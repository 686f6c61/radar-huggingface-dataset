# mobilint/convnext_atto_ols_a2_in1k

## Resumen

`convnext_atto_ols_a2_in1k` es una adaptación del modelo de clasificación de imágenes ConvNeXt-AttO entrenado sobre ImageNet-1k, publicada por Mobilint como artefacto cuantizado en formato MXQv7 para su plataforma de aceleración ARIES-RB. El modelo original procede de la librería `timm` (Hugging Face `pytorch-image-models`), con el checkpoint base `timm/convnext_atto_ols.a2_in1k` y licencia Apache-2.0 declarada en la model card.

ConvNeXt es una red convolucional pura (sin atención) inspirada en el diseño de los transformers de visión, con kernel grande de 7x7 y normalización LayerNorm. La variante "atto" es la más pequeña de la familia, diseñada para entornos con restricciones severas de cómputo. El artefacto pesa aproximadamente 5,3 MB (5.306.280 bytes) y alcanza un 76,97 % de top-1 en ImageNet-1k (50.000 muestras de validación) según la comprobación de release 1.5.1 de Mobilint.

Es relevante para desarrolladores que despliegan clasificadores de imagen en hardware de borde o aceleradores específicos, porque proporciona un binario ya compilado en MXQv7 con modos de ejecución predefinidos (`single`, `multi`, `global4`, `global8`) y una retención del 99,69 % respecto a la precisión de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, variante Atto con kernel 7x7 y LayerNorm) |
| Parametros totales | no disponible (el artefacto MXQv7 ocupa 5.306.280 bytes; el recuento exacto de parámetros del checkpoint base no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen; no procesa texto) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detalla el esquema de cuantización subyacente |
| Idiomas soportados | no disponible (clasificación de imagen, sin componente lingüístico) |
| Licencia | Apache-2.0 (declarada en la model card del checkpoint; el código timm también es Apache-2.0) |
| Formato de pesos | MXQv7 (contenedor `aries-rb/`); el upstream timm distribuye el checkpoint en formato PyTorch/safetensors no especificado en la información disponible |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt, una red convolucional que adopta decisiones de diseño de los transformers de visión: parches no solapados mediante convolución con stride, kernel grande de 7x7 en profundidad, LayerNorm en lugar de BatchNorm, GELU y menos capas de normalización. La variante "atto" reduce canales y bloques para minimizar el coste computacional. El sufijo `ols_a2` indica el esquema de ajuste de hiperparámetros de timm (OLS con factor de escala 2), y `in1k` indica entrenamiento sobre ImageNet-1k.

El modelo se entrenó sobre ImageNet-1k según la model card. No se dispone de información sobre el número exacto de tokens/imágenes vistas, composición del dataset, técnicas de aumento de datos ni si hubo destilación. La model card de Mobilint no documenta innovaciones técnicas adicionales más allá del empaquetado en MXQv7 y la compilación con `inference_scheme: all` para los cuatro modos de ejecución soportados. El entrenamiento y la evaluación del upstream son los de timm; Mobilint solo aporta la conversión y verificación de release.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 de 0,7697 sobre 50.000 muestras de validación).
- Inferencia en cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, orientados a distintos niveles de paralelismo o agregación en el acelerador ARIES-RB.
- Ejecución compilada para el runtime `mobilint` / `aries-rb`, sin necesidad de recompilar desde PyTorch.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imagen.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el artefacto de 5,3 MB cabe en memoria muy reducida y se ejecuta en el acelerador ARIES-RB, adecuado para cámaras inteligentes o sensores con presupuesto de cómputo mínimo.
- Filtrado previo en pipelines de visión: usar el top-1 de 0,77 como primera etapa para descartar categorías irrelevantes antes de un modelo mayor, reduciendo coste computacional en servidores de inferencia.
- Indexación y etiquetado automático de catálogos de producto: clasificar imágenes en las 1.000 clases de ImageNet como etiquetado débil para búsqueda o moderación.
- Prototipado rápido de clasificadores: al estar ya compilado en MXQv7 y verificado con un protocolo reproducible (release 1.5.1, run `20261206T052652Z-e9e592ff`), sirve como línea base para comparar precisión y latencia en el hardware objetivo.
- Validación de cuantización en producción: el campo `retention_percent` (99,69 % de retención de top-1) permite monitorizar la degradación introducida por la compilación frente al checkpoint original de timm.
- Sistemas de control de calidad industrial: clasificación de piezas o defectos reentrenando la cabeza sobre las 1.000 clases o ajustando el modelo a un conjunto propio, dado que la licencia Apache-2.0 permite uso comercial y modificación.
- Detección de contenido en flujos de vídeo: ejecución por fotograma en modo `multi` o `global4`/`global8` para agregar predicciones a lo largo de una secuencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Protocolo |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | top-1 accuracy | 0,7697 | `imagenet/imagenet-top1@1`, release check 1.5.1, run `20261206T052652Z-e9e592ff` |
| Retencion frente a referencia | retention_percent top-1 | 99,6917 % | respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 5.306.280 bytes (aproximadamente 5,1 MiB), por lo que el peso en memoria es muy reducido.
- GPU recomendadas: el artefacto está compilado para el acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es específico de la plataforma `mobilint`/`aries-rb` y no se indica que sea ejecutable en CUDA estándar.
- Opciones de despliegue: runtime `mobilint` con el contenedor `aries-rb/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/convnext_atto_ols_a2_in1k` | no disponible (artefacto de 5,3 MB) | imagen (resolucion no indicada) | top-1 0,7697 en ImageNet-1k | Apache-2.0 | Hugging Face, formato MXQv7 para ARIES-RB |
| `timm/convnext_atto_ols.a2_in1k` | no disponible | imagen | referencia upstream (retencion del 99,69 % respecto a este) | Apache-2.0 | Hugging Face, checkpoint PyTorch |
| Otras variantes ConvNeXt de timm (p. ej. `convnext_nano`, `convnext_tiny`) | no disponible | imagen | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

No se dispone de datos numéricos de las variantes alternativas en la información proporcionada; la única comparación cuantitativa documentada es la retención del 99,69 % frente al checkpoint de referencia de timm.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet-1k: no generaliza a categorías fuera de ese conjunto sin reentrenamiento o ajuste fino.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase y sesgos de representación); no se documenta análisis de sesgo en la model card.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que "publication grants no additional rights" y que la licencia upstream de timm sigue siendo aplicable.
- No se registraron términos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding; conviene verificar las condiciones de ImageNet para usos comerciales.
- El formato MXQv7 y el runtime `mobilint`/`aries-rb` son específicos de Mobilint; la portabilidad a otras plataformas no está documentada.
- La cuantización introduce una pérdida de precisión del 0,31 % en top-1 respecto a la referencia (retención del 99,69 %); en dominios distintos de ImageNet la degradación podría ser mayor.
- No se documentan latencias, throughput ni requisitos de memoria en tiempo de ejecución, lo que dificulta estimar el rendimiento en producción sin medirlo en el hardware objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/convnext_atto_ols_a2_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/convnext_atto_ols.a2_in1k/blob/e5c9e1af0cd67a61db8ebe00a6c57019704b2a07/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/convnext_atto_ols_a2_in1k

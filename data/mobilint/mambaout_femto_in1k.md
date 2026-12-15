# mobilint/mambaout_femto_in1k

## Resumen

`mobilint/mambaout_femto_in1k` es una conversión a formato ONNX/MXQ del checkpoint `timm/mambaout_femto.in1k`, un clasificador de imágenes de la familia MambaOut en su variante "femto" (la más pequeña de la familia), originalmente publicada en el repositorio `pytorch-image-models` (timm) de Hugging Face. El modelo está entrenado sobre ImageNet-1k y realiza clasificación de imágenes en 1.000 clases.

El valor de esta publicación concreta no está en el modelo en sí, sino en el empaquetado: Mobilint distribuye el checkpoint en su formato propietario MXQv7 dentro de la carpeta `aries-rb/`, pensado para su toolchain de compilación y despliegue en hardware de inferencia de bajo consumo (modos `single`, `multi`, `global4` y `global8`). El checkpoint pesa 11.962.196 bytes (aproximadamente 11,4 MiB) y declara una precisión top-1 de 0,79654 sobre los 50.000 ejemplos de validación de ImageNet.

Es relevante para desarrolladores que trabajen con despliegue de visión por computador en dispositivos con recursos limitados y para quienes necesiten una referencia de rendimiento de la familia MambaOut en un runtime concreto. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaOut (familia timm, variante femto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos de ejecución `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el checkpoint upstream de timm se distribuye en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

MambaOut es una familia de redes de clasificación de imágenes propuesta como contrapunto a los modelos de espacio de estados (SSM) tipo Mamba aplicados a visión. La familia explora hasta qué punto las capas SSM aportan ventaja real frente a bloques de atención y convolución en tareas de reconocimiento de imágenes, y en su configuración "femto" es la variante de menor coste computacional del conjunto. La arquitectura concreta de la variante femto (número de bloques, dimensiones, resolución de entrada) no está detallada en la información disponible.

El entrenamiento se realizó sobre ImageNet-1k, según la model card upstream. No se documenta en la información proporcionada el número de tokens o imágenes vistas, la composición del dataset más allá de ImageNet-1k, ni si hubo fases de ajuste fino adicionales. La conversión publicada por Mobilint se generó con la release check 1.5.1 (run `20261205T111608Z-fa19f510`, toolchain `2ce0bc8a4676`) y el esquema de inferencia compilado es `all`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el runtime de Mobilint (MXQv7) con cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- Sin capacidades multilingües (no procesa texto).
- Sin modo de razonamiento (thinking) ni capacidades de audio o vídeo.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el checkpoint de 11,4 MiB y el formato MXQ compilado permiten desplegar reconocimiento de 1.000 categorías en hardware de bajo consumo con un presupuesto de memoria muy reducido.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar imágenes antes de pasar a modelos más costosos (detección, segmentación o modelos multimodales).
- Prototipado rápido de aplicaciones de visión: al estar disponible en timm y en formato ONNX/MXQ, se puede integrar en un flujo de experimentación sin necesidad de entrenar desde cero.
- Benchmarking de runtimes de inferencia: el modelo sirve como referencia reproducible (0,79654 top-1 sobre 50.000 muestras) para comparar el rendimiento de distintos backends de despliegue.
- Moderación de contenido basada en categorías: clasificación de imágenes entrantes en categorías conocidas para aplicar reglas de filtrado.
- Control de calidad en líneas de producción: clasificación de piezas o productos en categorías predefinidas cuando las clases de interés coinciden con las de ImageNet.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,79654 | 50.000 muestras (val) |
| ImageNet-1k | retention top-1 | 99,7545 % | respecto al checkpoint de referencia |

Los datos provienen de la release check 1.5.1 de Mobilint (run `20261205T111608Z-fa19f510`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint MXQ ocupa 11.962.196 bytes (aproximadamente 11,4 MiB), por lo que el requisito de memoria es muy bajo.
- GPU recomendadas: no disponible. El formato MXQv7 está orientado al toolchain de Mobilint y a su hardware `aries-rb`.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint, aunque no se documenta compatibilidad con GPUs convencionales en la información proporcionada.
- Opciones de despliegue: runtime de Mobilint (formato MXQv7); el checkpoint upstream de timm puede ejecutarse con PyTorch/timm y exportarse a ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/mambaout_femto_in1k | no disponible | no aplica | top-1 0,79654 en ImageNet-1k | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/mambaout_femto.in1k | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (checkpoint original) |
| Otras variantes MambaOut (familia timm) | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face / GitHub timm |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros autores (por ejemplo, ResNet, MobileNet o ViT pequeños).

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo generalista de visión.
- No se documentan sesgos conocidos del checkpoint en la información disponible, pero al estar entrenado solo con ImageNet-1k hereda los sesgos de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de idioma: no aplica (modelo de visión).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales más allá de la licencia upstream de timm.
- El formato MXQv7 es propietario de Mobilint; su uso fuera del toolchain de Mobilint puede requerir conversión.
- La model card no documenta términos específicos del dataset de entrenamiento (ImageNet-1k) más allá de la mención al propio dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mambaout_femto_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/mambaout_femto.in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_femto_in1k

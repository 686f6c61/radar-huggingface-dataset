# mobilint/swinv2_base_window16_256_ms_in1k

## Resumen

`swinv2_base_window16_256_ms_in1k` es una conversión a formato MXQv7 del conocido modelo de clasificación de imágenes Swin Transformer V2 Base (ventana de 16, resolución 256, entrenado en ImageNet-1k), publicado por Mobilint dentro de su catálogo de modelos optimizados para sus aceleradores Aries-RB. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face y se distribuye aquí en un formato propietario (MXQv7) acompañado de un artefacto ONNX, con el objetivo de ejecutarse sobre el hardware de inferencia de Mobilint.

Se trata de un transformer jerárquico con atención por ventanas desplazadas, de aproximadamente 88 millones de parámetros, pensado para clasificación de imágenes a 256×256 píxeles sobre las 1.000 clases de ImageNet-1k. La relevancia de esta publicación es fundamentalmente operativa: permite desplegar un backbone de visión consolidado en el stack de Mobilint con modos de ejecución precompilados (`single`, `multi`, `global4`, `global8`) y una precisión top-1 verificada de 0,84618 sobre las 50.000 imágenes de validación de ImageNet.

No es un modelo generativo ni multimodal: es un clasificador de imagen puro, por lo que su uso se limita a tareas de reconocimiento y etiquetado de imágenes o como backbone congelado para tareas derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (transformer jerárquico con atención por ventanas desplazadas) |
| Parametros totales | Aproximadamente 88 millones (variante Base de SwinV2; no se indica cifra exacta en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 256×256, ventana de 16) |
| Tipos de cuantizacion | No disponible (formato MXQv7 propietario; no se detallan niveles de cuantización) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT (según la model card del checkpoint); el código de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint) y ONNX |

## Arquitectura y entrenamiento

El modelo es un Swin Transformer V2 en configuración Base, con tamaño de ventana 16 y resolución de entrada 256×256. SwinV2 es un transformer jerárquico que construye mapas de características multiescala mediante bloques de atención por ventanas desplazadas, lo que reduce el coste cuadrático de la atención frente a un ViT estándar. La variante V2 introduce mejoras de estabilidad y escalado respecto a SwinV1 (como la atención con sesgo logarítmico continuo y la normalización residual post-LN), orientadas a entrenar modelos más grandes sin inestabilidad.

El entrenamiento original se realizó sobre ImageNet-1k, según declara la model card de origen. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset, técnicas de regularización, aumento de datos ni si hubo fases de ajuste adicionales. Tampoco se documenta en esta ficha si la conversión a MXQv7 introduce cuantización o poda, más allá de que el artefacto resultante ocupa 138.687.952 bytes (aproximadamente 132 MB) y se ejecuta en los modos `single`, `multi`, `global4` y `global8` del toolchain de Mobilint.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales como backbone congelado para tareas derivadas (detección, segmentación, recuperación de imágenes) si se reutiliza el modelo original en timm.
- Inferencia optimizada para el hardware Aries-RB de Mobilint mediante los modos precompilados `single`, `multi`, `global4` y `global8`.
- Exportación en ONNX para integración en pipelines de inferencia estándar.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo etiqueta imágenes a 256×256 en una de las 1.000 clases de ImageNet con una precisión top-1 verificada de 0,84618, adecuado para filtrado y organización de catálogos visuales.
- Moderación y triaje visual: como primer filtro para detectar categorías de contenido en flujos de subida de imágenes, aprovechando la baja latencia esperada de un modelo de 88 millones de parámetros en hardware dedicado.
- Backbone para transferencia de aprendizaje: congelar las características de SwinV2 Base y entrenar una cabeza ligera para tareas específicas de dominio (clasificación médica, defectos industriales) cuando no se requiere un modelo fundacional grande.
- Sistemas de visión embebidos en el acelerador Aries-RB: despliegue en dispositivos con el runtime de Mobilint usando los modos `global4`/`global8` para equilibrar latencia y throughput según el presupuesto de cómputo.
- Etiquetado asistido de datasets: preclasificar grandes volúmenes de imágenes para acelerar la anotación humana antes de entrenar modelos propios.
- Recuperación y búsqueda visual: usar los embeddings intermedios del transformer como representación para indexar y recuperar imágenes similares en un motor de búsqueda interno.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,84618 | 50.000 muestras de validación |

Los resultados proceden del release check 1.5.1 de Mobilint (run `20261205T111608Z-796e2f88`, toolchain `2ce0bc8a4676`). El campo `retention_percent` indica 100,026 % respecto a la referencia, lo que sugiere que la conversión a MXQv7 no degrada la precisión top-1 del checkpoint original. No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa aproximadamente 132 MB, por lo que la huella en memoria es reducida y compatible con GPUs de gama media.
- GPU recomendadas: el modelo está orientado al acelerador Aries-RB de Mobilint; en GPUs convencionales puede ejecutarse la versión ONNX en tarjetas como RTX 3060/4090 o superiores, aunque no se documentan requisitos mínimos.
- Cabe en GPU de consumo: sí, por tamaño (88 M de parámetros) es apto para GPUs de consumo, si bien el formato MXQv7 está atado al runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint (modos `single`, `multi`, `global4`, `global8`), ONNX Runtime y, para el checkpoint original, timm/PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swinv2_base_window16_256_ms_in1k (este) | ~88 M | Imagen 256×256, ventana 16 | 0,84618 | MIT (checkpoint) / Apache-2.0 (código timm) | Hugging Face (Mobilint) y timm |
| SwinV2 Base original (timm) | ~88 M | Imagen 256×256, ventana 16 | No disponible en esta ficha | MIT / Apache-2.0 | Hugging Face (timm) |
| ViT-Base/16 (referencia) | ~86 M | Imagen 224×224 | No disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| ConvNeXt-Base (referencia) | ~89 M | Imagen 224×224 | No disponible en esta ficha | MIT | Hugging Face (timm) |

La comparativa se limita a parámetros, formato de entrada y licencia; no se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se incluyen cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-1k, hereda los sesgos de representación de ese dataset (clases desequilibradas, predominio de categorías occidentales y de objetos cotidianos).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una clase con alta confianza a imágenes fuera de distribución; conviene calibrar umbrales en producción.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene capacidades multilingües. La entrada está restringida a imágenes de 256×256 con ventana de 16.
- Restricciones de licencia: la model card declara MIT para el checkpoint, pero el código de timm es Apache-2.0 y la publicación de Mobilint no otorga derechos adicionales; el uso del formato MXQv7 puede estar sujeto a los términos del runtime de Mobilint. No se registraron términos del dataset en el onboarding.
- Caveats para producción: el formato MXQv7 es propietario y requiere el toolchain de Mobilint (versión 1.5.1 o compatible); la reproducibilidad depende del hash de toolchain `2ce0bc8a4676`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción. No se documentan niveles de cuantización ni precisión en otros formatos (FP16, INT8) más allá del resultado top-1 reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/swinv2_base_window16_256_ms_in1k
- Checkpoint original en timm: https://huggingface.co/timm/swinv2_base_window16_256.ms_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swinv2_base_window16_256_ms_in1k
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE

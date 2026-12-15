# mobilint/maxvit_rmlp_nano_rw_256_sw_in1k

## Resumen

`mobilint/maxvit_rmlp_nano_rw_256_sw_in1k` es una conversión y verificación de despliegue del modelo de clasificación de imágenes MaxViT en su variante nano, originalmente publicado en la librería `timm` (PyTorch Image Models) de Hugging Face con el identificador `timm/maxvit_rmlp_nano_rw_256.sw_in1k`. El repositorio lo publica la empresa Mobilint dentro de su iniciativa `mblt-model-arxiv`, que recopila checkpoints convertidos a su formato propietario MXQv7 para su plataforma de aceleración `aries-rb`. No es, por tanto, un modelo nuevo entrenado por Mobilint, sino un artefacto de despliegue derivado de un checkpoint ya existente.

El modelo resuelve la tarea de clasificación de imágenes sobre las 1.000 clases de ImageNet-1k. La arquitectura MaxViT combina atención por ventanas con convoluciones en una jerarquía multi-escala, y la variante `rmlp_nano_rw_256_sw` indica un modelo de tamaño nano con resolución de entrada de 256x256 píxeles, pesos preentrenados con receta "rw" (random weights / receta de entrenamiento de timm) y atención de ventana con solapamiento ("sw", shifted window). El checkpoint convertido ocupa 28.747.928 bytes (unos 27,4 MiB) en formato MXQv7.

Su relevancia es acotada: interesa a desarrolladores que despliegan modelos en el hardware de Mobilint y necesitan una referencia verificada con métricas de precisión reproducibles (top-1 de 0,82846 sobre las 50.000 muestras de validación de ImageNet). Para el resto de casos, lo razonable es usar el checkpoint original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (vision transformer híbrido con atención por ventanas y convoluciones), variante nano `rmlp_nano_rw_256_sw` |
| Parametros totales | no disponible (no se indica el recuento en la información proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada 256x256 píxeles) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (tarea de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 (según la model card del checkpoint; el código de timm es Apache-2.0) |
| Formato de pesos | MXQv7 (formato propietario de Mobilint, 28.747.928 bytes); el checkpoint original de `timm` está en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

MaxViT (Multi-Axis Vision Transformer) es una arquitectura híbrida de visión que alterna bloques de atención por ventanas locales con bloques convolucionales y atención global, organizados en una jerarquía multi-escala con reducción de resolución entre etapas. La variante `rmlp_nano_rw_256_sw` corresponde a un tamaño nano con resolución de entrada de 256x256 y atención de ventana desplazada ("sw"). El sufijo `rmlp` hace referencia a la variante de capa de perceptrón multicapa con mezcla de canales empleada en timm.

El entrenamiento original se realizó sobre ImageNet-1k, según declara la model card. No se dispone en la información proporcionada del número de tokens, la composición exacta del dataset, ni de si hubo etapas de ajuste fino o regularización adicional. El artefacto publicado por Mobilint es una conversión del checkpoint de `timm` al formato MXQv7, verificada mediante una "release check" (versión 1.5.1, ejecución `20261205T111608Z-7b1ad632`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validación de ImageNet.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (top-1 de 0,82846 en validación).
- Extracción de características visuales de la penúltima capa (comportamiento estándar de los modelos de timm; no confirmado explícitamente en la model card).
- Inferencia en los modos de ejecución `single`, `multi`, `global4` y `global8` del runtime `aries-rb` de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el checkpoint MXQv7 está verificado con una precisión top-1 de 0,82846 sobre ImageNet, por lo que sirve como referencia de despliegue en la plataforma `aries-rb`.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías de ImageNet para descartar o etiquetar contenido antes de un pipeline posterior.
- Etiquetado automático de conjuntos de datos: generar etiquetas preliminares a escala sobre imágenes no anotadas para acelerar la curación de datasets.
- Búsqueda visual por similitud: usar las características de la penúltima capa como embedding para indexar y recuperar imágenes parecidas.
- Control de calidad en líneas de inspección: clasificar productos o piezas en categorías predefinidas cuando las clases de interés coinciden con las de ImageNet o tras un ajuste fino.
- Prototipado de modelos de visión en dispositivos con acelerador dedicado: validar el flujo de conversión y ejecución antes de pasar a modelos mayores de la misma familia MaxViT.
- Benchmark de referencia para comparar el rendimiento del runtime `aries-rb` frente a la ejecución en PyTorch/timm del checkpoint original.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (validación, 50.000 muestras) | Top-1 accuracy | 0,82846 | Release check 1.5.1, ejecución `20261205T111608Z-7b1ad632` |
| Retención frente al checkpoint original | Top-1 accuracy | 99,864991923624 % | Calculado por Mobilint en la release check |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, ImageNet-ReaL, ImageNet-V2 o robustez a corrupción).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint MXQv7 ocupa 28.747.928 bytes (unos 27,4 MiB), lo que sugiere un modelo muy pequeño, pero no se indica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El artefacto está orientado al acelerador `aries-rb` de Mobilint; no se especifican GPU de NVIDIA u otros fabricantes.
- Compatibilidad con GPU de consumo: no confirmada. Al ser un formato MXQv7 propietario, no se puede asumir ejecución directa en CUDA sin conversión al checkpoint original de `timm`.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con los modos `single`, `multi`, `global4` y `global8`. Para el checkpoint original de `timm`, sería posible usar PyTorch o exportarlo a ONNX, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/maxvit_rmlp_nano_rw_256_sw_in1k` (este) | no disponible | 256x256 px | Top-1 0,82846 en ImageNet-1k (release check) | Apache-2.0 | MXQv7 en Hugging Face (repo de 0,0 GB declarado) |
| `timm/maxvit_rmlp_nano_rw_256.sw_in1k` | no disponible | 256x256 px | No disponible en la información proporcionada | Apache-2.0 | Checkpoint original en Hugging Face |
| Otras variantes MaxViT de timm (tiny, small, base) | no disponible | 224x224 o 256x256 px según variante | No disponible en la información proporcionada | Apache-2.0 | Checkpoints en Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otras familias (por ejemplo, ConvNeXt, EfficientNet o ViT) en términos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El artefacto está en formato MXQv7, propietario de Mobilint, y solo se documenta su ejecución en el runtime `aries-rb`; no es un checkpoint portable a PyTorch o ONNX sin conversión.
- La model card no detalla el número de parámetros, la composición del dataset de entrenamiento ni posibles sesgos; el modelo se entrenó sobre ImageNet-1k, con los sesgos de clase y de representación habituales en ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet (dominios médicos, satelitales, industriales, etc.).
- La precisión top-1 de 0,82846 corresponde a la validación estándar de ImageNet-1k; no hay datos de robustez ante corrupción, cambios de dominio o imágenes adversarias.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales" y no se registró un hallazgo sobre los términos del dataset de entrenamiento.
- El repositorio declara un tamaño de 0,0 GB y 0 descargas, lo que sugiere que el artefacto puede no estar íntegramente subido o que las métricas de Hugging Face no reflejan su contenido real.
- No hay información sobre latencia, throughput ni consumo de memoria en ejecución, por lo que no se puede garantizar su idoneidad para despliegues con requisitos estrictos de tiempo real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/maxvit_rmlp_nano_rw_256_sw_in1k
- Checkpoint original en timm: https://huggingface.co/timm/maxvit_rmlp_nano_rw_256.sw_in1k
- README del checkpoint original: https://huggingface.co/timm/maxvit_rmlp_nano_rw_256.sw_in1k/blob/02fdc6bbc9a311120ac634df6bdf0cf6a9ce8315/README.md
- Repositorio de PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_rmlp_nano_rw_256_sw_in1k

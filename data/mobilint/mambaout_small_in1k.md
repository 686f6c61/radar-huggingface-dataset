# mobilint/mambaout_small_in1k

## Resumen

`mobilint/mambaout_small_in1k` es una exportación en formato MXQ del modelo de clasificación de imágenes `mambaout_small.in1k`, originalmente publicado en la librería `timm` (PyTorch Image Models) de Hugging Face. Mobilint lo distribuye empaquetado para su toolchain de compilación e inferencia, con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8` en el formato propietario MXQv7.

El modelo resuelve la tarea de clasificación de imágenes sobre las 1.000 clases de ImageNet-1k, con una precisión top-1 de 0,84446 medida sobre las 50.000 muestras del conjunto de validación. La arquitectura de origen es MambaOut, una familia de modelos que combina bloques de atención con bloques de tipo SSM (state space model) sin recurrencia, propuesta como alternativa a los transformers de visión puros.

Su relevancia práctica radica en que proporciona un artefacto ya compilado y verificado (release check 1.5.1) para despliegue en el runtime de Mobilint, con licencia Apache-2.0 heredada del checkpoint de `timm`. El tamaño del repositorio es de 0,1 GB y el fichero MXQ pesa 54.780.980 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MambaOut (bloques de atención y bloques SSM sin recurrencia, familia de visión) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detallan niveles de cuantización |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 (código de `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQ (MXQv7), fichero de 54.780.980 bytes; SHA-256 `101a8c971ce7f37f819de556a0bf8b350c570badde912a1d46203ee1d3f6840c` |

## Arquitectura y entrenamiento

MambaOut es una arquitectura de clasificación de imágenes que combina bloques de atención con bloques de espacio de estados (SSM) sin recurrencia, orientada a evaluar cuánto de la ventaja de los modelos de estado espacio-temporal se debe realmente a la recurrencia. La variante `small` corresponde a la escala pequeña de la familia y se distribuye dentro de `pytorch-image-models` (timm).

El entrenamiento se realizó sobre ImageNet-1k según indica la model card. No se detallan en la información disponible el número de tokens o épocas, la composición exacta del dataset, ni si hubo fases de ajuste fino o regularización específicas. Tampoco se documentan innovaciones de inferencia como decodificación especulativa, ya que la tarea es de clasificación y no de generación.

La exportación de Mobilint añade una capa de compilación: el artefacto MXQv7 se genera con la toolchain de hash `2ce0bc8a4676` y el release check 1.5.1 (run `20261205T111608Z-7558d0cb`), con esquema de inferencia `all` y soporte para los modos `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecución del runtime de Mobilint: `single`, `multi`, `global4` y `global8`.
- Formato MXQv7 listo para el toolchain de compilación e inferencia de Mobilint (no es un checkpoint PyTorch estándar).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa ni capacidades multimodales más allá de la clasificación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Clasificación automática de imágenes en pipelines de visión por computador: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen de entrada, con una precisión top-1 de 0,84446 sobre el conjunto de validación, adecuado para tareas de etiquetado genérico.
- Filtrado y moderación de contenido visual: puede usarse como primera etapa para descartar o etiquetar imágenes según categorías de ImageNet antes de un análisis más fino.
- Indexación y búsqueda de catálogos de imágenes: generar etiquetas de clase para organizar grandes volúmenes de imágenes en bases de datos o motores de búsqueda.
- Verificación de modelos en el runtime de Mobilint: el artefacto incluye un release check reproducible (run `20261205T111608Z-7558d0cb`, toolchain `2ce0bc8a4676`) que permite validar la integridad y el rendimiento del despliegue en los modos `single`, `multi`, `global4` y `global8`.
- Benchmarking de hardware de aceleración: al ser un modelo de clasificación con precisión conocida (0,84446 top-1) y tamaño de fichero concreto (54.780.980 bytes), sirve como referencia para medir latencia y throughput en el runtime de Mobilint.
- Clasificación en el borde (edge) o en dispositivos con runtime propietario: el formato MXQv7 y el tamaño reducido del artefacto (0,1 GB de repositorio) facilitan el despliegue en entornos donde no se quiere cargar un checkpoint PyTorch completo.
- Base para ajuste fino posterior: al derivar de un checkpoint `timm` con licencia Apache-2.0, puede servir como punto de partida para tareas de clasificación específicas, siempre que se respete la licencia upstream.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Protocolo |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | top-1 accuracy | 0,84446 | `imagenet/imagenet-top1@1` |
| ImageNet-1k (retención) | retention_percent top-1 | 99,93372937918629 % | release check 1.5.1 |

Los datos provienen del release check 1.5.1, run `20261205T111608Z-7558d0cb`, toolchain `2ce0bc8a4676`, sobre `imagenet/val/all-50000`. No se han publicado en la información disponible resultados de otros benchmarks ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQv7 ocupa 54.780.980 bytes, lo que da una cota inferior del espacio de pesos, pero no se detalla el pico de memoria de activaciones.
- GPU recomendadas: no disponible; el modelo está empaquetado para el runtime de Mobilint y no se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en tarjetas consumer ni en cuáles.
- Opciones de despliegue: runtime de Mobilint con el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/mambaout_small_in1k` | no disponible | no aplica (clasificación) | top-1 0,84446 en ImageNet-1k (50.000 muestras) | Apache-2.0 | MXQv7 en Hugging Face, runtime Mobilint |
| `timm/mambaout_small.in1k` | no disponible | no aplica (clasificación) | no disponible en la información proporcionada | Apache-2.0 (checkpoint) | Checkpoint `timm` en Hugging Face |
| Otras variantes de la familia MambaOut | no disponible | no aplica (clasificación) | no disponible en la información proporcionada | Apache-2.0 (código `timm`) | Repositorio `pytorch-image-models` |

No se dispone de datos suficientes en la información proporcionada para comparar numéricamente con alternativas de la misma categoría (por ejemplo, otros clasificadores de ImageNet-1k de escala similar). La única comparación directa posible es con el checkpoint upstream `timm/mambaout_small.in1k`, del que este artefacto deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse sobre ImageNet-1k, hereda los sesgos de etiquetado y distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea fuera de la distribución de ImageNet-1k; la precisión top-1 es 0,84446, lo que implica aproximadamente un 15,6 % de errores top-1 en validación.
- Limitaciones de contexto o idioma: no procesa texto ni tiene ventana de contexto; está restringido a las 1.000 clases de ImageNet-1k.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de `timm` (Apache-2.0) sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registró un análisis de términos del dataset de entrenamiento (imagenet-1k) en el onboarding.
- Caveat de producción: el artefacto está en formato MXQv7 y depende del runtime y la toolchain de Mobilint (toolchain `2ce0bc8a4676`, release check 1.5.1); no es un checkpoint PyTorch estándar y no se garantiza su portabilidad a otros runtimes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación/actualización indicada es 2026-12-15, por lo que se trata de una publicación reciente sin validación comunitaria extensa.
- No se detallan los niveles de cuantización aplicados en MXQv7, por lo que no se puede evaluar la pérdida de precisión asociada a la compilación más allá del `retention_percent` de 99,9337 % en top-1.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mambaout_small_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/mambaout_small.in1k/blob/6dab12890168444e9e114f91ccf8b568b73f7228/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_small_in1k

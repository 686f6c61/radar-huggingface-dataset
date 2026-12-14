# keystats/hotosm-african-highway-upernet-convnext-l

## Resumen

El modelo `keystats/hotosm-african-highway-upernet-convnext-l` es un segmentador semántico binario de carreteras sobre ortoimágenes aéreas de 256x256 píxeles, desarrollado por keystats para la tarea *HOT OSM African highway segmentation*. Combina un encoder ConvNeXt-Large (vía `timm`) con un decoder UPerNet de `segmentation-models-pytorch`, sumando 208.189.505 parámetros y un repositorio de 0,8 GB en formato safetensors.

El modelo parte de `keystats/african-roads-upernet-convnext-l`, entrenado primero con 46.863 teselas globales y después con 48.836 teselas africanas, y se ajusta finamente en dos etapas (14 épocas en dominio mixto y 3 épocas a 0,2x de learning rate en teselas del dominio de competición). La métrica objetivo combina 0,5 x F1 de línea central con buffer de 1 m, 0,3 x APLS y 0,2 x TOPO F1, lo que lo hace relevante para proyectos de cartografía vial asistida por IA en zonas con cobertura OSM incompleta.

Su interés práctico radica en que ofrece pesos listos para inferencia en `segmentation-models-pytorch` con una receta de umbralización publicada (histéresis 0,45/0,3 y esqueletonización), y en que documenta de forma explícita las limitaciones de etiquetas automáticas derivadas de OpenStreetMap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UPerNet (`smp.UPerNet`, `decoder_width` 256) con encoder ConvNeXt-Large (`tu-convnext_large`, timm) |
| Parametros totales | 208.189.505 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada fija de 3x256x256 píxeles |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | `other` con `license_name: cc-by-4.0-odbl-1.0` (etiquetas ODbL-1.0; licencias de imagen variables por tesela) |
| Formato de pesos | safetensors |
| Libreria | segmentation-models-pytorch |
| Pipeline | image-segmentation |
| Entrada / salida | 3x256x256 RGB normalizado ImageNet / 1x256x256 logits |
| Drop path rate | 0,2 |
| Modelo base | keystats/african-roads-upernet-convnext-l |

## Arquitectura y entrenamiento

La arquitectura es un segmentador denso clásico: encoder ConvNeXt-Large preentrenado en ImageNet y decoder UPerNet con anchura 256, que combina características multi-escala mediante Pyramid Pooling Module y fusión jerárquica. La entrada son teselas RGB de 256x256 normalizadas con media y desviación estándar de ImageNet en formato NCHW, y la salida es un mapa de logits 1x256x256 que se pasa por sigmoide para obtener probabilidad de carretera por píxel. El entrenamiento usa `drop_path_rate` 0,2 como regularización estocástica de profundidad.

El ajuste se realizó en dos etapas sobre un conjunto que mezcla teselas de competición, de la misma campaña de levantamiento, del país y externas. La etapa A cubre 14 épocas con AdamW (learning rate 5e-05 en encoder y 0,0005 en decoder, weight decay 0,05), un epoch de warmup y decaimiento coseno, con autocast bf16 y clipping de gradiente a 5. La aumentación consiste en transformaciones `d4` (ocho simetrías del cuadrado) más jitter fotométrico. La función de pérdida es una combinación de BCE tolerante, Dice y clDice con un anillo de 3 píxeles marcado como "don't care" alrededor de cada banda de etiqueta. La etapa B añade 3 épocas a 0,2x del learning rate sobre teselas del dominio de competición. Los pesos publicados corresponden a la media móvil exponencial (EMA) de la época 7, seleccionada por la métrica oficial en un holdout de 400 teselas por época, no por pérdida.

## Capacidades

- Segmentación semántica binaria de carreteras sobre teselas aéreas RGB de 256x256 píxeles.
- Producción de mapas de probabilidad por píxel con los que aplicar umbralización histérica y esqueletonización para obtener líneas centrales.
- Detección de trazados viales en entornos africanos con cobertura OSM parcial o de baja calidad.
- Integración directa en `segmentation-models-pytorch` mediante `smp.from_pretrained`.
- Inferencia en GPU con bf16 y en CPU (sin datos de latencia publicados).
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multimodales más allá de la imagen de entrada.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.

## Casos de uso

- Actualización asistida de OpenStreetMap: procesar teselas de OpenAerialMap y volcar las líneas centrales extraídas como candidatos a revisión humana en el editor de OSM, acelerando el mapeo de carreteras en zonas rurales africanas.
- Control de calidad de datos existentes: comparar la máscara predicha con las líneas `highway=*` ya registradas para detectar tramos ausentes, desplazados o mal etiquetados antes de una campaña de campo.
- Planificación logística y humanitaria: generar una capa vectorial de carreteras transitables a partir de ortoimágenes recientes para calcular rutas de acceso en regiones donde el mapa oficial está desactualizado.
- Monitorización de cambios: ejecutar el modelo sobre teselas de dos fechas distintas y comparar las máscaras binarias para identificar nuevas carreteras o tramos abandonados.
- Evaluación de impacto de infraestructuras: cuantificar la longitud de red vial en un área de interés antes y después de un proyecto, usando la esqueletonización de las máscaras para obtener métricas de longitud.
- Entrenamiento de modelos downstream: emplear las probabilidades por píxel como pseudoetiquetas para preentrenar o aumentar un segmentador propio en una región concreta.
- Investigación en teledetección: servir de baseline reproducible para comparar arquitecturas de segmentación fina (pérdidas con clDice, umbralización histérica) en tareas de extracción de redes viarias.

## Benchmarks y rendimiento

Los únicos datos publicados son la curva de entrenamiento con la métrica oficial de la competición y el F1 de máscara en el holdout. No se han publicado comparativas frente a otros modelos.

| Epoca | Etapa | Train loss | Train F1 | Val mask F1 | Official |
|---|---|---:|---:|---:|---:|
| 7 | A | 0,7089 | 0,4181 | 0,4133 | 0,5447 |
| 14 | A | 0,6335 | 0,4430 | 0,4159 | 0,5385 |
| 15 | B | 0,4704 | 0,5236 | 0,4161 | 0,5382 |
| 16 | B | 0,4665 | 0,5261 | 0,4161 | 0,5408 |
| 17 | B | 0,4629 | 0,5279 | 0,4163 | 0,5422 |

La métrica oficial combina 0,5 x F1 de línea central con buffer de 1 m, 0,3 x APLS y 0,2 x TOPO F1. El mejor valor registrado es 0,5447 en la época 7, que es la que se publica como EMA. El F1 de máscara plano con umbral 0,5 se estanca en torno a 0,416, lo que el autor atribuye a que el modelo sobrepredice con ese umbral y a que las etiquetas son bandas de 5 píxeles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 208 millones de parámetros en fp32 los pesos ocupan aproximadamente 0,83 GB, y en bf16/fp16 unos 0,42 GB, más el coste de activaciones para teselas de 256x256.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería poder ejecutar la inferencia en bf16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores; no hay datos oficiales de consumo.
- Opciones de despliegue: `segmentation-models-pytorch` con PyTorch (carga vía `smp.from_pretrained`), exportación a TorchScript u ONNX no documentada, y despliegue en servidores de inferencia compatibles con PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas del autor frente a otros segmentadores. Como referencias de la misma categoría (segmentación semántica con encoder ConvNeXt y decoder UPerNet) pueden citarse las configuraciones estándar de `segmentation-models-pytorch`, pero no hay datos de rendimiento comparables en la información disponible.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| keystats/hotosm-african-highway-upernet-convnext-l | 208.189.505 | 256x256 píxeles | cc-by-4.0-odbl-1.0 | Hugging Face |
| keystats/african-roads-upernet-convnext-l (modelo base) | no disponible | 256x256 píxeles | no disponible | Hugging Face |
| Otros segmentadores UPerNet + ConvNeXt-Large de smp | ~200 M (referencia de arquitectura) | variable | según pesos del encoder | timm / smp |

## Limitaciones y advertencias

- La umbralización importa más que las probabilidades brutas: con un corte ingenuo de 0,5 el modelo sobrepredice; el pipeline de entrenamiento usa histéresis (aproximadamente 0,45 fuerte / 0,3 débil) y después esqueletoniza.
- Las etiquetas son automáticas: líneas centrales `highway=*` de OpenStreetMap rasterizadas a bandas de 5 píxeles, no anotación manual, por lo que pueden estar incompletas o desplazadas unos píxeles.
- El holdout comparte las tres huellas de levantamiento de la competición; el rendimiento medido corresponde a esos proyectos y no a un levantamiento arbitrario no visto.
- Las licencias de las imágenes varían por tesela (CC-BY-4.0, CC-BY-NC-4.0, CC-BY-SA-4.0 o sin especificar de contribuyentes de OpenAerialMap); las etiquetas son ODbL-1.0. Hay que comprobar las teselas de origen antes de cualquier uso comercial.
- La licencia del modelo es `other` con nombre `cc-by-4.0-odbl-1.0`, lo que impone obligaciones de atribución y share-alike sobre las etiquetas derivadas.
- No hay datos publicados de sesgo geográfico más allá del dominio africano declarado, ni de comportamiento fuera de ese dominio.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita el despliegue en entornos sin PyTorch.
- El repositorio tiene 5 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l
- Modelo base: https://huggingface.co/keystats/african-roads-upernet-convnext-l
- Librería segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
- timm (encoder ConvNeXt): https://github.com/huggingface/pytorch-image-models
- OpenStreetMap: https://www.openstreetmap.org
- OpenAerialMap: https://openaerialmap.org
- Humanitarian OpenStreetMap Team: https://www.hotosm.org

# keystats/world-roads-upernet-convnext-l

## Resumen

World road segmentation - UPerNet + ConvNeXt-Large es un modelo de segmentación semántica binaria especializado en la detección de carreteras sobre teselas aéreas y de satélite de 256x256 píxeles. Lo desarrolla el usuario keystats y se distribuye a través de Hugging Face con la librería `segmentation-models-pytorch`. El modelo combina un encoder ConvNeXt-Large preentrenado en ImageNet con un decoder UPerNet y devuelve un único canal de logits que, tras aplicar sigmoide, proporciona una probabilidad de carretera por píxel.

Con 208,2 millones de parámetros (196,2 M en el encoder y 12,0 M en el decoder), el modelo se entrenó sobre 46.863 teselas procedentes de 110 países, con etiquetas derivadas de las líneas centrales `highway=*` de OpenStreetMap rasterizadas como bandas de 5 píxeles. Es relevante porque aborda la extracción automática de redes viarias a escala global a partir de imágenes aéreas, una tarea clave para cartografía, análisis de infraestructuras y planificación urbana, y lo hace con un pipeline reproducible y pesos abiertos.

El entrenamiento se realizó en una única etapa de 14 épocas (20.496 pasos con batch de 32) sobre una RTX PRO 6000 Blackwell en 47 minutos, sin conjunto de validación separado ni self-training. El modelo se publica con pesos EMA y una licencia compuesta cc-by-4.0-odbl-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UPerNet (decoder) + ConvNeXt-Large (encoder, pesos ImageNet) |
| Parametros totales | 208.189.505 (196,2 M encoder + 12,0 M decoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada fija de 3x256x256) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de segmentación de imágenes) |
| Licencia | cc-by-4.0-odbl-1.0 (etiquetas ODbL-1.0; imágenes con licencias variables) |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder clásica para segmentación semántica. El encoder es un ConvNeXt-Large de la librería `timm` con pesos preentrenados en ImageNet, y el decoder es un UPerNet de `segmentation-models-pytorch` con `decoder_channels` de 256 y normalización por lotes. La entrada es una imagen RGB de 3x256x256 normalizada con estadísticas de ImageNet, y la salida es un tensor de 1x256x256 de logits. Se aplica `drop_path_rate` de 0,2 como regularización por profundidad estocástica.

El entrenamiento utilizó el conjunto `keystats/world-roads` con 46.863 teselas de 110 países. Las etiquetas son líneas centrales `highway=*` de OpenStreetMap rasterizadas a bandas de 5 píxeles. Se entrenó durante 14 épocas (20.496 pasos, batch 32) con AdamW, learning rate de 5e-5 en el encoder y 5e-4 en el decoder, weight decay de 0,05, warmup lineal de una época seguido de cosine decay hasta cero, precisión bf16 con autocast y gradient clipping en 5. La aumentación consistió en las 8 orientaciones sin pérdida del grupo diédrico D4 más ajustes suaves de brillo y contraste. La función de pérdida combinó BCE tolerante, Dice y 0,3 de clDice, con un anillo de "don't care" de 3 píxeles alrededor de cada banda de etiqueta. Los pesos publicados son EMA con decay 0,999 y rampa de warmup. El entrenamiento se completó en 47 minutos en una RTX PRO 6000 Blackwell.

## Capacidades

- Segmentación binaria de carreteras píxel a píxel sobre teselas aéreas o de satélite de 256x256 píxeles.
- Salida de probabilidad por píxel mediante sigmoide sobre un único canal de logits.
- Procesamiento de imágenes RGB normalizadas con estadísticas de ImageNet en formato NCHW.
- Funciona sobre imágenes de múltiples fuentes y países (el conjunto de entrenamiento cubre 110 países).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión para segmentación.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Extracción de redes viarias a escala global: dado un mosaico de teselas aéreas, el modelo genera máscaras de probabilidad de carretera que, tras umbralización por histéresis y esqueletonización, permiten reconstruir líneas centrales para bases de datos cartográficas.
- Actualización de cartografía OpenStreetMap: el modelo puede señalar carreteras presentes en imágenes aéreas recientes que no aparecen en OSM, ayudando a priorizar ediciones y detectar vías faltantes.
- Análisis de infraestructura en proyectos de planificación urbana: la segmentación automática de carreteras facilita calcular densidad viaria, conectividad y cobertura por zona a partir de ortofotos.
- Monitorización de cambios: comparando segmentaciones de la misma zona en fechas distintas se pueden detectar nuevas carreteras o modificaciones en la red viaria.
- Evaluación de daños tras desastres: la segmentación rápida de carreteras sobre imágenes post-evento ayuda a identificar tramos potencialmente afectados o cortados.
- Investigación en teledetección: el modelo sirve como baseline reproducible para experimentos de segmentación semántica en imágenes aéreas, con pipeline de carga y preprocesado documentado.
- Generación de capas de entrada para modelos GIS: las máscaras de carretera pueden exportarse como rásteres o vectores para su integración en sistemas de información geográfica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre conjuntos de validación o test en la información disponible. La model card incluye únicamente métricas de entrenamiento (sin conjunto de validación separado), que indican cómo de bien se ajusta el modelo a los datos de entrenamiento, no su capacidad de generalización:

| Epoca | Loss | Pixel F1 | Precision | Recall | clDice loss |
|---|---:|---:|---:|---:|---:|
| 1 | 1.3244 | 0.1825 | 0.1276 | 0.3205 | 0.7727 |
| 7 | 1.0045 | 0.2645 | 0.1961 | 0.4064 | 0.5523 |
| 14 | 0.9127 | 0.2986 | 0.2194 | 0.4671 | 0.4906 |

La pérdida desciende de forma monótona y el pixel F1 seguía subiendo en la última época, lo que sugiere que el entrenamiento no había saturado y que más épocas o más datos probablemente mejorarían el resultado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 208,2 M de parámetros en fp32 los pesos ocupan aproximadamente 0,8 GB, y en bf16/fp16 alrededor de 0,4 GB, más el overhead de activaciones para teselas de 256x256.
- GPU recomendadas: el entrenamiento se realizó en una RTX PRO 6000 Blackwell; para inferencia, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: la carga documentada es mediante `segmentation_models_pytorch` (`smp.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación de imágenes). Podría exportarse a ONNX o TorchScript, aunque no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos de segmentación de carreteras en la información disponible. Como referencia estructural, el modelo se basa en la combinación estándar UPerNet + ConvNeXt-Large de `segmentation-models-pytorch` y `timm`, pero no se dispone de cifras comparativas frente a alternativas como DeepGlobe Road Extraction baselines, SpaceNet road models u otros modelos de segmentación viaria.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keystats/world-roads-upernet-convnext-l | 208,2 M | 256x256 | Solo métricas de entrenamiento (pixel F1 0,2986 en época 14) | cc-by-4.0-odbl-1.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La umbralización importa más que las probabilidades brutas: la pérdida trata un anillo de 3 píxeles alrededor de cada banda como "don't care", las etiquetas son bandas de 5 píxeles y el modelo sobrepredice con un corte ingenuo de 0,5. Se recomienda umbralización por histéresis (umbral fuerte en torno a 0,45 y débil en torno a 0,30) y esqueletonización si se necesitan líneas centrales.
- Las etiquetas son automáticas: proceden de líneas centrales de OpenStreetMap, no de anotación manual, por lo que pueden estar incompletas. En aproximadamente el 14% de las teselas parte de la etiqueta cae sobre relleno en blanco de OpenAerialMap.
- No existe conjunto de validación separado: las métricas publicadas son de entrenamiento y no permiten estimar la generalización a datos no vistos.
- Las licencias de las imágenes varían por tesela (CC-BY-4.0, CC-BY-NC-4.0, CC-BY-SA-4.0 o sin especificar de contribuidores de OpenAerialMap). Las etiquetas son ODbL-1.0 de contribuidores de OpenStreetMap. Es necesario comprobar las teselas de origen antes de un uso comercial.
- Riesgo de sesgo geográfico: aunque el entrenamiento cubre 110 países, la distribución de teselas y la calidad de las etiquetas OSM pueden variar entre regiones.
- El modelo solo produce segmentación binaria de carreteras; no detecta otros elementos viarios (aceras, carriles, señalización) ni ofrece clasificación de tipo de vía.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que puede limitar el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/keystats/world-roads-upernet-convnext-l
- Conjunto de datos de entrenamiento: `keystats/world-roads` (referenciado en la model card; no se proporciona URL directa)
- Resultado de búsqueda web sin relación con el modelo: https://www.martinilabs.com/dao-powered-donations-how-communities-are-funding-the-future/

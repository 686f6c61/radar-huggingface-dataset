# keystats/hotosm-african-highway-upernet-convnext-l-v2

## Resumen

El modelo `keystats/hotosm-african-highway-upernet-convnext-l-v2` es un modelo de segmentación semántica binaria de carreteras en imágenes aéreas, desarrollado por el usuario de Hugging Face `keystats`. Está diseñado específicamente para la tarea *HOT OSM African highway segmentation*, orientada a extraer la red viaria de azulejos aéreos de 256x256 píxeles en el continente africano, con el objetivo de apoyar la cartografía colaborativa de Humanitarian OpenStreetMap Team (HOT).

Técnicamente es un modelo de segmentación con arquitectura UPerNet como decodificador y un encoder ConvNeXt-Large de `timm` (`tu-convnext_large`), con 208.189.505 parámetros totales. Se trata de un fine-tuning del modelo base `keystats/hotosm-african-highway-upernet-convnext-l`, que a su vez se entrenó sobre 46.863 azulejos globales y después sobre 48.836 azulejos africanos. Su relevancia radica en que aborda un problema real de mapeo humanitario: la extracción automática de carreteras en zonas con cartografía incompleta a partir de imágenes de OpenAerialMap.

El modelo se distribuye en formato `safetensors` con la librería `segmentation-models-pytorch`, bajo una licencia compuesta `cc-by-4.0-odbl-1.0` (etiquetas ODbL-1.0 de OpenStreetMap e imágenes con licencias variables por azulejo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UPerNet (decoder_width 256) + ConvNeXt-Large (`tu-convnext_large`, timm) |
| Parametros totales | 208.189.505 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 3x256x256 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | cc-by-4.0-odbl-1.0 (etiquetas ODbL-1.0; imágenes con licencias variables) |
| Formato de pesos | safetensors |
| Entrada / salida | 3x256x256 RGB normalizado ImageNet / 1x256x256 logits |
| Drop path rate | 0.2 |
| Libreria | segmentation-models-pytorch |
| Tamano del repo | 0.8 GB |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

El modelo emplea un esquema encoder-decoder clásico de segmentación semántica: un encoder ConvNeXt-Large preentrenado de `timm` y un decodificador UPerNet con anchura 256. La entrada son azulejos RGB de 256x256 normalizados con estadísticas de ImageNet, y la salida es un mapa de logits de 1x256x256 que se pasa por sigmoide para obtener la probabilidad de carretera por píxel. Se aplica `drop_path_rate` de 0.2 como regularización.

El entrenamiento se estructuró en dos fases: una etapa A de 9 épocas sobre una tabla mixta (competición, misma encuesta, en país y azulejos externos) y una etapa B de 0 épocas a 0.2x de tasa de aprendizaje sobre azulejos del dominio de la competición. Se usó AdamW con lr 5e-05 en el encoder y 0.0005 en el decoder, weight decay 0.05, un epoch de warmup y decaimiento coseno, precisión bf16 con recorte de gradiente a 5, y aumentación `d4` más jitter fotométrico. La función de pérdida combina BCE con conciencia de tolerancia, Dice y clDice, con un anillo de "don't care" de 3 px alrededor de las etiquetas (que son bandas de 5 px). Los pesos publicados son EMA del epoch 6, seleccionados por la métrica oficial en azulejos de competición retenidos (400 por época), no por pérdida.

La métrica de la tarea combina 0.5 x F1 de línea central con buffer (tolerancia 1 m) + 0.3 x APLS (similitud de camino más corto) + 0.2 x TOPO F1 (conectividad local de red). El mejor valor oficial registrado en la curva de entrenamiento es 0.5828 en el epoch 6 (val mask F1 de 0.4232 en ese mismo epoch).

## Capacidades

- Segmentación semántica binaria de carreteras en imágenes aéreas de 256x256 píxeles.
- Detección de trazados viarios a partir de azulejos RGB normalizados con estadísticas de ImageNet.
- Salida de probabilidad por píxel (logits) apta para umbralización posterior y esqueletonización a líneas centrales.
- Diseñado específicamente para el dominio geográfico africano y la tarea HOT OSM African highway segmentation.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión puro).
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Cartografía humanitaria automatizada: el modelo permite generar capas preliminares de carreteras a partir de azulejos de OpenAerialMap en zonas de África con cartografía OSM incompleta, acelerando el trabajo de mapeadores voluntarios de HOT.
- Control de calidad de datos OSM: comparando la segmentación del modelo con las líneas centrales ya existentes en OpenStreetMap se pueden señalar discrepancias (vías faltantes o mal trazadas) para revisión humana.
- Planificación de respuesta a desastres: en escenarios de crisis, la extracción rápida de la red viaria desde imágenes aéreas recientes ayuda a identificar rutas accesibles y zonas incomunicadas.
- Análisis de conectividad rural: la métrica TOPO F1 y la esqueletonización a líneas centrales permiten estudiar la conectividad de la red viaria en regiones remotas.
- Integración en pipelines de actualización cartográfica: el modelo puede ejecutarse por lotes sobre azulejos de 256x256 para producir máscaras y líneas centrales que alimenten procesos de edición asistida en OSM.
- Investigación en teledetección: sirve como baseline reproducible para experimentos de segmentación de carreteras en imágenes aéreas de resolución media en el continente africano.
- Detección de cambios: aplicando el modelo a imágenes de distintas fechas sobre la misma zona se pueden identificar nuevas vías o modificaciones en la red viaria.

## Benchmarks y rendimiento

La model card incluye la curva de entrenamiento con la métrica oficial y el F1 de máscara en el conjunto de retención. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no aplican a este tipo de modelo; los datos disponibles son los de la propia tarea:

| Epoca | Etapa | Train loss | Train F1 | Val mask F1 | Official |
|---|---|---:|---:|---:|---:|
| 1 | A | 0.8201 | 0.3542 | 0.4081 | 0.5769 |
| 2 | A | 0.8361 | 0.3503 | 0.4091 | 0.5750 |
| 3 | A | 0.8235 | 0.3534 | 0.4109 | 0.5777 |
| 4 | A | 0.6732 | 0.4422 | 0.4196 | 0.5808 |
| 5 | A | 0.6525 | 0.4497 | 0.4216 | 0.5794 |
| 6 | A | 0.6357 | 0.4573 | 0.4232 | 0.5828 |
| 7 | A | 0.6018 | 0.4782 | 0.4241 | 0.5775 |
| 8 | A | 0.5881 | 0.4824 | 0.4250 | 0.5822 |
| 9 | A | 0.5824 | 0.4847 | 0.4252 | 0.5815 |

`official` es la métrica de competición (0.5 x F1 de línea central con buffer + 0.3 x APLS + 0.2 x TOPO F1) sobre azulejos retenidos; `Val mask F1` es un F1 de píxel agrupado con umbral 0.5 sobre el mismo holdout. Los pesos publicados corresponden al epoch 6 (EMA), con `official` 0.5828.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 208 millones de parámetros; en fp32 ocupa aproximadamente 0,83 GB de pesos, y en bf16/fp16 alrededor de 0,42 GB. Con activaciones para un azulejo de 256x256, la inferencia cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento o fine-tuning se recomienda una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: al estar basado en `segmentation-models-pytorch`, se carga con `smp.from_pretrained(...)` y se ejecuta con PyTorch; no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama (no aplican a un modelo de visión de segmentación).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia estructural, el modelo base `keystats/hotosm-african-highway-upernet-convnext-l` comparte arquitectura (UPerNet + ConvNeXt-Large) y fue el punto de partida del fine-tuning; la versión v2 añade el ajuste específico sobre azulejos africanos y el entrenamiento en dos etapas. No se dispone de datos de otros modelos comparables de segmentación de carreteras en imágenes aéreas africanas en la información proporcionada.

## Limitaciones y advertencias

- La umbralización importa más que las probabilidades brutas: la pérdida trata un anillo de 3 px alrededor de cada banda de etiqueta como "don't care", las etiquetas son bandas de 5 px y el modelo sobrepredice con un corte ingenuo de 0.5. El pipeline de entrenamiento usa umbralización por histéresis (aproximadamente 0.45 fuerte / 0.3 débil) y después esqueletoniza a líneas centrales.
- Las etiquetas son automáticas: son líneas centrales `highway=*` de OpenStreetMap rasterizadas a bandas de 5 px, no anotación manual, por lo que pueden estar incompletas o desplazadas unos píxeles.
- El conjunto de retención comparte las tres huellas de encuesta de la competición; mide rendimiento en esos proyectos, no en una encuesta arbitraria no vista.
- Las licencias de las imágenes varían por azulejo: CC-BY-4.0, CC-BY-NC-4.0, CC-BY-SA-4.0 o sin especificar (colaboradores de OpenAerialMap). Las etiquetas son ODbL-1.0 (colaboradores de OpenStreetMap). Es necesario comprobar los azulejos de origen antes de un uso comercial.
- Riesgo de alucinación: no aplica en el sentido de texto, pero el modelo puede predecir carreteras inexistentes o fragmentadas en zonas con vegetación densa, sombras o imágenes de baja calidad.
- Sesgo geográfico: entrenado específicamente con azulejos africanos; su rendimiento fuera de ese dominio no está garantizado.
- Restricciones de licencia: la licencia compuesta `cc-by-4.0-odbl-1.0` implica obligaciones de atribución y compartir-igual para las etiquetas ODbL; el uso comercial depende de la licencia de cada azulejo de imagen de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l-v2
- Modelo base: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l
- Librería segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
- OpenStreetMap: https://www.openstreetmap.org
- OpenAerialMap: https://openaerialmap.org
- Humanitarian OpenStreetMap Team: https://www.hotosm.org

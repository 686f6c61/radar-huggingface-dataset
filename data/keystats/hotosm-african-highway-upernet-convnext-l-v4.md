# keystats/hotosm-african-highway-upernet-convnext-l-v4

## Resumen

El modelo `keystats/hotosm-african-highway-upernet-convnext-l-v4` es un modelo de segmentación semántica de imágenes aéreas especializado en la detección de carreteras en el continente africano. Lo desarrolla el usuario keystats y se basa en la combinación de un encoder ConvNeXt-Large (de timm) con un decoder UPerNet implementado mediante la librería `segmentation-models-pytorch`. Se trata de un fine-tune del modelo `keystats/hotosm-african-highway-upernet-convnext-l-v3`, entrenado sobre teselas aéreas del desafío HOT OSM African Highway Segmentation Challenge, con imágenes de Freetown (Sierra Leona), Nairobi (Kenia) y Stellenbosch (Sudáfrica).

El modelo resuelve la extracción automática de redes viarias a partir de ortoimágenes aéreas, un caso de uso clave para mapeo humanitario y actualización de OpenStreetMap en regiones con cartografía incompleta. Su relevancia radica en que la versión v4 introduce mejoras específicas de topología: añade una pérdida por tesela y una pérdida de Dice sobre líneas centrales (centerline-Dice) para penalizar carreteras cortadas y extremos de red no conectados, lo que mejora métricas de grafo como APLS y TOPO F1 frente a la v3.

El modelo tiene aproximadamente 208 millones de parámetros, opera sobre teselas de 256x256 píxeles RGB y produce una máscara binaria de logits del mismo tamaño. Se distribuye en formato safetensors con un tamaño de repositorio de 0,8 GB y licencia dual CC-BY-4.0 / ODbL-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UPerNet (decoder, `decoder_channels` 256) + ConvNeXt-Large (encoder, timm `tu-convnext_large`) |
| Parametros totales | 208.189.505 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 3x256x256) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | cc-by-4.0-odbl-1.0 (etiquetas ODbL-1.0, imágenes con licencias variables por tesela) |
| Formato de pesos | safetensors |
| Entrada / salida | 3x256x256 RGB normalizado ImageNet / 1x256x256 logits |
| Drop path rate | 0.2 |
| Libreria | segmentation-models-pytorch |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

La arquitectura es un segmentador semántico binario compuesto por un encoder ConvNeXt-Large de timm y un decoder UPerNet con 256 canales de decoder. La entrada son teselas RGB de 256x256 normalizadas con media y desviación estándar de ImageNet en formato NCHW, y la salida es un mapa de logits 1x256x256 que, tras aplicar sigmoide, da la probabilidad de carretera por píxel. El `drop_path_rate` es de 0,2.

El fine-tune se realizó durante 12 épocas con batch size 32, optimizador AdamW (learning rate 5e-05 en el encoder y 0,0005 en el decoder, weight decay 0,05), un epoch de warmup seguido de cosine decay y aumentación d4 más jitter fotométrico. La función de pérdida combina BCE+Dice por píxel, BCE+Dice por tesela (mezcla 0,5) y centerline-Dice (peso 0,5) sobre bandas de 5 píxeles. El muestreo es uniforme pero las teselas con poca carretera se sobremuestrean hasta 2,0x. La selección del mejor epoch se hizo con la métrica ponderada 0,5 x F1 + 0,3 x APLS + 0,2 x TOPO. La innovación técnica principal de la v4 frente a la v3 es la inclusión de la pérdida por tesela (cada tesela vota una vez) y la pérdida de Dice sobre líneas centrales, diseñadas para no penalizar la rotura de líneas y los extremos de red desconectados, que las métricas de grafo sí castigan.

## Capacidades

- Segmentación semántica binaria de carreteras en imágenes aéreas RGB de 256x256 píxeles.
- Detección de líneas centrales de carretera mediante post-procesado con umbralización por histéresis (0,45 fuerte / 0,30 débil), esqueletonización a líneas de un píxel y trazado a `MULTILINESTRING` en WKT.
- Salida en coordenadas de píxel de tesela (x = columna, y = fila, origen arriba-izquierda), directamente convertible a geometrías para OSM.
- Orientada a imágenes de África (Freetown, Nairobi, Stellenbosch) y a la cartografía de OpenStreetMap.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo al no ser un modelo de lenguaje.
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Actualización de OpenStreetMap en zonas rurales y periurbanas de África: el modelo genera máscaras de carretera a partir de ortoimágenes aéreas que luego se vectorizan a `MULTILINESTRING` y se comparan con las vías existentes en OSM para detectar tramos ausentes o desactualizados.
- Mapeo humanitario tras desastres: ante una inundación o un terremoto, se pueden procesar teselas aéreas recientes para reconstruir rápidamente la red viaria y priorizar rutas de acceso a poblaciones afectadas.
- Planificación logística y de última milla: la red extraída sirve para calcular rutas de reparto o de ayuda humanitaria en regiones donde el callejero oficial está incompleto.
- Detección de cambios en infraestructura viaria: comparando las máscaras generadas sobre ortoimágenes de distintas fechas se pueden identificar nuevas carreteras o tramos abandonados.
- Control de calidad de cartografía existente: el modelo actúa como auditor que señala discrepancias entre la red OSM y la evidencia visual en imágenes aéreas de alta resolución.
- Integración en pipelines de teledetección: el modelo se carga con `smp.from_pretrained` y se ejecuta en lotes sobre mosaicos de imagen aérea para alimentar bases de datos geoespaciales o servicios de enrutamiento.
- Generación de conjuntos de entrenamiento sintéticos: las máscaras producidas pueden servir como pseudoetiquetas para preentrenar otros segmentadores de carreteras en regiones con poca anotación manual.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas locales de la competición, comparando la v3 base con la v4:

| Metrica | v3 base | v4 (este modelo) |
|---|---|---|
| Buffered F1 (1 m) | 0.7485 | 0.8127 |
| APLS | 0.5277 | 0.5735 |
| TOPO F1 | 0.6665 | 0.7217 |
| Ponderada (0.5 F1 + 0.3 APLS + 0.2 TOPO) | 0.6659 | 0.7227 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: con 208 millones de parámetros en safetensors (aproximadamente 0,83 GB en fp32), la inferencia en fp32 requiere en torno a 1,5-2 GB de VRAM; en fp16 o bf16 se reduce a aproximadamente 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; se recomienda NVIDIA RTX 3090/4090, A100 o H100 para procesar lotes grandes de teselas y maximizar throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 2060, RTX 3060, RTX 4060 o superior) e incluso en GPUs integradas con más de 2 GB de memoria compartida.
- Opciones de despliegue: la librería `segmentation-models-pytorch` con PyTorch es la vía documentada (`smp.from_pretrained`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keystats/hotosm-african-highway-upernet-convnext-l-v4 | 208 M | 256x256 RGB | F1 0.8127, APLS 0.5735, TOPO 0.7217 | CC-BY-4.0 / ODbL-1.0 | Hugging Face |
| keystats/hotosm-african-highway-upernet-convnext-l-v3 | no disponible | 256x256 RGB | F1 0.7485, APLS 0.5277, TOPO 0.6665 | no disponible | Hugging Face |
| Otros segmentadores de carreteras (p. ej. variantes U-Net o DeepLabV3+ sobre ConvNeXt) | no disponible | variable | no disponible | variable | no disponible |

La comparativa se limita al modelo base v3 del que deriva, ya que no se han proporcionado datos de otros segmentadores de carreteras comparables en la información disponible.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son automáticas: líneas centrales `highway=*` de OpenStreetMap rasterizadas a una banda de 5 píxeles, por lo que pueden estar incompletas o desplazadas algunos píxeles respecto a la realidad.
- Las licencias de las imágenes aéreas varían por tesela (CC-BY-4.0, CC-BY-NC-4.0, CC-BY-SA-4.0 o sin especificar), lo que puede restringir el uso comercial de los datos de entrenamiento subyacentes.
- Las etiquetas son ODbL-1.0 (OpenStreetMap contributors), lo que impone obligaciones de atribución y share-alike sobre las anotaciones derivadas.
- El modelo está entrenado únicamente con teselas de la competición (Freetown, Nairobi, Stellenbosch); su generalización a otras regiones de África o a otros continentes no está documentada y puede degradarse.
- La entrada está fija a teselas de 256x256 píxeles, lo que obliga a trocear imágenes de mayor tamaño y a gestionar los bordes entre teselas.
- El post-procesado de puntuación (histéresis 0,45/0,30, esqueletonización y trazado a WKT) es parte del pipeline de evaluación; usos distintos pueden requerir umbrales ajustados.
- Riesgo de falsos positivos en superficies con textura similar a carreteras (caminos de tierra, líneas de tendido eléctrico, surcos agrícolas) no cuantificado en la información disponible.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo entrenado sobre datos geográficamente acotados, el sesgo geográfico es inherente.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM medidos; las cifras de hardware son estimaciones basadas en el tamaño de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l-v4
- Modelo base v3: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l-v3
- Librería segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
- timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- OpenStreetMap: https://www.openstreetmap.org
- OpenAerialMap: https://openaerialmap.org
- HOT OSM African Highway Segmentation Challenge: no disponible (no se proporciona URL directa en la información)

# eurocontrol-asu/deepcontrail-segmentation-mtg

## Resumen

DeepContrail segmentation MTG es un modelo de segmentación semántica de estelas de condensación (contrails) diseñado para datos del instrumento FCI a bordo del satélite Meteosat Third Generation Imager 1 (MTG-I1). Lo desarrolla el consorcio Eurocontrol-ASU y forma parte del proyecto open source DeepContrail. El modelo recibe una secuencia de frames FCI separados 10 minutos y devuelve, para cada píxel de cada frame, la probabilidad de que corresponda a una estela de condensación.

Técnicamente es una red de segmentación con encoder CAFormer-B36 (preentrenado en ImageNet-22k e ImageNet-1k a 384 px) y decoder Unet++, con un módulo de alineación temporal que estima el movimiento entre frames vecinos a escala 1/8 y una memoria de seguimiento que arrastra la predicción del frame anterior. Tiene 128.205.799 parámetros y trabaja sobre composites RGB de ceniza volcánica estándar a ~1 km de resolución, con frames de entrada de al menos 512 × 512 px (las imágenes mayores se trocean en tiles con solape del 50 %).

Es relevante porque las estelas de condensación tienen un impacto climático no despreciable y su detección automática a escala global requiere modelos específicos para cada sensor geoestacionario. Este checkpoint adapta el modelo original de GOES-16 al sensor FCI de MTG-I1 mediante fine-tuning sobre el dataset ContrailLife, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CAFormer-B36 (`caformer_b36.sail_in22k_ft_in1k_384`) con stem a media escala + alineación temporal a 1/8 de escala + fusión por convolución 3×3 por escala + memoria de seguimiento + decoder Unet++ |
| Parametros totales | 128.205.799 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada mínima 512 × 512 px, frames separados 10 minutos |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de segmentación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | deepcontrail (PyPI: `deepcontrail-segmentation`) |
| Pipeline | image-segmentation |
| Tamaño del repositorio | 0,5 GB |
| Umbral de decisión | 0,45 (config.threshold, elegido en validación) |
| Test-time augmentation | Recomendado y activado por defecto (media de 8 flips y rotaciones) |
| Cadencia de frames | 10 minutos; a 20 minutos pierde ~0,008 Dice; ~10 % de frames ausentes cuesta ~0,002 |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `eurocontrol-asu/deepcontrail-segmentation-goes` v0.1.0 (entrenado para GOES-16) y lo adapta a MTG-I1 FCI. El encoder CAFormer-B36 se comparte entre los tres frames de la ventana temporal (t − 10 min, t y t + 10 min). A escala 1/8, las características de los frames vecinos se alinean con el frame central mediante una búsqueda de movimiento en un rango de ±32 px; ese movimiento se aplica a todas las escalas para arrastrar las características vecinas hasta el frame t. Cada escala fusiona los tres frames con una convolución 3×3. Además, el mapa de probabilidad predicho para t − 10 min se desplaza con el mismo campo de movimiento y se suma a las características en todas las escalas, actuando como memoria de seguimiento. El decoder es Unet++ de `segmentation-models-pytorch`. Cargar los pesos fuera de DeepContrail requiere usar su función `build_model`.

El entrenamiento se hizo sobre ContrailLife v1.0.0: 120 secuencias de hasta 48 frames de 1024 × 1024 px, con cada frame etiquetado por tres anotadores. El split es por días completos: 3.992 frames de entrenamiento, 623 de validación (9 días) y 1.104 de test (14 días). El objetivo de entrenamiento es la media de los tres etiquetadores; en validación y test se evalúa contra la mayoría (píxeles anotados por al menos dos). La receta usa recortes aleatorios de 512 px sin redimensionado, pérdida BCE + soft Dice, AdamW con lr 1e-4 y weight decay 0,05, 10 épocas con schedule coseno, batch 32, precisión `bf16-mixed` y semilla 42. Durante el entrenamiento, la memoria se alimenta con la etiqueta del frame anterior degradada para parecerse a una predicción (desplazada, desenfocada, sin estelas y con copias falsas). El checkpoint se selecciona sobre frames de validación predichos en orden temporal, alimentando cada uno con la predicción previa del propio modelo. El cómputo total fue de aproximadamente 1,5 horas en una GPU de 96 GB.

## Capacidades

- Segmentación semántica píxel a píxel de estelas de condensación sobre composites RGB de ceniza volcánica estándar (canales R: T12.3 − T10.5 en [−4, 2] K; G: T10.5 − T8.7 en [−4, 5] K; B: T10.5 en [243, 303] K).
- Procesamiento temporal de secuencias: `predict_sequence` predice los frames en orden, apilando cada frame con sus vecinos y alimentando el mapa predicho del frame anterior.
- Alineación de movimiento entre frames para compensar el desplazamiento de las nubes entre observaciones.
- Memoria de seguimiento para mantener coherencia temporal de las detecciones.
- Manejo de frames grandes mediante troceado en tiles de 512 px con solape del 50 % y mezcla de los mapas resultantes.
- Test-time augmentation con media de 8 flips y rotaciones.
- Normalización de entrada incorporada (media [0.485, 0.456, 0.406], desviación [0.229, 0.224, 0.225]).
- Relleno de píxeles sin dato (NaN) como negro (`nan_fill: 0`), coherente con la herramienta de etiquetado.
- No soporta tool calling, agentes, texto ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Monitorización operativa de estelas de condensación a escala continental: el modelo procesa secuencias FCI de MTG-I1 a cadencia de 10 minutos y produce máscaras binarias (probabilidad > 0,45) listas para alimentar sistemas de vigilancia atmosférica sobre Europa, África y el Atlántico.
- Estudios de impacto climático: la segmentación automática de estelas permite cuantificar su cobertura y persistencia a lo largo de días completos, datos necesarios para estimar el forzamiento radiativo asociado.
- Integración en pipelines de datos EUMETSAT: los frames se construyen desde FCI Level-1c del EUMETSAT Data Store con `deepcontrail.contraillife.frames.read_frame`, de modo que el modelo se puede encadenar directamente al flujo de descarga y preprocesado.
- Evaluación y validación de modelos de predicción de estelas: las máscaras predichas sirven como referencia o como entrada para modelos de nowcasting que predicen la evolución de las estelas en las próximas horas.
- Investigación sobre detección temporal: la arquitectura con alineación de movimiento y memoria de seguimiento es un punto de partida reutilizable para otros fenómenos atmosféricos con evolución temporal (nubes convectivas, penachos volcánicos) sobre datos geoestacionarios.
- Generación de datasets etiquetados a gran escala: el modelo puede preetiquetar frames FCI para acelerar la anotación humana en nuevas regiones o periodos, reduciendo el coste de ampliar ContrailLife.
- Análisis de robustez a cadencias y huecos: con degradaciones conocidas (20 min cuesta ~0,008 Dice; 10 % de frames ausentes ~0,002), el modelo es adecuado para escenarios con pérdida parcial de datos, reiniciando secuencia tras huecos de más de 60–90 minutos.

## Benchmarks y rendimiento

La model card menciona una evaluación con Dice global sobre el split de test retenido (1.104 frames, 23 secuencias de 14 días nunca usados en entrenamiento), pero el valor numérico no aparece en la información proporcionada. Tampoco se publican comparativas con otros modelos en la información disponible.

| Metrica | Valor |
|---|---|
| Dice global en test (1.104 frames, 23 secuencias, 14 días) | No disponible en la información proporcionada |
| Degradación con cadencia de 20 min | ~0,008 Dice |
| Degradación con ~10 % de frames ausentes | ~0,002 Dice |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 128 M de parámetros en fp32 los pesos ocupan ~0,5 GB, y el pico de memoria depende del tamaño del tile (512 × 512 px) y del test-time augmentation (8 pasadas).
- GPU recomendadas: el entrenamiento se hizo en una GPU de 96 GB (por ejemplo A100 80 GB o H100), pero la inferencia con tiles de 512 px cabe con holgura en GPUs consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM (RTX 3060, RTX 4070, RTX 4090), aunque no se han publicado mediciones específicas.
- Opciones de despliegue: la librería `deepcontrail` (PyPI: `deepcontrail-segmentation`, requiere DeepContrail 0.4 o superior) con `load_pretrained` y `predict_sequence`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imágenes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Sensor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eurocontrol-asu/deepcontrail-segmentation-mtg` | 128.205.799 | Secuencia de frames 10 min, tiles de 512 px | MTG-I1 FCI | Apache 2.0 | Hugging Face |
| `eurocontrol-asu/deepcontrail-segmentation-goes` | No disponible | Secuencia temporal, GOES-16 | GOES-16 | Apache 2.0 (según repositorio del autor) | Hugging Face |
| Otros modelos de segmentación de contrails | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo MTG es una adaptación directa del modelo GOES-16 del mismo autor: comparte encoder CAFormer-B36 y añade alineación temporal y memoria de seguimiento específicas para FCI. No se han identificado en la información proporcionada otros modelos comparables de segmentación de estelas para MTG-I1.

## Limitaciones y advertencias

- El modelo está entrenado y validado únicamente sobre datos de ContrailLife v1.0.0 (120 secuencias de hasta 48 frames, 1024 × 1024 px). Su generalización a otras regiones, estaciones o condiciones atmosféricas no está documentada.
- La cadencia esperada es de 10 minutos; a 20 minutos la precisión cae (~0,008 Dice) y tras huecos de más de 60–90 minutos hay que reiniciar la secuencia, lo que puede provocar detecciones inconsistentes en los primeros frames tras el reinicio.
- La entrada debe ser un composite RGB de ceniza volcánica estándar con los rangos y bandas exactos documentados; usar otras bandas o normalizaciones invalida las predicciones.
- Los píxeles sin dato (NaN) se rellenan como negro, lo que puede introducir falsos positivos o negativos en los bordes de la imagen.
- El umbral de decisión (0,45) se eligió en validación; en otros dominios puede requerir recalibración.
- Cargar los pesos fuera de la librería DeepContrail exige usar su `build_model`; no hay pesos en GGUF ni cuantizaciones publicadas.
- Riesgo de alucinación en el sentido de falsos positivos: la memoria de seguimiento puede propagar detecciones erróneas entre frames consecutivos.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de rendimiento en producción ni auditorías de sesgo sobre el dataset de entrenamiento.
- No se han publicado métricas de benchmarks numéricas en la información disponible, por lo que no es posible comparar cuantitativamente con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eurocontrol-asu/deepcontrail-segmentation-mtg
- Repositorio DeepContrail: https://github.com/eurocontrol-asu/deepcontrail
- Configuración de entrenamiento MTG: https://github.com/eurocontrol-asu/deepcontrail/blob/main/packages/segmentation/configs/mtg.yaml
- Modelo GOES-16 base: https://huggingface.co/eurocontrol-asu/deepcontrail-segmentation-goes
- Dataset de muestras: https://huggingface.co/datasets/eurocontrol-asu/deepcontrail-samples
- Dataset ContrailLife (DOI): https://doi.org/10.5281/zenodo.25023634
- EUMETSAT Data Store: https://data.eumetsat.int/

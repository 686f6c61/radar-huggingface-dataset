# eurocontrol-asu/deepcontrail-segmentation-mtg

## Resumen

DeepContrail segmentation MTG es un modelo de segmentación semántica de estelas de condensación (contrails) desarrollado por EUROCONTROL ASU para su plataforma DeepContrail. Toma secuencias de imágenes del satélite Meteosat Third Generation Imager 1 (MTG-I1) captadas por el instrumento Flexible Combined Imager (FCI) y devuelve, para cada píxel, la probabilidad de que corresponda a una estela de condensación. El modelo combina un codificador CAFormer-B36 con un decodificador Unet++ y añade mecanismos temporales para explotar la cadencia de 10 minutos entre frames.

Con 128,2 millones de parámetros y un tamaño de repositorio de 0,5 GB, el modelo está pensado para aplicaciones de monitorización atmosférica y aviación sostenible: detectar estelas de condensación es relevante porque contribuyen al forzamiento radiativo de la aviación. Se ha ajustado fino sobre el conjunto de datos ContrailLife v1.0.0, partiendo del modelo GOES-16 del mismo proyecto, y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAFormer-B36 (codificador) + Unet++ (decodificador) con módulos de alineación temporal y memoria de seguimiento |
| Parametros totales | 128.205.799 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de al menos 512 × 512 px, frames cada 10 minutos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo procesa secuencias de frames MTG-I1 FCI separados 10 minutos. Cada frame se compone en una imagen RGB de ceniza estándar (canales basados en T12,3 − T10,5, T10,5 − T8,7 y T10,5) y se pasa por un codificador CAFormer-B36 compartido entre los frames t − 10 min, t y t + 10 min. A escala 1/8, las características de los vecinos se alinean con el frame t mediante búsqueda de movimiento en un rango de ±32 px, y ese movimiento se aplica a todas las escalas. Una convolución 3 × 3 por escala fusiona los tres frames, y el mapa predicho para t − 10 min, desplazado con el mismo movimiento, se suma como memoria de seguimiento en cada escala. El decodificador es Unet++, implementado con segmentation-models-pytorch.

El entrenamiento parte de los pesos del modelo GOES-16 `eurocontrol-asu/deepcontrail-segmentation-goes` v0.1.0, con las capas nuevas inicializadas para reproducir la salida del modelo GOES-16 antes del ajuste. Los datos proceden de ContrailLife v1.0.0: 120 secuencias de hasta 48 frames de 1024 × 1024 px, cada uno anotado por tres etiquetadores, con partición por días completos (3.992 frames de entrenamiento, 623 de validación en 9 días y 1.104 de test en 14 días). La receta usa recortes aleatorios de 512 px, pérdida BCE + soft Dice, AdamW con lr 1e-4 y weight decay 0,05, 10 épocas con schedule coseno, batch 32, precisión `bf16-mixed` y semilla 42. En entrenamiento, la memoria es la etiqueta del frame anterior. El modelo aplica test-time augmentation promediando 8 flips y rotaciones, y umbraliza a 0,45 (elegido en validación).

## Capacidades

- Segmentación semántica píxel a píxel de estelas de condensación en imágenes satelitales MTG-I1 FCI.
- Procesamiento de secuencias temporales: `predict_sequence` predice los frames en orden temporal, apilando cada frame con sus vecinos y realimentando el mapa del frame anterior.
- Manejo de frames de al menos 512 × 512 px; los frames mayores se dividen en teselas de 512 px con solapamiento del 50 % y los mapas se mezclan.
- Test-time augmentation opcional (8 flips y rotaciones), activada por defecto.
- Robustez a cadencias distintas: una cadencia de 20 minutos cuesta ~0,008 de Dice y un 10 % de frames ausentes ~0,002 (en días de validación).
- Inferencia en CPU o GPU (`device="cuda"`).
- No dispone de tool calling, agentes, capacidades multilingües ni modos de razonamiento, al ser un modelo puramente de visión.

## Casos de uso

- Monitorización operativa de estelas de condensación: el modelo procesa secuencias FCI cada 10 minutos y genera máscaras binarias por frame con umbral 0,45, aptas para seguimiento continuo de la cobertura de estelas sobre Europa y el Atlántico.
- Investigación sobre forzamiento radiativo de la aviación: las probabilidades píxel a píxel permiten cuantificar la extensión y evolución temporal de las estelas en estudios climáticos, usando la memoria de seguimiento para mantener coherencia entre frames.
- Validación de modelos meteorológicos y de dispersión: las máscaras segmentadas sirven como referencia para evaluar simulaciones de formación y persistencia de estelas.
- Integración en pipelines de datos satelitales: mediante `deepcontrail.contraillife.frames.read_frame` se pueden leer frames FCI Level-1c de EUMETSAT Data Store y alimentar el modelo directamente en producción.
- Análisis retrospectivo de episodios: con secuencias de hasta 48 frames y tolerancia a huecos de 60-90 minutos, el modelo permite reconstruir la evolución de estelas en episodios históricos de ContrailLife.
- Planificación de rutas con conciencia de estelas: las máscaras pueden alimentar sistemas de evitación de estelas, donde la detección temprana con cadencia de 10 minutos es crítica para la toma de decisiones operativas.
- Docencia y prototipado: al ejecutarse en CPU (unos 5 minutos por frame de 1024 px en 8 hilos) o en GPU (~4 s con ~4 GB de VRAM), es viable en entornos sin infraestructura de aceleración dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Test Dice (con TTA) | 0,6576 |
| Test Dice (sin TTA) | 0,6525 |
| Coste de cadencia de 20 min | ~0,008 Dice |
| Coste de 10 % de frames ausentes | ~0,002 Dice |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible, al tratarse de un modelo de segmentación de imágenes.

## Requisitos de hardware

- VRAM estimada: ~4 GB de memoria GPU para un frame de 1024 px con test-time augmentation.
- GPU recomendadas: cualquier GPU reciente con al menos 4 GB de VRAM; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Inferencia en CPU: ~5 minutos por frame de 1024 px en 8 hilos de CPU.
- Latencia en GPU: ~4 s por frame de 1024 px con TTA; 8 veces más rápido con `tta=False` (~0,5 s).
- Despliegue: la librería `deepcontrail-segmentation` (PyPI, versión 0.4 o superior) con `deepcontrail-core`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- El modelo se ejecuta en CPU por defecto; hay que pasar `device="cuda"` a `load_pretrained` para usar GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepcontrail-segmentation-mtg | 128,2 M | Secuencias MTG-I1 FCI, frames cada 10 min | Test Dice 0,6576 (con TTA) | Apache 2.0 | Hugging Face |
| deepcontrail-segmentation-goes | no disponible | Secuencias GOES-16 | no disponible | no disponible | Hugging Face |
| Otros modelos de segmentación de estelas | no disponible | no disponible | no disponible | no disponible | no disponible |

El único modelo comparable identificado en la información disponible es el modelo GOES-16 del mismo proyecto, del que este MTG deriva por ajuste fino. No se dispone de datos de benchmarks de ese modelo ni de alternativas de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con imágenes MTG-I1 FCI compuestas en RGB de ceniza estándar con la normalización específica (media [0,485, 0,456, 0,406], desviación [0,229, 0,224, 0,225]); otras entradas producirán resultados incorrectos.
- La cadencia esperada es de 10 minutos; cadencias de 20 minutos degradan el Dice ~0,008 y tras huecos de más de 60-90 minutos conviene iniciar una nueva secuencia.
- El umbral de 0,45 está fijado en validación y puede requerir ajuste para otros dominios o regiones.
- No se han documentado sesgos específicos, pero el entrenamiento se limita a ContrailLife v1.0.0 (120 secuencias), por lo que la generalización a otras regiones, estaciones o condiciones atmosféricas no está garantizada.
- Riesgo de alucinación en el sentido de falsos positivos/negativos en la segmentación: no hay métricas de precisión/recall publicadas en la información disponible.
- Cargar los pesos fuera de DeepContrail requiere su función `build_model`; no es un checkpoint estándar de transformers.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales relevantes, pero conviene revisar las condiciones de los datos de entrenamiento (ContrailLife) si se redistribuye el modelo.
- El modelo no procesa texto ni tiene capacidades multilingües; cualquier uso fuera de segmentación de imágenes no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eurocontrol-asu/deepcontrail-segmentation-mtg
- Repositorio DeepContrail: https://github.com/eurocontrol-asu/deepcontrail
- Modelo GOES-16 base: https://huggingface.co/eurocontrol-asu/deepcontrail-segmentation-goes
- Dataset de muestras: https://huggingface.co/datasets/eurocontrol-asu/deepcontrail-samples
- Dataset ContrailLife: https://doi.org/10.5281/zenodo.25023634
- Configuración de entrenamiento: https://github.com/eurocontrol-asu/deepcontrail/blob/main/packages/segmentation/configs/mtg.yaml
- EUMETSAT Data Store: https://data.eumetsat.int/

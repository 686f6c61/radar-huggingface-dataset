# ccmusic-database/CNPM

## Resumen

CNPM (Chinese National Pentatonic Mode Recognition Model) es un modelo de clasificacion de audio desarrollado por ccmusic-database que identifica los cinco modos pentatonicos de la musica tradicional china (Gong, Shang, Jiao, Zhi y Yu), incluyendo escalas de cinco, seis y siete tonos. El modelo se distribuye a traves de la libreria timm como una red de vision preentrenada adaptada a la clasificacion de espectrogramas de audio.

El modelo se entrena sobre el Chinese National Pentatonic Mode Dataset, un corpus que combina anotacion manual con analisis computacional. Su proposito es facilitar la preservacion digital de la musica etnica china y proporcionar soporte tecnico para la recuperacion y el analisis de caracteristicas musicales.

La relevancia actual del modelo radica en que ataca una tarea con muy pocos recursos comparables: la clasificacion automatica de modos musicales tradicionales chinos. Con una licencia MIT y un repositorio de 5,1 GB, se presenta como una base reutilizable dentro del ecosistema CCMusic para investigacion en recuperacion de informacion musical (MIR). La arquitectura concreta del checkpoint publicado no se detalla en la model card, aunque la tabla de resultados muestra que la mejor configuracion utilizada fue `vit_l_16` con caracteristicas CQT (F1 de 0,859).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (timm); mejor configuracion documentada dentro del proyecto: `vit_l_16` sobre espectrogramas CQT (checkpoint publicado: no disponible) |
| Parametros totales | 304,3 M en la mejor configuracion reportada (`vit_l_16`); el checkpoint publicado no especifica su variante exacta |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion de audio); longitud de audio de entrada no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en (etiquetas de la model card); el dato de idiomas aparecia como no disponible en los metadatos de la API |
| Licencia | MIT |
| Formato de pesos | No disponible (distribucion via `huggingface_hub.snapshot_download` y timm) |

## Arquitectura y entrenamiento

El modelo se distribuye como checkpoint de `timm` (PyTorch Image Models) y se emplea en tareas de clasificacion de audio. El proyecto CCMusic evaluo varias familias de backbone: Vision Transformer (`vit_l_32`, `vit_l_16`), CNN clásicas (`vgg11_bn`, `alexnet`, `wide_resnet50_2`), `regnet_y_16gf` y `shufflenet_v2_x2_0`. Las caracteristicas de audio se extraen mediante tres representaciones espectrales distintas: Mel, CQT (Constant-Q Transform) y Chroma. La mejor combinacion reportada es `vit_l_16` con CQT, que obtiene un F1 de 0,859. El checkpoint publicado se actual Base de una configuracion previa de la misma base `ccmusic-database/CNPM`, aunque la model card no indica explicitamente que variante corresponde.

El dataset de entrenamiento, `ccmusic-database/CNPM`, combina anotacion manual con analisis computacional y cubre las cinco tonalidades pentatonicas principales de la musica tradicional china, incluyendo escalas de cinco, seis y siete tonos. La model card describe un flujo de extraccion de caracteristicas, analisis espectral y reconocimiento de patrones, pero no reporta el numero de tokens, horas de audio, composicion exacta del corpus ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El repositorio incluye curvas de perdida, curvas de precision de entrenamiento y validacion y matriz de confusion para la mejor ejecucion (`vit_l_16_cqt_2024-12-03_12-31-17`).

## Capacidades

- Clasificacion de audio musical en cinco modos pentatonicos chinos (Gong, Shang, Jiao, Zhi y Yu).
- Reconocimiento sobre escalas de cinco, seis y siete tonos.
- Extraccion de caracteristicas espectrales mediante representaciones Mel, CQT y Chroma.
- Salida de clasificacion con metrica F1 reportada por el autor.
- Uso mediante `pipeline_tag: audio-classification` y libreria `timm`.
- Capacidades multilingues limitadas a las etiquetas zh y en de la model card.
- No se documenta soporte de tool calling, agentes, modo thinking, vision ni audio generativo.

## Casos de uso

- Preservacion digital de musica tradicional china: clasificar automaticamente un archivo de audio en uno de los cinco modos pentatonicos para enriquecer metadatos de archivos etnograficos y colecciones archivisticas.
- Indexacion y recuperacion musical (MIR): etiquetar grandes volumenes de grabaciones por modo tonal para construir motores de busqueda y filtrado dentro de bibliotecas de musica etnica.
- Investigacion musicologica: anotar sistematicamente corpus de musica china para estudios comparativos sobre la distribucion de modos en distintas regiones o periodos.
- Docencia y divulgacion: generar retroalimentacion automatica a estudiantes que analizan audios y necesitan una verificacion frente a la clasificacion del modelo.
- Pipeline de catalogacion en plataformas musicales: enriquecer fichas de audio con la tonalidad detectada para recomendar piezas con afinidad modal.
- Analisis comparativo del repertorio: procesar corpus para cuantificar la proporcion de escalas de cinco frente a seis y siete tonos en un conjunto de grabaciones.
- Deteccion de similitud estructural: usar la probabilidad de cada modo como vector de caracteristicas para agrupar grabaciones con rasgos modales comunes.

## Benchmarks y rendimiento

Resultados publicados en la model card del proyecto CCMusic, expresados como F1 por representacion espectral:

| Backbone | Tamano (M) | Mel | CQT | Chroma |
|---|---:|---:|---:|---:|
| `vit_l_32` | 306,5 | 0,680 | 0,769 | 0,399 |
| `vit_l_16` | 304,3 | **0,823** | **0,859** | **0,549** |
| `vgg11_bn` | 132,9 | **0,807** | **0,843** | **0,609** |
| `regnet_y_16gf` | 83,6 | 0,590 | 0,832 | 0,535 |
| `wide_resnet50_2` | 68,9 | 0,694 | 0,757 | 0,531 |
| `alexnet` | 61,1 | 0,742 | 0,744 | 0,542 |
| `shufflenet_v2_x2_0` | 7,4 | 0,473 | 0,720 | 0,266 |

El mejor resultado global corresponde a `vit_l_16` con CQT (F1 = 0,859); el mejor resultado por representacion Mel y Chroma es el de `vit_l_16` en Mel (0,823) y `vgg11_bn` en Chroma (0,609). No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K porque la tarea es de clasificacion de audio.

## Requisitos de hardware

- VRAM estimada para inferencia (checkpoint de la variante `vit_l_16`, aproximadamente 304,3 M de parametros): en torno a 1,3 GB en FP32 y unos 0,6 GB en FP16 solo para pesos; el total con activaciones depende del tamano del lote y de la longitud del audio, no disponible.
- GPU recomendadas: al ser un modelo de vision de tamano medio, funciona con GPU consumer de gama media; para procesamiento por lotes de corpus grandes son adecuadas A100 y H100. Una RTX 4090 o similar es suficiente para inferencia y lotes moderados.
- Cabida en GPU consumer: si; modelos alrededor de 300 M de parametros en FP16 caben en GPU consumer de gama media y alta, aunque el dimensionado exacto de activaciones no se documenta.
- Opciones de despliegue: distribucion via `huggingface_hub.snapshot_download` y timm; tambien existe un espejo en ModelScope. No se detallan scripts de servicio tipo vLLM, llama.cpp, Ollama o TGI, que no aplican a este modelo de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han documentado modelos comparables publicados en la informacion disponible. La model card solo compara variantes de backbone dentro del mismo proyecto:

| Alternativa interna CCMusic | Parametros (M) | F1 CQT | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| `vit_l_16` (mejor) | 304,3 | 0,859 | MIT (del repositorio) | Hugging Face y ModelScope |
| `vgg11_bn` | 132,9 | 0,843 | MIT (del repositorio) | Hugging Face y ModelScope |
| `regnet_y_16gf` | 83,6 | 0,832 | MIT (del repositorio) | Hugging Face y ModelScope |

## Limitaciones y advertencias

- La model card no especifica que variante exacta de backbone corresponde al checkpoint publicado en `ccmusic-database/CNPM`; los resultados se dan por variante y no por checkpoint individual.
- No se documenta el tamano ni la composicion exacta del dataset, lo que limita la evaluacion de sesgos y de cobertura.
- El modelo restringe su salida a cinco modos pentatonicos chinos; audios fuera de ese dominio tonal pueden recibir etiquetas poco fiables.
- No se reportan analisis de sesgo ni de robustez ante ruido, grabaciones de baja calidad o repertorios no chinos.
- No se documenta la longitud de audio de entrada ni el procedimiento exacto de extraccion de caracteristicas, lo que dificulta la reproduccion fiel.
- Riesgo de alucinacion de clasificacion: un modelo de clasificacion puede asignar un modo con alta confianza a audios ambiguos o fuera de distribucion; conviene validar la matriz de confusion publicada en el repositorio.
- Licencia MIT: permite uso comercial y modificaciones, pero la ausencia de documentacion detallada sobre datos de entrenamiento implica revisar los terminos del dataset `ccmusic-database/CNPM` antes de un uso comercial.
- El numero de descargas registrado es 0 y la actividad reciente proviene principalmente de la actualizacion del repositorio; antes de produccion conviene verificar el estado de mantenimiento.
- La model card enlaza imagenes alojadas en ModelScope; si esos recursos cambian o desaparecen se pierde parte de la evidencia de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccmusic-database/CNPM
- Dataset: https://huggingface.co/datasets/ccmusic-database/CNPM
- Demo (Space): https://huggingface.co/spaces/ccmusic-database/CNPM
- Espejo en ModelScope: https://www.modelscope.cn/models/ccmusic-database/CNPM
- Evaluacion (GitHub): https://github.com/monetjoe/ccmusic_eval
- Articulo CCMusic (TISMIR 2025): https://doi.org/10.5334/tismir.194

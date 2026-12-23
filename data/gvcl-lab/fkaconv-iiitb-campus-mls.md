# GVCL-Lab/FKAConv-IIITB-Campus-MLS

## Resumen

FKAConv-IIITB-Campus-MLS es un conjunto de pesos entrenados para segmentación semántica de nubes de puntos LiDAR 3D, desarrollado por GVCL-Lab sobre la arquitectura FKAConv (combinación de KPConvSeg y búsqueda de vecinos SearchQuantized). El modelo se ha entrenado específicamente sobre el IIIT-Bangalore 3D LiDAR Benchmarking Dataset, un conjunto de datos de campus universitario con nubes de puntos etiquetadas en nueve clases (suelo, edificio, poste/señal, bolardo, papelera, barrera, peatón, vehículo y vegetación).

El repositorio incluye los pesos finales (`checkpoint_epoch_100.pth`, 122,58 MB), la configuración de entrenamiento, el log completo de 100 épocas y scripts de entrenamiento e inferencia. La entrada del modelo son únicamente coordenadas XYZ centradas (sin información RGB), muestreadas en pilares de 8 m x 8 m con 16.384 puntos cada uno. El modelo se entrenó durante aproximadamente 19 horas en una NVIDIA RTX 4000 Ada Generation.

Es relevante porque proporciona una referencia reproducible y abierta (licencia Apache-2.0) para segmentación semántica LiDAR en entornos de campus, con comparativas detalladas frente a otros métodos (PointNet++, PointCNN, KPConv, RandLA-Net, EyeNet, PointNAT) y una discusión explícita de las limitaciones en clases minoritarias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | KPConvSeg con capas FKAConv (`kernel_separation: false`) y búsqueda de vecinos SearchQuantized (`K = 16`, `kernel_size = 16`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de nube de puntos; entrada de 16.384 puntos por pilar de 8 m x 8 m) |
| Tipos de cuantización | no disponible (pesos en PyTorch `.pth`) |
| Idiomas soportados | no aplica (modelo de visión 3D, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pth` (`weights/checkpoint_epoch_100.pth`, 122,58 MB, guarda `state_dict` y `optimizer` en `cuda:0`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FKAConv, construida sobre las librerías de Valeo `FKAConv` y `LightConvPoint` (ambas Apache-2.0), con `KPConvSeg` como backbone y capas FKAConv sin separación de kernel (`kernel_separation: false`). La búsqueda de vecinos se realiza mediante `SearchQuantized` con `K = 16` vecinos y `kernel_size = 16`. La entrada son coordenadas XYZ centradas, con canales RGB desactivados (`rgb: false`, canales dummy constantes `[1, 1, 1]`), muestreadas en pilares de 8 m x 8 m con 16.384 puntos.

El entrenamiento usó Adam (`lr = 0.001`), batch size 32, pesos de clase uniformes (`weights: false`), rotación aleatoria en el eje z (`jitter = 0.0`), 500 pasos de entrenamiento y 25 de validación por época, 100 épocas y semilla 603222819. Se usaron 6 tiles de `training_9_classes` y 1 tile reservado de `test_9_classes` (`Campus_BlockCb_group_*.ply`). El entrenamiento duró unas 19 h 04 m en una NVIDIA RTX 4000 Ada Generation. No se menciona RLHF, DPO ni técnicas de ajuste por preferencias (no aplica a un modelo de segmentación).

## Capacidades

- Segmentación semántica de nubes de puntos LiDAR 3D en nueve clases: suelo, edificio, poste/señal, bolardo, papelera, barrera, peatón, vehículo y vegetación.
- Procesamiento de nubes de puntos por pilares de 8 m x 8 m con 16.384 puntos por pilar.
- Inferencia mediante script de pilares deslizantes (`scripts/inference.py`) sobre ficheros PLY.
- Entrada basada únicamente en geometría XYZ (sin RGB).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking) ni capacidades de visión 2D, audio o vídeo.

## Casos de uso

- Cartografía semántica de campus universitarios: el modelo clasifica nubes de puntos LiDAR en nueve clases, permitiendo generar mapas 3D etiquetados de entornos universitarios con pilares de 8 m x 8 m y 16.384 puntos, adecuado para inventario de infraestructura y vegetación.
- Inventario de infraestructura urbana: la segmentación de clases como edificio, barrera, bolardo y poste/señal permite extraer automáticamente elementos de mobiliario urbano a partir de escaneos LiDAR, aunque con rendimiento limitado en clases minoritarias.
- Monitorización de vegetación: la clase vegetación obtiene IoU de validación del 93,42 % en la época 99, lo que lo hace útil para seguimiento de cubierta vegetal en campus y parques.
- Investigación comparativa en segmentación LiDAR: el repositorio incluye resultados frente a PointNet++, PointCNN, KPConv, RandLA-Net, EyeNet y PointNAT, sirviendo como baseline reproducible para nuevos métodos sobre el dataset IIITB-Campus-MLS.
- Análisis de accesibilidad y movilidad: la detección de suelo, barreras y bolardos puede apoyar estudios de rutas accesibles, siempre que se complemente con modelos que mejoren las clases minoritarias.
- Docencia y formación en aprendizaje profundo 3D: el repositorio incluye notebook de adaptación, scripts de entrenamiento (Sacred) e inferencia, config y log completo, lo que facilita su uso como material didáctico para pipelines de segmentación de nubes de puntos.
- Prototipado de pipelines LiDAR en entornos controlados: con pesos de 122,58 MB y entrenamiento en una RTX 4000 Ada, es viable reproducir el flujo completo en hardware de gama profesional media.

## Benchmarks y rendimiento

Resultados del checkpoint subido (`checkpoint_epoch_100.pth`, época 99) y de la época 62 reportada en la Tabla 2 del artículo:

| Ejecución / época | Split | OA (%) | mAcc (%) | mIoU (%) |
|---|---|---:|---:|---:|
| `epoch:62` (Tabla 2 del paper, no guardado aparte) | Val | 92,99 | 41,90 | 38,61 |
| `epoch:99` (`checkpoint_epoch_100.pth`, subido) | Train | 96,92 | 59,21 | 54,89 |
| `epoch:99` (`checkpoint_epoch_100.pth`, subido) | Val | 88,72 | 35,64 | 30,72 |

IoU por clase (%):

| ID | Clase | Val, `epoch:62` (Tabla 2) | Train, `epoch:99` | Val, `epoch:99` (subido) |
|---:|---|---:|---:|---:|
| 0 | Ground | 90,58 | 92,91 | 87,58 |
| 1 | Building | 81,27 | 93,11 | 64,78 |
| 2 | Pole/Sign | 0,00 | 51,51 | 0,00 |
| 3 | Bollard | 38,60 | 0,00 | 30,72 |
| 4 | Trash Can | 0,00 | 0,00 | 0,00 |
| 5 | Barrier | 43,52 | 81,83 | 0,00 |
| 6 | Pedestrian | 0,00 | 0,00 | 0,00 |
| 7 | Vehicle | 0,00 | 78,49 | 0,00 |
| 8 | Vegetation | 93,48 | 96,13 | 93,42 |

Comparativa completa de la Tabla 2 del manuscrito IEEE Access (solo XYZ, OA / mIoU / IoU por clase en %; mIoU es la media no ponderada de las nueve clases evaluadas, excluyendo la clase 12):

| Método | OA | mIoU | Ground | Building | Pole | Bollard | Trash can | Barrier | Pedestrian | Vehicle | Vegetation |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PointNet++ | 85,20 | 27,38 | 76,40 | 40,90 | 11,10 | 0,00 | 0,00 | 33,30 | 0,00 | 0,00 | 84,70 |
| PointCNN | 94,76 | 34,31 | 91,72 | 69,75 | 4,30 | 0,00 | 10,10 | 0,00 | 7,00 | 40,35 | 85,60 |
| KPConv | 95,01 | 50,69 | 93,24 | 92,52 | 33,44 | 5,14 | 0,03 | 65,04 | 50,68 | 22,48 | 93,63 |
| RandLA-Net | 79,19 | 23,62 | 63,90 | 60,59 | 1,51 | 0,00 | 0,00 | 0,00 | 12,74 | 0,00 | 73,82 |
| FKAConv (este repo) | 92,99 | 38,61 | 90,58 | 81,27 | 0,00 | 38,60 | 0,00 | 43,52 | 0,00 | 0,00 | 93,48 |
| EyeNet | 94,57 | 40,38 | 86,46 | 83,40 | 8,00 | 0,95 | 4,98 | 15,75 | 34,15 | 34,44 | 95,27 |
| PointNAT | 63,92 | 22,63 | 26,84 | 0,29 | 0,00 | 0,00 | 14,83 | 0,49 | 1,08 | 60,17 | 100,00 |

Point Transformer también se evaluó en el estudio, pero se omitió de la Tabla 2 por no disponer de IoU por clase completos para la tabla final.

## Requisitos de hardware

- El entrenamiento se realizó en una NVIDIA RTX 4000 Ada Generation durante unas 19 h 04 m, lo que indica que el modelo es viable en GPU profesional de gama media.
- Tamaño del checkpoint: 122,58 MB (incluye `state_dict` y `optimizer`), por lo que la inferencia requiere poca memoria comparada con modelos de lenguaje.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint y la entrada (16.384 puntos por pilar), es esperable que quepa en GPUs consumer de gama media-alta, aunque no se han publicado cifras concretas.
- GPU recomendadas: NVIDIA RTX 4000 Ada Generation (usada en entrenamiento); no se especifican otras.
- Despliegue: scripts PyTorch propios (`scripts/train.py`, `scripts/inference.py`) sobre las librerías `FKAConv` y `LightConvPoint` de Valeo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | OA (%) | mIoU (%) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| FKAConv (este repo) | 92,99 | 38,61 | Apache-2.0 | Pesos en Hugging Face |
| KPConv | 95,01 | 50,69 | Código Valeo (Apache-2.0 en FKAConv/LightConvPoint) | Implementación pública |
| EyeNet | 94,57 | 40,38 | no disponible | Resultados en paper |
| PointCNN | 94,76 | 34,31 | no disponible | Resultados en paper |
| PointNet++ | 85,20 | 27,38 | no disponible | Implementación pública |
| RandLA-Net | 79,19 | 23,62 | no disponible | Implementación pública |
| PointNAT | 63,92 | 22,63 | no disponible | Resultados en paper |

En la comparativa de la Tabla 2, KPConv obtiene el mejor mIoU (50,69 %) y EyeNet el mejor equilibrio entre OA (94,57 %) y mIoU (40,38 %). FKAConv destaca en la clase Bollard (38,60 % frente a 5,14 % de KPConv y 0,95 % de EyeNet), pero cae a 0 % en Pole, Trash can, Pedestrian y Vehicle en validación.

## Limitaciones y advertencias

- Desequilibrio de clases severo: Ground, Building y Vegetation representan aproximadamente el 95 % del dataset; con pesos de clase uniformes (`weights: false`), las clases minoritarias (postes, papeleras, peatones, vehículos) obtienen IoU de 0 % en validación.
- Validación sobre un único tile reservado (`Campus_BlockCb_group_*.ply`), por lo que las métricas de validación tienen alta varianza y no son representativas de un conjunto de test amplio.
- El checkpoint subido corresponde a la época final (99), que empeora respecto a la época 62 en validación (OA 88,72 % frente a 92,99 %; mIoU 30,72 % frente a 38,61 %), lo que sugiere sobreajuste.
- El modelo solo usa coordenadas XYZ; no aprovecha información RGB ni intensidad, lo que limita la discriminación de clases visualmente similares.
- Riesgo de sobreajuste al dominio: entrenado con 6 tiles de un único campus, la generalización a otros entornos LiDAR no está demostrada.
- Licencia Apache-2.0 permite uso comercial, pero las librerías de terceros (`FKAConv`, `LightConvPoint`) deben cumplir también sus términos.
- No se han publicado requisitos de VRAM, latencia ni throughput para producción.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni capacidades multilingües.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/GVCL-Lab/FKAConv-IIITB-Campus-MLS
- Hugging Face (dataset): https://huggingface.co/datasets/GVCL-Lab/IIITB-Campus-MLS
- FKAConv (Valeo): https://github.com/valeoai/FKAConv
- LightConvPoint (Valeo): https://github.com/valeoai/LightConvPoint

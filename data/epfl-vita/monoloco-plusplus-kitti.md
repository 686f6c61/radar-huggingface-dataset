# epfl-vita/monoloco-plusplus-kitti

## Resumen

MonoLoco++ es un modelo de localizacion 3D monoculo de personas desarrollado por el laboratorio VITA de la EPFL. No es un modelo de lenguaje ni un transformer generativo: es una red neuronal de pequeno tamano que estima la posicion 3D de peatones en el espacio metrico a partir de keypoints 2D detectados en una imagen y de la calibracion de la camara. El checkpoint publicado aqui (`monoloco_pp-210422-1601.pkl`) corresponde al modelo oficial entrenado sobre KITTI, con fecha 2021-04-22, espejado desde la carpeta publica de los autores para garantizar acceso duradero.

El modelo consume 34 entradas (keypoints 2D y parametros de calibracion) y produce 9 salidas (coordenadas 3D, incertidumbre y dimensiones), con una capa oculta de 1024 unidades. Se integra tipicamente con OpenPifPaf, que aporta las poses 2D, mientras que el propio MonoLoco++ se encarga de la elevacion a 3D y de la decodificacion.

Su relevancia actual es acotada: es un artefacto de investigacion historico para tareas de percepcion en conduccion autonoma y analisis de multitudes. No sustituye a un detector de imagenes completo y su uso en produccion exige respetar la licencia AGPLv3 del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected sobre keypoints 2D (LocoModel), no transformer |
| Parametros totales | no disponible (checkpoint de 33.919.794 bytes, ~34 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision original) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | other, con aviso upstream GNU AGPLv3 o posterior y declaraciones adicionales de uso |
| Formato de pesos | `.pkl` (state_dict de PyTorch) |

## Arquitectura y entrenamiento

MonoLoco++ es una red feed-forward que toma 34 valores de entrada (coordenadas de keypoints 2D y calibracion de camara) y devuelve 9 salidas, con una capa oculta de 1024 neuronas. El checkpoint se valido contra la arquitectura `LocoModel` original con coincidencia estricta, lo que confirma que los bytes no han sido alterados ni reconvertidos. El modelo no procesa imagenes directamente: depende de un detector de poses 2D externo (OpenPifPaf en la demo oficial) y del preprocesado y decodificado de `Loco(..., mode='mono')` del repositorio original.

El entrenamiento se realizo sobre el dataset KITTI, segun identifica el proyecto upstream. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no procede en esta familia de modelos). La innovacion tecnica reside en la estimacion de incertidumbre y en la prediccion de dimensiones 3D de personas a partir de senales 2D y calibracion, sin necesidad de LiDAR ni de estereo.

## Capacidades

- Localizacion 3D monoculo de peatones en coordenadas metricas (X, Y, Z).
- Estimacion de incertidumbre asociada a cada prediccion 3D.
- Prediccion de dimensiones fisicas de la persona (altura, anchura, profundidad).
- Consumo de keypoints 2D y parametros de calibracion de camara como entrada.
- Integracion con OpenPifPaf para el pipeline completo de deteccion de poses 2D a 3D.
- Ejecucion validada en CPU y CUDA con salidas 3D finitas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de vision propia: no es un detector de imagenes completo.

## Casos de uso

- Percepcion de peatones en conduccion autonoma: el modelo eleva keypoints 2D a posiciones 3D metricas para alimentar modulos de planificacion de trayectorias y evasion de obstaculos, aprovechando su entrenamiento especifico sobre KITTI.
- Analisis de flujo de multitudes: combinado con OpenPifPaf, permite estimar distancias y posiciones de personas en escenas grabadas con una sola camara, util para estudios de aforo y distanciamiento.
- Investigacion en vision 3D monoculo: sirve como baseline reproducible para comparar metodos de localizacion 3D sin LiDAR, con checkpoint oficial y hash verificado.
- Reproduccion de resultados academicos: el checkpoint oficial con SHA-256 documentado permite replicar experimentos de los papers de Bertoni et al. sin depender de enlaces volatiles.
- Sistemas de vigilancia con camaras fijas calibradas: estimacion de posiciones 3D de personas en entornos controlados donde la calibracion es estable y el dominio similar a KITTI.
- Prototipado de robots sociales o vehiculos de interior: integracion en pipelines de percepcion que ya dispongan de deteccion de poses 2D y necesiten una capa de elevacion a 3D ligera (34 MB) que quepa en cualquier GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna precision de benchmark nueva para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa unos 34 MB y la red es de muy baja profundidad.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el cuello de botella estara en el detector de poses 2D (OpenPifPaf), no en MonoLoco++.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con `torch.load(..., weights_only=True)`, integrado en el repositorio `vita-epfl/monoloco` y en la demo de Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles; dependen principalmente del detector de poses 2D y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MonoLoco++ (este) | Red FC sobre keypoints 2D | Keypoints 2D + calibracion | 3D metrico + incertidumbre | AGPLv3 o posterior con declaraciones adicionales | Checkpoint oficial en HF |
| MonoLoco (original) | Red FC sobre keypoints 2D | Keypoints 2D + calibracion | 3D metrico | AGPLv3 (upstream) | Repositorio GitHub |
| OpenPifPaf | Detector de poses 2D | Imagen | Keypoints 2D | Apache 2.0 | PyPI / GitHub |
| Metodos LiDAR-based | Multiples | Nube de puntos | 3D metrico | Variable | Variable |

La comparacion con modelos de lenguaje o generativos no procede: MonoLoco++ pertenece a la categoria de localizacion 3D monoculo y sus alternativas naturales son otros estimadores monoculos o pipelines LiDAR, para los que no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no admite prompts, texto ni tool calling.
- No es un detector de imagenes completo: requiere un detector de poses 2D externo y el preprocesado del proyecto original.
- La calibracion de camara y el domain shift afectan gravemente a las estimaciones 3D metricas; el rendimiento fuera del dominio KITTI puede degradarse.
- No se incluyen imagenes, etiquetas de KITTI ni audio del Montreux Jazz Festival en el repositorio.
- La licencia es `other` con aviso upstream AGPLv3 o posterior y declaraciones adicionales de uso; el uso comercial exige revisar el texto completo de LICENSE y COPYING_AGPLv3.
- Riesgo de sesgos: el modelo se entreno sobre KITTI, con posibles sesgos de escena, iluminacion y demografia propias del dataset.
- Riesgo de alucinacion en el sentido de predicciones 3D plausibles pero incorrectas cuando la calibracion es erronea o los keypoints 2D son de baja calidad.
- No se reclama ninguna mejora de precision respecto al checkpoint original; los bytes son identicos.
- El checkpoint historico de nuScenes 2020 referenciado por demos antiguas no estaba disponible; este release es el de KITTI 2021.

## Enlaces

- Hugging Face: https://huggingface.co/epfl-vita/monoloco-plusplus-kitti
- Repositorio original: https://github.com/vita-epfl/monoloco
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/epfl-vita/pedestrian
- Carpeta de modelos de los autores: https://drive.google.com/drive/folders/1kQpaTcDsiNyY6eh1kUurcpptfAXkBjAJ
- Licencia: https://huggingface.co/epfl-vita/monoloco-plusplus-kitti/blob/main/LICENSE
- Texto AGPLv3: https://huggingface.co/epfl-vita/monoloco-plusplus-kitti/blob/main/COPYING_AGPLv3
- Registro de procedencia: https://huggingface.co/epfl-vita/monoloco-plusplus-kitti/blob/main/provenance.json

# fastforks/c-foundationstereo

## Resumen

C-FoundationStereo es un modelo de estimacion de disparidad estereo (stereo matching) desarrollado originalmente por NVIDIA dentro de su conjunto de liberaciones comercialmente licenciadas de FoundationStereo, distribuido aqui a traves del repositorio `fastforks/c-foundationstereo`. El modelo toma un par de imagenes rectificadas izquierda/derecha y produce un mapa de disparidad en pixeles para la vista izquierda, que sirve como base para reconstruccion 3D y estimacion de profundidad.

La familia incluye dos variantes: C-FoundationStereo-S, que combina un backbone DepthAnything-ViT-S con caracteristicas CNN y un volumen de coste 3D filtrado mediante un transformer de disparidad con ConvGRU y 22 iteraciones, y C-Fast-FoundationStereo, una version destilada con caracteristicas EdgeNeXt y solo 8 iteraciones. Esta ultima reduce el tiempo de inferencia en un factor de hasta 3,9x frente a la implementacion original fp32 y en 2,4x frente al backend portable.

El repositorio de Hugging Face no aloja pesos: actua como model card que enlaza los checkpoints originales de NVIDIA y verifica su integridad mediante SHA-256. Es relevante ahora porque ofrece un pipeline estereo listo para produccion con backends `portable` y `kernels` (CUDA), licencias aptas para uso comercial en dos de las tres variantes y un consumo de VRAM que permite ejecutarlo en GPUs de consumo con 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red estereo con backbone DepthAnything-ViT-S + caracteristicas CNN (C-FoundationStereo-S) o EdgeNeXt (C-Fast-FoundationStereo), volumen de coste 3D con filtrado mediante transformer de disparidad y ConvGRU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen H x W >= 32, rellenada a multiplo de 32) |
| Tipos de cuantizacion | fp32 y fp16 (segun los resultados de velocidad y memoria publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | mixta: LicenseRef-NVIDIA-Open-Model-Agreement (c-fast-foundationstereo, uso comercial permitido), LicenseRef-NVIDIA-Open-Model-License (c-foundationstereo-s, uso comercial permitido) y LicenseRef-NVIDIA-Source-Code-License-NC (fast-foundationstereo, no comercial); codigo Apache-2.0 |
| Formato de pesos | PyTorch `.pth` (ficheros `model_best_bp2_serialize.pth` y `trainable_foundation_stereo_small.pth`), verificados por SHA-256 |

## Arquitectura y entrenamiento

El modelo sigue un esquema estereo clasico de volumen de coste: extrae caracteristicas de las dos vistas con un backbone de vision (DepthAnything-ViT-S combinado con ramas CNN en la variante S, EdgeNeXt en la variante destilada), construye un volumen de coste 3D y lo filtra con un transformer de disparidad seguido de un ConvGRU que refina de forma iterativa el mapa de disparidad. La variante S ejecuta 22 iteraciones de refinamiento, mientras que C-Fast-FoundationStereo, destilado de la anterior, reduce el numero a 8, lo que explica su menor latencia y huella de memoria.

El entrenamiento utiliza el Foundation Stereo Dataset (FSD, sintetico de NVIDIA) y el dataset estereo sintetico CREStereo (Megvii) como datos de preentrenamiento, con ajuste fino posterior sobre FSD y TartanAir. No se documenta en la informacion disponible si hubo etapas de RLHF o DPO, algo poco habitual en modelos de vision estereo. La innovacion principal es la destilacion a 8 iteraciones manteniendo la arquitectura de refinamiento y la disponibilidad de dos backends de inferencia (`portable` y `kernels` CUDA) con aceleraciones medidas.

## Capacidades

- Estimacion de disparidad esterea a partir de un par de imagenes rectificadas izquierda/derecha, con salida de mapa de disparidad en pixeles para la vista izquierda.
- Entrada de cualquier resolucion H x W >= 32, rellenada internamente a un multiplo de 32.
- Estimacion de profundidad derivada del mapa de disparidad (pipeline `depth-estimation`).
- Inferencia en fp32 y fp16.
- Backends `portable` y `kernels` (CUDA) con aceleraciones de hasta 3,9x frente a la implementacion original.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al tratarse de un modelo puramente de vision.

## Casos de uso

- Robotica movil y navegacion: el modelo genera mapas de disparidad densos a partir del par estereo de una camara, lo que permite estimar obstaculos y distancias en tiempo real; C-Fast-FoundationStereo procesa una imagen de 994x1482 en 135 ms con el backend `kernels`, adecuado para bucles de control a 5-10 Hz.
- Reconstruccion 3D y escaneo de objetos: con disparidad de alta calidad en resoluciones de hasta 1988x2880, el modelo sirve para generar nubes de puntos y mallas 3D en pipelines de fotogrametria o inspeccion industrial.
- Automocion y ADAS: la version C-FoundationStereo-S, con 22 iteraciones de refinamiento y licencia comercial, se emplea en aplicaciones de percepcion donde prima la precision sobre la latencia.
- Realidad aumentada y medicion de profundidad en movil: el modelo puede ejecutarse en GPUs de consumo con 16 GB (probado en RTX 5060 Ti) a resolucion 1024x2048 con 8,3 GiB de pico asignado.
- Inspeccion industrial y control de calidad: la comparacion de disparidad entre vistas permite detectar defectos de profundidad o deformaciones en piezas fabricadas.
- Drones y vehiculos autonomos: la variante destilada de 8 iteraciones reduce el consumo de memoria a 1196 MiB asignados en 994x1482, viable en plataformas con recursos limitados.
- Investigacion en vision estereo: el checkpoint `fast-foundationstereo` (no comercial) reproduce el resultado mas preciso de la demo original, util como referencia academica.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria, no de metricas de precision (como EPE o D1) sobre Middlebury.

Stereo, Middlebury 2014 half, 994x1482:

| Modelo | Tiempo original fp32 (ms) | Tiempo original (ms) | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleracion kernels vs original | Memoria pico portable (MiB asignada/reservada) | Memoria pico kernels (MiB asignada/reservada) |
|---|---|---|---|---|---|---|---|
| c-fast-foundationstereo (disp_range 192, valid_iters 8) | 741 | 527 | 330 | 135 | 3,9x | 2142 / 2496 | 1196 / 1516 |
| c-foundationstereo-s | OOM | 3874 | 3305 | no disponible | no disponible | 3255 / 4254 | no disponible |
| fast-foundationstereo (disp_range 192, valid_iters 8) | 741 | 527 | 330 | 135 | 3,9x | 2142 / 2496 | 1196 / 1576 |

Stereo, sintetico, 994x1482:

| Modelo | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleracion kernels vs portable | Memoria pico kernels (MiB asignada/reservada) |
|---|---|---|---|---|
| c-fast-foundationstereo | no disponible | 100 | no disponible | 1120 / 1238 |
| c-foundationstereo-s | 3631 | 927 | 3,9x | 2205 / 2506 |

Arranque y primera llamada (375x1242):

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| c-fast-foundationstereo | 0,17 | 0,25 | 0,63 | 0,17 | 1,25 | 0,39 |
| c-foundationstereo-s | 1,67 | 0,64 | 0,72 | 2,73 | 2,04 | 0,66 |

No se han publicado resultados de benchmarks de precision (EPE, D1, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,1 y 1,5 GiB de memoria pico (asignada/reservada) para C-Fast-FoundationStereo a 994x1482 con backend `kernels`; entre 3,2 y 4,3 GiB para C-FoundationStereo-S con backend `portable`.
- Resolucion maxima probada en RTX 5060 Ti 16 GB: 1988x2880 para C-Fast-FoundationStereo (9,3 GiB asignados, 12,3 reservados) y 1024x2048 para C-FoundationStereo-S (8,3 GiB asignados, 11,1 reservados).
- GPU recomendadas: NVIDIA con CUDA para backend `kernels`; no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, probado en RTX 5060 Ti de 16 GB; la variante destilada cabe con holgura en GPUs de 8 GB a resoluciones moderadas.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), kernels en `fastforks/kernel-libs`, codigo original de NVIDIA TAO (`tao_pytorch_backend` en el commit `77fb1a4bca02`); no se documentan vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de vision.
- Latencia y throughput: 100 ms por imagen de 994x1482 en sintetico con `kernels` (C-Fast-FoundationStereo) y 135 ms en Middlebury 2014 half; la variante S tarda 927 ms en sintetico con `kernels`.

## Comparativa con modelos similares

| Modelo | Backbone | Iteraciones | Tiempo 994x1482 (kernels, ms) | Memoria pico asignada (MiB) | Licencia | Uso comercial |
|---|---|---|---|---|---|---|
| c-fast-foundationstereo | EdgeNeXt | 8 | 135 | 1196 | NVIDIA Open Model Agreement | Si |
| c-foundationstereo-s | DepthAnything-ViT-S + CNN | 22 | 927 | 2205 | NVIDIA Open Model License | Si |
| fast-foundationstereo | EdgeNeXt | 8 | 135 | 1196 | NVIDIA Source Code License-NC | No |

## Limitaciones y advertencias

- Requiere un par de imagenes estereo rectificadas; no realiza rectificacion ni calibracion.
- La entrada debe tener dimensiones multiplos de 32 (se rellena internamente), lo que puede introducir artefactos en bordes.
- La precision del modelo no esta cuantificada en benchmarks publicos (EPE, D1), solo se reportan tiempos y memoria.
- C-FoundationStereo-S presenta OOM en la implementacion original fp32 a 994x1482; es necesario usar backend portable o kernels o reducir la resolucion.
- La variante `fast-foundationstereo` no permite uso comercial (NVIDIA Source Code License-NC).
- C-Fast-FoundationStereo tiene una contradiccion en su model card: los terminos de licencia (NVIDIA Open Model Agreement) permiten uso comercial, pero el texto la describe como "para investigacion y evaluacion"; la ficha del autor sigue los terminos de licencia, no la descripcion.
- El entrenamiento con el dataset FSD de NVIDIA deja poco claros los terminos de uso comercial de los modelos entrenados, segun la model card.
- No hay informacion sobre sesgos, risgo de alucinacion ni limitaciones idiomaticas por tratarse de un modelo puramente visual.
- Al no alojar pesos, la disponibilidad depende de los enlaces externos de NVIDIA y de una descarga verificada por SHA-256.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/c-foundationstereo
- Checkpoint original C-Fast-FoundationStereo (NVIDIA): https://huggingface.co/nvidia/c-fast-foundationstereo
- Checkpoint original C-FoundationStereo-S (NVIDIA): https://huggingface.co/nvidia/c-foundationstereo-s
- Model card con terminos de licencia: https://huggingface.co/nvidia/c-fast-foundationstereo/blob/53a84e28a368f37e699776250215fcb450d6a109/README.md
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original NVIDIA TAO: https://github.com/NVIDIA/tao_pytorch_backend
- Ficha de configuracion del modelo (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/c_foundationstereo/card.toml

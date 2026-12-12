# kimjunhan/vkgs-sim

## Resumen

vkgs-sim no es un modelo de lenguaje, sino un simulador de conduccion cerrado (closed-loop) construido sobre Vulkan 3D Gaussian Splatting y mapas de nuScenes en Singapur. Lo desarrolla el usuario kimjunhan y su proposito es evaluar modelos VLM/VLA de conduccion autonoma de forma interactiva: el modelo recibe seis imagenes de camara (1600x900 cada una), emite una accion de direccion y aceleracion, y el simulador integra esa accion con un modelo de bicicleta restringido por el grafo de carriles de Singapur y vuelve a renderizar las seis vistas desde la nueva pose. A diferencia de la evaluacion open-loop que reproduce logs, aqui la accion del modelo modifica la observacion siguiente.

El repositorio de Hugging Face (0,4 GB) contiene el codigo fuente, configuracion, entorno (`environment.yml`, `docker/`) y dependencias de terceros para compilar el visor. Los datos pesados se distribuyen aparte: el dataset `kimjunhan/vkgs-sim-singapore` (284 escenas diurnas de Singapur, 696 tramos, unos 335 GB, licencia CC BY-NC-SA 4.0) y el dataset de aumentacion `kimjunhan/vkgs-sim-aug` con pesos de ArtiFixer.

El estado del proyecto es temprano: las fases 0 (entorno local CUDA+Vulkan+PyTorch y capa de datos nuScenes) y 1 (reconstruccion 3DGS con inicializacion LiDAR y entrenamiento gsplat, PSNR estatico de 25,62 dB en scene-0003) estan completadas o con linea base superada; la fase 2 (renderizador Vulkan) tiene la ruta billboard terminada con coincidencia de 56 dB frente a gsplat; y la fase 3 (entorno closed-loop y puente VLA) no se ha iniciado. No es un modelo entrenado con pesos publicados en el repo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Simulador closed-loop basado en 3D Gaussian Splatting (renderizador Vulkan propio) sobre mapas nuScenes; no es un modelo neuronal |
| Parametros totales | no disponible (no aplica; el repo contiene codigo, no pesos de un modelo) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica; ventana de observacion de 6 camaras a 1600x900) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (documentacion y model card en coreano) |
| Licencia | no disponible en el repo principal; el dataset asociado `vkgs-sim-singapore` es CC BY-NC-SA 4.0 |
| Formato de pesos | no disponible (reconstrucciones 3DGS y archivos de runtime en el dataset asociado; codigo C++/Vulkan y Python en el repo) |

## Arquitectura y entrenamiento

El sistema se compone de tres capas. La capa de datos construye un indice de escenas a partir de nuScenes v1.0-trainval mediante un parser de streaming (`nusim.io.jsonstream`) que recorre `sample_data.json` (1,35 GB, 2,63 millones de filas) y `ego_pose.json` (645 MB) con un pico de RSS de 30 MB, generando un catalogo y ficheros por escena (`scene-XXXX.json.gz`). El indice completo de 383 escenas ocupa 35 MB y se construye en 35,8 segundos con 0,51 GB de pico de memoria; cargar una escena tarda 7 ms.

La capa de reconstruccion usa 3D Gaussian Splatting: inicializacion desde LiDAR y entrenamiento con gsplat 1.4.0 sobre CUDA 12.1 y PyTorch 2.4.1. Cada gaussiana en fp32 ocupa unos 236 B (12 de posicion, 12 de escala, 16 de rotacion, 4 de opacidad y 192 de coeficientes SH). El renderizador Vulkan (`src/vkgs`) implementa primero una ruta billboard y despues una ruta de rasterizacion por tiles en computo, que es requisito para alcanzar 10 Hz con 8,6 Mpixel por fotograma (6 camaras a 1600x900). El bucle closed-loop integra el estado del ego con un modelo de bicicleta restringido por el grafo de carriles de Singapur. No se documentan datos de entrenamiento con RLHF/DPO ni ajuste de un modelo de lenguaje; el entrenamiento se limita a las reconstrucciones 3DGS por escena.

## Capacidades

- Renderizado de seis camaras simultaneas a 1600x900 desde poses arbitrarias del ego.
- Simulacion closed-loop: la accion del modelo VLM/VLA (direccion y aceleracion) altera la observacion siguiente.
- Integracion de estado del ego mediante modelo de bicicleta con restricciones del grafo de carriles de Singapur.
- Evaluacion con HD-Score y politica de replay (`nusim sim run scene-0402_easy --policy replay`).
- Visor de mapa con superposicion y modo autopilot (`nusim render map singapore-onenorth -- --autopilot`).
- Indexado y consulta de escenas por condiciones (por ejemplo, busqueda de escenas nocturnas o con lluvia con `nusim index list --grep rain`).
- Comprobacion de entorno CUDA/Vulkan/dataset con `vkgs-doctor` y validacion de la ruta Vulkan con `vkgs_probe`.
- Aumentacion de puntos de vista mediante el dataset `vkgs-sim-aug` y pesos de ArtiFixer.
- No soporta tool calling, agentes de texto ni capacidades multilingues propias: es infraestructura de simulacion.

## Casos de uso

- Evaluacion closed-loop de modelos VLA de conduccion: el modelo recibe las seis vistas renderizadas, emite control y el simulador genera la siguiente observacion, permitiendo medir como reacciona el modelo a sus propias acciones en lugar de a un log fijo.
- Generacion de datos sinteticos para entrenamiento: a partir de las 284 escenas y 696 tramos del dataset de Singapur se pueden renderizar trayectorias y vistas nuevas con el modo autopilot, utiles para aumentar la diversidad de un dataset de conduccion.
- Pruebas de regresion de planificadores: la politica de replay y el HD-Score permiten comparar el comportamiento de un planificador frente a una referencia reproducible por escena.
- Investigacion en reconstruccion 3DGS: el pipeline LiDAR + gsplat sirve como banco de pruebas para estudiar calidad de reconstruccion por condiciones (la linea base diurna alcanza 25,62 dB de PSNR en scene-0003; noche y lluvia siguen sin resolver).
- Desarrollo de renderizadores Vulkan para 3DGS: la ruta billboard ya coincide con gsplat a 56 dB de PSNR, lo que permite validar tecnicas de rasterizacion por tiles en hardware consumer.
- Prototipado en una sola GPU de 8 GB: el proyecto esta disenado explicitamente para una RTX 3060 Ti de 8 GB, con limites documentados de unos 20 millones de gaussianas en inferencia y 1-2 millones por escena en entrenamiento con downscale 2x, lo que facilita reproducir experimentos en estaciones de trabajo modestas.
- Analisis de condiciones adversas: el mapa singapore-hollandvillage concentra escenas nocturnas y con lluvia, util para estudiar la degradacion de la reconstruccion y del modelo en esas condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la informacion disponible. Los unicos datos cuantitativos son de rendimiento del propio simulador y de calidad de reconstruccion:

| Metrica | Valor | Contexto |
|---|---|---|
| PSNR reconstruccion estatica (scene-0003) | 25,62 dB | Linea base diurna, gsplat |
| Coincidencia renderizador Vulkan vs gsplat | 56 dB PSNR | Ruta billboard |
| Construccion del indice de escenas | 35,8 s | RTX 3060 Ti, datos en NFS |
| Pico de memoria en indexado | 0,51 GB | 383 escenas |
| Tamano del indice | 35 MB | 383 escenas |
| Carga de una escena | 7 ms | Desde cache |
| Pico de RSS del parser de streaming | 30 MB | `sample_data.json` de 2,63 M filas |
| Escenas y tramos del dataset | 284 escenas, 696 tramos | Singapur, diurno |
| Imagenes del dataset | 532.157 | 6 camaras, ~12 Hz, 20 s |

## Requisitos de hardware

- VRAM: la referencia del proyecto es una RTX 3060 Ti de 8 GB. En inferencia caben unas 20 millones de gaussianas (236 B por gaussiana en fp32); en entrenamiento el limite practico baja a 1-2 millones por escena con downscale de imagen 2x.
- GPU recomendadas: RTX 3060 Ti (minimo documentado); GPUs con mas VRAM permiten mas gaussianas por escena y renderizado a resolucion completa. No se documentan requisitos para A100 o H100.
- Cabe en GPU consumer: si, el proyecto esta disenado para ello (RTX 3060 Ti de 8 GB).
- Despliegue: instalacion local con micromamba sin sudo (`scripts/local_setup.sh`, `scripts/local_env.sh`) o via Docker (`scripts/host_install_docker.sh`, `scripts/build.sh`, `scripts/run.sh`). Stack: CUDA 12.1, PyTorch 2.4.1, gsplat 1.4.0, Vulkan, CMake con Ninja.
- Latencia y throughput: renderizar 6 camaras a 1600x900 supone 8,6 Mpixel por fotograma; alcanzar 10 Hz exige la ruta de rasterizacion por tiles, que aun no esta completa (solo la ruta billboard esta terminada). No se publican cifras de latencia por fotograma.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros simuladores closed-loop ni con frameworks de reconstruccion 3DGS, y no se dispone de datos verificables para establecer una tabla comparativa con alternativas.

## Limitaciones y advertencias

- Proyecto en desarrollo: la fase 3 (entorno closed-loop y puente VLA) no se ha iniciado; el renderizador Vulkan solo tiene completa la ruta billboard, no la de tiles necesaria para tiempo real.
- Cobertura geografica limitada: solo escenas de Singapur (383 escenas de nuScenes; las 467 de boston-seaport quedan fuera de alcance).
- Condiciones adversas sin resolver: noche y lluvia no estan resueltas en la reconstruccion, lo que limita la validez de la evaluacion en esos escenarios.
- Licencia del repo principal no declarada; el dataset asociado es CC BY-NC-SA 4.0, lo que restringe el uso comercial de los datos y derivados.
- El repo principal no contiene pesos de un modelo neuronal; quien busque un modelo de lenguaje o vision debe acudir a otro recurso.
- Requiere nuScenes original (`NUSCENES_ROOT`) para rehacer reconstruccion y aumentacion; sin el, solo se puede ejecutar con los datos descargados de Hugging Face.
- Dependencia de un stack concreto (CUDA 12.1, PyTorch 2.4.1, gsplat 1.4.0, Vulkan) que puede complicar la reproducibilidad en otros entornos.
- Documentacion y model card en coreano, lo que puede dificultar su adopcion por parte de equipos no coreanoparlantes.
- Al ser un simulador, no genera texto ni responde a prompts: no debe evaluarse con criterios de un LLM (benchmarks como MMLU o HumanEval no aplican).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kimjunhan/vkgs-sim
- Dataset de mapas de Singapur: https://huggingface.co/datasets/kimjunhan/vkgs-sim-singapore
- Dataset de aumentacion y pesos de ArtiFixer: https://huggingface.co/datasets/kimjunhan/vkgs-sim-aug
- Plan del proyecto: docs/roadmap.md (dentro del repositorio)
- Documento de arquitectura: docs/architecture.md (dentro del repositorio)

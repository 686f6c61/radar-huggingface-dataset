# mpilligua/idsplat-benchmark-checkpoints

## Resumen

IDSplat benchmark checkpoints es una coleccion de puntos de control de entrenamiento del metodo IDSplat, una tecnica de reconstruccion de escenas basada en gaussian splatting orientada a conduccion autonoma. El repositorio lo publica el usuario mpilligua y contiene 45,8 GB de checkpoints completos (incluido el estado del optimizador) en el paso 30k de entrenamiento, distribuidos en tres carpetas que cubren hasta 14 escenas de conduccion de cinco conjuntos de datos distintos.

El material no es un modelo de lenguaje ni un modelo generativo de proposito general: son pesos de un sistema de reconstruccion neuronal de escenas 3D. Cada checkpoint permite reanudar o evaluar el entrenamiento de IDSplat sobre escenas concretas de Waymo, TruckScenes, nuScenes, KITTI y PandaSet, lo que lo hace util para reproducir resultados, comparar variantes de preprocesado (por ejemplo, el arreglo del parser LiDAR z-up) y estudiar el efecto del enmascarado de vehiculos en la funcion de perdida.

La relevancia es acotada pero clara para el nicho de investigacion en reconstruccion de escenas para conduccion: los checkpoints estan entrenados con una version modificada de IDSplat que incluye un parser de datos propio (`truckscenes_zup_dataparser`) no presente en el repositorio upstream, y las rutas de datos deben editarse manualmente para poder usarlos. No se incluyen imagenes ni ficheros LiDAR de los conjuntos de datos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gaussian splatting para reconstruccion de escenas (IDSplat); no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | other (se aplican las licencias de cada conjunto de datos de origen) |
| Formato de pesos | checkpoints de entrenamiento completos, incluido estado del optimizador (formato nativo de IDSplat) |
| Tamano del repositorio | 45,8 GB |
| Paso de entrenamiento | 30k |
| Escenas cubiertas | hasta 14 (11 en `full_scene_lidar_fixed`, 13 en `full_scene_old_lidar_parser`, 9 en `background_only`) |
| Conjuntos de datos | Waymo (`wy`), TruckScenes (`ts`), nuScenes (`nu`), KITTI (`ki`), PandaSet (`pa`) |

## Arquitectura y entrenamiento

IDSplat es un metodo de reconstruccion de escenas basado en gaussian splatting, una representacion explicita de la escena mediante primitivas gaussianas 3D optimizadas por descenso de gradiente a partir de imagenes y, en estas variantes, datos LiDAR. Los checkpoints publicados corresponden al paso 30k de entrenamiento e incluyen el estado del optimizador, lo que permite reanudar el entrenamiento o inspeccionar la dinamica de optimizacion. No se dispone de informacion sobre el numero de iteraciones totales previstas, el tamano del conjunto de entrenamiento ni la composicion exacta de las perdidas mas alla de lo indicado en la model card.

El repositorio organiza los pesos en tres variantes. `full_scene_lidar_fixed/` contiene escenas completas entrenadas con un arreglo del parser LiDAR z-up y es la version recomendada por el autor (11 escenas; faltan `b_wy1357`, `b_wy1738` y `b_wy6324`). `full_scene_old_lidar_parser/` conserva los entrenamientos previos al arreglo, solo como referencia (13 escenas; falta `b_wy1738`). `background_only/` entrena enmascarando vehiculos y sus sombras dinamicas fuera de la funcion de perdida (9 escenas; faltan `b_wy1331`, `b_tsf644`, `b_tsbd14`, `b_nu0286` y `b_pa123`). Los prefijos de escena identifican el conjunto de datos de origen. Las configuraciones emplean un parser de datos propio (`truckscenes_zup_dataparser` para las ejecuciones corregidas) que no forma parte de IDSplat upstream y cuyas rutas de datos deben editarse antes de su uso.

## Capacidades

- Reconstruccion de escenas 3D de conduccion autonoma mediante gaussian splatting a partir de imagenes y LiDAR.
- Checkpoints reanudables: incluyen estado del optimizador, lo que permite continuar el entrenamiento desde el paso 30k.
- Evaluacion comparativa de variantes de preprocesado: permite contrastar el efecto del arreglo del parser LiDAR z-up frente a la version antigua.
- Entrenamiento con vehiculos enmascarados: la variante `background_only` permite estudiar reconstruccion sin objetos dinamicos.
- Cobertura multi-conjunto: Waymo, TruckScenes, nuScenes, KITTI y PandaSet bajo una misma canalizacion de entrenamiento.
- No soporta generacion de texto, codigo, vision por lenguaje, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados de IDSplat: cargar los checkpoints de `full_scene_lidar_fixed` y evaluar la calidad de reconstruccion sobre las escenas de Waymo, TruckScenes, nuScenes, KITTI y PandaSet para replicar las cifras del autor.
- Reanudacion de entrenamiento: al incluir el estado del optimizador, los checkpoints permiten continuar el entrenamiento mas alla del paso 30k sin reiniciar desde cero, util para ajustar hiperparametros en fases tardias.
- Estudio del efecto del parser LiDAR: comparar `full_scene_lidar_fixed` con `full_scene_old_lidar_parser` sobre las escenas comunes para cuantificar el impacto del arreglo z-up en la reconstruccion.
- Analisis de reconstruccion sin objetos dinamicos: usar `background_only` para evaluar como afecta el enmascarado de vehiculos y sombras a la geometria de fondo en escenas urbanas.
- Transferencia entre conjuntos de datos: aprovechar los checkpoints de un conjunto (por ejemplo, nuScenes) como inicializacion para ajustar sobre otro (por ejemplo, KITTI), dado que comparten canalizacion de datos.
- Docencia e investigacion en reconstruccion neuronal: servir como material de partida en cursos o proyectos que estudien gaussian splatting aplicado a conduccion, sin necesidad de entrenar desde cero.
- Validacion de canalizaciones de datos: usar las configuraciones con `truckscenes_zup_dataparser` como referencia para verificar parsers propios de LiDAR en coordenadas z-up.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del numero de gaussianas por escena y de la resolucion de renderizado, no indicado en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento de gaussian splatting suele requerir GPU con memoria amplia, pero no se confirma ningun modelo concreto.
- Cabe en GPU de consumo: no disponible; el repositorio ocupa 45,8 GB en disco, pero el requisito de VRAM por checkpoint no se especifica.
- Opciones de despliegue: el codigo de referencia es el repositorio de IDSplat (https://github.com/zenseact/idsplat), con el parser personalizado `truckscenes_zup_dataparser` y rutas de datos editadas manualmente. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDSplat benchmark checkpoints (este repo) | Gaussian splatting para conduccion | no disponible | no aplica | other | Hugging Face, 45,8 GB |
| IDSplat upstream (zenseact/idsplat) | Gaussian splatting para conduccion | no disponible | no aplica | no disponible en la informacion | GitHub |
| 3D Gaussian Splatting original | Gaussian splatting para escenas generales | no disponible | no aplica | no disponible en la informacion | Repositorio publico |
| Modelos de lenguaje comparables | no aplica | no aplica | no aplica | no aplica | no aplica |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas; la comparacion anterior es solo cualitativa y de disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; cualquier uso en ese sentido es inadecuado.
- Licencia `other`: los pesos derivan de Waymo, TruckScenes, nuScenes, KITTI y PandaSet, por lo que se aplican las condiciones de cada conjunto de datos de origen, que pueden restringir el uso comercial.
- No se incluyen imagenes ni ficheros LiDAR: sin los conjuntos de datos originales y las rutas configuradas correctamente, los checkpoints no son utilizables.
- Dependencia de codigo no upstream: el parser `truckscenes_zup_dataparser` no forma parte de IDSplat, lo que complica la reproducibilidad fuera del entorno del autor.
- Cobertura incompleta: faltan escenas en las tres carpetas (por ejemplo, `b_wy1357`, `b_wy1738`, `b_wy6324` en la version recomendada), por lo que no se cubren las 14 escenas completas en ninguna variante.
- Sin datos de benchmarks ni de rendimiento: no es posible validar la calidad de reconstruccion a partir de la informacion publicada.
- Riesgo de sobreajuste a las escenas de entrenamiento: al ser checkpoints de un entrenamiento concreto, su generalizacion a escenas nuevas no esta documentada.
- Fecha de creacion futura (2026-12-11) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mpilligua/idsplat-benchmark-checkpoints
- Codigo de IDSplat: https://github.com/zenseact/idsplat

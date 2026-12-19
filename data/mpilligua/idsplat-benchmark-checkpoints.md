# mpilligua/idsplat-benchmark-checkpoints

## Resumen

`mpilligua/idsplat-benchmark-checkpoints` es un repositorio de checkpoints de entrenamiento para el metodo IDSplat (Gaussian Splatting aplicado a conduccion autonoma), desarrollado por el usuario mpilligua a partir del codigo de Zenseact. No es un modelo de lenguaje ni una red neuronal de proposito general: contiene pesos de modelos de reconstruccion de escenas 3D entrenados sobre 14 escenas de conduccion procedentes de cinco conjuntos de datos publicos (Waymo, TruckScenes, nuScenes, KITTI y PandaSet).

El repositorio ocupa 56,7 GB e incluye, por cada escena, el checkpoint completo de entrenamiento a 30.000 pasos, con estado del optimizador. Se organiza en tres carpetas: `full_scene_lidar_fixed/` (14 escenas, version recomendada), `full_scene_old_lidar_parser/` (13 escenas, solo referencia) y `background_only/` (14 escenas, con vehiculos y sombras dinamicas enmascarados en la funcion de perdida).

Su relevancia es acotada: sirve como referencia reproducible para evaluar IDSplat en reconstruccion de escenas de conduccion, pero no es un modelo desplegable como servicio de inferencia generica y requiere editar rutas de datos y un parser personalizado no incluido en el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gaussian Splatting (IDSplat) para reconstruccion de escenas 3D; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | other |
| Formato de pesos | checkpoints de entrenamiento completos (incluyen estado del optimizador); formato exacto no disponible |

## Arquitectura y entrenamiento

IDSplat es un metodo basado en Gaussian Splatting para reconstruir escenas de conduccion a partir de datos de camara y LiDAR. Los checkpoints se entrenaron durante 30.000 pasos por escena. Las configuraciones emplean un parser de datos personalizado, `truckscenes_zup_dataparser`, que no forma parte del IDSplat upstream y cuyas rutas de datos deben editarse antes de reutilizar los checkpoints.

Las escenas se identifican por prefijo de dataset: `wy` (Waymo), `ts` (TruckScenes), `nu` (nuScenes), `ki` (KITTI) y `pa` (PandaSet). La variante `full_scene_lidar_fixed/` incorpora una correccion en el parser LiDAR con eje z hacia arriba; la variante `full_scene_old_lidar_parser/` se conserva solo como referencia y le falta la escena `b_wy1738`. La variante `background_only/` enmascara vehiculos y sus sombras dinamicas en la perdida. No se proporcionan detalles sobre numero de iteraciones efectivas, composicion exacta del dataset ni tecnicas de regularizacion.

## Capacidades

- Reconstruccion de escenas 3D de conduccion mediante Gaussian Splatting a partir de camaras y LiDAR.
- Generacion de representaciones de escena completa (14 escenas) y de fondo estatico sin vehiculos ni sombras dinamicas.
- Evaluacion reproducible de IDSplat sobre cinco datasets de conduccion autonoma.
- Reentrenamiento o ajuste fino a partir de checkpoints con estado del optimizador.
- No soporta generacion de texto, codigo, vision por lenguaje, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Evaluacion comparativa de metodos de Gaussian Splatting en conduccion: los checkpoints a 30k pasos permiten reproducir resultados de IDSplat sobre 14 escenas y comparar variantes de parser LiDAR.
- Investigacion en reconstruccion de fondo estatico: la carpeta `background_only/` sirve para estudiar escenas sin contaminacion de vehiculos y sombras dinamicas.
- Desarrollo de pipelines de conduccion autonoma: las reconstrucciones pueden alimentar simuladores o modulos de percepcion para validar geometria de escena.
- Reentrenamiento con nuevos datos: al incluir estado del optimizador, los checkpoints permiten continuar el entrenamiento con configuraciones propias.
- Analisis de sensibilidad al parser LiDAR: comparar `full_scene_lidar_fixed/` frente a `full_scene_old_lidar_parser/` permite medir el impacto de la correccion del eje z.
- Reproducibilidad de benchmarks academicos: util para replicar experimentos sobre Waymo, TruckScenes, nuScenes, KITTI y PandaSet sin reentrenar desde cero.
- Estudio de generalizacion entre datasets: los prefijos de escena permiten analizar el comportamiento del metodo en dominios de conduccion distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del numero de gaussianas por escena y de la resolucion, no especificados.
- GPU recomendadas: no disponible; Gaussian Splatting suele beneficiarse de GPU con soporte CUDA, pero no se indican modelos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible; el repositorio contiene checkpoints de entrenamiento, no un servidor de inferencia. El codigo de referencia es IDSplat (https://github.com/zenseact/idsplat).
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio ocupa 56,7 GB, por lo que se requiere espacio en disco equivalente o superior para descargarlo y trabajar con el.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida, y el repositorio no es un modelo de lenguaje sino un conjunto de checkpoints de Gaussian Splatting para conduccion autonoma.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no sirve para generacion de texto, codigo, agentes ni tareas NLP.
- Requiere editar las rutas de datos en las configuraciones; no se incluyen imagenes ni ficheros LiDAR de los datasets.
- Depende de un parser personalizado (`truckscenes_zup_dataparser`) ausente en IDSplat upstream, lo que complica la reproduccion directa.
- Los checkpoints se entrenaron sobre Waymo, TruckScenes, nuScenes, KITTI y PandaSet, por lo que aplican las licencias de cada dataset; su uso comercial puede estar restringido.
- La licencia del repositorio es "other" y no se detallan sus terminos; conviene revisarla antes de cualquier uso en produccion.
- La carpeta `full_scene_old_lidar_parser/` esta incompleta (falta `b_wy1738`) y se conserva solo como referencia.
- Los checkpoints incluyen estado del optimizador, lo que incrementa el tamano (56,7 GB) y no son directamente pesos de inferencia ligeros.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no aplican a este tipo de modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mpilligua/idsplat-benchmark-checkpoints
- Codigo de IDSplat: https://github.com/zenseact/idsplat

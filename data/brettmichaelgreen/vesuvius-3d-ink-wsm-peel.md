# brettmichaelgreen/vesuvius-3d-ink-wsm-peel

## Resumen

`vesuvius-3d-ink-wsm-peel` es un conjunto de pesos personalizados publicados por el usuario `brettmichaelgreen` en Hugging Face para la deteccion volumetrica de tinta en tomos de papiro carbonizados del Vesuvius Challenge, con aplicacion directa al yacimiento de Herculano. No es un modelo de lenguaje: se trata de una pila de modelos de vision 3D (cabezales y lectores de "peel" basados en winding surface model y SDHN) que operan sobre volumenes de tomografia de rayos X para reconstruir la superficie del papiro y detectar tinta voxel a voxel.

La version v2.6, denominada `PHercParis4` `2.4→9 µm` Physics Curriculum + Voronoi Competing `±3` Splat, agrupa varios checkpoints en PyTorch (repo de 2.0 GB): `wsm_signed_fiber_head_v3.pt` (5,26 MiB, cabezal de normal firmado y continuidad de fibra 4D sobre el modelo congelado `scrollprize/winding_surface_model_v2`) y dos lectores de peel de 132 MiB cada uno (`argus_peel_v7_p4phys.pth` y `reader_v3_peel_v7_p4phys.pth`), ademas de un lector base sin modificar (`domenicor046/reader-v4`). El codigo de inferencia vive en el repositorio `vesuvius-3d-ink` y se invoca mediante `scripts/predict_volume.py`.

Es relevante porque aplica restricciones de "prize compliance" estrictas (campo de vision de un solo recorte de hasta 2,50 mm, sin mallas externas, sin segmentacion, sin uso del umbilicus y sin estadisticas globales del volumen), lo que permite evaluar el modelo bajo condiciones auditables. La model card reporta mejoras medibles en tareas ciegas de deteccion de tinta sobre volumenes no vistos (`PHerc1447`), con validaciones en 12 recortes sellados y 26 recortes de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pila de modelos de vision volumetrica 3D en PyTorch: cabezal WSM (normal firmado por voxel + continuidad de fibra 4D) sobre `scrollprize/winding_surface_model_v2` congelado, y lectores de superficie ("peel") SDHN |
| Parametros totales | No disponible (la model card informa de tamanos de fichero: 5,26 MiB y 132 MiB por checkpoint, no de conteo de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo volumetrico; restriccion de campo de vision de hasta 2,50 mm por recorte simple) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt` y `.pth`; no se documenta cuantizacion) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, `.pth`) |

## Arquitectura y entrenamiento

La pila v2.6 combina tres componentes. El primero es un cabezal auxiliar entrenado desde cero (`wsm_signed_fiber_head_v3.pt`, 5,26 MiB) que predice, por cada voxel, la normal firmada del recto y una senal de continuidad de fibra en 4D, montado sobre el modelo `scrollprize/winding_surface_model_v2` mantenido congelado. Los otros dos son lectores del tipo "peel" con arquitectura SDHN (`argus_peel_v7_p4phys.pth` y `reader_v3_peel_v7_p4phys.pth`, 132 MiB cada uno), derivados respectivamente de los modelos MIT `ruiconte/argus-v3` y `domenicor046/reader-v3`, con un peso de geometria (`geom`) de 0,30 y 0,20. Se incluye ademas el lector base sin modificar `domenicor046/reader-v4`, con `geom` 0,50 y `pu_floor` 0,25.

El entrenamiento de los lectores v2.6 introduce un curriculo fisico que degrada recortes conformes de tomos completos de `PHercParis4` no pertenecientes al conjunto GP mediante un modelo ajustado de PSF 3D, Fresnel y ruido de 2,4 a 9 micras, y reequilibra el conjunto hacia geometrias adquiridas a 116 keV. El cabezal WSM se entrena sobre un conjunto conforme de 15 rollos, incluida geometria de `PHerc0175A` a 116 keV. La model card indica 0 violaciones reservadas de top-1/3 GP en 8.757 recortes de entrenamiento auditados repartidos en 18 manifiestos. La mejora adicional de la version es un operador "Voronoi Competing ±3 Splat" con `voronoi_sigma = 0.60`, que recupera desplazamientos de arruga del papiro de ±2,5 a 3,0 voxeles sin fusionar vueltas de enrollado (verificado en secciones transversales con Z=128).

## Capacidades

- Deteccion de tinta 3D en volumenes tomograficos de papiros carbonizados, con salida alineada al volumen de entrada (formato OME-Zarr en el ejemplo de inferencia).
- Prediccion de la superficie del papiro mediante lectura "peel" sobre el modelo de superficie de enrollado.
- Prediccion de normal firmado del recto y continuidad de fibra en 4D como senales auxiliares de reconstruccion geometrica.
- Manejo de desplazamientos y arrugas del papiro de ±2,5 a 3,0 voxeles mediante el operador Voronoi Competing Splat.
- Inferencia bajo restricciones estrictas de campo de vision (hasta 2,50 mm por recorte simple), sin mallas externas, sin segmentacion y sin estadisticas globales del volumen.
- Procesado por rangos de profundidad Z (el ejemplo oficial usa `--z-start 12688 --z-end 19032`), lo que permite segmentar el volumen de trabajo.
- Compatibilidad hacia atras con checkpoints archivados de las versiones v1, v2.0, v2.1, v2.2, v2.3, v2.4 y v2.5.
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes, vision natural ni audio: es un modelo especifico de reconstruccion volumetrica.

## Casos de uso

- Deteccion de tinta sobre volumenes OME-Zarr del Vesuvius Challenge: se ejecuta `predict_volume.py` sobre un `.zarr` de entrada (por ejemplo `PHerc0211.zarr`) y se obtiene un `.zarr` de salida con la probabilidad de tinta por voxel, util porque el pipeline ya asume el formato y las restricciones del concurso.
- Reconstruccion de superficies de papiro en zonas con arrugas: el operador Voronoi Competing `±3` Splat recupera desplazamientos de ±2,5 a 3,0 voxeles sin fusionar vueltas, adecuado para regiones de enrollado deformadas.
- Evaluacion ciega de modelos antes de invertir en anotacion humana: el regimen de 12 recortes sellados `PHerc1447` permite medir ROC y PR en zero-shot sin filtrar informacion del conjunto de prueba.
- Control de falsos positivos en zonas en blanco: los datos de estres `PHerc0800_blank` (porcentaje de voxeles por encima de 0,35 rebajado un 29 % frente a v2.5) son utiles para calibrar umbrales en regiones sin tinta.
- Segmentacion de rango Z para procesar grandes volumenes por tramos: la inferencia por `--z-start`/`--z-end` permite manejar tomos de gran tamano en equipos con memoria de GPU limitada.
- Investigacion reproducible sobre lectura sin mallas: al no requerir mallas externas ni segmentacion previa, sirve como linea base para comparar metodos que si las usan sin introducir variables confusoras.
- Deteccion sobre geometrias adquiridas a 116 keV: el reequilibrio del curriculo hacia esta energia facilita aplicar los lectores a volumenes de tomos medidos en esa banda.

## Benchmarks y rendimiento

La model card reporta resultados internos, no benchmarks estandar de la literatura. Las cifras se expresan como ROC y PR agregados y como porcentaje de falsos positivos por encima de umbral.

| Evaluacion | v2.5 (referencia) | v2.6 |
|---|---|---|
| Lockbox ciego `PHerc1447`, 12 recortes, ROC ALL12 | 0,6890 | 0,7208 (+3,18 %) |
| Lockbox ciego `PHerc1447`, 12 recortes, PR ALL12 | 0,5239 | 0,5497 (+2,58 %) |
| Lockbox ciego `PHerc1447`, victorias por recorte | — | 10/12 en ROC y 10/12 en PR |
| Suite DEV de 26 recortes, `ALN8` zero-shot `PHerc1447` ROC / PR | 0,7394 / 0,6196 | 0,7654 / 0,6402 (+2,60 % / +2,06 %) |
| Suite DEV de 26 recortes, `NG8` nativo 9 µm ROC / PR | 0,8346 / 0,8104 | 0,8660 / 0,8356 (+3,14 % / +2,52 %) |
| Estres de FP en 4 recortes `PHerc0800_blank`, % voxeles > 0,35 | 0,309 % | 0,218 % (-29 %) |
| Estres de FP en 4 recortes `PHerc0800_blank`, pico maximo | 0,840 | 0,754 |
| Estres de FP heredado en 4 recortes | 1,114 % | 1,019 % (-9 %) |
| Gate heredado de 7 segmentos con GT humano, ROC / PR | — | 0,8659 / 0,8923 (+2,86 % / +1,83 % frente a v2.5) |
| `PHerc0800_blank` en el gate de 7 segmentos | — | max 0,257; 0,000 % > 0,35 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la deteccion de tinta volumetrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Los checkpoints ocupan 132 MiB en disco cada uno, por lo que el peso en memoria de los parametros es pequeno frente al consumo de las activaciones sobre volumenes 3D, que depende del rango Z y del campo de vision.
- GPU recomendadas: no disponible. El ejemplo de inferencia fija `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, lo que indica ejecucion en GPU NVIDIA con PyTorch CUDA y gestion de memoria fragmentada.
- Cabe en GPU de consumo: no disponible. La model card no indica tamaños de GPU probados ni memoria minima.
- Opciones de despliegue: inferencia con PyTorch mediante el repositorio `vesuvius-3d-ink` (`uv sync --extra ml` y `scripts/predict_volume.py`), con entrada y salida en OME-Zarr. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card no publica tiempos por volumen ni voxeles por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Estado | Notas |
|---|---|---|---|---|
| `vesuvius-3d-ink-wsm-peel` (v2.6) | Pila WSM + lectores SDHN peel | MIT | Pesos publicados (2,0 GB, descargas 0, likes 0) | Curriculo fisico 2,4→9 µm y Voronoi Competing `±3` Splat |
| `ruiconte/argus-v3` | Lector argus base | MIT | Upstream citado | Base de `argus_peel_v7_p4phys.pth`; sin curriculo fisico v2.6 |
| `domenicor046/reader-v3` | Lector reader base | MIT | Upstream citado | Base de `reader_v3_peel_v7_p4phys.pth` |
| `domenicor046/reader-v4` | Lector PU base (`geom` 0,50, `pu_floor` 0,25) | MIT | Limpiado en diciembre de 2026 (`pmh47`) | Usado sin modificar como ancla dentro de la pila v2.6 |
| `scrollprize/winding_surface_model_v2` | Modelo de superficie de enrollado | No disponible en la informacion | Mantenido congelado | Se usa como base del cabezal WSM |

No se dispone de cifras publicadas de los modelos comparables para contrastar directamente ROC y PR; los datos de la tabla anterior no comparan resultados, solo procedencia y licencia.

## Limitaciones y advertencias

- Ambito restringido: el modelo solo detecta tinta en volumenes de tomografia de papiros; no sirve para tareas generales de vision ni de lenguaje.
- Restricciones de diseno exigidas por el concurso: campo de vision de hasta 2,50 mm por recorte simple, sin mallas externas, sin segmentacion, sin uso del umbilicus y sin estadisticas globales del volumen; cualquier uso que relaje estas condiciones se sale del regimen validado.
- Rendimiento medido solo sobre un conjunto muy reducido de recortes y rollos concretos (`PHerc1447`, `PHerc0800`, `PHercParis4`, `PHerc0175A`, `PHerc0211`); la generalizacion a otros rollos o a otras energias de adquisicion no esta cuantificada.
- Riesgo de falsos positivos documentado en superficies en blanco: la version v2.6 aun reporta un 0,218 % de voxeles por encima de 0,35 en 4 recortes `PHerc0800_blank`, de modo que la deteccion debe umbralizarse y auditarse visualmente.
- Los resultados reportados son internos y no han sido verificados de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.
- El regimen de reequilibrio hacia 116 keV puede degradar el rendimiento en volumenes adquiridos a otras energias, no evaluadas en la documentacion.
- Sin informacion sobre sesgos, idiomas ni datos personales, porque el modelo no procesa texto ni imagenes naturales.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero debe respetarse la licencia MIT de los modelos upstream (`ruiconte/argus-v3`, `domenicor046/reader-v3`, `domenicor046/reader-v4`) y las condiciones del Vesuvius Challenge para la competicion.
- Dependencia de la cadena de herramientas del repositorio `vesuvius-3d-ink` y de la gestion de memoria CUDA con `expandable_segments`; sin datos de memoria minima, el despliegue en produccion requiere probar primero los rangos Z.

## Enlaces

- Hugging Face: https://huggingface.co/brettmichaelgreen/vesuvius-3d-ink-wsm-peel
- Repositorio de codigo: https://github.com/greenbrettmichael/vesuvius-3d-ink
- Modelo base WSM: `scrollprize/winding_surface_model_v2`
- Lector upstream: `ruiconte/argus-v3`
- Lector upstream: `domenicor046/reader-v3`
- Lector upstream: `domenicor046/reader-v4`
- Figuras citadas en la model card (relativas al repo): `figures/v2p6_lockbox_voronoi_benchmark.png`, `figures/v2p6_voronoi_cross_section.png`

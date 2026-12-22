# ducido/aloha_left_s1_s2

## Resumen

`ducido/aloha_left_s1_s2` no es un modelo de lenguaje, sino un paquete de datos de calibracion y dinamica (capas S1 y S2) para el brazo seguidor izquierdo de Mobile ALOHA, el sistema de manipulacion robotica de bajo coste desarrollado originalmente en Stanford. Lo publica el usuario `ducido` como capa de robot para el proyecto `real2sim2real`, una pipeline que transfiere politicas de manipulacion entre simulacion y mundo real (real-to-sim-to-real).

El repositorio contiene ficheros URDF, mallas de colision, calibracion de camaras (intrinsecos y extrinsicos), tablas de mapeo de columnas de dataset a articulaciones, y parametros de accionamiento por articulacion (kp, kd, armature, friccion, esfuerzo) ajustados por identificacion de sistemas sobre demostraciones reales. Su relevancia es acotada pero practica: permite reconstruir fielmente la cinematica y la dinamica del brazo en simulacion para hacer replay de demostraciones y entrenar politicas con menos brecha sim-a-real.

El modelo card documenta con detalle el origen de cada valor (medido a mano, ajustado por herramientas S1/S2 o heredado de `tt1225/aloha_left_urdf`), incluye limites conocidos y deja explicitos los parametros no medidos. El repositorio pesa 0.0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de datos de robot: URDF, YAML, JSON); brazo manipulador Mobile ALOHA izquierdo (follower) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (ficheros URDF, mallas, YAML y JSON) |

## Arquitectura y entrenamiento

El paquete no tiene arquitectura de red neuronal. Se compone de: `model.urdf` y `meshes/` con cinematica, cascos de colision y frames de camara superior y de muneca; `camera_intrinsics.yaml` con intrinsecos de color y profundidad y la transformacion depth-to-colour; `cameras_calib.json` con las matrices K, distorsion y poses de las camaras `agentview` (superior) y `wrist`; `robot.yaml` con el mapeo de columnas del dataset a articulaciones URDF, unidades y `gripper_table`; `robot.json` con el accionamiento por articulacion (kp, kd, armature, friccion, esfuerzo) y rangos de domain randomisation; y `controller.json` con la frecuencia de control y el espacio de acciones.

El ajuste de parametros se hizo con identificacion de sistemas sobre demostraciones previas de cube-bowl y un refit del accionamiento del dedo sobre `ducido/place_green_cube_into_bowl@6d1ea4b`. La correccion de la camara superior se obtuvo por traslacion rigida del centro optico de [-4.04, -8.87, 0.21] mm, que reduce el error de silueta del brazo de 7.4-9.5 mm a 4.8 mm (mediana, en la mano); un refit sobre las demos nuevas dio 4.9 mm, por lo que se mantuvo la correccion antigua. La camara de muneca usa la pose hand-eye del URDF sin corregir, con un desplazamiento de silueta de 2.07 mm de mediana (p90 6.6 mm). El `gripper_table` entre anclas se ajusto sobre 35 frames descargados de las demos nuevas (rms 1.77 mm), con la formula de separacion de dedos en las puntas = 2 x (slide - 7.85 mm).

## Capacidades

- Representacion cinematica completa del brazo seguidor izquierdo de Mobile ALOHA mediante URDF, con origenes de articulacion identicos a `meta/follower_left.urdf` de los datasets de 2026-12.
- Calibracion de camaras de color y profundidad, con intrinsecos, distorsion y extrinsicos para las vistas superior y de muneca.
- Mapeo configurable de columnas de dataset a articulaciones URDF, con unidades y tabla de conversion de motor (rad) a deslizamiento del dedo (m).
- Parametros dinamicos por articulacion (kp, kd, armature, friccion, esfuerzo) y rangos de domain randomisation listos para simulacion.
- Tabla de agarre calibrada con dos anclas medidas en el robot real: 0.6197 rad (dedos juntos) y 1.6214 rad (totalmente abierto, unos 67 mm +-2 mm entre dedos).
- Definicion de frecuencia de control y espacio de acciones via `controller.json`.
- Integracion directa con la pipeline `real2sim2real` (rama `unified`) como capa de robot (`robot_name: aloha_left`).

## Casos de uso

- Replay de demostraciones en simulacion: cargar la capa como `robot_layer` en `real2sim2real` para reproducir trayectorias reales de `place_green_cube_into_bowl` con lag-0; con esta capa, 5 de las 9 demos se reproducen con agarre limpio (tasa 0.9-1.0 en 10 repeticiones).
- Identificacion de sistemas y ajuste de controladores: usar `robot.json`, `sysid.json` y `robot_demo_fit.json` como punto de partida para refinar kp/kd o validar controladores PD antes de desplegarlos en el brazo fisico.
- Entrenamiento de politicas con domain randomisation: los rangos DR de `robot.json` permiten generar variaciones de friccion, masa y accionamiento para robustecer politicas de manipulacion antes del transfer sim-a-real.
- Calibracion de vision para manipulacion: emplear `cameras_calib.json` y `camera_intrinsics.yaml` para proyectar puntos 3D a imagen en tareas de agarre, con error de silueta de ~4.8 mm en la camara superior.
- Conversion de lecturas de motor a apertura real del gripper: usar `gripper_table` para traducir radianes de motor a separacion de dedos en milimetros, con precision sub-milimetrica en el rango de agarre de un cubo de 30 mm (diferencia <0.3 mm frente a la tabla anterior).
- Reconstruccion de escena con dos camaras: combinar las poses de `agentview` y `wrist` para estimar la altura de la mesa por interseccion de rayos (en las demos del 2026-12-22 se obtuvo -29.7 mm, con rayos que se cruzan en 3 de 9 demos).
- Base para extensiones a otros brazos o tareas: el formato de capa (URDF + YAML + JSON con procedencia documentada) sirve como plantilla para publicar capas de robot de otros datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son metricas de ajuste y validacion del propio paquete:

| Metrica | Valor |
|---|---|
| Error de silueta, camara superior (antes de correccion) | 7.4-9.5 mm (mediana, en la mano) |
| Error de silueta, camara superior (tras correccion) | 4.8 mm en demos previas; 4.7 mm en demos 2026-12-22 |
| Error de silueta, camara de muneca (URDF sin corregir) | 2.07 mm mediana (p90 6.6 mm) |
| Ajuste de `gripper_table` (n=35 frames) | rms 1.77 mm |
| Ajuste de kp del dedo (tracking en movimiento libre) | 1794 N/m por dedo, rms 0.50 mm en held-out |
| Replay lag-0 de `place_green_cube_into_bowl` | 5/9 demos con agarre limpio (tasa 0.9-1.0 en 10 repeticiones) |

## Requisitos de hardware

- No aplica inferencia de red neuronal; el paquete es de datos y se consume desde Python (herramientas S1/S2 de `real2sim2real`).
- Requiere un entorno de simulacion fisica compatible con URDF (por ejemplo, MuJoCo o Isaac) para cargar `model.urdf` y las mallas de colision.
- El coste computacional depende del simulador y del numero de entornos paralelos; no se proporcionan cifras de latencia ni throughput.
- No requiere GPU para inspeccionar o editar los ficheros; para entrenamiento de politicas en simulacion se recomienda GPU, aunque no se especifica modelo.
- Opciones de despliegue: carga directa como `robot_layer` en `real2sim2real` (rama `unified`), o importacion manual de URDF/YAML/JSON en cualquier pipeline de robotica que los soporte.

## Comparativa con modelos similares

| Paquete | Contenido | Relacion con este repo | Licencia |
|---|---|---|---|
| `tt1225/aloha_left_urdf` (rev. `bc33da82`) | URDF, mallas, intrinsecos de camara | Base heredada; este repo lo extiende con calibracion, mapeo de columnas y dinamica | No disponible |
| `ducido/aloha_left_s1_s2` | URDF + camaras + `robot.yaml`/`robot.json` + `controller.json` | Paquete completo de capa S1/S2 para `real2sim2real` | No disponible |
| `ducido/place_green_cube_into_bowl@6d1ea4b` | Dataset de demostraciones | Fuente del refit del accionamiento del dedo | No disponible |

No se dispone de otros paquetes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El replay lag-0 falla en 4 de las 9 demos de `place_green_cube_into_bowl` (demos 2, 3, 4 y 5), aquellas en las que la mano real gira o empuja el cubo antes o durante el cierre. No hay sim pack publicado para ese dataset.
- El ajuste de la camara de muneca sigue colocando los contornos de los dedos del URDF a unos 5 mm de separacion en la lectura de cerrado (5 frames descargados); posiblemente los dedos reales son mas gruesos por dentro que la malla URDF. Sin resolver.
- El limite de fuerza del dedo (12 N) es un valor puesto a mano, nunca medido.
- El plano de la mesa no forma parte de esta capa: la ruta de color estima la altura por rayos de dos camaras (solo convergen en 3 de 9 demos) y la ruta de profundidad necesita un campo `"table"` en `cameras_calib.json` que no se proporciona.
- La masa del cubo y la friccion de las almohadillas son priors con rangos de randomisation en los ficheros de tarea, no en esta capa.
- Algunos JSON conservan rutas del PC del robot y de la maquina de build en las notas de procedencia (marcadas como `<workspace>` cuando se han limpiado).
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- No hay informacion sobre idiomas, pipeline ni descargas; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ducido/aloha_left_s1_s2
- Repositorio base heredado: https://huggingface.co/tt1225/aloha_left_urdf
- Proyecto `real2sim2real` (rama `unified`): https://github.com/ducido/real2sim2real
- Documentacion de entradas (`docs/INPUTS.md`): https://github.com/ducido/real2sim2real/blob/unified/docs/INPUTS.md
- Dataset de referencia para el refit del gripper: https://huggingface.co/datasets/ducido/place_green_cube_into_bowl (revision `6d1ea4b`)

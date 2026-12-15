# ducido/so101-twin-isaac

## Resumen

`ducido/so101-twin-isaac` no es un modelo de lenguaje, sino un gemelo digital (digital twin) en formato USD para Isaac Sim de un brazo robotico SO-101, empaquetado como un unico fichero autocontenido `so101_twin.usdz`. El repositorio contiene la escena fisica (robot, cubo, mesa, luces y dos camaras calibradas) junto con scripts para renderizar exactamente lo que ve un "student" (politica de aprendizaje por refuerzo) en el entorno de evaluacion, con la ruta de imagen completa: ganancia de color, composicion con fondo splat, recorte de huella y downsample a 128 x 128.

La tarea asociada es "lift the red cube and then place it back". El twin usa fisica nominal sin domain randomisation, con restitution del cubo de 0.2 y fisica a 120 Hz (la politica corre a 30 Hz, 4 pasos de fisica por paso de politica). El repo pesa 9.7 GB, no declara licencia ni idiomas, y no tiene descargas ni likes.

Es relevante para investigadores en robotica y sim2real que necesitan reproducir fielmente el entorno de evaluacion de una politica entrenada, verificando que la observacion sintetica coincide con la real antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (gemelo digital en USD para Isaac Sim; no es un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | USDZ (escena USD empaquetada), USD (`splat/splat_v4.usdc`), PNG, JSON, NPY, MP4, JPG |

## Arquitectura y entrenamiento

El artefacto principal es `so101_twin.usdz`, un USD aplanado y autocontenido del twin `build_student3`. La escena incluye una articulacion SO-101 de 6 joints en la pose `DEMO_START` `[-10.3, -102.8, 99.2, 59.7, 13.9, 6.0]` (grados reales / %), con drives PhysX (kp, kd, fuerza maxima, armature, friccion) documentados en `export_info.json`. El cubo tiene masa 0.0295 kg, friccion 0.8/0.8 con combine average, restitution 0.2 con combine max, y arranca en la pose P1 (`x 0.322, y 0.0596 m, yaw 15°` en el frame de la base del robot).

La fisica corre a 120 Hz con bounce threshold de 0.2 m/s. Hay dos camaras calibradas con K y pose: `cam_agentview` (vista superior) y `cam_robot0_eye_in_hand` (muneca). La iluminacion es una dome light (166) y una distant light (160, direccion 270°/60°, angulo 50°) tomadas de `shade.json`.

La ruta de imagen de `student_view.py` parte de un render del twin a 256 x 256, aplica la ganancia de color por canal de la camara real truncada a uint8, sustituye el fondo por un fondo splat precomputado solo en la camara superior (segun segmentacion de instancias, salvo que el splat este mas cerca de 1 cm), recorta la huella de la camara real (pixeles fuera de la imagen real a negro) y hace downsample por area a 128 x 128, que es la entrada de la politica. El fondo splat se precalculo una vez con gsplat para la pose fija de la camara superior y sin domain randomisation; no requiere gsplat ni NuRec en tiempo de ejecucion.

Verificacion headless contra el twin de evaluacion (mismas pose inicial y P1, comparando imagenes de 128 px con el tick 0): diferencia media absoluta de 0.29 niveles de gris (p95 = 0) en la camara superior y 4.0 (p95 = 14) en la de muneca, atribuida a ruido de muestreo RTX.

## Capacidades

- Renderizado fisico de una escena robotica en Isaac Sim con fisica PhysX a 120 Hz.
- Reproduccion de la ruta de observacion de un "student": ganancia de color, composicion con fondo splat, recorte de huella y downsample a 128 x 128.
- Renderizado de dos camaras calibradas (superior y de muneca) con K y pose conocidos.
- Composicion de fondo splat precomputado con segmentacion de instancias (robot y cubo conservan su color del twin salvo que el splat este mas cerca de 1 cm).
- Verificacion de integridad de la escena: apertura standalone con `Usd.Stage.Open` sin rutas de assets sin resolver, 60 pasos PhysX tras Play, drift del cubo de 1e-9 m y deriva de pose del brazo dentro de 7.2 mm en 0.5 s.
- Ejecucion en modo headless (`./python.sh student_view.py`) y en la GUI de Isaac Sim (Script Editor).
- No es un modelo de lenguaje: no hay generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion reproducible de politicas sim2real: usar `so101_twin.usdz` como entorno de evaluacion nominal para medir el rendimiento de una politica entrenada sin domain randomisation, comparando directamente con las metricas de la politica real.
- Verificacion de paridad observacion real vs. sintetica: ejecutar `student_view.py` y comparar las imagenes de 128 x 128 con las entradas registradas de una ejecucion real (como `real_vs_twin_P2_t0.jpg`) para detectar desajustes de calibracion o iluminacion antes de desplegar.
- Depuracion de politicas de manipulacion: cargar la escena en la GUI de Isaac Sim, posar el brazo o pulsar Play y renderizar lo que veria el student en cada tick, para inspeccionar por que falla un episodio de "lift the red cube and then place it back".
- Generacion de datos sinteticos de observacion: producir pares de imagen 256 x 256 y 128 x 128 con la ruta de imagen exacta del student para aumentar datasets de entrenamiento o validacion.
- Pruebas de fisica y control: validar drives PhysX, friccion y restitution del cubo frente a mediciones reales, usando los parametros documentados en `export_info.json`.
- Integracion en pipelines de CI de robotica: ejecutar la comprobacion headless (`Usd.Stage.Open`, 60 pasos PhysX, drift del cubo y deriva del brazo) como test de regresion de la escena tras cambios en el export.
- Referencia para reconstruccion de escenas: reutilizar `cameras.json`, `footprint_*.png` y `top_splat_{rgb.png, depth.npy, valid.png}` como plantilla para construir twins de otros robots o tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las comprobaciones de fidelidad del twin frente al entorno de evaluacion:

| Comprobacion | Resultado |
|---|---|
| Apertura standalone (`Usd.Stage.Open`) | 0 rutas de assets sin resolver |
| Pasos PhysX tras Play | 60 |
| Drift del cubo en reposo | 1e-9 m |
| Deriva maxima de link del brazo (0.5 s) | 7.2 mm |
| Diferencia media absoluta camara superior (128 px) | 0.29 niveles de gris (p95 = 0) |
| Diferencia media absoluta camara de muneca (128 px) | 4.0 niveles de gris (p95 = 14) |

## Requisitos de hardware

- Isaac Sim 6.2.0 (verificado en modo headless el 2026-11-23). No se especifican requisitos minimos de GPU en la informacion disponible.
- El renderizado con RTX no se comprobo en los hosts del autor porque no tenian RT cores; solo se verifico la fisica.
- El fondo splat opcional (`splat/splat_v4.usdc`) requiere GPU RTX para renderizarse.
- El fondo splat precomputado de la camara superior no requiere gsplat ni NuRec en tiempo de ejecucion.
- Opciones de despliegue: Isaac Sim standalone (`./python.sh student_view.py --usd so101_twin.usdz --out out_dir`) y GUI de Isaac Sim mediante Script Editor.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros gemelos digitales ni escenas USD comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una politica entrenada: es una escena de simulacion y utilidades de renderizado. No tiene licencia declarada, por lo que el uso comercial queda sin definir.
- El fondo splat precomputado solo es valido para la camara superior fija y sin domain randomisation. Con una camara superior movida o con el splat v4.1 limpio habria que re-renderizarlo (`student_view_assets.py` en el repo de codigo).
- El renderizado NuRec de `splat/splat_v4.usdc` en Isaac Sim es un renderer distinto (sin affine de color ni refinamiento de pose) y solo es un sustituto aproximado; no se usa en esta ruta.
- El domain randomisation de entrenamiento no se aplica: jitter de ganancia de color, pose de camara, ganancia/blur del splat, distractores y luces.
- La ruta GUI puede diferir del entrenamiento: `student_view.py` aplica los ajustes `rtx.*` de Isaac Lab 3.0 (luz ambiente 1.0 e indirecta difusa); sin ellos la imagen de muneca es aproximadamente 1.6 veces mas oscura. Los ajustes que una sesion GUI sobrescriba despues del script no se reaplican.
- El renderizado no se verifico en los hosts del autor (sin RT cores); la verificacion cubre solo fisica y apertura de escena.
- La diferencia en la camara de muneca (4.0 niveles de gris de media, p95 = 14) se atribuye a ruido de muestreo RTX.
- El twin usa fisica nominal sin domain randomisation, por lo que no representa variabilidad de condiciones reales.

## Enlaces

- Hugging Face: https://huggingface.co/ducido/so101-twin-isaac

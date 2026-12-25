# ducido/aloha_left_s1_s2

## Resumen

`ducido/aloha_left_s1_s2` no es un modelo de lenguaje, sino una capa de datos y parametros fisicos del brazo follower izquierdo de Mobile ALOHA: reune la calibracion (S1) y la dinamica (S2) necesarias para alimentar la capa de robot del proyecto `ducido/real2sim2real` (rama `unified`). El repositorio empaqueta URDF, mallas, intrinsicos de camara, matrices de calibracion camara-manipulador y ficheros JSON con ganancias de control, rangos de domain randomization y tablas de agarre, todo en formatos que la libreria lee directamente.

El paquete amplia el repositorio previo `tt1225/aloha_left_urdf` (revision `bc33da82`) con las partes que aquel no contenia: la correccion de la pose de la camara cenital, el refinamiento de la dinamica del dedo y la tabla completa de conversion entre radianes del motor de pinza y milimetros de apertura. Se trata, por tanto, de un artefacto orientado a gemelos digitales (real2sim2real) de manipulacion robotica, no de un modelo neuronal, y su utilidad es permitir que un simulador reproduzca el comportamiento de la pinza y del brazo reales con un error de unos pocos milimetros.

El repositorio fue creado el 22 de diciembre de 2026 y actualizado el 25 de diciembre de 2026; ocupa 0.0 GB en disco, no tiene descargas ni likes y no declara pipeline, licencia ni idiomas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no es un modelo neuronal; es una capa de robot (URDF + calibracion + dinamica) para real2sim2real |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no aplica; contiene `model.urdf`, `model_color.urdf`, `meshes/`, `camera_intrinsics.yaml`, `cameras_calib.json`, `robot.yaml`, `robot.json`, `sysid.json`, `robot_demo_fit.json`, `hold.json`, `sysid_gripper_refit.json` y `controller.json` |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni proceso de entrenamiento. La capa se compone de: un URDF con la cinematica y los cascos de colision del brazo y las camaras cenital y de muneca (con origenes articulares identicos a `meta/follower_left.urdf` de los datasets de diciembre de 2026); mallas del modelo; intrinsicos de color y profundidad; y tres ficheros JSON con la identificacion del sistema. La identificacion del brazo (`sysid.json`, `robot_demo_fit.json`, `hold.json`) se ajusto sobre demos previas de cubo-bol del usuario, y el refinamiento de la dinamica del dedo (`sysid_gripper_refit.json`) sobre `ducido/place_green_cube_into_bowl@6d1ea4b`. El fichero `controller.json` define frecuencia de control y espacio de acciones segun la tarea ALOHA del repositorio.

Los datos medidos manualmente sobre el robot son dos anclas de la pinza follower: minimo 0.6197 rad (dedos en contacto) y maximo 1.6214 rad (totalmente abierta), con unos 67 mm (+-2 mm) entre dedos en apertura maxima. A partir de ellas, la tabla `gripper_table` se ajusto con imagenes de muneca en 35 frames descargados (rms 1.77 mm); la apertura en las puntas se calcula como 2 x (desplazamiento - 7.85 mm). La correccion de la camara cenital es una traslacion rigida de su centro de [-4.04, -8.87, 0.21] mm, ajustada sobre las demos de cubo-bol y aplicada el 18 de diciembre de 2026: reduce el error de silueta proyectada de 7.4-9.5 mm (mediana, en la mano) a 4.8 mm en las demos previas y 4.7 mm en las del 22 de diciembre; un reajuste sobre las demos nuevas daba 4.9 mm, por lo que se mantuvo el anterior. La camara de muneca usa la pose mano-ojo del URDF sin corregir, con desplazamiento de silueta de 2.07 mm de mediana (p90 6.6 mm). La rigidez del dedo es de 1794 N/m por dedo, con rms en validacion de 0.50 mm.

Quedan valores no medidos: el limite de fuerza del dedo (12 N) es un ajuste manual, el plano de la mesa no forma parte de la capa (la ruta de profundidad requiere un campo `"table"` en `cameras_calib.json` que no se proporciona) y la masa del cubo y la friccion de los dedos son priors con rangos de aleatorizacion definidos en los ficheros de tarea.

## Capacidades

- Reconstruccion de la cinematica del brazo follower izquierdo de Mobile ALOHA en un simulador fisico a partir de URDF y mallas.
- Proyeccion de puntos 3D a imagen desde las camaras cenital y de muneca con calibracion corregida.
- Conversion entre radianes del motor de pinza y apertura en milimetros de los dedos.
- Parametros de control por articulacion (kp, kd, armature, friccion, esfuerzo) y rangos de domain randomization para entrenamiento por refuerzo en simulacion.
- Reproduccion lag-0 de episodios reales en simulacion: con esta capa, la repeticion de `ducido/place_green_cube_into_bowl` logra agarre limpio en las 5 demos adecuadas (tasa 0.9-1.0 en 10 repeticiones) y falla en las 4 en las que la mano real gira o empuja el cubo antes o durante el cierre.
- Variante con colores realistas (`model_color.urdf`) para inspeccion visual, con las mismas articulaciones, masas y mallas que `model.urdf`.

## Casos de uso

- Gemelo digital de manipulacion: cargar `model.urdf` junto con `robot.json` en un simulador para entrenar politicas de RL que se transfieran al brazo real, aprovechando que la dinamica del dedo ya esta ajustada a datos reales.
- Evaluacion real2sim2real: repetir en simulacion datasets propios (como `place_green_cube_into_bowl`) para medir la brecha sim-real antes de entrenar o desplegar politicas.
- Reconstruccion 3D a partir de imagenes: usar `cameras_calib.json` y los intrinsicos para proyectar detecciones 2D al espacio del brazo, imprescindible para localizacion de objetos en tareas de pick-and-place.
- Control de pinza en produccion: transformar consignas en milimetros a radianes de motor con `gripper_table` y su modelo de apertura, util para mantener la apertura calibrada entre sesiones.
- Validacion experimental de calibracion: utilizar `sysid.json` y `sysid_gripper_refit.json` como referencia para diagnosticar desviaciones cuando el robot real se recalibra tras un cambio de dedos o de camara.
- Generacion de escenarios de domain randomization: leer los rangos DR de `robot.json` para aleatorizar masa, friccion y rigidez en el simulador y aumentar la robustez de los modelos entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como metricas de error del propio artefacto, la model card reporta:

| Metrica | Valor |
|---|---|
| Error de silueta camara cenital (mediana, en la mano) | 4.8 mm (demos previas); 4.7 mm (demos 2026-12-22); 7.4-9.5 mm sin correccion |
| Error de silueta camara de muneca (URDF sin corregir) | 2.07 mm mediana; p90 6.6 mm |
| Ajuste de `gripper_table` (35 frames descargados) | rms 1.77 mm |
| Rigidez de dedo con rms en validacion | 0.50 mm |
| Tasa de exito de repeticion lag-0 en simulacion | 0.9-1.0 (10 repeticiones) en las 5 demos de agarre limpio; falla en 4 |

## Requisitos de hardware

- No requiere GPU para cargar la capa: al ser un conjunto de URDF, mallas y JSON, el coste de computo lo determina el simulador que la consuma.
- El simulador fisico puede ejecutarse en CPU; para simulacion masiva de politicas de RL se recomienda GPU (por ejemplo, RTX 4090 para un numero reducido de entornos y A100/H100 para lotes grandes).
- No hay datos de latencia ni de throughput publicados en la información disponible.
- Opciones de despliegue: el propio repositorio `real2sim2real` (rama `unified`), que lee la carpeta como `robot_layer` con `robot_name: aloha_left`. No hay garantia de compatibilidad declarada con otros pipelines.

## Comparativa con modelos similares

| Repositorio | Tipo | Lo que aporta | Diferencias |
|---|---|---|---|
| `tt1225/aloha_left_urdf` (rev. `bc33da82`) | URDF base | Cinematica, mallas e intrinsicos | No incluye calibracion de camaras corregida, tabla de pinza completa ni refinamiento de dedo |
| `ducido/aloha_left_s1_s2` | Capa S1/S2 | Extiende el anterior con calibracion y dinamica | Es el objeto de esta ficha |
| Otros paquetes de ALOHA | Varios | no disponible | no disponible |

## Limitaciones y advertencias

- No hay licencia declarada en la ficha de Hugging Face; antes de usar el artefacto en produccion o en proyectos comerciales es necesario contactar con el autor para obtener condiciones.
- Los datos provienen de una unica instalacion fisica (el brazo del usuario) y de un conjunto limitado de demos (cubo-bol y un dataset posterior), por lo que la calibracion no es necesariamente transferible a otro brazo.
- El agarre falla en las demos en las que la mano real gira o empuja el cubo antes o durante el cierre; no se libera un paquete sim para ese dataset.
- Ajuste de silueta del dedo en cierre: las siluetas del URDF quedan unos 5 mm separadas; puede deberse a que los dedos reales sean mas gruesos que la malla. Sin resolver.
- El plano de la mesa no esta en la capa; sin el campo `"table"` en `cameras_calib.json`, la ruta de profundidad no es funcional.
- Los limites de fuerza del dedo (12 N) y la masa/friccion del cubo no estan medidos, sino fijados a mano o como priors.
- Algunos ficheros JSON conservan rutas del PC del robot y de la maquina de build en las notas de procedencia (parcialmente redactadas con `<workspace>`).
- No es un modelo neuronal: no debe evaluarse con benchmarks de texto, codigo o vision.

## Enlaces

- Hugging Face: https://huggingface.co/ducido/aloha_left_s1_s2
- Repositorio base: https://huggingface.co/tt1225/aloha_left_urdf
- Repositorio `real2sim2real`: https://github.com/ducido/real2sim2real
- Dataset de referencia: https://huggingface.co/datasets/ducido/place_green_cube_into_bowl
- Otros enlaces (papers, blogs, demos): no disponible

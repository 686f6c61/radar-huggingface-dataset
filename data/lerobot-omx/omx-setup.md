# lerobot-omx/omx-setup

## Resumen

`lerobot-omx/omx-setup` no es un modelo de IA en sentido estricto, sino un repositorio de Hugging Face que contiene material de soporte tecnico para el robot OpenManipulator-X (OMX) de ROBOTIS integrado con LeRobot. Publicado por el usuario `lerobot-omx`, recopila una guia de resolucion de problemas de motores Dynamixel (sobrecalentamiento, sobrecarga, calibracion) junto con parches de codigo, ficheros de calibracion y scripts de diagnostico en Python.

El contenido se centra en el fallo de sobrecarga (error 32) del gripper seguidor (ID 16) y en como ajustar parametros como `Current_Limit`, `Goal_Current` y las ganancias PID para estabilizar el accionamiento. Incluye ademas una herramienta CLI externa llamada OMX-Doctor, alojada en GitHub, que automatiza parte del diagnostico.

Es relevante para desarrolladores e investigadores que trabajan con aprendizaje por imitacion sobre robots de bajo coste y necesitan depurar el hardware antes de entrenar politicas. No contiene pesos de red neuronal, no es un modelo generativo y no dispone de arquitectura transformer ni de datos de entrenamiento en el sentido habitual de la IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; repositorio de configuracion y scripts para robot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la guia esta redactada en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (contiene `omx_patches.diff`, `omx_calibration.tar.gz` y directorio `omx_calibration/`) |

## Arquitectura y entrenamiento

No aplica en el sentido convencional. El repositorio no define una red neuronal ni un proceso de entrenamiento. Su "arquitectura" es un conjunto de artefactos de ingenieria: un parche de codigo (`omx_patches.diff`) aplicable con `git apply` sobre el codigo fuente de LeRobot, un archivo comprimido con la cache de calibracion (`~/.cache/huggingface/lerobot/calibration`) y scripts de diagnostico que se comunican con los motores Dynamixel mediante el protocolo Dynamixel Protocol 2.0 a 1.000.000 baudios usando `dynamixel-sdk`.

Los valores de referencia documentados son: `Current_Limit` 600, `Goal_Current` 100 (200 en movimiento), ganancias de posicion P 800 / I 0 / D 0, rango de movimiento 2123 a 2873 y opcion de linea de comandos `--teleop.gripper_open_pos=95`. El autor advierte que estas cifras son mediciones propias y recomienda repetir el procedimiento de calibracion en cada unidad.

## Capacidades

- Diagnostico de estado de motores Dynamixel: lectura de posicion, corriente, temperatura, par y bits de error mediante `motor_status.py`.
- Deteccion y limpieza de errores de sobrecarga (bit 32) y sobrecalentamiento (bit 4), incluyendo reinicio (`reboot`) y desactivacion de par (`Torque_Enable = 0`).
- Medicion y aplicacion de rangos de movimiento fisicos para cada articulacion.
- Sincronizacion de posturas entre brazo lider y brazo seguidor en LeRobot.
- Ajuste de la apertura del gripper seguidor mediante opciones de teleoperacion.
- Monitorizacion continua de motores (`watch_motor.py`) y comparacion de posiciones (`compare_pos.py`).
- Soporte para cualquier entorno que use Dynamixel Protocol 2.0 en los capitulos 1 a 3; los capitulos 4 y parte del 5 son especificos de LeRobot.
- Herramienta CLI externa OMX-Doctor para ejecutar el troubleshooting sin clonar ni compilar manualmente.

## Casos de uso

- Puesta en marcha de un OpenManipulator-X con LeRobot: ejecutar `motor_status.py` para verificar que los doce motores responden, identificar IDs y confirmar que no hay bits de error antes de iniciar la teleoperacion.
- Resolucion de sobrecarga en el gripper: aplicar los valores documentados de `Current_Limit` y `Goal_Current` y ajustar la apertura con `--teleop.gripper_open_pos=95` cuando el gripper seguidor no abre lo suficiente.
- Recuperacion tras un cierre abrupto del software de control: usar el script de limpieza de errores para reiniciar motores bloqueados con par activo y evitar que se calienten sin carga.
- Calibracion de un brazo nuevo: medir el rango real de cada articulacion con los scripts incluidos y regenerar el archivo de calibracion en lugar de reutilizar el del autor.
- Integracion en un pipeline de aprendizaje por imitacion: aplicar `omx_patches.diff` sobre LeRobot para reproducir el entorno exacto en el que se captaron las demostraciones.
- Formacion de nuevos usuarios: usar la tabla de sintomas del README como arbol de decision para identificar rapidamente si el problema es de hardware, calibracion o configuracion de lazo de control.
- Automatizacion del diagnostico en laboratorio: desplegar OMX-Doctor en varias estaciones para comprobar el estado de los robots antes de cada sesion de recogida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de rendimiento de politicas ni comparaciones cuantitativas con otros conjuntos de configuracion.

## Requisitos de hardware

- Robot fisico ROBOTIS OpenManipulator-X con servos Dynamixel de las series documentadas (IDs de modelo 1060, 1190 y 1200 en los ejemplos).
- Interfaz USB-serial accesible en `/dev/ttyUSB*` o `/dev/ttyACM*`, con permisos del grupo `dialout`.
- Fuente de alimentacion del brazo y cableado en buen estado; el script de diagnostico falla de forma explicita si no detecta puertos o motores.
- Ordenador anfitrion con Python y el paquete `dynamixel-sdk` instalado (`pip install dynamixel-sdk`).
- No requiere GPU ni VRAM: no hay inferencia de red neuronal implicada.
- Para la parte de LeRobot, se necesita el entorno de LeRobot con su cache de calibracion en `~/.cache/huggingface/lerobot/calibration`.
- Opciones de despliegue: ejecucion directa de los scripts en terminal, aplicacion del parche con `git apply` o uso de la CLI OMX-Doctor desde GitHub.
- Latencia y throughput: no disponibles; el baudrate de comunicacion con los motores es de 1.000.000 bps.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de la misma categoria (utilidades de calibracion y troubleshooting para OpenManipulator-X con LeRobot).

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no puede usarse como sustituto de un LLM o de un modelo robotico entrenado.
- Los valores numericos (limites de corriente, ganancias PID, rangos) son mediciones de una unidad concreta y pueden no transferirse a otro robot; el autor recomienda recalibrar.
- La guia esta redactada en coreano, lo que puede dificultar su uso a lectores que no dominen el idioma.
- Los capitulos 4 y parte del 5 dependen de la version concreta de LeRobot; los parches pueden no aplicar sobre versiones posteriores del codigo.
- El repositorio tiene 0 descargas y 1 like, sin validacion comunitaria amplia; el tamano es de 0.0 GB en la metadata, por lo que el contenido real debe verificarse tras la descarga.
- Riesgo de dano fisico: manipular limites de corriente y ganancias sin seguir el procedimiento puede provocar sobrecalentamiento o fallo de los servos.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el material.
- No se especifican sesgos, alucinaciones ni limitaciones de contexto por no tratarse de un modelo linguistico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lerobot-omx/omx-setup
- Herramienta OMX-Doctor: https://github.com/yanwoo8/omx-doctor

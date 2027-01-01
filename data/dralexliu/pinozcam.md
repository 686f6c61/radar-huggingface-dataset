# DrAlexLiu/PiNozCam

## Resumen

PiNozCam es un detector de objetos basado en CNN disenado especificamente para detectar "spaghetti" (filamento suelto en el aire, sobre la pieza o sobre la cama) durante la impresion 3D. Lo desarrolla DrAlexLiu como componente de IA del plugin gratuito OctoPrint-PiNozCam, que analiza las imagenes de camara de una impresion en curso y alerta, pausa o detiene la impresion cuando detecta un fallo. La version actual es la 1.1.2 y el repositorio ocupa aproximadamente 1,0 GB.

El modelo esta optimizado para ejecutarse en hardware de borde, desde una Raspberry Pi Zero 2 W hasta NPUs de Rockchip, D-Robotics y Allwinner, con un unico archivo por tipo de chip (CPU ARM/x86, GPU Vulkan, Apple Neural Engine y NPUs). Funciona con camaras montadas en la boquilla y con camaras de vision general de la impresora, sin enviar imagenes a la nube. La precision es int8 y las entradas admitidas son de 1280x736, 640x384 o 640x352 pixeles. Su relevancia actual radica en que permite deteccion de fallos totalmente autoalojada en placas de bajo coste, con latencias de entre 0,015 s y 2,4 s segun el hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos CNN con piramide de caracteristicas de 5 niveles |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | ExecuTorch (.pte), RKNN (.rknn), D-Robotics (.bin), Allwinner (.nb) |
| Entrada | RGB 0-255, 1280x736, 640x384 o 640x352 |
| Salida | 10 tensores (puntuaciones y cajas de los 5 niveles de la piramide de caracteristicas) |
| Clases | 1 (spaghetti) |
| Version | 1.1.2 |

## Arquitectura y entrenamiento

El modelo es un detector de objetos CNN compactado para placas pequenas, con una piramide de caracteristicas de cinco niveles que produce puntuaciones y cajas delimitadoras en cada nivel. La salida consta de 10 tensores; en los archivos para Rockchip las puntuaciones se entregan antes de la sigmoid y el decodificador se encuentra en el directorio `src/` del repositorio de GitHub. La red realiza la normalizacion internamente y esta cuantizada a int8 en todos los formatos distribuidos.

Los datos de entrenamiento no se detallan en la informacion disponible (numero de tokens, composicion del dataset o uso de RLHF/DPO no aplican ni se indican). La evaluacion se realizo sobre 80 impresiones fallidas y 90 impresiones correctas no vistas durante el entrenamiento, con la sensibilidad por defecto. Ademas, se midio la generalizacion a impresoras desconocidas con versiones de prueba que no conocian algunas impresoras: de 45 impresiones correctas de esas impresoras, 3 generaron alarma con 1280x736 y 8 con 640x384.

## Capacidades

- Deteccion de spaghetti: filamento suelto en el aire, sobre la pieza o sobre la cama.
- Deteccion tanto con camara de boquilla como con camara de vision general de la impresora.
- Salida de cajas delimitadoras con puntuacion entre 0 y 1 por cada deteccion.
- Analisis temporal: PiNozCam revisa las imagenes de los ultimos dos minutos antes de alertar, pausar o detener la impresion.
- Ejecucion local en CPU ARM/x86, GPU Vulkan, Apple Neural Engine y NPUs de Rockchip, D-Robotics y Allwinner.
- No detecta: subextrusion, stringing, desplazamiento de capas, warping ni boquilla obstruida sin filamento suelto.

## Casos de uso

- Monitorizacion de impresiones 3D autoalojada: el modelo analiza las imagenes de la camara en la propia placa (Raspberry Pi, Orange Pi, Radxa, Jetson o Mac) sin enviar imagenes a la nube, lo que permite mantener la privacidad y funcionar sin conexion.
- Alertas tempranas en OctoPrint: integrado como plugin, puede enviar alertas, pausar o detener la impresion cuando detecta spaghetti, reduciendo el desperdicio de filamento y el tiempo de maquina.
- Instalaciones con camara de boquilla: detecta filamento suelto junto a la boquilla en imagenes de 1280x736, adecuado para placas con NPU o GPU que ejecutan la inferencia en menos de 0,3 s.
- Granjas de impresoras 3D economicas: con Raspberry Pi Zero 2 W (2,4 s por comprobacion) o Raspberry Pi 4/CM4 (1,4 s) se puede desplegar deteccion de fallos en flotas de bajo coste.
- Despliegue en placas con NPU: los archivos RKNN para RK3566, RK3576 y RK3588, asi como los formatos de D-Robotics RDK X5 y Allwinner A733/T527, permiten latencias de 0,13 s a 0,8 s por comprobacion.
- Entornos de desarrollo e investigacion en deteccion de fallos: el modelo sirve como base para experimentar con deteccion de anomalias en fabricacion aditiva y para comparar tecnicas de cuantizacion int8 en hardware de borde.
- Prototipado en escritorio con Apple Silicon: el archivo CoreML para Apple Neural Engine ejecuta una comprobacion en 0,015 s en un Mac mini M4, util para pruebas y validacion antes de desplegar en la impresora.

## Benchmarks y rendimiento

Precision en impresiones no vistas (sensibilidad por defecto, medido antes de la cuantizacion a int8):

| Metrica | 1280x736 | 640x384 |
|---|---:|---:|
| Impresiones fallidas detectadas | 75 de 80 | 77 de 80 |
| Impresiones correctas con alarma | 6 de 90 | 6 de 90 |

Generalizacion a impresoras desconocidas (45 impresiones correctas):

| Metrica | 1280x736 | 640x384 |
|---|---:|---:|
| Impresiones correctas con alarma | 3 de 45 | 8 de 45 |

Latencia por comprobacion:

| Placa | Ejecucion | Tiempo |
|---|---|---:|
| Raspberry Pi 5 | CPU, 2 nucleos | 0,31 s |
| Raspberry Pi CM4 (como Raspberry Pi 4) | CPU, 2 nucleos | 1,4 s |
| Raspberry Pi Zero 2 W | CPU, 3 nucleos | 2,4 s |
| Orange Pi 3B (RK3566) | NPU | 0,7 a 0,8 s |
| LubanCat-4 (RK3588) | NPU | 0,13 s |
| Radxa ROCK 4D (RK3576) | NPU | 0,18 s |
| Radxa Cubie A7S (Allwinner A733) | NPU | 0,47 s |
| WalnutPi 2B (Allwinner T527) | NPU | 0,50 s |
| D-Robotics RDK X5 | NPU | 0,25 s |
| Jetson Orin Nano Super | GPU | 0,09 s |
| Mac mini M4 | Neural Engine | 0,015 s |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta cuantizado a int8 y disenado para ejecutarse en CPU, GPU o NPU de borde.
- GPU recomendadas: no disponible; se mencionan GPU Vulkan genericas y el Apple Neural Engine, asi como la GPU del Jetson Orin Nano Super.
- Cabe en placas de consumo: Raspberry Pi 5, Raspberry Pi 4/CM4, Raspberry Pi Zero 2 W, Raspberry Pi 3, Orange Pi 3B, Radxa ROCK 4D, Radxa Cubie A7S, WalnutPi 2B, D-Robotics RDK X5 y Jetson Orin Nano Super.
- Opciones de despliegue: runtime de PiNozCam con archivos ExecuTorch (.pte), RKNN para NPUs de Rockchip, .bin para D-Robotics y .nb para Allwinner. Algunos archivos .pte usan una convolucion rapida propia de PiNozCam que no esta en el ExecuTorch estandar.
- Latencia y throughput: entre 0,015 s (Mac mini M4) y 2,4 s (Raspberry Pi Zero 2 W) por comprobacion; el throughput no se indica.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los modelos de proposito general de deteccion de objetos no estan evaluados en la model card frente a PiNozCam, y no se han encontrado alternativas especificas de deteccion de spaghetti en la informacion disponible.

## Limitaciones y advertencias

- Solo detecta spaghetti; no detecta subextrusion, stringing, desplazamiento de capas, warping ni boquilla obstruida sin filamento suelto.
- En impresoras que el modelo no ha visto comete mas errores: 3 de 45 falsos positivos con 1280x736 y 8 de 45 con 640x384.
- Los resultados de precision se midieron antes de la cuantizacion a int8, por lo que los archivos int8 pueden diferir ligeramente.
- Se recomienda empezar en modo "solo alerta" y activar pausa o parada solo tras validar que las alertas son correctas en varias impresiones.
- PiNozCam no es un dispositivo de seguridad: no detecta fuego, calor ni humo.
- Los archivos NPU solo funcionan en su chip correspondiente.
- Para uso comercial, la licencia CC BY-SA 3.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; revisar compatibilidad antes de integrar en productos propietarios.
- Las versiones de PiNozCam anteriores usan commits anteriores del repositorio, por lo que el historial debe conservarse para mantener la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/DrAlexLiu/PiNozCam
- Repositorio GitHub del plugin OctoPrint-PiNozCam: https://github.com/DrAlexLiu/OctoPrint-PiNozCam
- Documentacion de rendimiento: https://pinozcam.readthedocs.io/en/latest/performance/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/

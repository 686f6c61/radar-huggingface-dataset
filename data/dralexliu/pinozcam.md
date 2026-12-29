# DrAlexLiu/PiNozCam

## Resumen

PiNozCam es un detector de objetos especializado en la deteccion de "spaghetti" en impresiones 3D, es decir, filamento suelto que la impresora deposita en el aire cuando una pieza se rompe o una capa falla. Lo desarrolla DrAlexLiu como componente de IA del plugin gratuito OctoPrint-PiNozCam, y esta disenado para ejecutarse integramente en placas locales (Raspberry Pi, NPU de Rockchip, D-Robotics, Allwinner, Apple Neural Engine, GPU Vulkan), sin enviar imagenes a la nube.

Se trata de un detector CNN de una sola clase (spaghetti) con cuantizacion int8, version 1.1.2rc1, que acepta entradas de 1280x736, 640x384 o 640x352 pixeles. Su relevancia radica en que es una prueba practica de inferencia en el borde (edge AI) sobre hardware muy limitado, incluida una Raspberry Pi Zero 2 W con 512 MB de RAM, y en que reduce la dependencia de servicios cloud para monitorizacion industrial de bajo coste.

El repositorio ocupa 1,0 GB e incluye multiples artefactos compilados (`.pte`, `.rknn`, `.bin`, `.nb`) para diferentes familias de chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detector de objetos (feature pyramid de cinco niveles), una clase: spaghetti |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por imagen) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible (modelo de vision; etiquetas en ingles: "spaghetti") |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | `.pte` (ExecuTorch), `.rknn` (Rockchip), `.bin` (D-Robotics), `.nb` (Allwinner); int8 |
| Tamano del repo | 1,0 GB |
| Version | 1.1.2rc1 |
| Resolucion de entrada | 1280x736, 640x384 o 640x352 |
| Salida | 10 tensores (puntuaciones y cajas de los cinco niveles del feature pyramid) |
| Descargas / likes | 284 descargas, 1 like |

## Arquitectura y entrenamiento

La red es una CNN detectora compacta derivada de un modelo preentrenado en imagenes de objetos cotidianos. Sobre esa base se realizo ajuste fino con imagenes de impresiones 3D reales generadas por las propias impresoras del proyecto, tanto impresiones fallidas como correctas, capturadas con camaras de boquilla y camaras de vision general. Posteriormente el autor redujo el tamano de la red, la reentreno y convirtio los pesos a int8 por chip, con variantes de kernels (por ejemplo `wino`, `wpad`, `res2`, `lmres2`) adaptadas a las capacidades de cada CPU.

La entrada es RGB con valores 0-255; la propia red realiza la normalizacion. La imagen debe escalarse manteniendo la proporcion (Pillow, bicubico) y rellenarse con negro el resto. En los ficheros de Rockchip las puntuaciones se emiten antes de la sigmoide. Los `.pte` requieren el runtime de PiNozCam, ya que algunos usan una convolucion rapida propia ausente en ExecuTorch estandar. Los datos de entrenamiento no son publicos.

## Capacidades

- Deteccion de un unico tipo de defecto: spaghetti (filamento suelto en el aire, sobre la pieza o sobre la cama).
- Deteccion desde camara de boquilla y desde camara de vision general de la impresora.
- Salida de cajas delimitadoras con puntuacion entre 0 y 1 por deteccion.
- Analisis temporal: una sola imagen no dispara nada; PiNozCam evalua las imagenes de los ultimos dos minutos antes de alertar, pausar o detener la impresion.
- Ejecucion 100 % local en CPU ARM/x86, GPU Vulkan, Apple Neural Engine y NPU de Rockchip, D-Robotics y Allwinner.
- Integracion con OctoPrint mediante plugin.
- No detecta: subextrusion, stringing, desplazamiento de capa, warping ni boquilla obstruida sin filamento suelto.

## Casos de uso

- Monitorizacion autonomica de impresion 3D en granja de impresoras: el plugin analiza las ultimas dos minutos de imagenes y pausa o detiene la impresora cuando detecta spaghetti, evitando acumular filamento sobre una pieza ya fallida y ahorrando material y horas de maquina.
- Instalacion en Raspberry Pi Zero 2 W: con 2,4 s por comprobacion sobre 3 nucleos y 512 MB de memoria, es viable como sistema de bajo coste en impresoras domesticas o equipos de laboratorio docente.
- Impresion con camara de boquilla: la deteccion temprana de filamento en el aire permite abortar la pieza en las primeras capas, antes de que el fallo sea visible en una camara general.
- Agregacion de datos en laboratorio de materiales: el registro de alertas (6 alarmas sobre 90 impresiones correctas con el modelo 640x384) sirve como senal para auditar tasas de fallo por material o geometria.
- Inferencia en NPU de placa RK3588 (0,13 s por comprobacion) o Jetson Orin Nano Super (0,09 s): adecuado para sistemas con varias camaras compartiendo un mismo SoC.
- Prototipo de research en edge AI: el repositorio ofrece artefactos int8 para siete familias de hardware, lo que permite comparar latencia y exactitud entre CPU, GPU, NPU y Neural Engine con un mismo modelo base.
- Base para una expansion a otras clases de fallo: al ser un detector generico con una sola clase, sirve de plantilla metodologica para anadir clases (subextrusion, warping) con datos propios.
- Auditoria de privacidad: al no salir ninguna imagen de la placa, encaja en entornos con requisitos de confidencialidad sobre las piezas impresas.

## Benchmarks y rendimiento

Exactitud declarada por el autor sobre impresiones completas no vistas en entrenamiento (80 fallidas y 90 correctas), con sensibilidad por defecto y medida antes del cambio a int8:

| Metrica | 1280x736 | 640x384 |
|---|---:|---:|
| Impresiones fallidas detectadas | 75 de 80 | 77 de 80 |
| Impresiones correctas con alarma | 6 de 90 | 6 de 90 |

En las seis impresiones correctas con alarma del modelo 640x384, una revision humana confirmo que dos tenian realmente un fallo y dos eran ambiguas.

En generalizacion a impresoras no vistas en entrenamiento, con 45 impresiones correctas de esas impresoras, se produjeron 3 alarmas con 1280x736 y 8 con 640x384.

Latencia por comprobacion (de la imagen de camara al resultado):

| Placa | Ejecucion | Tiempo |
|---|---|---:|
| Raspberry Pi 5 | CPU, 2 nucleos | 0,31 s |
| Raspberry Pi CM4 (como Raspberry Pi 4) | CPU, 2 nucleos | 1,4 s |
| Raspberry Pi Zero 2 W | CPU, 3 nucleos | 2,4 s |
| Orange Pi 3B (RK3566) | NPU | 0,7 a 0,8 s |
| LubanCat-4 (RK3588) | NPU | 0,13 s |
| D-Robotics RDK X5 | NPU | 0,25 s |
| Jetson Orin Nano Super | GPU | 0,09 s |
| Mac mini M4 | Neural Engine | 0,015 s |

## Requisitos de hardware

- VRAM/RAM: el fichero para Raspberry Pi Zero 2 W esta adaptado a 512 MB de memoria (variante `wino-lmres2-wpad`). Toda la inferencia es int8.
- GPU de escritorio: no requiere GPU; existe un fichero Vulkan (`gpu/mix_736.vk.int8.pte`) para GPU compatibles con Vulkan.
- Aceleradores: Apple Neural Engine (`npu/mix_736.coreml.int8.pte`), NPU Rockchip RK3566/RK3576/RK3588, D-Robotics RDK X5 y Allwinner A733/T527.
- Cabe en cualquier Raspberry Pi (desde Pi 3 hasta Pi 5 y CM4), ademas de PC/Mac en CPU.
- Despliegue: runtime de PiNozCam sobre ExecuTorch (los `.pte` pueden no funcionar con ExecuTorch estandar por la convolucion rapida propia); los ficheros NPU solo corren en su chip concreto. No se mencionan vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia: de 0,015 s (Mac mini M4) a 2,4 s (Raspberry Pi Zero 2 W) por comprobacion.
- Caveat de madurez: los ficheros para RK3576, A733 y T527 solo se han ejecutado en simuladores del fabricante, no en placa real.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores de fallos de impresion 3D. Se pueden citar como referencias categoricas genericas, sin datos de rendimiento comparables:

| Modelo | Tipo | Clases | Licencia | Hardware objetivo |
|---|---|---|---|---|
| PiNozCam 1.1.2rc1 | CNN detector int8 | 1 (spaghetti) | CC BY-SA 3.0 | CPU ARM/x86, GPU Vulkan, NPU, Neural Engine |
| Detectores genericos de objetos (p. ej. familias YOLO) | CNN detector | decenas de clases | variable | GPU, CPU |
| Clasificadores de fallo a medida en la nube | CNN/cloud | variable | no disponible | servidores con GPU |

La ventaja diferencial de PiNozCam es el despliegue en dispositivos muy limitados con cuantizacion int8 y artefactos precompilados por chip; la contrapartida es el alcance de una unica clase de defecto.

## Limitaciones y advertencias

- Detecta unicamente spaghetti. No detecta subextrusion, stringing, desplazamiento de capa, warping ni boquilla obstruida sin filamento suelto.
- Rendimiento inferior en impresoras no vistas durante el entrenamiento: las alarmas falsas pasan de 0 a 3 (1280x736) y de 6 a 8 (640x384) sobre 45 impresiones correctas.
- Tasa de falsas alarmas medida: 6 sobre 90 impresiones correctas en el conjunto de prueba principal, de las cuales solo 2 se confirmaron como fallos reales.
- Las metricas de exactitud se midieron antes de la cuantizacion a int8; los ficheros int8 pueden diferir ligeramente.
- El modelo no es un dispositivo de seguridad: no ve fuego, calor ni humo.
- Recomendacion del autor: empezar en modo "solo alerta" y habilitar pausa o parada solo tras varias impresiones con alertas correctas.
- Licencia CC BY-SA 3.0: permite uso comercial, pero obliga a atribucion y a compartir bajo la misma licencia las obras derivadas; conviene revisar implicaciones si se integra en producto propietario.
- Los datos de entrenamiento no son publicos, lo que impide auditar sesgos o composicion del dataset.
- Los ficheros RK3576, A733 y T527 no se han validado en placa real.
- Los `.pte` dependen de un runtime especifico (PiNozCam) y pueden no cargar en ExecuTorch estandar.
- Uso de versiones: debe referenciarse el commit completo en la URL de descarga, no `main`, para fijar una version reproducible.
- Idiomas: no aplica a vision, pero las etiquetas y documentacion estan en ingles; los mensajes de la interfaz dependen del plugin OctoPrint.

## Enlaces

- Hugging Face: https://huggingface.co/DrAlexLiu/PiNozCam
- Repositorio del plugin y codigo: https://github.com/DrAlexLiu/OctoPrint-PiNozCam
- Decodificador y fuentes: https://github.com/DrAlexLiu/OctoPrint-PiNozCam/tree/master/src
- Documentacion de rendimiento por placa: https://pinozcam.readthedocs.io/en/latest/performance/
- CHANGELOG del proyecto: CHANGELOG.md (dentro del repositorio de Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

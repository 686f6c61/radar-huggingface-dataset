# cagataydev/microduck-walk

## Resumen

MicroDuck Walk es una política de locomoción para el robot cuadrúpedo MicroDuck de Pollen Robotics, desarrollada por el usuario cagataydev como un ajuste fino (finetune) del modelo base `pollen-robotics/microduck-training`. No es un modelo de lenguaje: es una red neuronal de control entrenada mediante aprendizaje por refuerzo que traduce las órdenes de un joystick en patrones de marcha estables, cubriendo velocidades lentas, rápidas, desplazamientos en diagonal, giros sobre el propio eje y parada estable.

El modelo se distribuye en formato ONNX, con un tamaño de repositorio de 0,1 GB, y se integra en el flujo de trabajo del robot a través de la aplicación Quack. Su relevancia radica en que la política de referencia de Pollen solo ejecuta aproximadamente el 46 % de las órdenes recibidas, mientras que la versión v7 de este modelo alcanza el 92 %, con una tasa de caída del 2 % en simulación y una mejora sustancial en la respuesta a comandos lentos y en la precisión de trayectorias.

La información pública disponible no especifica la arquitectura de red, el número de parámetros ni la longitud de contexto (concepto que no aplica a un modelo de control robótico). La ficha recoge únicamente los datos presentes en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de política para control de locomoción, formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico, no de lenguaje) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | inglés (etiqueta `en` en metadatos; no aplica a un modelo de control) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Modelo base | pollen-robotics/microduck-training (finetune) |
| Librería | microduck |
| Tarea (pipeline) | robotics |
| Tamaño del repositorio | 0,1 GB |
| Fecha de creación | 2026-12-24 |
| Última actualización | 2026-12-25 |
| Descargas | 253 |
| Likes | 1 |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura de la red (número de capas, tipo de red, tamaño de las entradas y salidas) en la información disponible. Los metadatos indican que se trata de un ajuste fino del modelo `pollen-robotics/microduck-training`, entrenado con aprendizaje por refuerzo en simulación (MuJoCo) y orientado a transferencia sim-to-real. El modelo se exporta a ONNX para su ejecución en el robot.

La model card documenta la evolución de siete versiones (v1 a v7) evaluadas en 2.552 intentos por política no utilizados ni en entrenamiento ni en selección, con como máximo un fallo introducido a la vez. La versión v7 mantiene las mismas redes de marcha que v6 y se centra en mejorar la recuperación ante empujones hacia atrás estando de pie: reduce la tasa de caída o apagado de la marcha del 28 % al 20 %. Los datos de evaluación incluyen 2.140 intentos sin empujones (suelos, objetos sueltos y conducción con joystick) y 1.872 con empujones, sobre robots simulados con pequeños fallos no usados en entrenamiento ni selección. No se indica el número de tokens ni el volumen de episodios de entrenamiento, ni si se emplearon técnicas como RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Control de locomoción por joystick con velocidad variable: desde marcha lenta (0,05 a 0,2 m/s) hasta rápida (0,4 m/s).
- Desplazamiento en diagonal, giro sobre el propio eje, avance lento y parada estable.
- Inicio autónomo de la marcha: 96 % de arranques dentro de los primeros 0,5 s.
- Recuperación tras caída: 98 % de incorporaciones exitosas (datos en simulación).
- Resistencia a empujones estando de pie: 59 % de estabilidad ante empujones; mejora específica ante empujones hacia atrás.
- Capacidad de evitar objetos sueltos en el suelo: 94 % de estabilidad con objetos dispersos.
- Mantenimiento de la posición y cabeza estable al detenerse: 5,4° de desviación media (cabeza y balanceo acumulados).
- Integración con la aplicación Quack del ecosistema MicroDuck para reemplazar la política de marcha.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso (no aplican a su tarea).

## Casos de uso

- Teleoperación remota del MicroDuck: la política traduce las órdenes del joystick en movimientos precisos con un 6,5 cm de desviación media respecto a la trayectoria solicitada y un 92 % de cumplimiento de las órdenes, lo que la hace adecuada para pilotar el robot en espacios controlados.
- Robótica educativa y demostraciones: el robot responde de forma predecible a comandos lentos (error del 8 % en el rango 0,05–0,2 m/s, frente al 91 % de la política de Pollen), lo que permite enseñar conceptos de control y aprendizaje por refuerzo con respuestas consistentes.
- Sustitución directa de la política de referencia en Quack: se instala desde Care → How it moves → Walking → Replace seleccionando `cagataydev/microduck-walk`, sin cambios de código adicionales, gracias al formato ONNX y a la integración con la librería `microduck`.
- Navegación de precisión en interior: el bajo error en diagonales (5,2° de desviación frente a 52,2° de Pollen) y en giros sobre el eje (4,4 cm de deriva frente a 6,1 cm) permite recorrer circuitos estrechos.
- Investigación en sim-to-real: el modelo sirve como punto de partida para validar técnicas de transferencia (v6 ya caminó y giró durante un minuto y medio a hasta 0,4 m/s sin caerse en el robot real) y para comparar métodos de entrenamiento con la política base.
- Desarrollo de aplicaciones sobre MicroDuck: el robot puede usarse en tareas de entrega o exploración ligeras donde se requiera arrancar y detenerse de forma fiable (96 % de arranques en 0,5 s y 93 % de reposo tras parada) sobre superficies lisas.
- Estudio de recuperación ante perturbaciones: los datos de empujones (59 % de estabilidad de pie, 20 % de caídas tras empujón fuerte hacia atrás) permiten analizar la robustez de políticas de locomoción y entrenar versiones posteriores.

## Benchmarks y rendimiento

Datos de simulación publicados en la model card (2.552 intentos por política, sin usar en entrenamiento ni selección, con como máximo un fallo a la vez):

| Métrica | Pollen (referencia) | v1 | v6 | v7 |
|---|---|---|---|---|
| Órdenes cumplidas (21 situaciones) | 46 % | 78 % | 92 % | 92 % |
| Caídas | 3 % | 8 % | 2 % | 2 % |
| No arranca (en 1,5 s) | 43 % | <1 % | <1 % | <1 % |
| Tiembla de pie | <1 % | 0 % | 5 % | 5 % |
| Se levanta tras caída | 83 % | 85 % | 97 % | 97 % |
| Arranca solo en 0,5 s | 1 % | 49 % | 96 % | 96 % |
| Caídas sin empujones (1.672 intentos) | 40 | 48 | 3 | 3 |
| Velocidad alcanzada con consigna de 0,4 m/s | 42 % | 89 % | 89 % | 89 % |
| Error de velocidad a marcha lenta (0,05–0,2 m/s) | 91 % | 29 % | 8 % | 8 % |
| Desviación de ruta con joystick | 19,9 cm | 10,1 cm | 6,5 cm | 6,5 cm |
| Desviación en diagonal | 52,2° | 11,1° | 5,2° | 5,2° |
| Deriva al girar sobre el eje | 6,1 cm | 10,3 cm | 4,4 cm | 4,4 cm |
| Quietud tras parada | 93 % | 88 % | 94 % | 93 % |
| Desviación y balanceo de cabeza | 7,3° | 18,4° | 5,4° | 5,4° |
| Movimiento de patas por 0,1 s tras parada | 1,2° | 0,8° | 0,6° | 0,6° |
| Sigue dando pasos tras parada | 3 % | 4 % | 1 % | 1 % |
| Se recupera tras caída | 96 % | 97 % | 98 % | 98 % |
| Estabilidad ante empujones de pie | 55 % | 50 % | 59 % | 59 % |
| Estabilidad con objetos sueltos | 96 % | 78 % | 94 % | 94 % |

Datos en el robot real (Robot Duck, según la columna «On a real duck» de la tabla de versiones): la política de Pollen camina con normalidad pero a aproximadamente la mitad de la velocidad solicitada; v1 cayó una o dos veces en 4 minutos; v2 vibró y cayó 3 veces en medio minuto; v6 caminó y giró durante 1 minuto y medio a hasta 0,4 m/s sin caídas, con ligero balanceo al estar de pie; v7 no se ha probado aún en el robot real.

## Requisitos de hardware

- No se dispone de datos de VRAM, GPU recomendadas ni latencia publicados en la información disponible.
- El tamaño del repositorio (0,1 GB) y el formato ONNX indican que la carga es ligera y que la inferencia está pensada para ejecutarse en el propio robot o en un ordenador conectado.
- No se confirma compatibilidad con GPU de consumo concretas (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: ejecución mediante la aplicación Quack (integración oficial con la librería `microduck`) y ejecución directa del modelo ONNX en entornos compatibles con ONNX Runtime.
- No se han publicado estimaciones de latencia ni de throughput. Como referencia del entorno real, la v6 alcanzó hasta 0,4 m/s en el robot físico, lo que indica que la inferencia debe ejecutarse con frecuencia suficiente para el lazo de control.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (simulación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MicroDuck Walk v7 (cagataydev) | Política de locomoción RL (ONNX) | no disponible | no aplica | 92 % órdenes cumplidas, 2 % caídas, 97 % recuperación | no disponible | Hugging Face (253 descargas, 1 like) |
| Walk de Pollen Robotics (referencia) | Política de locomoción | no disponible | no aplica | 46 % órdenes cumplidas, 3 % caídas, 83 % recuperación; camina a ~mitad de velocidad en robot real | no disponible | Integrada en el robot/quack |
| Versiones anteriores (v1–v6) | Políticas de locomoción RL | no disponible | no aplica | v1: 78 %; v2: 86 %; v3–v4: 90–92 %; v6: 92 % y 97 % recuperación | no disponible | Distribuidas por el mismo autor (según la model card) |

No se han identificado otros modelos comparables en la información disponible más allá de las políticas del propio ecosistema MicroDuck.

## Limitaciones y advertencias

- La versión v7 no se ha probado todavía en el robot físico; la validación real procede de v6, que usa las mismas redes de marcha.
- En el robot real, v6 oscila adelante y atrás al estar de pie a 2,5 Hz con hasta 3° de amplitud; v7 comparte la red de reposo y el siguiente ajuste prevé corregirlo.
- La recuperación ante empujones solo se activa tras un segundo en posición erguida; conviene mantener la mano cerca justo después de que el robot se levante o se deposite en el suelo.
- Si se coloca el robot en el suelo con el joystick aún empujado, la tasa de caída es similar a la de v6: se recomienda soltar el joystick y estabilizar el robot medio segundo.
- Los empujones mientras camina siguen siendo tan arriesgados como en v6.
- Tras una parada desde velocidad máxima, el robot muestra inquietud un segundo después en aproximadamente 1 de cada 4 intentos.
- Justo después de recoger un calcetín, la tasa de caída en intentos difíciles es del 2 % (frente al 1,6 % de v6).
- Con varios fallos simultáneos (batería débil sobre suelo resbaladizo), la mejora respecto a v6 es pequeña.
- En diagonales hacia delante la desviación es de unos 4° y a 0,4 m/s solo se alcanza cerca del 90 % de la velocidad ordenada.
- Los objetos sueltos en el suelo aún hacen tropezar al robot a velocidad máxima.
- Ante la orden de bajar el cuerpo, el robot se mantiene estable pero no llega a descender (igual que versiones anteriores y la política de Pollen).
- No se especifíca la licencia en los metadatos, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No se han publicado datos de sesgos ni de comportamiento fuera de los escenarios de simulación documentados.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-walk
- Modelo base: https://huggingface.co/pollen-robotics/microduck-training
- Repositorio del robot MicroDuck: https://github.com/pollen-robotics/microduck
- Aplicación Quack para MicroDuck: https://github.com/cagataycali/quack-the-microduck
- Vídeo de demostración: https://huggingface.co/cagataydev/microduck-walk/resolve/main/media/walk.mp4
- Resultados en simulación (imagen): https://huggingface.co/cagataydev/microduck-walk/resolve/main/media/results.png
- Escenarios evaluados (imagen): https://huggingface.co/cagataydev/microduck-walk/resolve/main/media/scenes.png

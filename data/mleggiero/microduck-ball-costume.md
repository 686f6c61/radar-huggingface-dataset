# MLeggiero/microduck-ball-costume

## Resumen

Microduck ball costume (Gasket) es una política de control entrenada por refuerzo (reinforcement learning) para el robot Microduck de Pollen Robotics, que lo convierte en un robot rodante que se equilibra sobre una pelota de 50 cm mientras lo conduces. El repositorio incluye el modelo `policy.onnx`, los ficheros CAD de las piezas impresas en 3D, un script de simulación en MuJoCo (`replay.py`) y las instrucciones de montaje (`BUILD.md`).

Desarrollado por MLeggiero y publicado bajo licencia Apache 2.0 (las piezas y material visual derivados de Pollen Robotics quedan bajo CC BY-NC-SA 4.0), el modelo resuelve el problema de transformar un robot caminante en uno rodante reutilizando los mismos motores y añadiendo una nueva política de control. En simulación completa el 79 % de recorridos de 30 segundos sobre moqueta de pelo bajo y avanza a unos 9 cm/s.

Es relevante como ejemplo de pipeline de RL en simulación para robótica de bajo coste, con transferencia maestro-alumno y uso exclusivo de sensores propios del robot, aunque todavía no está validado en hardware físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal entrenada por reinforcement learning (arquitectura interna no disponible); formato ONNX, librería `microduck` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (política de control continua, sin contexto de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiqueta del repositorio; no aplica a una política de control) |
| Licencia | Apache 2.0 (política y script); CC BY-NC-SA 4.0 para piezas, fotos y vídeo derivados de modelos 3D de Pollen Robotics |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política se entrenó mediante aprendizaje por refuerzo en simulación. El proceso partió de la política caminante de Pollen Robotics y empleó un esquema maestro-alumno (distillation): primero un maestro aprendió a montar usando acceso directo al estado de la pelota, y después un alumno aprendió la misma tarea utilizando únicamente los sensores del propio Microduck. El entrenamiento del alumno incluyó ruido en sensores, baches, pendientes suaves y empujones ligeros para mejorar la robustez.

No se dispone de datos sobre el número de parámetros, la arquitectura concreta de la red, el número de episodios de entrenamiento ni el algoritmo de RL empleado. El repositorio incluye los ficheros CAD de las piezas impresas y el script `replay.py` para conducir a Gasket en MuJoCo.

## Capacidades

- Equilibrio rodante sobre una pelota de 50 cm en simulación.
- Conducción controlable: el robot sigue las órdenes de dirección del usuario (mejor comportamiento al parar, girar y luego avanzar).
- Avance a aproximadamente 9 cm/s y finalización del 79 % de recorridos de 30 s sobre moqueta de pelo bajo.
- Reconversión de un robot caminante en rodante reutilizando los motores existentes del Microduck.
- Diseño físico: piezas impresas en 3D con cúpula translúcida y ficheros CAD incluidos.
- Entorno de simulación reproducible: script `replay.py` para MuJoCo.
- No soporta tool calling, generación de texto, visión, audio ni capacidades multilingües (no aplica).

## Casos de uso

- Prototipado de políticas RL para robots rodantes: usar `policy.onnx` en MuJoCo con `replay.py` para evaluar el equilibrio antes de fabricar hardware.
- Investigación en destilación maestro-alumno: reutilizar el esquema de entrenamiento (maestro con estado privilegiado de la pelota, alumno con sensores propios) como referencia para otros robots de bajo coste.
- Fabricación de un robot educativo/DIY: imprimir las piezas CAD y montar la cúpula sobre un Microduck existente siguiendo `BUILD.md`.
- Benchmark de robustez a perturbaciones: reproducir los empujones y el ruido de sensores para medir la tasa de éxito (79 % sin empujones, 36 % con un empujón cada 3 s).
- Docencia de robótica de bajo coste: demostrar cómo un cambio de política convierte un robot caminante en uno rodante con los mismos motores.
- Validación experimental de simulación: servir de caso de estudio de las brechas sim-to-real (el modelo no se ha probado en hardware).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la información disponible. Los únicos datos de rendimiento proceden de la model card (simulación):

| Métrica | Valor |
|---|---|
| Finalización de recorridos de 30 s (moqueta de pelo bajo) | 79 % |
| Finalización con un empujón cada 3 s | 36 % |
| Velocidad de avance | ~9 cm/s |
| Prueba en hardware real | no realizada |

## Requisitos de hardware

- Inferencia ligera: al ser un modelo ONNX de política de control, la VRAM estimada es mínima (no disponible con exactitud; probablemente ejecutable en CPU).
- GPU recomendadas: no se especifican; cualquier GPU moderna o CPU es suficiente para inferencia de una política de control.
- Compatible con GPU de consumo y con ejecución en CPU.
- Despliegue: ONNX Runtime; simulación en MuJoCo con `replay.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se han encontrado modelos comparables de políticas de control rodante para el Microduck en la información proporcionada.

## Limitaciones y advertencias

- Solo probado en simulación; ninguna pieza se ha impreso todavía.
- No funciona en un Microduck real sin modificar el software: el robot arranca en su pose de pie, que no cabe bajo la cúpula.
- Se desestabiliza con empujones ligeros y sensores ruidosos (otra vez 36 % de éxito con un empujón cada 3 s).
- Cada recorrido exige que el robot ya esté sobre la bola y una ayuda manual durante el primer segundo.
- Movilidad limitada: apenas avanza en lateral, retrocede despacio y deriva ligeramente tras detenerse.
- Licencia de piezas, fotos y vídeo: CC BY-NC-SA 4.0 (uso no comercial, con atribución y compartir igual); la política y el script son Apache 2.0.
- Idiomas: etiqueta en inglés; no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/MLeggiero/microduck-ball-costume
- Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Rhoban (modelos de servos): https://github.com/Rhoban/bam
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/

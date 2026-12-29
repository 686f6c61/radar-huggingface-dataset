# MLeggiero/microduck-side-roll

## Resumen

Microduck side roll es una política de control entrenada mediante aprendizaje por refuerzo que permite al robot bípedo Microduck de Pollen Robotics ejecutar una voltereta lateral completa (hacia la izquierda o la derecha) partiendo de la posición de pie y aterrizando de nuevo sobre sus pies. El modelo lo publica MLeggiero en Hugging Face bajo licencia Apache 2.0 y se distribuye en formato ONNX con la librería `microduck`, etiquetado con el pipeline `robotics`.

La política es relevante porque ejemplifica el despliegue de controladores aprendidos (sim-to-real, aunque en este caso solo simulado) en robots de bajo coste de código abierto, con una tasa de éxito reportada de aproximadamente el 98 % en simulación, incluyendo el suavizado que aplica el propio software del robot. El repositorio ocupa 0,0 GB y acumula 62 descargas y 2 likes desde su creación el 26 de diciembre de 2026.

No es un modelo de lenguaje: no genera texto ni código, no tiene parámetros de tipo LLM ni ventana de contexto conversacional. Su única función es mapear observaciones del robot a comandos de servo para ejecutar la voltereta lateral.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (red neuronal exportada a ONNX); arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana de observaciones no disponible) |
| Tipos de cuantización | no disponible (distribución en ONNX) |
| Idiomas soportados | en (metadato de la model card; no aplica a inferencia) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card indica que se trata de una política entrenada con aprendizaje por refuerzo (tag `reinforcement-learning`) y exportada a ONNX, destinada a ejecutarse en el robot Microduck de Pollen Robotics mediante el comando `robotctl`. No se especifican en la información disponible el tipo de red (MLP, CNN, etc.), el número de capas, el número de parámetros, el entorno de simulación empleado ni el número de pasos de entrenamiento.

Los créditos de la model card atribuyen el robot, su modelo y el código base de entrenamiento a Pollen Robotics, los modelos de servo a Rhoban (`bam`) y la primera voltereta lateral de Microduck a xinhuagu (`my-microduck-journal`). No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste; el entrenamiento declarado es únicamente por refuerzo en simulación. La política se invoca con un rango de comando de `0,-1,0` a `0,1,0` con valor por defecto `0,1,0` y una retención (`--hold`) de 0,6 s.

## Capacidades

- Ejecutar una voltereta lateral completa (izquierda o derecha) desde la posición de pie y aterrizar sobre los pies.
- Aceptar comandos de dirección mediante `robotctl robot do side-roll` (izquierda por defecto) y `--command 0,-1,0` (derecha).
- Integrarse como skill en el software del robot con `robotctl policy add side-roll MLeggiero/microduck-side-roll --hold 0.6 --command 0,1,0 --command-min 0,-1,0 --command-max 0,1,0`.
- Funcionar en simulación con una tasa de éxito reportada de aproximadamente el 98 %, incluyendo el suavizado del software del robot.
- No soporta tool calling, generación de texto, razonamiento multi-paso, visión ni audio.
- No puede caminar: la model card advierte explícitamente de que no debe cargarse en el slot `walk`.

## Casos de uso

- Demostración de acrobacias en simulación: ejecutar la voltereta lateral en el simulador de Microduck para validar el pipeline de políticas comunitarias y el flujo `robotctl policy add` / `robotctl robot do` antes de cualquier prueba física.
- Investigación en aprendizaje por refuerzo para robótica: usar la política como referencia o línea base para comparar controladores entrenados con RL en un robot bípedo de bajo coste, dado que el código base de entrenamiento es de Pollen Robotics.
- Desarrollo de skills para Microduck: integrar la política como skill adicional en el software del robot para ampliar el repertorio de comportamientos disponibles sin tocar el controlador de marcha.
- Pruebas de robustez sim-to-real: someter la política a variaciones de fricción, masa o retardo de servo en simulación para estudiar la brecha entre simulación y realidad antes de desplegarla en hardware.
- Educación y robótica de aficionados: ilustrar cómo una política ONNX de RL se carga en un robot open source mediante comandos de línea de órdenes, con la advertencia de usar una colchoneta gruesa y mantener un corte de alimentación accesible.
- Benchmarking de políticas comunitarias: comparar la tasa de éxito del ~98 % reportada en simulación con otras políticas publicadas para el mismo robot (por ejemplo, la primera voltereta lateral de xinhuagu) en condiciones equivalentes.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| Tasa de éxito de la voltereta | ~98 % | En simulación, incluyendo el suavizado del software del robot |
| Pruebas en hardware real | 0 | Nunca se ha ejecutado en un Microduck físico |

No se han publicado resultados de benchmarks adicionales (por ejemplo, latencia, consumo de cómputo o número de parámetros) en la información disponible. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se exporta a ONNX y el tamaño del repositorio es de 0,0 GB, por lo que se espera una huella mínima, pero no se publican cifras.
- GPU recomendadas: no disponible; al ser una política de control para un robot bípedo pequeño, es probable que se ejecute en CPU o en el propio ordenador de control del robot, pero la model card no lo especifica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el software del robot mediante `robotctl` (versión reciente con políticas comunitarias permitidas); el formato ONNX permite otros runtimes ONNX, aunque no se documentan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Microduck side roll (MLeggiero) | Política RL para voltereta lateral | no disponible | no aplica | ~98 % en simulación | Apache 2.0 | Hugging Face, 62 descargas |
| Primera voltereta lateral de Microduck (xinhuagu) | Política RL para voltereta lateral | no disponible | no aplica | no disponible | no disponible | Repositorio `my-microduck-journal` en GitHub |
| Base training code de Pollen Robotics | Código base de entrenamiento RL | no disponible | no aplica | no disponible | no disponible | GitHub `pollen-robotics/microduck` |

No se dispone de datos suficientes para una comparativa numérica con otras políticas del mismo robot; los datos de parámetros, contexto y rendimiento de las alternativas no están publicados en la información disponible.

## Limitaciones y advertencias

- Solo se ha probado en simulación: nunca se ha ejecutado en un Microduck real, por lo que el rendimiento en hardware es desconocido.
- En cada voltereta la cabeza y el cuerpo golpean el suelo; la protección contra caídas del robot está desactivada mientras se ejecuta, así que se recomienda usar una colchoneta gruesa y mantener un medio para cortar la alimentación.
- Requiere una versión reciente del software del robot con políticas comunitarias permitidas.
- No puede caminar: debe añadirse como skill y no cargarse en el slot `walk`.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Sesgos conocidos: no disponible.
- Restricciones de licencia: la política es Apache 2.0 (uso comercial permitido); sin embargo, el vídeo asociado muestra modelos 3D de Pollen Robotics y está bajo CC BY-NC-SA 4.0, por lo que no puede reutilizarse comercialmente.
- Caveat para producción: al no existir validación en hardware, no debe desplegarse en un robot físico sin pruebas previas y medidas de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/MLeggiero/microduck-side-roll
- Robot Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Modelos de servo (Rhoban): https://github.com/Rhoban/bam
- Primera voltereta lateral de Microduck (xinhuagu): https://github.com/xinhuagu/my-microduck-journal
- Licencia CC BY-NC-SA 4.0 del vídeo: https://creativecommons.org/licenses/by-nc-sa/4.0/

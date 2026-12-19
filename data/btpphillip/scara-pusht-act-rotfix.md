# btpphillip/scara-pusht-act-rotfix

## Resumen

`scara-pusht-act-rotfix` es un modelo de política robótica basado en ACT (Action Chunking with Transformers) publicado por el usuario btpphillip en Hugging Face dentro de la librería LeRobot. Su propósito es controlar un brazo robótico SCARA de dos ejes construido con motores NEMA17 y placas step_servo (RP2040 + TMC2209 + MT6701) que emulan servos seriales Feetech STS3215, ejecutando la tarea Push-T (empujar un objeto en forma de T hasta una posición objetivo).

El modelo se entrenó durante 60.000 pasos con 93 episodios de demostración, un chunk de acciones de 100 pasos y aumentación de imágenes, incorporando una corrección de rotación en el hombro ("rotfix"). Ocupa aproximadamente 0,2 GB con 51.660.418 parámetros en formato safetensors y se distribuye bajo licencia MIT.

Su relevancia es acotada: no es un modelo de lenguaje generalista, sino un checkpoint de robótica de propósito específico para un montaje hardware concreto. Resulta útil como referencia reproducible de entrenamiento de ACT con LeRobot en un brazo SCARA de bajo coste, y como ejemplo de integración de actuadores paso a paso emulando el bus Feetech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.660.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acciones de 100 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT, un transformer de imitación que predice fragmentos (chunks) de 100 acciones a partir de observaciones visuales y del estado del robot. La entrada visual es una cámara cenital (iPhone con Camo) a 640x360 y 15 fps, y el estado y la acción se expresan como posición x, y del empujador en milímetros en el marco del brazo.

El entrenamiento se realizó con LeRobot sobre 93 episodios, 60.000 pasos y aumentación de imágenes, con una corrección de rotación en el hombro. El montaje hardware es un SCARA de dos ejes con motores NEMA17 (direct-drive/geared) y placas step_servo que emulan el protocolo Feetech STS3215, de modo que LeRobot puede controlarlo con su código de bus Feetech estándar. No se detalla en la información disponible el número total de tokens, la composición del dataset ni si se aplicó RLHF o DPO (no aplica en este tipo de modelo).

## Capacidades

- Generación de acciones robóticas para la tarea Push-T: predice secuencias de 100 pasos del empujador en coordenadas x, y (mm).
- Imitación visual: consume imágenes cenitales de 640x360 a 15 fps junto con el estado del robot.
- Control de un brazo SCARA de dos ejes mediante bus serial emulado (Feetech STS3215).
- Ejecución de tareas de empuje de precisión con un objeto en forma de T.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de imitación robótica: sirve como checkpoint de referencia para replicar el entrenamiento de ACT con LeRobot sobre un SCARA de dos ejes y validar la corrección de rotación del hombro.
- Control de un brazo SCARA de bajo coste en laboratorio: el modelo puede desplegarse sobre el montaje NEMA17 + step_servo para ejecutar Push-T en entornos de investigación con hardware asequible.
- Evaluación de aumentación de imágenes en políticas de imitación: al haberse entrenado con aumentación, permite comparar su efecto frente a checkpoints sin aumentación en la misma tarea.
- Integración con el bus Feetech de LeRobot: al emular los servos STS3215, el modelo se conecta directamente al código de bus estándar de LeRobot sin adaptadores personalizados.
- Punto de partida para fine-tuning en tareas de empuje: los 51,6 M de parámetros y el formato safetensors facilitan reentrenar o adaptar la política a variantes de Push-T o a otros objetos.
- Docencia y prototipado en robótica: ejemplo completo y documentado de pipeline cámara + estado + política ACT + actuadores paso a paso para cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica de forma cualitativa que el modelo "tiende a quedarse corto respecto al objetivo" (tends to stop short of the target).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (repo de 0,2 GB), la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: LeRobot (librería nativa del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scara-pusht-act-rotfix | 51,66 M | chunk de 100 pasos | Push-T en SCARA de 2 ejes | MIT | Hugging Face (btpphillip) |
| Otros checkpoints ACT de LeRobot | no disponible | no disponible | imitación robótica genérica | variable | Hugging Face |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | no disponible | imitación robótica | variable | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Tendencia a quedarse corto respecto al objetivo en la tarea Push-T, según la propia model card.
- Entrenado con solo 93 episodios y para un montaje hardware muy concreto (SCARA NEMA17 + step_servo + cámara iPhone cenital); no es transferible sin reentrenamiento a otros brazos, cámaras o tareas.
- Sin capacidades lingüísticas ni de propósito general; no debe usarse como modelo de texto.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no genera lenguaje.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- El checkpoint corresponde a un paso concreto (060000) del run `act_pusht150_rotfix_aug_2026-12-06`; versiones posteriores o anteriores pueden comportarse de forma distinta.
- En producción robótica debe validarse el comportamiento en el hardware real, ya que no hay métricas cuantitativas de éxito publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/btpphillip/scara-pusht-act-rotfix
- LeRobot (librería): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot

# btpphillip/scara-pusht-act-110ep-BAD

## Resumen

`scara-pusht-act-110ep-BAD` es un modelo de política robótica basado en ACT (Action Chunking with Transformers) publicado por el usuario `btpphillip` en Hugging Face bajo la librería LeRobot. Está entrenado para resolver la tarea Push-T con un brazo robótico SCARA de dos ejes construido con motores paso a paso NEMA17, placas step_servo (RP2040 + TMC2209 + MT6701) que emulan servos seriales Feetech STS3215, y una cámara cenital (iPhone con Camo) a 640x360 y 15 fps. El estado y la acción son la posición x, y del empujador en milímetros en el marco del brazo.

El propio autor lo marca explícitamente como **no recomendado**: fue entrenado durante 80 000 pasos antes de descubrir que los episodios 60-109 tenían un motor del hombro desfasado una revolución (36 grados), de modo que la mitad de los datos de entrenamiento son incorrectos. Se conserva únicamente como registro histórico. El autor remite al modelo `act_pusht150_110ep_aug_2026-12-05`, checkpoint 080000, como sustituto válido.

El modelo tiene 51 660 418 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors. No es un modelo de lenguaje: es una política de imitación para control robótico, por lo que muchas de las filas habituales de una ficha de LLM (contexto, idiomas, cuantización) no aplican o no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con encoder visual y decoder transformer |
| Parámetros totales | 51 660 418 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de la política no especificada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Tarea | Push-T (empuje de objeto en forma de T) |
| Entrada de estado/acción | posición x, y del empujador en mm (marco del brazo) |
| Entrada visual | cámara cenital iPhone (Camo), 640x360, 15 fps |
| Pasos de entrenamiento | 80 000 |
| Episodios de entrenamiento | 110 (episodios 60-109 con datos erróneos) |

## Arquitectura y entrenamiento

El modelo implementa ACT (Action Chunking with Transformers), una política de imitación que predice secuencias de acciones (chunks) a partir de observaciones visuales y de estado. La arquitectura combina un backbone de visión para procesar la imagen cenital de 640x360 con un decoder transformer que genera las acciones de control del empujador en coordenadas x, y del marco del brazo. El entrenamiento se realizó con LeRobot sobre un SCARA de dos ejes con motores NEMA17 direct-drive/geared, cada uno con una placa step_servo (RP2040 + TMC2209 + MT6701) que emula un servo serial Feetech STS3215, permitiendo que LeRobot use su código estándar de bus Feetech sin modificaciones.

El entrenamiento constó de 80 000 pasos sobre 110 episodios de la tarea Push-T. El defecto crítico es que los episodios 60-109 se grabaron con un motor del hombro desfasado una revolución (36 grados), por lo que aproximadamente la mitad del dataset contiene acciones y estados inconsistentes con la cinemática real del brazo. Esto degrada la política resultante y motiva la advertencia del autor de no utilizarlo. No se documentan técnicas de RLHF, DPO ni aumentación de datos en esta versión; el autor menciona una variante posterior con aumentación (`act_pusht150_110ep_aug_2026-12-05`) como reemplazo.

## Capacidades

- Control robótico de imitación para la tarea Push-T: predice acciones de empuje en coordenadas x, y del marco del brazo a partir de observaciones visuales y de estado.
- Procesamiento de imagen cenital de 640x360 a 15 fps como entrada visual.
- Generación de chunks de acción (action chunking) para reducir el efecto de errores acumulados en el control.
- Integración nativa con LeRobot y con el bus serial Feetech emulado por las placas step_servo.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.
- No dispone de capacidades de visión general, audio ni generación de texto.

## Casos de uso

- Registro histórico de experimentos: el modelo sirve como referencia documental de un fallo de calibración en la captura de datos (episodios 60-109 con el hombro desfasado 36 grados), útil para auditar pipelines de recogida de datos en robótica.
- Diagnóstico de pipelines de imitación: permite estudiar cómo datos con offsets cinemáticos sistemáticos degradan el rendimiento de ACT y calibrar la tolerancia a errores de anotación.
- Reproducción de experimentos en LeRobot: al estar en formato safetensors y librería lerobot, puede cargarse con el código estándar para verificar el comportamiento defectuoso frente a la variante corregida.
- Comparación de checkpoints: sirve como línea base negativa para medir la mejora de `act_pusht150_110ep_aug_2026-12-05` frente a una política entrenada con datos parcialmente corruptos.
- Docencia y formación en robótica: ejemplo real de por qué la calibración de sensores y la verificación de episodios son críticas antes de entrenar políticas de imitación.
- No se recomienda su uso en producción ni en despliegue real sobre hardware, tal como indica el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta tasas de éxito de la tarea Push-T ni métricas de evaluación para este checkpoint, y explícitamente lo desaconseja por el defecto de datos descrito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos safetensors en fp32 (≈0,2 GB de repositorio), la huella en memoria es pequeña y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100 indistintamente).
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: LeRobot (librería nativa del modelo); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles. La captura de cámara opera a 15 fps (640x360), pero no se reportan tiempos de inferencia de la política.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Estado |
|---|---|---|---|---|
| `btpphillip/scara-pusht-act-110ep-BAD` | 51,7 M | Push-T (SCARA) | MIT | No recomendado (datos defectuosos) |
| `act_pusht150_110ep_aug_2026-12-05` (checkpoint 080000) | no disponible | Push-T (SCARA) | no disponible | Recomendado por el autor como reemplazo |
| Otras políticas ACT de LeRobot para Push-T | no disponible | Push-T | no disponible | No disponible en la información |

La única alternativa concreta citada por el autor es `act_pusht150_110ep_aug_2026-12-05`, checkpoint 080000, que corrige el problema de calibración y añade aumentación de datos. No se dispone de datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- Modelo explícitamente no recomendado por el autor: los episodios 60-109 se grabaron con un motor del hombro desfasado una revolución (36 grados), por lo que aproximadamente la mitad de los datos de entrenamiento son incorrectos.
- Riesgo de comportamiento errático en despliegue real: las acciones aprendidas pueden ser inconsistentes con la cinemática del brazo.
- Sesgos de datos: el offset sistemático de calibración introduce un sesgo direccional en las predicciones de acción.
- Restricciones de licencia: MIT permite uso comercial, pero el estado defectuoso del modelo desaconseja cualquier uso en producción.
- Limitaciones de alcance: es una política específica para Push-T con un SCARA de dos ejes y cámara cenital; no generaliza a otras tareas, brazos ni configuraciones de cámara.
- Sin capacidades lingüísticas ni de contexto: no aplica el análisis habitual de idiomas, ventana de contexto o cuantización de LLM.
- Caveat de producción: usar la variante corregida `act_pusht150_110ep_aug_2026-12-05` (checkpoint 080000) en lugar de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/btpphillip/scara-pusht-act-110ep-BAD
- LeRobot (librería): https://github.com/huggingface/lerobot
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.

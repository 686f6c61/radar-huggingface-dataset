# langpeu/omx_qr_pick_smolvla_ep90

## Resumen

`langpeu/omx_qr_pick_smolvla_ep90` es una política de control robótico (visión-lenguaje-acción, VLA) afinada a partir de `lerobot/smolvla_base` para una tarea concreta de *order picking* sobre un brazo ROBOTIS OMX-AI: recoger un cubo con código QR de una celda concreta de una cuadrícula y depositarlo en una caja. El autor es el usuario de Hugging Face `langpeu`, que publica el modelo bajo licencia Apache 2.0 con 450.046.176 parámetros (unos 450 M) y un repositorio de 0,9 GB en formato safetensors para la librería LeRobot.

El modelo no es un LLM de propósito general: es una política de imitación entrenada con 90 episodios de demostración (30 por cada una de las celdas 1, 2 y 4) durante 20.000 pasos con batch 16 y tasa de aprendizaje 1e-4, sobre una RTX 4080. Recibe como entrada el estado articular de 6 grados de libertad y tres cámaras a 640×480, y emite como salida objetivos articulares de 6 dimensiones con *action chunking* de 50 pasos.

Su relevancia es práctica: demuestra que un modelo VLA compacto (~450 M de parámetros) puede alcanzar un 85 % de éxito global en una tarea de manipulación real con instrucciones en lenguaje natural por celda, ejecutándose en hardware de consumo y desplegable mediante LeRobot 0.6.1/0.7.0 con inferencia remota y RTC. Es un ejemplo reproducible de *fine-tuning* de SmolVLA para automatización de picking en laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción derivada de `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | instrucciones de tarea en inglés (frases de picking por celda); idiomas generales no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,9 GB, librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, la política SmolVLA de LeRobot que combina un codificador visual, un codificador de lenguaje para la instrucción de tarea y un cabezal de acciones que predice secuencias de comandos articulares. La entrada son 6 valores de `observation.state` (posición articular) más tres cámaras RGB a 640×480 (`camera1` superior, `camera2` en la muñeca, `camera3` lateral). La salida son 6 objetivos articulares (`shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_roll`, `gripper`) con un *action chunk* de 50 pasos (`n_action_steps` = 50).

El entrenamiento es de imitación supervisada sobre el dataset `langpeu/omx_qr_pick_v1`, con los episodios 0 a 89 (90 episodios, 30 por celda). Se usaron batch 16, 20.000 pasos y tasa de aprendizaje 1e-4, en LeRobot 0.6.1 sobre una RTX 4080. La instrucción de tarea se condiciona mediante frases del tipo "Pick up the cube in slot N and put it in the box", lo que permite dirigir el objetivo a la celda 1, 2 o 4. No se documentan en la información disponible fases de RLHF, DPO ni innovaciones de decodificación especulativa; el rasgo técnico destacable es el uso de *action chunking* de 50 pasos para producir trayectorias suaves y el despliegue con inferencia remota y RTC en LeRobot 0.7.0.

## Capacidades

- Control robótico de manipulación: genera comandos articulares de 6 GDL para un brazo ROBOTIS OMX-AI.
- Condicionamiento por lenguaje natural: selecciona la celda objetivo según la frase de tarea ("slot 1", "slot 2", "slot 4").
- Percepción multi-cámara: integra tres vistas RGB a 640×480 (superior, muñeca, lateral).
- Ejecución de trayectorias con *action chunking* de 50 pasos para movimientos continuos.
- Tarea de *order picking*: recoger un cubo con QR y depositarlo en una caja.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni visión general; es una política especializada, no un modelo de lenguaje.

## Casos de uso

- Automatización de picking en laboratorio: el modelo ejecuta la secuencia de recogida y depósito en celdas concretas con un 85 % de éxito global, adecuado para prototipos de almacén a pequeña escala.
- Clasificación por código QR en línea de montaje: al condicionar la instrucción por celda, se puede integrar en una rutina que seleccione el cubo correcto según la orden de pedido.
- Investigación en VLA compactos: sirve como referencia reproducible de *fine-tuning* de SmolVLA con 90 episodios y hardware de consumo (RTX 4080).
- Pruebas de despliegue LeRobot: útil para validar pipelines de inferencia remota con RTC en LeRobot 0.7.0 sobre un brazo OMX-AI real.
- Benchmark de manipulación: su tabla de éxito por celda (95 %, 70 %, 90 %) permite comparar variantes de datos y configuraciones de entrenamiento.
- Formación y demos: ejemplo didáctico de condicionamiento por lenguaje en robótica de manipulación con tres cámaras y estado articular.

## Benchmarks y rendimiento

Resultados publicados por el autor (misma configuración: 90 episodios, batch 16, 20.000 pasos; 20 intentos por celda sin reintentos; 2026-11-15, LeRobot 0.7.0 con inferencia remota y RTC):

| Celda | Éxito | Intentos |
|---|---|---|
| slot1 | 95 % (19/20) | 20 |
| slot2 | 70 % (14/20) | 20 |
| slot4 | 90 % (18/20) | 20 |
| Global | 85 % (51/60) | 60 |

Tiempo medio por intento: 11,3 segundos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a una política de control.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (fp32/bf16) el peso ronda 0,9–1,8 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: RTX 4080 (16 GB), suficiente para batch 16 y 20.000 pasos.
- GPU recomendadas para inferencia: RTX 4080/4090 o superiores; también A100/H100 si se requiere servir varias políticas en paralelo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, aunque el dato exacto de VRAM no está publicado.
- Opciones de despliegue: LeRobot (0.6.1 para entrenamiento, 0.7.0 para inferencia remota con RTC); se invoca con `--policy.path=langpeu/omx_qr_pick_smolvla_ep90`.
- Latencia y throughput: 11,3 s por intento de picking completo (medido por el autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `langpeu/omx_qr_pick_smolvla_ep90` | 450 M | no aplica | Picking QR en OMX-AI | Apache 2.0 | Hugging Face (60 descargas) |
| `lerobot/smolvla_base` | no disponible en la información | no aplica | VLA base multi-tarea | no disponible en la información | Hugging Face |
| Otras políticas VLA de LeRobot (p. ej. variantes de SmolVLA afinadas) | variable | no aplica | Manipulación | variable | Hugging Face |

No se dispone de datos de rendimiento comparables de alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización estrecha: solo realiza la tarea de picking QR en las celdas 1, 2 y 4; no generaliza a otras celdas ni objetos sin reentrenamiento.
- Rendimiento desigual: la celda 2 cae al 70 % frente al 95 % de la celda 1, lo que indica sensibilidad a la posición y posible escasez de datos o variabilidad de la escena.
- Dependencia del *setup*: requiere el mismo brazo (OMX-AI), los mismos nombres de cámara (`camera1`, `camera2`, `camera3`) y la misma resolución (640×480); cambios de calibración o iluminación pueden degradar el éxito.
- Dataset pequeño: 90 episodios (30 por celda) limitan la robustez ante perturbaciones; riesgo de sobreajuste a las condiciones de recogida.
- Idiomas: las instrucciones de tarea están en inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación en producción recae en el integrador.
- Sin benchmarks estándar de lenguaje: no debe evaluarse como LLM; su métrica es la tasa de éxito física.
- Riesgo de alucinación en el sentido de acciones erróneas: puede ejecutar trayectorias incorrectas sin señal de confianza explícita, por lo que se recomienda supervisión y límites de seguridad en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/langpeu/omx_qr_pick_smolvla_ep90
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/langpeu/omx_qr_pick_v1
- LeRobot (librería): https://github.com/huggingface/lerobot

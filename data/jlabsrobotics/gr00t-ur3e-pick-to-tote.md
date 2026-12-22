# jLabsRobotics/Gr00t-UR3e-Pick-to-Tote

## Resumen

Gr00t-UR3e-Pick-to-Tote es una política visión-lenguaje-acción (VLA) desarrollada por jLabsRobotics mediante ajuste fino de NVIDIA GR00T N1.7-3B. Su tarea es concreta: recoger un cartón de una mesa con una ventosa de vacío y depositarlo en una caja (tote), sobre un brazo Universal Robots UR3e simulado con pinza OnRobot VGC10 en NVIDIA Isaac Sim 6.2. El modelo parte de los 3.144 millones de parámetros del modelo base, del cual se entrenan 1.620 millones (cabeza de acción y proyectores), manteniendo congelados el modelo de lenguaje y el codificador de imagen.

Es relevante porque demuestra un flujo completo de imitación robótica: datos de teleoperación recogidos con un brazo líder impreso en 3D (J-bot), ajuste fino de una política VLA y despliegue en un Jetson AGX Thor. El modelo alcanza un 92,5 % de éxito (111/120) en bucle cerrado en Isaac Sim con cartones no vistos durante el entrenamiento, con un tiempo mediano de 12,6 segundos por intento.

Se trata de un modelo de simulación: no se ha probado en un robot real. La arquitectura es la del modelo base GR00T N1.7, con una cabeza de acción basada en transformer de difusión con flow matching que genera 40 pasos de acción (1,33 s a 30 Hz) por inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en NVIDIA GR00T N1.7 (transformer de difusión con flow matching para la cabeza de acción) |
| Parametros totales | 3.144.016.000 (3,14 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (libreria gr00t) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T N1.7-3B: un codificador de imagen y un modelo de lenguaje congelados que procesan dos cámaras RGB (overhead y muñeca) junto con la instrucción en lenguaje natural, y una cabeza de acción entrenada que es un transformer de difusión con flow matching. La cabeza produce 40 pasos de acción futuros para 6 articulaciones del brazo (relativas a las articulaciones actuales) y un comando absoluto de vacío, con una frecuencia de 30 Hz.

El ajuste fino se realizó sobre el dataset jLabsRobotics/UR3e-pick-n-place-sim-v2, compuesto por demostraciones teleoperadas con una única instrucción y saltos de comando suavizados; el 10 % de los episodios se reservó para validación. Se entrenaron la cabeza de acción y los proyectores con pérdida de flow matching ponderada (el vacío cuenta el doble y los pasos 17-40 tienen la mitad de peso, ya que en evaluación solo se ejecutan los 16 primeros), optimizador AdamW con tasa de aprendizaje 1e-4, calendario coseno con 5 % de warm-up, batch 32 en bf16, hasta 20.000 pasos con parada temprana, y media móvil exponencial de pesos (0,999). La aumento de datos incluyó variación de color en ambas cámaras.

## Capacidades

- Generación de acciones robóticas de pick-and-place: recoger un cartón con ventosa y depositarlo en una caja a la derecha del robot.
- Control de brazo de 6 articulaciones mediante objetivos de articulación relativos a 30 Hz.
- Control de ventosa de vacío (comando binario absoluto, activo por encima de 0,5).
- Percepción visual con dos cámaras RGB de 640 × 480 a 30 fps (sin profundidad).
- Condicionamiento por instrucción en lenguaje natural (una frase fija en inglés).
- Generalización a variaciones de superficie de mesa, color de caja, iluminación y pose de cámara (±3 mm y ±1° por layout).
- Ejecución en bucle cerrado: ejecuta los primeros 16 pasos de cada respuesta de 40 y vuelve a consultar.
- No dispone de tool calling, agentes multi-paso, capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Automatización de pick-and-place en almacén simulado: el modelo puede controlar un UR3e con ventosa para mover cartones de una mesa a una caja, con un 92,5 % de éxito en bucle cerrado y tiempos de 8-20 s por intento, adecuado para validar layouts de célula antes de invertir en hardware.
- Generación de datos sintéticos para entrenamiento: al ejecutarse en Isaac Sim 6.2 con variaciones aleatorias de mesa, caja, luz y cámaras, puede usarse para producir trayectorias etiquetadas que alimenten otros modelos de imitación.
- Pruebas de robustez de percepción: las dos cámaras RGB (overhead D435 y muñeca D405) con perturbaciones de montaje permiten evaluar cómo afectan errores de calibración de ±3 mm y ±1° al éxito de la tarea.
- Benchmark de políticas VLA en robótica: sirve como referencia reproducible en simulación para comparar ajustes finos de GR00T N1.7 sobre la misma tarea y dataset.
- Despliegue en borde con Jetson AGX Thor: el modelo fue entrenado y servido desde un Jetson AGX Thor, por lo que es un caso práctico de inferencia VLA en hardware embebido con 3,14 B de parámetros.
- Validación de flujos de teleoperación con brazo líder: permite cerrar el ciclo entre demos grabadas con J-bot, ajuste fino y evaluación en simulación antes de trasladar la política a un robot real.
- Investigación en imitación con flow matching: la ponderación de la pérdida (vacío ×2, pasos 17-40 ×0,5) y la ejecución de solo 16 pasos ofrecen un ejemplo concreto de diseño de entrenamiento para control de frecuencia fija.

## Benchmarks y rendimiento

| Modelo | Entorno | Cartones no vistos | Éxito | Rango 95 % |
|---|---|---|---|---|
| clean_v2 (este modelo) | Isaac Sim, bucle cerrado | Sí | 111 / 120 (92,5 %) | 86 – 96 % |
| clean_v1 (versión anterior) | Isaac Sim, bucle cerrado | Sí | 35 / 40 (88 %) | 74 – 95 % |

El autor indica que los rangos se solapan, por lo que el test no demuestra superioridad estadística de clean_v2 sobre clean_v1; lo que cambia es el tipo de fallo. Tiempo mediano de un intento exitoso: 12,6 s (la mayoría entre 8 y 20 s), comparable a las demostraciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 12,6 GB en safetensors, lo que da una cota inferior del espacio de pesos en precisión de almacenamiento.
- GPU recomendadas: no se especifican; el modelo fue entrenado y servido desde un NVIDIA Jetson AGX Thor.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: servidor de Isaac-GR00T (`gr00t/eval/run_gr00t_server.py`) o la clase `Gr00tPolicy` en Python, con la librería `gr00t` y el commit `83485ee` de Isaac-GR00T (versiones anteriores pueden rechazar los ficheros del procesador).
- Latencia y throughput: no disponible; el control opera a 30 Hz y ejecuta 16 de los 40 pasos generados por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gr00t-UR3e-Pick-to-Tote (este) | 3,14 B (1,62 B entrenados) | no disponible | Pick-and-place UR3e + ventosa en Isaac Sim | nvidia-open-model-license | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3,14 B | no disponible | Política VLA general de robótica | nvidia-open-model-license | Hugging Face |
| clean_v1 (versión anterior de este modelo) | 3,14 B | no disponible | Pick-and-place UR3e + ventosa en Isaac Sim | nvidia-open-model-license | No disponible como repo independiente en la información proporcionada |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: no se ha ejecutado en un robot real; el éxito del 92,5 % corresponde a Isaac Sim 6.2.
- Tarea única: solo ejecuta pick-and-place de un cartón a una caja con la instrucción fija en inglés; no es un modelo generalista.
- Convención de articulaciones: los ángulos son los del brazo líder J-bot, no el cero del UR3e; hay que aplicar el desplazamiento [0, −90°, 0, −90°, 0, 0] o se envían ángulos incorrectos.
- Dependencia de versión: requiere Isaac-GR00T en el commit `83485ee`; checkouts más antiguos pueden rechazar los ficheros del procesador.
- Idiomas: solo inglés.
- Percepción: cámaras RGB sin profundidad; la ventosa se modela como articulación de succión que solo sostiene el cartón si la copa está sellada sobre una cara.
- Licencia: nvidia-open-model-license; revisar sus términos antes de uso comercial.
- Riesgo de alucinación: no aplica en el sentido de texto libre, pero la política puede generar trayectorias inválidas ante layouts fuera de la distribución de entrenamiento.
- Sesgos: no disponibles en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jLabsRobotics/Gr00t-UR3e-Pick-to-Tote
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/jLabsRobotics/UR3e-pick-n-place-sim-v2
- Repositorio Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

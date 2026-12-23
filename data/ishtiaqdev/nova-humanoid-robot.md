# Ishtiaqdev/Nova-Humanoid-Robot

## Resumen

Nova-Humanoid-Robot es un conjunto de políticas de control para NOVA-1, un robot humanoide simulado original de 42,2 kg, 1,46 m de altura y 19 motores, desarrollado por Ishtiaq Ahmed (usuario Ishtiaqdev en Hugging Face). El modelo resuelve el problema de la locomoción bípeda y la recuperación tras caídas mediante aprendizaje por refuerzo: las políticas se entrenaron desde cero con una implementación de PPO escrita a mano sobre el simulador de física GPU Genesis, con 4.096 robots en paralelo y una única RTX 5070 Ti.

El repositorio contiene cuatro políticas especializadas: `walk` (caminar, correr, girar, saltar, subir y bajar escaleras y rampas), `leap` (salto hacia delante), `squat` (sentadilla profunda) y `getup` (tumbarse y levantarse). Cada política emite 19 desplazamientos de posición articular a 50 Hz, seguidos por un bucle PD a 200 Hz. Es relevante ahora porque demuestra que es viable entrenar controladores de locomoción humanoide complejos en hardware de consumo, aunque el trabajo es exclusivamente de simulación y no se ha validado en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de redes neuronales para control motor (aprendizaje por refuerzo, PPO); arquitectura interna de la red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica) |
| Licencia | MIT |
| Formato de pesos | safetensors y TorchScript (`.torchscript.pt`) |

Datos adicionales del repositorio: pipeline `robotics`, librería `pytorch`, tamaño del repo 0,0 GB, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El sistema se compone de cuatro políticas entrenadas con PPO (Proximal Policy Optimization) en el simulador Genesis con física acelerada por GPU. El entrenamiento se realizó desde cero con 4.096 instancias del robot en paralelo sobre una RTX 5070 Ti. El robot NOVA-1 se describe en el fichero `nova1.xml` y tiene 42,2 kg, 1,46 m y 19 motores.

Las políticas `walk`, `leap` y `squat` reciben un vector de observación de 230 valores; `getup` recibe 70. La observación de 230 valores incluye, en este orden: velocidad lineal de la base (x2), velocidad angular de la base (x0,25), dirección de la gravedad, comando de velocidad, comando de altura, modo, marcha, frecuencia y ciclo de paso, reloj de marcha, comando de salto, posiciones articulares menos la pose de reposo, velocidades articulares (x0,05), última acción y un escaneo de altura de 16x9. Cada política genera 19 desplazamientos de posición articular a 50 Hz que un bucle PD a 200 Hz transforma en pares motores. Los ficheros `*_config.json` contienen las ganancias de control, la escala de acción y los rangos de comando.

## Capacidades

- Locomoción bípeda: caminar y correr entre 0,3 y 2,4 m/s, girar, saltar, subir y bajar escaleras de hasta 26 cm y rampas.
- Salto hacia delante especializado (`leap`): 0,73 m de distancia media.
- Sentadilla profunda (`squat`).
- Recuperación tras caída (`getup`): tumbarse y volver a levantarse.
- Control por comandos de velocidad, altura, marcha, frecuencia y salto.
- Percepción proprioceptiva y de altura del terreno mediante el escaneo de 16x9.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en locomoción bípeda: usar las políticas como línea base o punto de partida para experimentos de PPO en Genesis con hardware de consumo, dado que el entrenamiento completo cabe en una RTX 5070 Ti.
- Simulación de robots humanoides en entornos con escaleras y rampas: la política `walk` permite validar diseños mecánicos (masas, longitudes, límites articulares) antes de fabricar un prototipo físico.
- Desarrollo de controladores de recuperación: la política `getup` sirve para estudiar estrategias de levantamiento tras caídas aleatorias, con 64/64 éxitos en simulación.
- Benchmarking de simuladores de física GPU: el conjunto de pruebas (velocidad, escaleras, salto, levantamiento) con 64 robots aleatorizados y semillas no usadas en desarrollo es un protocolo reproducible para comparar Genesis con otros simuladores.
- Educación y divulgación en robótica: el código de carga en PyTorch y los ficheros de configuración permiten demostrar un pipeline completo de RL a control articular en un curso o taller.
- Pruebas de robustez de políticas: evaluar la sensibilidad a perturbaciones (caídas aleatorias, escalones de 24-26 cm) antes de transferir a hardware, aunque la transferencia sim-to-real no está demostrada.

## Benchmarks y rendimiento

Resultados publicados en la model card, en simulación con 64 robots aleatorizados por prueba y semillas nunca usadas en desarrollo:

| Prueba | Resultado |
|---|---|
| Caminar y correr, 0,3 a 2,4 m/s | 0 de 64 caídas |
| Escaleras de 26 cm, subida y bajada | 64/64 [94-100 %] |
| Salto hacia delante | 0,73 m [0,71, 0,75], 64/64 erguidos |
| Levantarse tras caída aleatoria | 64/64 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Entrenamiento: una RTX 5070 Ti con 4.096 robots en paralelo en Genesis (dato del autor); VRAM exacta no disponible.
- Inferencia: no disponible; el tamaño del repo es 0,0 GB y las políticas son redes pequeñas, por lo que cabe en cualquier GPU consumer, aunque no se especifica VRAM mínima.
- GPU recomendadas: no disponible; el autor solo menciona la RTX 5070 Ti para entrenamiento.
- Despliegue: carga directa en PyTorch (`policy.load("walk.safetensors")`) o mediante los ficheros TorchScript originales; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a robótica).
- Latencia y throughput: no disponibles; la política se ejecuta a 50 Hz y el bucle PD a 200 Hz.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, existen políticas de locomoción humanoide en simulación como las de Unitree, Berkeley Humanoid o Humanoid-Gym, pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el modelo nunca se ha ejecutado en un robot físico; no hay validación sim-to-real.
- Tasa de éxito del entrenamiento: tres de cuatro ejecuciones de entrenamiento pasaron; una se atascó en escaleras de 24 cm.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- Limitaciones de contexto o idioma: no aplica.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; sin restricciones adicionales conocidas.
- Caveat para producción: cualquier uso en hardware real requiere validación previa, ya que las métricas provienen exclusivamente del simulador Genesis.

## Enlaces

- Hugging Face: https://huggingface.co/Ishtiaqdev/Nova-Humanoid-Robot
- GitHub del autor: https://github.com/ishtiaq-ahmed-dev
- Simulador Genesis: no se proporciona enlace en la información disponible
- Paper: no disponible

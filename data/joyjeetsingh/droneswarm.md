# Joyjeetsingh/droneswarm

## Resumen

`Joyjeetsingh/droneswarm` es un repositorio de artefactos de investigación publicado por Joyjeet Singh que acompaña al artículo "Simulator-to-Simulator Gap of Learned Quadrotor Swarms" (arXiv:2612.34739). No es un modelo de lenguaje, sino un conjunto de 226 políticas de control entrenadas con aprendizaje por refuerzo (PPO) para enjambres de cuadricópteros de entre 2 y 16 drones, junto con las curvas de entrenamiento, las puntuaciones de evaluación y las grabaciones de vuelo que sustentan los resultados del paper.

Cada política es una red neuronal pequeña compartida por todos los drones del enjambre: cada dron observa su objetivo, su velocidad, su última orden y sus dos vecinos más cercanos, y emite una orden de velocidad. El entrenamiento se realiza en un simulador de masas puntuales y la evaluación se lleva a cabo en `gym-pybullet-drones` con el modelo Crazyflie 2.x, lo que permite medir la brecha de transferencia entre simuladores (sim-to-sim) en condiciones controladas de tamaño de enjambre, aleatorización de dominio, efecto downwash y tareas (formación, persecución y obstáculos).

Su relevancia es metodológica: ofrece un banco reproducible de políticas y resultados para estudiar cómo se degrada el rendimiento de controladores aprendidos al cambiar de simulador, un paso previo imprescindible antes de plantear cualquier despliegue en hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña Actor-Critic compartida entre todos los drones (observaciones: objetivo, velocidad, última orden y 2 vecinos más cercanos; salida: orden de velocidad) |
| Parámetros totales | No disponible (no se especifica el número de parámetros de la red) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de control, no de lenguaje) |
| Tipos de cuantización | No disponible; se mencionan políticas "ternary-aware" en `runs_q/` y pesos en float32 salvo indicación en la carpeta |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, float32 por defecto) |

## Arquitectura y entrenamiento

La política es una red Actor-Critic pequeña con arquitectura no detallada en la model card. Todas las unidades del enjambre comparten los mismos pesos, de modo que el control es descentralizado y homogéneo. La observación de cada dron incluye su objetivo, su vector de velocidad, su última orden emitida y la información de sus dos vecinos más próximos; la acción es una orden de velocidad que, en el simulador de prueba, se convierte en velocidades de motor mediante un controlador PID.

El entrenamiento emplea PPO en un simulador de masas puntuales durante 300 actualizaciones de aproximadamente 48.000 pasos cada una. El repositorio cubre varias condiciones experimentales: estudio principal con 2 a 16 drones, con y sin aleatorización de dominio, 5 semillas por configuración; variantes con downwash y downwash aleatorizado; políticas entrenadas contra un simulador reajustado a un dron de bajo empuje; condiciones de aglomeración fija (bloques de 4 drones) y espaciado fijo; una variante de comandos más rápidos descartada del paper; políticas ternary-aware; y tareas de formación, persecución y obstáculos. La evaluación se realiza en `gym-pybullet-drones` (commit `a997b05`, Crazyflie 2.x).

## Capacidades

- Control descentralizado de enjambres de cuadricópteros de 2 a 16 drones mediante una política compartida.
- Generación de órdenes de velocidad a partir de observaciones locales (objetivo, velocidad propia, última orden y dos vecinos).
- Navegación en tareas de formación, persecución y esquiva de obstáculos (carpeta `runs_tasks/`).
- Modelado del efecto downwash entre drones, con variantes entrenadas con downwash fijo y aleatorizado.
- Políticas ternary-aware para estudiar restricciones de cuantización en la política.
- Evaluación sim-to-sim reproducible mediante puntuaciones registradas en ambos simuladores (`eval*.json`).
- Reproducción de vuelos mediante `replay/flights.json` y la página de replay del repositorio de código.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en sim-to-sim: comparar el rendimiento de una política entre el simulador de entrenamiento (masas puntuales) y `gym-pybullet-drones` para cuantificar la brecha de transferencia antes de abordar el sim-to-real.
- Estudio de escalado de enjambres: analizar cómo varía la puntuación de las políticas al pasar de 2 a 16 drones usando las 5 semillas disponibles por configuración.
- Análisis de robustez a dinámicas no modeladas: evaluar políticas entrenadas con y sin downwash en el simulador de prueba para medir el impacto de efectos aerodinámicos entre drones.
- Benchmarking de algoritmos de RL multi-agente: usar las políticas PPO y las tablas de resultados como línea base frente a nuevos algoritmos de control aprendido.
- Estudio de cuantización en control: emplear las políticas ternary-aware de `runs_q/` para analizar la pérdida de rendimiento al reducir la precisión de la red.
- Reproducción y divulgación: el archivo `replay/flights.json` y la página de replay permiten visualizar vuelos grabados para docencia o revisión de resultados.
- Diseño de experimentos de identificación de sistemas: los ficheros `sysid.json` y `sysid_low.json` documentan la respuesta ajustada del simulador de entrenamiento y pueden reutilizarse para calibrar otros simuladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las tablas con las puntuaciones del paper están en la carpeta `results/` del repositorio (en JSON y Markdown), pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; se trata de redes pequeñas en float32, por lo que la inferencia cabe holgadamente en CPU.
- GPU recomendadas: no se especifican; el ejemplo de carga de la model card utiliza `map_location="cpu"`.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido de las políticas, aunque no se publican requisitos concretos.
- Opciones de despliegue: carga directa con PyTorch (`policy.py` del repositorio de código) y evaluación con `evaluate.py` y `gym-pybullet-drones`.
- Latencia y throughput estimados: no disponibles. El entrenamiento se describe como 300 actualizaciones de unos 48.000 pasos en un simulador de masas puntuales, sin datos de tiempos ni de hardware empleado.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (políticas RL para enjambres de cuadricópteros) con datos de parámetros, contexto o rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Todos los vuelos son simulados: no se ha volado nada en drones reales. La propia model card advierte de que una brecha pequeña entre simuladores no implica una brecha pequeña en hardware.
- La evaluación se realiza con el modelo Crazyflie 2.x y un PID concreto (commit `a997b05` de `gym-pybullet-drones`); los resultados dependen de esa configuración.
- La arquitectura de la red no se detalla (número de capas, unidades, función de activación), lo que dificulta la reimplementación sin consultar el repositorio de código.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 22 de diciembre de 2026; no hay evidencia de uso externo ni validación por terceros.
- El tamaño del repositorio figura como 0.0 GB en los metadatos, lo que no refleja necesariamente el contenido real de las 226 políticas.
- Algunas variantes (como `runs_fast/`) fueron descartadas del paper, por lo que sus políticas no deben tratarse como resultados validados.
- La licencia MIT permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el comportamiento de las políticas fuera de los simuladores evaluados.
- El contenido de las carpetas `results/`, `replay/` y los JSON de evaluación no se detalla en la información disponible, por lo que no pueden verificarse las cifras del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joyjeetsingh/droneswarm
- Paper: https://arxiv.org/abs/2612.34739
- Código: https://github.com/joyjeet-singh/droneswarm

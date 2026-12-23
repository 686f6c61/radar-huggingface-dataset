# ducido/RSS_aloha_cube_bowl_sim

## Resumen

`ducido/RSS_aloha_cube_bowl_sim` es un entorno de simulación orientado a robótica y aprendizaje por refuerzo, no un modelo de lenguaje. Reproduce en simulador la tarea "colocar el cubo en el cuenco" con el brazo seguidor izquierdo de un robot ALOHA, reconstruida a partir de demostraciones reales y empaquetada como entorno Gymnasium para entrenar políticas de RL.

El repositorio contiene la escena, los activos del robot (`assets/aloha_left/`) y los datos de referencia de las demostraciones (`ref/`), con un tamaño total de 0,1 GB. No requiere un checkpoint de red neuronal: el "modelo" aquí es la propia escena física y su interfaz de entorno (acción, observación, recompensa y criterio de éxito).

Su relevancia es práctica para quien investiga manipulación robótica: ofrece una tarea concreta, con observaciones de estado privilegiado y una métrica de éxito clara, lista para integrarse en cualquier librería de RL que consuma entornos Gymnasium. La model card advierte de que la recompensa no está ajustada y de que no se ha entrenado ninguna política en este entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (entorno de simulación física para RL, no red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; el repositorio contiene escena, activos del robot y datos de demostración (0,1 GB) |

Parámetros del entorno:

| Parametro | Valor |
|---|---|
| Frecuencia de paso | 15 Hz (un frame del controlador real) |
| Espacio de acción | 7 valores en [-1, 1]: 6 objetivos articulares con desplazamiento máximo de 0,15 rad y pinza (-1 abierta, +1 cerrada) |
| Espacio de observación | 27 valores de estado privilegiado (articulaciones, objetivos, pose del cubo, posición del cuenco, puntas de los dedos) |
| Recompensa | Hasta 1 por paso por alcanzar, levantar y transportar sobre el cuenco; +10 al éxito |
| Criterio de éxito | Cubo en el fondo del cuenco y dedos sueltos; termina el episodio |
| Renderizado | Imágenes solo mediante `env.render()` |
| Dependencias | RoboSimStudio, GPU NVIDIA, `gymnasium` |

## Arquitectura y entrenamiento

El componente principal es una escena de RoboSimStudio que reconstruye, a partir de diez demostraciones reales, la dinámica del brazo seguidor izquierdo de ALOHA ejecutando la tarea de colocar un cubo en un cuenco. El robot modelado está en `assets/aloha_left/` (referencia a `ducido/aloha_left_s1_s2`) y las demostraciones provienen del dataset `tt1225/aloha_demo_place_cube_into_bowl_20261217` (Apache-2.0), con clips y datos articulares en `ref/`.

No se describe ningún proceso de entrenamiento de redes neuronales ni de ajuste por refuerzo humano. La model card indica explícitamente que la recompensa no está ajustada y que no se ha entrenado ninguna política en el entorno. La validación disponible consiste en reproducir las diez demostraciones reales dentro de la escena: el cubo acaba en el cuenco en 29 de 30 ejecuciones. Las diferencias respecto a los clips reales y los valores asumidos (masas, fricciones, altura de la mesa) se documentan en `REPORT.md`.

## Capacidades

- Simulación de una tarea de manipulación concreta: colocar un cubo en un cuenco con el brazo izquierdo de ALOHA.
- Interfaz Gymnasium estándar (`reset`, `step`, `render`) compatible con librerías de RL.
- Observaciones de estado privilegiado de 27 dimensiones, incluyendo pose del cubo y posición del cuenco.
- Aleatorización de las posiciones iniciales del cubo y del cuenco en cada `reset`.
- Recompensa por etapas (alcanzar, levantar, transportar) más bonificación de éxito.
- Script de autocomprobación que reproduce la demostración 0 mediante `step()` y verifica `success True`.
- No dispone de visión por imagen como entrada: las imágenes solo están disponibles vía `env.render()`.

## Casos de uso

- Entrenamiento de políticas de RL en manipulación: el entorno expone un espacio de acción continuo de 7 dimensiones y observaciones de estado, por lo que puede usarse directamente con librerías como Stable-Baselines3, CleanRL o similares para aprender la tarea desde cero.
- Evaluación de algoritmos de RL: la tarea tiene un criterio de éxito binario y una recompensa por etapas, lo que permite comparar algoritmos (PPO, SAC, TD3) en un escenario reproducible con semilla fija.
- Estudio de sim-to-real: al estar reconstruido desde demostraciones reales y documentar las discrepancias en `REPORT.md`, sirve para analizar la brecha entre simulación y realidad antes de transferir políticas a hardware.
- Aprendizaje por imitación: los datos articulares de `ref/` permiten construir conjuntos de pares observación-acción para entrenar políticas por imitación y compararlas con las obtenidas por RL.
- Validación de entornos de simulación: la reproducción de las diez demostraciones (29 de 30 éxitos) funciona como prueba de regresión de la fidelidad de la escena.
- Docencia e investigación en robótica: entorno pequeño, con dependencias acotadas (RoboSimStudio, `gymnasium`, GPU NVIDIA), adecuado para prácticas de RL aplicado a manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la reproducción de las diez demostraciones reales: el cubo termina en el cuenco en 29 de 30 ejecuciones.

## Requisitos de hardware

- GPU NVIDIA obligatoria según la model card.
- Rendimiento medido: aproximadamente 50 pasos por segundo en una GPU de portátil RTX 5050, sin batching.
- No se indica VRAM mínima ni recomendada.
- No se especifican opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI no aplican).
- Integración: copiar la carpeta en `examples/live/twins/aloha_cube_bowl/` dentro de un checkout de RoboSimStudio y ejecutar el autochequeo con `uv run --with gymnasium python examples/live/twins/aloha_cube_bowl/env.py`.

## Comparativa con modelos similares

No disponible. No se han proporcionado entornos comparables en la información recibida.

## Limitaciones y advertencias

- Un único entorno, no batcheado, con unos 50 pasos por segundo en una RTX 5050 de portátil.
- Solo se aleatorizan las posiciones iniciales del cubo y del cuenco.
- La recompensa no está ajustada y no se ha entrenado ninguna política en este entorno.
- Requiere RoboSimStudio instalado: no es un simulador autónomo.
- Requiere una GPU NVIDIA.
- Las observaciones son estado privilegiado; no hay entrada visual, solo renderizado.
- Las imágenes solo se obtienen mediante `env.render()`.
- La carpeta `run/` contiene los scripts de medición y las imágenes citadas en el informe, no todos los registros.
- Licencia del repositorio no disponible; el dataset de demostraciones asociado es Apache-2.0.
- Existen diferencias documentadas entre la simulación y los clips reales, además de valores asumidos (masas, fricciones, altura de la mesa).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ducido/RSS_aloha_cube_bowl_sim
- Robot modelado: https://huggingface.co/ducido/aloha_left_s1_s2
- Dataset de demostraciones: https://huggingface.co/datasets/tt1225/aloha_demo_place_cube_into_bowl_20261217

# Ibrahim2005Mohsin/lost-in-the-dark-hdplanner

## Resumen

HDPlanner (ONNX) es un política de red neuronal para exploración autónoma en entornos desconocidos, publicada originalmente por el MARMot Lab de la Universidad Nacional de Singapur (NUS-ME) y convertida a formato ONNX por Ibrahim2005Mohsin para su ejecución en Python y navegadores web. No se ha reentrenado: el artefacto del repositorio es una conversión directa de los pesos publicados por los autores del paper.

El modelo aborda un problema de planificación jerárquica en dos niveles: primero selecciona una región inexplorada prometedora y, a continuación, decide el siguiente movimiento hacia ella. La tarea objetivo es mapear un laberinto 2D desconocido minimizando la distancia recorrida. Se entrenó mediante aprendizaje por refuerzo con el algoritmo Soft Actor-Critic (SAC).

Con 1.730.560 parámetros y 7,2 MB de tamaño, es un modelo muy compacto, orientado a robótica y exploración autónoma. Su relevancia radica en que permite desplegar políticas de exploración jerárquica en entornos con recursos limitados y en el navegador mediante ONNX Runtime, sin necesidad de GPU dedicada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de decisión jerárquica (dos niveles: selección de región objetivo y siguiente movimiento); detalles de capas no disponibles |
| Parametros totales | 1.730.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje; entrada en forma de grafo con hasta n nodos y 25 slots de aristas/balizas) |
| Tipos de cuantizacion | No disponible (compatible con ejecución en float32); cuantizaciones adicionales no documentadas |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`hdplanner.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es una red de decisión jerárquica que opera sobre una representación en grafo del mapa del explorador. El nivel superior selecciona una zona inexplorada prometedora y el nivel inferior determina el siguiente paso hacia ella. La entrada combina características por nodo (`node_inputs`, forma `[1, n, 5]` con coordenadas normalizadas, utilidad, visitado y baliza), una máscara de aristas (`edge_mask`), el índice del nodo actual y vectores de hasta 25 slots para movimientos y balizas. La salida es `logp`, un vector float32 de 25 valores con la log-probabilidad de cada movimiento posible.

El entrenamiento se realizó con Soft Actor-Critic (SAC), según indican las etiquetas del repositorio y el paper de referencia (IEEE RA-L 10(1), 2025). Los autores entrenaron el modelo con un sensor de 80 px de radio, lo que se refleja en las métricas reportadas. No se dispone de información detallada sobre el volumen de episodios de entrenamiento, la composición de los laberintos de entrenamiento ni si se aplicaron técnicas adicionales como recompensas conformadas o currículos de dificultad.

## Capacidades

- Planificación jerárquica de exploración en laberintos 2D desconocidos: selección de región objetivo y movimiento siguiente.
- Toma de decisiones basada en grafo del mapa con nodos, aristas, utilidad y estado de visitado.
- Gestión de balizas (hasta 25 slots) como puntos de referencia en el mapa.
- Ejecución en Python mediante `onnxruntime` y en navegador web (formato ONNX).
- Inferencia con entradas de tamaño variable en número de nodos (`n`), dentro de las limitaciones del formato de grafo.
- Robustez frente a cambios dinámicos del entorno: los resultados propios del proyecto muestran tasas de finalización del 97,0 % al 99,0 % cuando se eliminan o derriban muros a mitad de ejecución.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multilingüe.

## Casos de uso

- Exploración de laberintos simulados en investigación: el modelo sirve como política de referencia para comparar algoritmos de exploración jerárquica frente a enfoques reactivos o basados en fronteras clásicos, gracias a su tamaño reducido y a la reproducibilidad del formato ONNX.
- Robótica móvil con recursos limitados: al ocupar 7,2 MB y 1,73 M de parámetros, puede ejecutarse en placas embebidas o CPU sin GPU, integrándose en un bucle de control que construya el grafo del mapa a partir de la odometría y el sensor.
- Demostraciones interactivas en navegador: el formato ONNX permite ejecutar la política directamente en el cliente web, útil para proyectos educativos y visualizaciones de exploración autónoma sin servidor de inferencia.
- Evaluación de robustez ante entornos dinámicos: los resultados con muros eliminados o derribados a mitad de ejecución (97,0 % y 99,0 % de laberintos completados) respaldan su uso en escenarios donde el mapa cambia durante la misión.
- Benchmark de políticas de exploración en simuladores propios: el proyecto *Lost in the Dark* lo emplea junto a otras dos políticas de papers para comparar rutas medias y tasas de finalización bajo reglas homogéneas.
- Planificación de rutas en mapas de rejilla con balizas: los 25 slots de balizas permiten marcar puntos de interés o zonas ya exploradas y reutilizar la política en tareas de cobertura con objetivos.
- Prototipado docente de aprendizaje por refuerzo: la combinación de paper, código original y pesos ONNX facilita estudiar SAC aplicado a planificación jerárquica sin entrenar desde cero.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a una evaluación propia del proyecto *Lost in the Dark* sobre 300 laberintos de prueba con sensor de 80 px, con las mismas reglas para todos los modelos comparados. Las rutas medias se promedian sobre los laberintos que todos los exploradores comparados completaron. Los autores entrenaron con sensor de 100 px, por lo que 80 px penaliza al modelo; a 100 px su ruta media sin cambios fue de 1196 px.

| Escenario | Laberintos completados | Ruta media |
|---|---|---|
| Muros sin cambios | 98,7 % | 1348 px |
| Muros eliminados a mitad de ejecución | 97,0 % | 1351 px |
| Muros derribados a mitad de ejecución | 99,0 % | 1361 px |
| Ambos cambios | 98,0 % | 1358 px |

Estos datos proceden del simulador y la regla de finalización del proyecto de conversión, por lo que difieren de las cifras del paper original. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a este dominio) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,73 M de parámetros en float32 el peso ocupa aproximadamente 6,9 MB, por lo que cabe en cualquier GPU consumer, CPU o incluso en memoria de un navegador.
- GPU recomendadas: no se requieren GPU dedicadas; funciona en CPU mediante `onnxruntime`. Cualquier GPU (RTX 4090, A100, H100) aceleraría la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier modelo, e incluso en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime en Python (`onnxruntime`), ejecución en navegador vía WebAssembly/WebGPU con el formato ONNX, y el simulador del repositorio `lost-in-the-dark`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HDPlanner (ONNX) | 1.730.560 | Grafo de mapa con n nodos y 25 slots | 98,7 % de laberintos completados sin cambios; ruta media 1348 px (sensor 80 px) | MIT | Hugging Face + GitHub del proyecto |
| Políticas comparadas en *Lost in the Dark* | No disponible | No disponible | No disponible | No disponible | Repositorio del proyecto |
| Otras políticas de exploración jerárquica del paper HDPlanner (referencia) | No disponible | No disponible | Cifras del paper no incluidas en la información disponible | MIT (según repositorio original) | GitHub `marmotlab/HDPlanner_Exp_and_Nav` |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (planificación de exploración con RL) más allá de la referencia al paper original y a las políticas del proyecto de comparación.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para laberintos 2D con un sensor de 100 px; la evaluación propia a 80 px muestra un rendimiento inferior, por lo que el rendimiento depende de la configuración del sensor.
- No es un modelo de lenguaje ni tiene capacidades de texto, visión o audio; su uso fuera de tareas de exploración en grafo no es válido.
- Requiere que el consumidor construya el grafo del mapa (nodos, aristas, utilidad, balizas) antes de la inferencia; el modelo no incluye la lógica de percepción ni de mapeo.
- Las tasas de finalización del 97,0 % al 99,0 % y las rutas medias proceden de un simulador y una regla de finalización propios del proyecto de conversión, no del paper original, y no son directamente comparables con las cifras publicadas por los autores.
- La model card indica explícitamente que no se reentrenó el modelo; cualquier cambio de dominio o de requisitos de la tarea exige reentrenamiento o ajuste.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe el riesgo de que la política produzca decisiones subóptimas o bucles en mapas con topologías o dinámicas no representadas en el entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: MIT, con copyright de MARMot Lab @ NUS-ME; permite uso comercial con atribución y conservación del aviso de licencia.
- Advertencia para producción: el valor del repositorio es 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB, por lo que conviene verificar la integridad de los artefactos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ibrahim2005Mohsin/lost-in-the-dark-hdplanner
- Paper (IEEE RA-L): https://doi.org/10.1109/LRA.2024.3506281
- Código y pesos originales: https://github.com/marmotlab/HDPlanner_Exp_and_Nav
- Proyecto de conversión y tests: https://github.com/ibrahimmohsin2005/lost-in-the-dark
- Demo interactiva (carrera 3D): https://ibrahimmohsin2005.github.io/lost-in-the-dark/

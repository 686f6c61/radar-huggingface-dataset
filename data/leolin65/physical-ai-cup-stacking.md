# leolin65/physical-ai-cup-stacking

## Resumen

Repositorio de proyecto (no contiene pesos) que documenta el entrenamiento de una política de imitación ACT para una tarea robótica de apilado de vasos: un brazo Franka debe coger un vaso azul y apilarlo sobre un vaso rosa en el entorno `HCIS-CupStacking-SingleArm-v0` de Isaac Sim. Forma parte del curso TAICA de Physical AI (nivel de entrada) y recoge tanto los datasets publicados como los modelos derivados.

El hallazgo principal es metodológico: sin reentrenar, cambiando dos campos del `config.json` (`n_action_steps` de 100 a 1 y `temporal_ensemble_coeff` de `null` a `0.01`) para activar *temporal ensembling* en la inferencia, los mismos pesos pasan de 28/50 a 43/50 escenas correctas en el conjunto de evaluación con semilla 42 (45/50 con semilla 43). La conclusión es que el fallo no estaba tanto en la cobertura de datos o en el entrenamiento sino en la ejecución en bucle abierto: ACT predice 100 acciones (~1,7 s) y las ejecuta sin mirar de nuevo las cámaras.

El proyecto también cuantifica el efecto de la cobertura de demostraciones (0/50 → 12/50 al mover las poses de las tazas al rectángulo de evaluación, 12/50 → 23/50 al cambiar de Diffusion Policy a ACT, y 23/50 → 28/50 al completar la cobertura de pose, iluminación y formulación de instrucciones con 178 episodios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementación de LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entradas: cámara frontal, cámara de muñeca y estado articular) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no genera texto libre) |
| Licencia | no disponible |
| Formato de pesos | no disponible en este repo (el repositorio no contiene pesos; el checkpoint enviado enlazado es `leolin65/act_r3_outer2x_a1_te`) |

## Arquitectura y entrenamiento

La política es ACT (*Action Chunking with Transformers*) bajo LeRobot 0.4.4. Recibe dos imágenes (cámara frontal y cámara de muñeca) más el estado articular y emite 7 objetivos articulares y un comando de pinza. Por defecto predice un *chunk* de 100 acciones (aproximadamente 1,7 s de ejecución) y las reproduce antes de volver a consultar las cámaras.

El entrenamiento se hizo con imitación supervisada sobre 242 demostraciones generadas con script (llamadas en la model card "scripted demonstrations"), repartidas en varias rondas. El proceso evolucionó por rondas: Round A con poses de vaso en un rango estrecho y Diffusion Policy (0/50); Round B moviendo las poses al rectángulo de evaluación y cambiando a ACT (12/50 → 23/50); Round C completando cobertura de pose, iluminación y redacción de la instrucción hasta 178 episodios (28/50); y A1 duplicando las demostraciones de la mitad exterior del rectángulo (28/50). No se indica número de tokens ni uso de RLHF/DPO (no aplica).

La innovación práctica documentada es el *temporal ensembling* en inferencia: la política se consulta en cada paso y el robot ejecuta una media ponderada de las predicciones de todos los planes para el paso actual (`temporal_ensemble_coeff = 0.01`). El repositorio separa el efecto de re-planificar del de promediar: solo la combinación de ambos (re-planificar cada paso + promediar) completa el apilado; re-planificar cada 25 pasos sin promediar deja el vaso junto al rosa, y re-planificar cada paso usando solo el plan más reciente provoca que la pinza se quede en el aire.

## Capacidades

- Manipulación robótica de precisión: coger un vaso azul y apilarlo sobre un vaso rosa a partir de observaciones visuales y de estado articular.
- Política visuomotora de extremo a extremo con dos vistas (frontal y de muñeca) y 7 grados de libertad más pinza.
- Generalización a posiciones aleatorias de los vasos, cambios de iluminación y variaciones en la redacción de la instrucción (50 escenas de test con esos factores aleatorizados).
- Control con corrección en bucle cerrado mediante temporal ensembling (re-planificación en cada paso con media ponderada de planes).
- No dispone de generación de texto, tool calling, agentes de propósito general, matemáticas ni capacidades multilingües: es un modelo de robótica especializado en una única tarea.

## Casos de uso

- Evaluación de métodos de imitación en robótica: el repo sirve como caso de estudio reproducible para comparar Diffusion Policy frente a ACT sobre la misma tarea y los mismos datos de demostración.
- Investigación sobre ejecución en bucle cerrado: permite medir el efecto del *temporal ensembling* y de la frecuencia de re-planificación sobre una tarea de manipulación con contacto, con métricas de éxito por escena (50 escenas, 20 s por escena).
- Diseño de pipelines de recogida de datos: el método de cobertura por celdas de pose (mínimo 3 episodios por celda, verificación por herramientas del curso) es directamente reutilizable para planificar cuántas demostraciones recolectar antes de entrenar.
- Replicación de resultados de selección de modelo: el repositorio detalla la regla de selección usando dos semillas de evaluación (42 y 43), útil como plantilla para evitar sobreajuste al conjunto de validación.
- Docencia y formación en Physical AI: proyecto de nivel de entrada con código, datasets, modelos y vídeos comparativos antes/después, adecuado como material práctico de laboratorio.
- Análisis de reproducibilidad: permite comprobar que la pérdida de entrenamiento (0,026–0,027 en las tres semillas A1) no predice el rendimiento en evaluación (28/50, 23/50 y 14/50), lo que lo hace útil para discutir criterios de selección de checkpoints.

## Benchmarks y rendimiento

| Configuracion | Cambio | Aciertos (semilla 42) |
|---|---|---|
| Round A (Diffusion Policy) | Demostraciones iniciales, poses estrechas | 0/50 |
| Round B (Diffusion Policy) | Poses movidas al rectángulo de evaluación | 12/50 |
| Round B (ACT) | Mismos datos, cambio a ACT | 23/50 |
| Round C (ACT) | Cobertura completa de pose, luz e instrucción (178 episodios) | 28/50 |
| A1 | Demostraciones de la mitad exterior duplicadas | 28/50 |
| a1_te | Mismos pesos A1 + temporal ensembling en inferencia | 43/50 |
| a1_te, semilla 43 | Segunda tanda de 50 escenas | 45/50 |

Estadística del cambio 28/50 → 43/50 en 50 escenas pareadas: se recuperan 15 fallos y no se pierde ninguno (McNemar exacto, p = 6,1e-5; p = 1,2e-4 tras ajuste de Holm). La mejora se mantiene en tres semillas de entrenamiento y reduce la dispersión entre semillas de 14 episodios a 5. Las tres semillas A1 terminan con pérdida de entrenamiento entre 0,026 y 0,027, pero puntúan 28/50, 23/50 y 14/50. En un escenario concreto, con temporal ensembling el apilado se completa a los 8 s (límite de 20 s por escena).

No hay benchmarks de texto (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no contiene pesos y no publica datos de tamaño de checkpoint ni de consumo de memoria.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Despliegue: librería LeRobot 0.4.4 (formato y runtime de LeRobot); el entorno de entrenamiento y evaluación es Isaac Sim con la tarea `HCIS-CupStacking-SingleArm-v0`. En la model card se enlaza una rama de código `aarch64-spark`, lo que sugiere soporte experimental en hardware Arm; no se especifica más.
- Latencia y throughput: no disponibles. Como referencia temporal del bucle de control, un *chunk* de 100 acciones de ACT corresponde a unos 1,7 s de ejecución.

## Comparativa con modelos similares

| Aspecto | ACT (este proyecto) | Diffusion Policy (misma tarea) | ACT por defecto (sin TE) |
|---|---|---|---|
| Tarea | Apilado de vasos en Isaac Sim | Apilado de vasos en Isaac Sim | Apilado de vasos en Isaac Sim |
| Datos | 242 demostraciones (rondas B/C/A1) | Demostraciones iniciales y de Round B | Mismos pesos A1 |
| Contexto / horizonte | 100 acciones por chunk, re-planificación configurable | no disponible | 100 acciones en bucle abierto |
| Aciertos | 43/50 (semilla 42), 45/50 (semilla 43) | 12/50 (Round B) | 28/50 |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Página de proyecto + checkpoints y datasets enlazados | No publicado aquí como checkpoint independiente | Pesos A1 enlazados (`act_r3_outer2x_a1_te`) |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es una página de proyecto que enlaza modelos y datasets externos. Para usar la política hay que descargar el checkpoint enlazado.
- La tarea está limitada a una única habilidad (apilar un vaso azul sobre uno rosa) con un robot y un entorno concretos (Franka en Isaac Sim, `HCIS-CupStacking-SingleArm-v0`); no hay evidencia de transferencia a hardware real ni a otras tareas.
- El rendimiento depende críticamente de ajustes de inferencia (`n_action_steps` y `temporal_ensemble_coeff`); con la configuración por defecto el modelo falla en 22 de 50 escenas.
- La pérdida de entrenamiento no es un indicador fiable de rendimiento: semillas con pérdidas casi idénticas varían entre 14/50 y 28/50.
- El repositorio indica que las demos se generaron con script; la validez en escenarios con instrucciones arbitrarias o cambios de entorno fuera de la distribución de evaluación no está documentada.
- Licencia no disponible: no hay base explícita para uso comercial y debe consultarse con el autor antes de cualquier despliegue.
- Sesgos y riesgo de alucinación en el sentido lingüístico no aplican; el riesgo equivalente es la ejecución de trayectorias erróneas cuando la observación visual queda fuera de la distribución de entrenamiento (por ejemplo, la mitad lejana de la mesa, que sigue mostrando la tasa de éxito más baja incluso tras cubrir la cobertura).
- Los resultados de la semilla 43 se usaron dentro de la regla de selección, por lo que 45/50 no debe interpretarse como un resultado independiente de test.

## Enlaces

- Página del proyecto en Hugging Face: https://huggingface.co/leolin65/physical-ai-cup-stacking
- Modelo enviado (checkpoint a1_te): https://huggingface.co/leolin65/act_r3_outer2x_a1_te
- Dataset principal: https://huggingface.co/datasets/leolin65/cup-stacking-r3-outer2x
- Dataset: https://huggingface.co/datasets/leolin65/cup-stacking-r3r4
- Dataset: https://huggingface.co/datasets/leolin65/cup-stacking-r3outer2x-r4
- Dataset: https://huggingface.co/datasets/leolin65/cup-stacking-b2-balanced
- Código: https://github.com/JoeW00/physical-ai26-course-project/tree/aarch64-spark
- Vídeo comparativo antes/después: https://huggingface.co/leolin65/physical-ai-cup-stacking/resolve/main/media/c_ba.mp4
- Vídeo de trayectorias de la pinza: https://huggingface.co/leolin65/physical-ai-cup-stacking/resolve/main/media/timelines.mp4

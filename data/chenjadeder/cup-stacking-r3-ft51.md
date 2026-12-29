# ChenJadeder/cup-stacking-r3-ft51

## Resumen

`cup-stacking-r3-ft51` es una política de robótica basada en ACT (Action Chunking Transformer) entrenada por el usuario ChenJadeder para la tarea de apilado de vasos en simulación. El modelo controla un brazo Franka que debe coger un vaso azul y colocarlo encima de otro vaso rosa en el entorno `HCIS-CupStacking-SingleArm-v0` de Isaac Sim 5.1. Se trata del modelo final de nivel de entrada del proyecto de curso de IA física (TAICA), identificado como `r3_ft51` en el informe.

La política sigue el formato de LeRobot 0.4.4 y se distribuye en safetensors. Emplea una red ResNet-18 como backbone visual, con predicción de bloques de acciones (action chunking) de 100 pasos, y se ha afinado en varias rondas sobre episodios de demostración generados en simulación (Isaac Sim 6.2 y 5.1). El modelo logra una tasa de éxito agregada de 219/250 (87,6 %) bajo la evaluación del curso.

Es relevante como ejemplo reciente de entrenamiento mediante aprendizaje por imitación sobre entornos simulados con Isaac Lab, con un pipeline reproducible (semillas de recolección documentadas) y especificación completa de resultados por semilla. No obstante, sus capacidades se limitan exclusivamente a la tarea de apilado de vasos en las condiciones del entorno de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 |
| Parámetros totales | 51.673.736 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (chunk size de 100 pasos de acción) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de robótica; no procesa instrucciones de texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa una política ACT con backbone ResNet-18, entrenada con LeRobot 0.4.4. La configuración de entrenamiento usa chunk size de 100, batch size de 8, tasa de aprendizaje 1e-5 y semilla de entrenamiento 1000. La política produce secuencias de acciones en bloque para el control del brazo, que es el patrón típico de action chunking introducido por ACT para mitigar el error acumulado en tareas de manipulación.

El entrenamiento se organizó en un ciclo de varios ajustes finos: primero, 30.000 pasos desde cero sobre 82 demostraciones generadas en Isaac Sim 6.2; después, tres ajustes finos adicionales de 7.000 pasos sobre 71 demostraciones (Isaac Sim 6.2), 7.295 pasos sobre 73 demostraciones (Isaac Sim 5.1) y 13.991 pasos sobre 140 demostraciones (Isaac Sim 5.1, que incluyen las 73 anteriores). El hash SHA-256 del archivo `model.safetensors` es `c6862329277abc2e7602e9d138569acc75b80d4577091a6c2826fe048a313b26`. Los conjuntos de entrenamiento de Isaac Sim 5.1 no se conservaron, pero el código del proyecto los regenera con las semillas de recolección 5201, 5202 y 5301.

## Capacidades

- Control de un brazo Franka mediante acciones continuas de manipulación en el entorno `HCIS-CupStacking-SingleArm-v0` de Isaac Sim 5.1.
- Aprendizaje por imitación: imita trayectorias de recogida y colocación demostradas.
- Predicción de bloques de acciones (chunk size 100), que reduce el número de decisiones de control por episodio.
- Condicionamiento visual mediante backbone ResNet-18.
- No procesa ni entiende instrucciones en lenguaje natural: la model card indica explícitamente que ACT no lee el texto de la instrucción.
- No dispone de soporte de tool calling, agentes ni razonamiento multilingüe (modelo de robótica, no de conversación).

## Casos de uso

- Investigación en aprendizaje por imitación en simulación: como referencia reproducible de una política ACT para tareas pick-and-place, con semillas de entrenamiento documentadas y resultados por semilla.
- Benchmarking de entornos Isaac Lab: servir de línea base de éxito (87,6 %) frente a políticas nuevas en el mismo escenario `HCIS-CupStacking-SingleArm-v0`.
- Educación y proyectos de curso en IA física: el pipeline (LeRobot 0.4.4, Isaac Sim 5.1) se adecúa a cursos que enseñan control robótico con aprendizaje por imitación.
- Transferencia sim-to-real experimental: evaluar si una política entrenada exclusivamente en simulación mantiene tasas de éxito al trasladarse al brazo físico, aunque no hay evidencias de que se haya probado en hardware.
- Aprendizaje por refuerzo con inicialización desde políticas imitadas: usar los pesos ACT como punto de partida para optimizaciones posteriores sobre la misma tarea.
- Evaluación de robustez y sensibilidad a condiciones iniciales: el modelo declara un 77 % (53/69) de éxito cuando el vaso azul arranca en la esquina de baja x y baja y, lo que permite diseñar estudios sobre distribución de escenarios.
- Componente de demostraciones en pipelines de recolección de datos: reutilizar la política para ampliar el conjunto de episodios sintéticos en Isaac Sim.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona únicamente tasas de éxito de la tarea de apilado de vasos en el archivo de evaluación del curso (50 episodios por semilla, límite de 20 s, Isaac Sim 5.1.0 / Isaac Lab 2.3.2):

| Semilla | Rol | Éxito |
|---|---|---|
| 42 | Por defecto del curso; usada para elegir el modelo | 42/50 |
| 7 | Usada para elegir el modelo | 43/50 |
| 2026 | Reservada (held out) | 43/50 |
| 31415 | Reservada (held out) | 43/50 |
| 8888 | Reservada (held out) | 48/50 |
| **Todas** | — | **219/250 = 87,6 %** (IC del 95 %: 82,9–91,1 %) |

Criterio de éxito: el vaso azul debe quedar a menos de 2 cm del vaso rosa en x y en y, y entre 8 y 10 cm por encima de él.

## Requisitos de hardware

- No se especifican requisitos de hardware en la información disponible.
- Se trata de una política ACT con ResNet-18 y 51,6 millones de parámetros; por su tamaño, es previsible que la inferencia sea ligera, pero no hay datos oficiales de VRAM ni de GPU recomendada.
- No hay información sobre si cabe en GPU de consumo (RTX 4090, etc.), aunque el reducido número de parámetros sugiere viabilidad en GPU modesta de consumo.
- Opciones de despliegue: integración mediante LeRobot 0.4.4 y ejecución en Isaac Sim 5.1 / Isaac Lab 2.3.2. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye referencias a modelos comparables en la misma tarea ni datos de otras políticas del mismo plurorchestrato.

## Limitaciones y advertencias

- Rendimiento débil cuando el vaso azul arranca en la esquina de baja x y baja y de su área: 53/69 (77 %).
- Los rangos de posición inicial, iluminación y redacción utilizados son los del archivo de evaluación del curso; otras condiciones no se probaron.
- ACT no lee el texto de la instrucción, por lo que no puede atender comandos en lenguaje natural.
- No se conservaron los conjuntos de entrenamiento de Isaac Sim 5.1 (solo se documentan las semillas 5201, 5202 y 5301 para su regeneración).
- Licencia no disponible: existe riesgo legal para uso comercial sin autorización expresa del autor.
- Validación exclusivamente en simulación (Isaac Sim 5.1.0 / Isaac Lab 2.3.2); no consta transferencia a hardware real.
- El error de éxito se evalúa con un criterio geométrico estricto (2 cm en x/y, 8–10 cm en altura) y un límite temporal de 20 s por episodio.
- No apto para generar texto, razonamiento, código ni vision-language; su única función es controlar el brazo en la tarea descrita.

## Enlaces

- [Hugging Face: ChenJadeder/cup-stacking-r3-ft51](https://huggingface.co/ChenJadeder/cup-stacking-r3-ft51)

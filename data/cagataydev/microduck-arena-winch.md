# cagataydev/microduck-arena-winch

## Resumen

Winch es una política de control para robótica presentada en el marco MicroDuck Arena, una competición de simulación de tirar de la cuerda (tug-of-war) entre controladores. El modelo ha sido desarrollado por el usuario cagataydev y se distribuye como un archivo ONNX de política (policy.onnx) que controla un robot simulado frente a un oponente congelado, T20-500 de Pollen Robotics. No es un modelo de lenguaje: es un controlador de movimiento entrenado específicamente para la tarea de arrastrar al oponente hacia una fosa en un entorno de simulación.

La relevancia de Winch radica en su resultado oficial en la Arena: 165,448 cm de desplazamiento con 5/5 victorias por fosa sobre los cinco arranques estándar, con una media de 148,3259 cm incluyendo penalizaciones. El modelo se entrenó a partir de controladores previos del mismo autor (Hammer, Snapback, Capstan y Anchor) y del oponente de referencia, mediante búsqueda de aperturas en simulación y aprendizaje de correcciones motoras a partir de demostraciones.

Al tratarse de un artefacto de simulación especializado, su interés es acotado: sirve como referencia para investigación en control robótico simulado y como participante en la competición MicroDuck Arena, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control neuronal (red adicional sobre controlador base; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control en tiempo real) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

Winch es una política de control para un robot simulado en la tarea de tug-of-war. La model card indica que se partió de los controladores T20-500 (oponente de referencia de Pollen Robotics), Hammer, Snapback, Capstan y Anchor. En simulación se probaron ocho aperturas distintas (crouch, forward lean, slack and pull, pivot, reverse step, hop, entre otras), además de variar la altura del tronco durante la aceleración y el momento del tirón final. De cinco secuencias seleccionadas, dos provinieron de nuevas búsquedas de apertura y tres de la optimización del tirón previo.

El entrenamiento combinó demostraciones para cada uno de los cinco arranques estándar con 64 ejemplos aleatorizados adicionales de la respuesta habitual de Capstan. Una red adicional aprende correcciones motoras a partir de esos ejemplos, utilizando velocidad angular, orientación, posición articular y otros datos (la descripción se corta en la model card). No se especifican el número de parámetros, la arquitectura exacta de la red ni el volumen total de datos de entrenamiento.

## Capacidades

- Control de movimiento en simulación para la tarea de tug-of-war: tirones, cambios de postura (pivot en el arranque 4, split step en el arranque 5) y ajuste de timing del tirón final.
- Ejecución de políticas en formato ONNX, apta para integración con runners de simulación (runner 5 en Linux).
- Generalización limitada a arranques no vistos: en pruebas adicionales con semillas 91256400–91257423, Winch obtiene -0,3444 cm frente a Anchor (IC 95%: -1,9025 a +1,1386) y +26,4102 cm frente al líder del evento en el momento del test (IC 95%: +24,7163 a +27,9236).
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso; es exclusivamente una política de control.

## Casos de uso

- Investigación en control robótico simulado: Winch sirve como política de referencia para comparar estrategias de apertura y timing en tareas de tracción, gracias a sus métricas reproducibles (retreat, ankle range, peak tilt, pit wins).
- Benchmarking de controladores en MicroDuck Arena: el modelo puede usarse como oponente o como línea base en evaluaciones de nuevas políticas, dado que su resultado oficial (165,448 cm, 5/5 pit wins) está documentado y reproducible con runner 5 en Linux.
- Estudio de transferencia entre arranques: los datos de replication.json y field-check.json permiten analizar cuánto generaliza una política entrenada sobre cinco arranques estándar a semillas nuevas, un problema relevante en aprendizaje por refuerzo simulado.
- Validación de pipelines de evaluación: el repositorio incluye evaluation.json, manifest.json y SHA256SUMS, útiles para verificar reproducibilidad de experimentos en entornos Linux.
- Desarrollo de estrategias de apertura: las mediciones de los primeros 500 ms (trunk travel, ankle range, peak tilt) permiten comparar decisiones de apertura (pivot, split step, crouch) y su efecto en el resultado final.
- Integración en simuladores de robótica con soporte ONNX: al ser un archivo ONNX ligero (repo de 0,0 GB), puede cargarse en runners de simulación para pruebas de bajo coste computacional.

## Benchmarks y rendimiento

| Modelo y replay | Retreat (cm) | Ankle range (cm) | Peak tilt | Official (cm) | Pit wins en 1.024 | Mean with penalties (cm) |
|:---|---:|---:|---:|---:|---:|---:|
| Winch | 22,0 | 9,2 | 35,6° | 165,448 | 1.014 | 148,3259 |
| Anchor | 22,3 | 9,7 | 37,8° | 164,912 | 1.015 | 148,6703 |
| Event leader en el momento del test | 21,7 | 9,8 | 18,3° | 169,001 | 1.023 | 121,9157 |

Resultados adicionales reportados en la model card:

- Validación separada: 64/64 pit wins, media de 150,224 cm.
- Comparación con Anchor en arranques no vistos: -0,3444 cm (IC 95%: -1,9025 a +1,1386).
- Comparación con el líder del evento en arranques no vistos: +26,4102 cm (IC 95%: +24,7163 a +27,9236).
- Primeros 500 ms: el marcador se desplazó 30,5 cm para Winch frente a 31,4 cm para Anchor; en la decisión de fosa, 65,45 cm para Winch frente a 64,9 cm para Anchor.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto principal es un archivo ONNX de política, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; al ser una política de control en ONNX, puede ejecutarse en CPU o en GPU de gama baja.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del artefacto.
- Opciones de despliegue: runner de simulación MicroDuck (runner 5 en Linux), ejecución directa de ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card menciona muestreo de articulaciones y ángulo del tronco cada 20 ms durante los primeros 500 ms, lo que sugiere un bucle de control a 50 Hz, pero no se reportan cifras de latencia del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado oficial (cm) | Pit wins en 1.024 | Mean with penalties (cm) | Licencia |
|:---|:---|---:|---:|---:|:---|
| Winch | Política de control (ONNX) | 165,448 | 1.014 | 148,3259 | no disponible |
| Anchor | Política de control (ONNX) | 164,912 | 1.015 | 148,6703 | no disponible |
| Event leader en el momento del test | Política de control (ONNX) | 169,001 | 1.023 | 121,9157 | no disponible |
| T20-500 (Pollen Robotics) | Oponente de referencia congelado | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en simulación: la propia model card indica "Simulation only"; no hay evidencia de transferencia a robot físico.
- Entrenado sobre los cinco arranques estándar: el resultado oficial mide rendimiento en esos mismos arranques, por lo que puede reflejar sobreajuste a ellos. En arranques no vistos, Winch no supera a Anchor (-0,3444 cm de diferencia, IC que incluye el cero).
- El líder del evento en el momento del test obtiene mejor resultado oficial (169,001 cm) y más pit wins (1.023) que Winch, aunque con peor media con penalizaciones (121,9157 cm frente a 148,3259 cm).
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso fuera de la competición.
- Idiomas y sesgos: no aplican al no ser un modelo de lenguaje, pero tampoco se documentan sesgos de política (por ejemplo, dependencia del oponente congelado T20-500).
- Dependencia del oponente de referencia: todos los resultados se obtienen contra el T20-500 congelado; el comportamiento frente a otros oponentes no está caracterizado.
- Documentación incompleta: la descripción de la red adicional se corta en la model card y no se detallan parámetros, arquitectura ni datos de entrenamiento completos.
- Reproducibilidad ligada a entorno: los resultados oficiales se reproducen con runner 5 en Linux; otras versiones del runner o sistemas operativos pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-winch
- Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABPQVSF4JHKVK9MAGCF
- Oponente de referencia T20-500: https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Hammer: https://huggingface.co/cagataydev/microduck-arena-hammer/blob/e001c3f2055c7cfaea35af248b058c048f8afb79/policy.onnx
- Snapback: https://huggingface.co/cagataydev/microduck-arena-snapback/blob/639b20fc7134bad651c135df75756faa191f59d4/policy.onnx
- Capstan: https://huggingface.co/cagataydev/microduck-arena-capstan/blob/5261298b4a02efb3b96890514640f62dffa20384/policy.onnx
- Anchor: https://huggingface.co/cagataydev/microduck-arena-anchor/blob/aea091ab324a46f86d257f7cb0ef2c3465cb29aa/policy.onnx
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-winch/tree/ad1cdcdcf0db5f4345870d682d99b6e83e729586
- Artefactos del repositorio: policy.onnx, manifest.json, evaluation.json, official.json, replication.json, field-check.json, SHA256SUMS, race.mp4, replay.mp4, opening.mp4, preview.mp4, film.json (todos bajo https://huggingface.co/cagataydev/microduck-arena-winch/resolve/main/)

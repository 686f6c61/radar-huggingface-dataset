# Morris0401/act-toyblocks-l0-20

## Resumen

`Morris0401/act-toyblocks-l0-20` es un checkpoint de politica robótica basada en ACT (Action Chunking Transformer) publicado en Hugging Face dentro del ecosistema LeRobot. Lo desarrolla el usuario Morris0401 como parte de un estudio sobre aprendizaje con pocos datos (low-data) para una tarea de recogida de bloques de juguete. El modelo se entrenó desde cero con tan solo 20 demostraciones y actúa como linea base ("starting policy") del estudio, no como politica principal del proyecto.

La arquitectura es ACT con backbone ResNet18 y un horizonte de chunking de acciones de 100 pasos, entrenado durante 40.000 pasos con batch size 32 usando LeRobot 0.4.4. El checkpoint ocupa unos 0,2 GB y contiene 51.673.736 parámetros. Su relevancia es metodológica: sirve para reproducir las comparativas del informe del autor frente a la politica principal L2-T-60, que alcanza 96/100 en las mismas escenas.

No es un modelo de lenguaje: es una politica de imitación para control robótico, por lo que no tiene capacidades de generación de texto, razonamiento ni multilingüismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet18 |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de control, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot (LeRobot 0.4.4) |
| Pipeline | robotics |
| Tamano del repositorio | 0,2 GB |
| Horizonte de chunking de acciones | 100 |
| Pasos de entrenamiento | 40.000 |
| Batch size | 32 |
| Datos de entrenamiento | 20 demostraciones (dataset Morris0401/toyblocks-l0-20) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una politica de imitación que combina un codificador visual (aquí ResNet18) con un transformer que predice chunks de acciones futuras en lugar de una sola acción por paso. El chunking de 100 pasos reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo se entrenó desde cero, sin inicialización desde pesos preentrenados, durante 40.000 pasos con batch size 32.

El entrenamiento utilizó exclusivamente 20 demostraciones del dataset `Morris0401/toyblocks-l0-20`, con bloques colocados de forma aleatoria. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de refuerzo; se trata de aprendizaje por imitación supervisada. Cada politica del estudio proviene de una única ejecución de entrenamiento, lo que conviene tener en cuenta al interpretar la varianza de los resultados.

## Capacidades

- Control robótico por imitación para la tarea de recogida de bloques de juguete.
- Predicción de chunks de acciones de 100 pasos a partir de observaciones visuales procesadas por ResNet18.
- Ejecución de una politica entrenada con muy pocos datos (20 demostraciones), útil como referencia de linea base.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de un LLM.
- Sin capacidades multilingües ni de visión general: la visión se limita al codificador ResNet18 para la tarea robótica.
- Sin modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Reproducción de experimentos de low-data: el checkpoint permite replicar las comparativas del informe del autor sobre cuántas demostraciones son necesarias para una politica ACT funcional.
- Linea base en estudios de imitación robótica: sirve como referencia inferior frente a politicas entrenadas con más datos (como L2-T-60, con 96/100) para medir la ganancia por demostración adicional.
- Evaluación en simulación de tareas de pick-and-place: se puede cargar en LeRobot y evaluar en las mismas escenas del estudio (54/100 de éxito agregado en 100 episodios).
- Docencia y formación en robótica: ejemplo reproducible de entrenamiento ACT desde cero con LeRobot 0.4.4 y un dataset pequeño.
- Validación de pipelines de entrenamiento: útil para comprobar que un entorno LeRobot, el dataset y el script de evaluación funcionan antes de lanzar entrenamientos mayores.
- Análisis de varianza entre semillas: al ser una única ejecución de entrenamiento, permite comparar su rendimiento (26/50 y 28/50 en dos semillas de evaluación) con otras politicas del mismo estudio.

## Benchmarks y rendimiento

Evaluación formal en simulación según la model card:

| Semilla de evaluacion | Exitos |
|---|---|
| Seed 101 | 26/50 |
| Seed 202 | 28/50 |
| Total | 54/100 |

Como referencia, la politica principal del proyecto, L2-T-60, obtiene 96/100 en las mismas escenas. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros y pesos safetensors de 0,2 GB, la huella es pequeña y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, aunque el autor no especifica requisitos.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint (0,2 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot 0.4.4 (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-toyblocks-l0-20 (este) | 51.673.736 | no aplica | 54/100 en simulacion | no disponible | Hugging Face |
| act-toyblocks-l2t-60 | no disponible | no aplica | 96/100 en las mismas escenas | no disponible | Hugging Face (Morris0401) |
| Otras politicas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

La unica alternativa comparable documentada en la información disponible es la politica principal del mismo proyecto, L2-T-60, entrenada con más datos y con mejor rendimiento en las mismas escenas.

## Limitaciones y advertencias

- Entrenado con solo 20 demostraciones: el rendimiento es bajo (54/100) y no es adecuado para producción.
- Cada politica proviene de una única ejecución de entrenamiento, por lo que no se reporta varianza entre ejecuciones.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Sin información sobre sesgos, alucinación o limitaciones de idioma porque no es un modelo de lenguaje.
- El alcance es una tarea concreta (recogida de bloques de juguete) y unas escenas de simulación específicas; no hay evidencia de generalización a otras tareas o entornos.
- No se detallan requisitos de hardware ni latencias, lo que dificulta planificar despliegues.
- El checkpoint se publica para reproducir comparativas del informe, no como modelo listo para uso final.

## Enlaces

- Hugging Face: https://huggingface.co/Morris0401/act-toyblocks-l0-20
- Dataset de entrenamiento: https://huggingface.co/datasets/Morris0401/toyblocks-l0-20
- Politica principal del proyecto (L2-T-60): https://huggingface.co/Morris0401/act-toyblocks-l2t-60
- Codigo y pasos de reproduccion: https://github.com/morris0401/physical-ai26-course-project/tree/main/experiments/lowdata

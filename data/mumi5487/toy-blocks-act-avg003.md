# Mumi5487/toy-blocks-act-avg003

## Resumen

Toy Blocks Collection — ACT avg003 es una política robótica de un solo brazo entrenada con el algoritmo ACT (Action Chunking Transformer) sobre el simulador Isaac Sim, para la tarea HCIS-ToyBlocksCollection-SingleArm-v0. El objetivo de la tarea es colocar un puente, un cilindro y un triángulo dentro de una caja de almacenamiento en un máximo de 60 segundos simulados. El modelo lo publica el usuario Mumi5487 y está pensado exclusivamente para el nivel Entry Level de la tarea, no para emparejamiento de colores multibin ni para hardware real.

Se trata de un checkpoint de imitación (imitation learning) que no es un modelo de lenguaje: es un transformer de política visomotora que consume imágenes RGB de cámara frontal y de muñeca a 640 × 480 junto con un estado de 9 dimensiones, y predice secuencias de 100 pasos de acciones de 8 dimensiones. Los pesos exportados son el promedio de los checkpoints 180k, 190k y 200k con pesos 0,2, 0,3 y 0,5, y suman 51.673.736 parámetros en formato safetensors.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline completo de LeRobot (entrenamiento, rollout y evaluación) sobre una tarea de manipulación simulada, con resultados de éxito publicados en el simulador. No aporta capacidades de razonamiento, código ni lenguaje, y su licencia e idiomas no están declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política visomotora transformer con decodificación por chunks de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; predice chunks de 100 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo robótico, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que mapea observaciones (imágenes RGB de cámara frontal y de muñeca a 640 × 480, más un vector de estado de 9 dimensiones) a chunks de 100 pasos de acciones de 8 dimensiones. La inferencia emplea temporal ensembling con coeficiente 0,003 y una acción por actualización, lo que suaviza la ejecución al combinar predicciones solapadas entre chunks.

El entrenamiento se realizó con LeRobot 0.4.4 sobre 200 demostraciones exitosas generadas por script (455.000 frames a 60 Hz), siguiendo la receta de recolección ACT-Eric v6. Se usó batch 8, optimizador AdamW con learning rate 1e-5 y semilla 42. Los pesos finales son el promedio ponderado de los checkpoints 180k, 190k y 200k (0,2 / 0,3 / 0,5). No se documentan datos de RLHF ni DPO, algo esperable en un modelo de imitación pura.

## Capacidades

- Manipulación robótica de un solo brazo en simulación: colocar un puente, un cilindro y un triángulo en una caja de almacenamiento.
- Percepción visomotora a partir de dos cámaras RGB (frontal y de muñeca) a 640 × 480.
- Predicción de chunks de acción de 100 pasos con 8 dimensiones por acción.
- Ejecución con temporal ensembling para suavizar transiciones entre chunks.
- Integración con el ecosistema LeRobot (carga directa del checkpoint como política ACT).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como checkpoint de referencia para validar un pipeline LeRobot completo (recolección, entrenamiento, rollout y evaluación) en la tarea HCIS-ToyBlocksCollection-SingleArm-v0.
- Evaluación de robustez en simulación: el propio autor documenta que ampliar el rango de colocación a ±6,5 cm reduce el éxito a 35/40 en la semilla 97213, lo que permite estudiar la sensibilidad a variaciones del entorno.
- Base para comparativas de algoritmos: al ser un ACT con receta y semilla documentadas, se puede contrastar con otros algoritmos de imitación sobre la misma tarea y dataset.
- Docencia y formación en robótica: la tarea de recoger bloques y colocarlos en una caja es un ejemplo didáctico de manipulación con estado y visión.
- Pruebas de integración de Isaac Sim con LeRobot: el checkpoint permite validar el bucle de inferencia en CUDA con la configuración de inferencia suministrada.
- Punto de partida para fine-tuning: los pesos promedio pueden servir como inicialización para variantes de la tarea (por ejemplo, rangos de colocación distintos), aunque requeriría datos adicionales.

## Benchmarks y rendimiento

| Evaluación | Entorno | Episodios | Resultado |
|---|---|---|---|
| Éxito en tarea Entry Level | Simulador público local, semillas 42, 0, 123 y 2026, 4 entornos paralelos, 5 rerenders de reset | 50 por semilla (200 en total) | 200/200 éxitos |
| Tiempo de completado | Misma configuración | 200 | Mediana de 34,49 s simulados |
| Robustez con rango de colocación ampliado a ±6,5 cm | Semilla 97213 | 40 | 35/40 éxitos |

Los resultados son de evaluación local en simulador público y no miden el rendimiento en test oculto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y dos cámaras RGB a 640 × 480, la carga es moderada y cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: el autor indica usar CUDA para la configuración de inferencia suministrada; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, por el tamaño del modelo, aunque no se documentan requisitos mínimos exactos.
- Opciones de despliegue: LeRobot (carga del directorio del repositorio como checkpoint ACT), con Isaac Sim para el entorno simulado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se conoce la mediana de tiempo de completado de la tarea (34,49 s simulados).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma tarea o tamaño.

## Limitaciones y advertencias

- Ámbito restringido: solo cubre la tarea Entry Level de un solo brazo en simulación; no sirve para emparejamiento de colores multibin ni para hardware real.
- Robustez limitada: ampliar el rango de colocación a ±6,5 cm reduce el éxito a 35/40, lo que sugiere sensibilidad a variaciones del entorno.
- Resultados no representativos del test oculto: la evaluación es local en simulador público y el propio autor advierte que no mide el rendimiento en test oculto.
- Licencia no declarada: no hay información sobre uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: al no ser un modelo de lenguaje, no aplica soporte multilingüe.
- Dependencia del pipeline: requiere conservar ambos procesadores y sus estados de normalización, y usar CUDA según la configuración suministrada; un uso incorrecto invalida los resultados.
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Sesgos: no documentados; al entrenarse con demostraciones scriptadas, puede heredar sesgos de la política generadora de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mumi5487/toy-blocks-act-avg003
- Registros de entrenamiento, rollout y evaluación: https://github.com/DerekKO226/physical-ai26-course-project/tree/ACT-Jackson/experiments/act

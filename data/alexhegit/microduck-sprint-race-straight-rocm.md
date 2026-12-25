# alexhegit/microduck-sprint-race-straight-rocm

## Resumen

`microduck-sprint-race-straight-rocm` es una política de control para el robot caminante Microduck, publicada por el usuario `alexhegit` en Hugging Face. No es un modelo de lenguaje: se trata de un controlador de locomocion entrenado con aprendizaje por refuerzo (PPO sobre MuJoCo) que mapea 61 observaciones de estado a 14 consignas de posicion articular, ejecutandose a 50 Hz. El artefacto se distribuye en formato ONNX con etiqueta de pipeline `robotics`.

La relevancia practica del modelo radica en que documenta un flujo de entrenamiento completo (entorno de simulacion `microduck_rl_unilab`, algoritmo PPO) ejecutado sobre GPU AMD con ROCm, y en que la politica resultante se declara participante del evento `sprint-2m` de la Microduck Arena, con un resultado local declarado de 1.338 s y 5 de 5 ensayos validos. Para equipos que trabajan con robots cuadrupedos de bajo coste o que quieren validar cadenas de entrenamiento RL fuera del ecosistema CUDA, es un punto de partida reproducible.

El modelo no incluye informacion sobre parametros, arquitectura de red (mas alla de que es una politica densa, segun el texto de la model card) ni idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica densa de RL (PPO) para control articular; topologia interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera con 61 observaciones por paso) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una politica de control para el Microduck, un robot caminante. La interfaz es explicita: recibe 61 observaciones y emite 14 objetivos de posicion articular a una frecuencia de 50 Hz. Segun la model card, la arquitectura de red se describe como "dense", aunque no se detallan numero de capas, dimensiones ocultas ni funciones de activacion.

El entrenamiento se realizo con PPO (Proximal Policy Optimization) sobre MuJoCo, utilizando el proyecto `microduck_rl_unilab` del repositorio `rocPAI-Forge`. La ejecucion se llevo a cabo en una GPU AMD con ROCm, de ahi el sufijo `rocm` del identificador. No se especifican presupuesto de pasos de entrenamiento, hiperparametros, distribucion de recompensas ni semillas. La model card indica que se trata de un "fresh sprint_race_v4 dense Arena pick" con un resultado local de 1.338 s y 5/5 intentos, sin desglose adicional de metricas.

## Capacidades

- Control de locomocion del robot Microduck en la tarea `sprint-2m` (carrera en linea recta de 2 metros).
- Mapeo directo de observaciones (61) a consignas articulares (14) a 50 Hz.
- Inferencia en tiempo real mediante ONNX Runtime, con soporte implicito para ejecucion en GPUs AMD (ROCm) y, por el formato, en CPU y otros backends compatibles con ONNX.
- No soporta generacion de texto, vision, tool calling, agentes ni procesamiento de lenguaje natural.
- No se documentan capacidades multilingues ni modos especiales de razonamiento.

## Casos de uso

- Validacion de politicas de locomocion en simulacion: ejecutar el ONNX en MuJoCo o en un simulador compatible para reproducir el resultado declarado de 1.338 s y comprobar la robustez de la politica en la tarea `sprint-2m`.
- Punto de partida para fine-tuning con PPO: usar la politica como inicializacion en `microduck_rl_unilab` para entrenar tareas de locomocion mas complejas (giros, rampas, terrenos irregulares).
- Despliegue en robot fisico: exportar la politica a un controlador embebido que ejecute inferencia ONNX a 50 Hz sobre el Microduck real, aprovechando las 61 entradas y 14 salidas documentadas.
- Benchmark de entrenamiento RL en ROCm: reproducir la cadena completa (MuJoCo + PPO + ROCm) para medir rendimiento y comparar con alternativas CUDA en el mismo entorno.
- Comparativa en la Microduck Arena: inscribir el modelo en el evento `sprint-2m` y contrastar sus tiempos con otras politicas participantes publicadas en el Space.
- Base para investigacion en control de bajo coste: emplear la politica como referencia al estudiar tecnicas de sim-a-real transfer o de destilacion a controladores clasicos en robots caminantes economicos.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es el resultado local declarado en la model card:

| Metrica | Valor |
|---|---|
| Tiempo en `sprint-2m` (local) | 1.338 s |
| Ensayos validos | 5/5 |
| Frecuencia de control | 50 Hz |

No se han publicado resultados de benchmarks adicionales (recompensa media, tasa de exito en simulacion extendida, comparaciones con otras politicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB y la politica es densa con 61 entradas y 14 salidas, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: el autor indica ejecucion en GPU AMD con ROCm; por el formato ONNX, cualquier GPU con soporte de ONNX Runtime (NVIDIA, AMD, Intel) o incluso CPU deberia ser suficiente.
- Cabida en GPU de consumo: si, con alta probabilidad en cualquier GPU de consumo actual, aunque no se aportan cifras concretas de memoria.
- Opciones de despliegue: ONNX Runtime (backend ROCm indicado por el autor, y CPU/CUDA por compatibilidad del formato), integracion en el bucle de control del simulador MuJoCo o del robot fisico.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el tiempo total de la carrera declarada (1.338 s) y la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexhegit/microduck-sprint-race-straight-rocm | Politica RL densa (ONNX) | no disponible | no disponible (61 obs / 14 act) | Apache 2.0 | Hugging Face |
| Otras politicas del Microduck Arena (`sprint-2m`) | Politicas RL | no disponible | no disponible | no disponible | Space de Pollen Robotics |
| Referencias de control clasico para Microduck | Controladores no neuronales | N/A | N/A | no disponible | Repositorios del proyecto |

No se dispone de datos cuantitativos de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a categoria, formato y licencia.

## Limitaciones y advertencias

- No hay informacion sobre sesgos, pero al tratarse de una politica entrenada en simulacion, existe riesgo de brecha sim-a-real (dinamica, friccion, latencias de actuadores) que la model card no cuantifica.
- El resultado de 1.338 s y 5/5 ensayos es una medicion local declarada por el autor, sin protocolo de evaluacion publico ni verificacion independiente.
- No se especifica la topologia de la red (capas, activaciones, normalizacion de observaciones), lo que dificulta auditar el comportamiento o reentrenar la politica.
- La tarea es muy restringida (carrera en linea recta de 2 metros); no hay evidencia de generalizacion a giros, obstaculos, terrenos irregulares o perturbaciones externas.
- El modelo no procesa lenguaje ni vision; cualquier uso fuera del control articular del Microduck no es aplicable.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero no se documenta si el entorno de entrenamiento (`microduck_rl_unilab`) o los assets del simulador tienen condiciones adicionales.
- La ausencia de idiomas y de especificaciones de cuantizacion impide planificar despliegues con requisitos formales de internacionalizacion o de precision numerica.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-race-straight-rocm
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab

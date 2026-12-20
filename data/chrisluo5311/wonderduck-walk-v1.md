# chrisluo5311/wonderduck-walk-v1

## Resumen

Wonder Duck Walk v1 es una política de locomoción bípeda entrenada mediante aprendizaje por refuerzo (PPO) para el robot WonderDuck de Hiwonder, un pequeño robot con forma de pato de dos patas. La desarrolla el usuario chrisluo5311 y se publica en Hugging Face bajo licencia Apache-2.0. El modelo resuelve el problema de generar comandos de articulación que hagan caminar al robot en las direcciones solicitadas (adelante, atrás, lateral y giro) a partir de observaciones propioceptivas y de comando de velocidad.

La política es una red MLP de 512-256-128 con activación ELU, entrenada desde cero con PPO y una pérdida de simetría izquierda-derecha en el simulador MuJoCo Warp a través de mjlab 1.3.0, con 1.028 entornos paralelos, 5.000 iteraciones y 123.360.000 pasos de entorno, todo ello en CPU de un Apple M2 Max durante unas 61,5 horas. Se distribuye como `policy.onnx` con normalización de observaciones integrada: entrada `obs` de forma `[1, 61]` y salida `actions` de forma `[1, 14]`, a 50 Hz de frecuencia de control.

Su relevancia radica en que demuestra que es posible entrenar políticas de locomoción para robots bípedos pequeños íntegramente en CPU de un portátil, y en que ofrece un artefacto ONNX listo para integrarse en el simulador WonderRL o en el repositorio wonderduck_rl de Hiwonder. No obstante, es un modelo exclusivamente de simulación: no se ha probado en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 512-256-128 con activación ELU (política de aprendizaje por refuerzo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje); observación de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX en precisión nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (los archivos de política; el modelo 3D del vídeo es CC BY-NC-SA 4.0 de Hiwonder y no se incluye) |
| Formato de pesos | ONNX (`policy.onnx`) y checkpoint PyTorch (`checkpoints/model_5099.pt`) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa de tres capas ocultas con dimensiones 512, 256 y 128 y activación ELU. Se entrenó con el algoritmo PPO implementado en rsl_rl, incorporando una pérdida de simetría izquierda-derecha. El entorno de entrenamiento es `Mjlab-Velocity-Flat-Wonderduck` (terreno plano), simulado con MuJoCo Warp a través de mjlab 1.3.0 y PyTorch 2.9.1. La observación tiene 61 dimensiones: velocidad angular (3), gravedad proyectada (3), posiciones articulares (14), velocidades articulares (14), acciones previas (14), comando de velocidad (3), comando de cabeza (4) y comando de cuerpo (6). La acción tiene 14 dimensiones, correspondientes a las articulaciones del robot, y el control se ejecuta a 50 Hz.

El entrenamiento partió de un calentamiento de 100 iteraciones con 16 entornos (38.400 pasos) y continuó durante 5.000 iteraciones (numeradas de 100 a 5.099) con 1.028 entornos paralelos, acumulando 123.360.000 pasos de entorno en aproximadamente 61,5 horas sobre la CPU de un Apple M2 Max con 32 GB de memoria, con semilla 42. Los comandos de entrenamiento cubrieron ±0,4 m/s adelante/atrás, ±0,3 m/s lateral y ±1,0 rad/s de giro; además se variaron fricción, masa y desfases de sensores, y se aplicaron empujones cada 3 a 6 segundos. La recompensa media pasó de -0,59 en la primera iteración a 130,04 en la última (media de las últimas 100: 133,16), con un máximo de 138,16 en la iteración 5.075; la longitud media de episodio (máximo 1.000 pasos, 20 segundos) subió de 23,64 a 947,68 pasos, y el valor registrado de caídas bajó de 13,08 a 0,17.

## Capacidades

- Generación de comandos de locomoción bípeda en cuatro direcciones: avance, retroceso, desplazamiento lateral y giro.
- Seguimiento de comandos de velocidad dentro de los rangos entrenados: ±0,4 m/s adelante/atrás, ±0,3 m/s lateral y ±1,0 rad/s de giro.
- Integración de normalización de observaciones dentro del propio archivo ONNX, de modo que la inferencia no requiere preprocesado adicional.
- Inferencia ligera mediante ONNX Runtime con una única pasada por paso de control a 50 Hz.
- Robustez moderada a perturbaciones: el entrenamiento incluyó empujones periódicos y variaciones de fricción, masa y desfases de sensores.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es una política de control motor, no un modelo de lenguaje.

## Casos de uso

- Simulación de locomoción en WonderRL: importar `policy.onnx` como modelo de caminata en la aplicación WonderRL de Hiwonder para conducir el pato virtual con el teclado y validar comportamientos de marcha antes de pasar al robot físico.
- Investigación en aprendizaje por refuerzo para robótica: usar el checkpoint `model_5099.0.pt` y `agent.yaml` como punto de partida para reanudar el entrenamiento con nuevas recompensas, dominios o morfologías, aprovechando que toda la configuración de PPO y de red está documentada.
- Desarrollo de tareas de locomoción en mjlab: emplear la política como línea base en el entorno `Mjlab-Velocity-Flat-Wonderduck` para comparar algoritmos, hiperparámetros o esquemas de simetría.
- Evaluación de pipelines de despliegue ONNX en robótica: integrar `policy.onnx` en un bucle de control a 50 Hz con ONNX Runtime para medir latencia y throughput en hardware diverso antes de portar la política a un robot real.
- Educación y demostraciones: el modelo y el vídeo `replay.mp4` sirven para ilustrar de forma reproducible cómo se entrena una política de marcha bípeda con PPO en CPU, con métricas de recompensa, longitud de episodio y caídas documentadas.
- Base para transferencia a hardware: aunque no está probado en robot real, la política puede servir como inicialización para ajuste fino con dinámicas reales o para pruebas con el robot suspendido y alimentación controlada, según recomienda el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí proporciona métricas de entrenamiento y de velocidad alcanzada en simulación:

| Metrica | Primera iteracion | Ultima iteracion | Media de las ultimas 100 |
|---|---|---|---|
| Recompensa media | -0,59 | 130,04 | 133,16 |
| Longitud media de episodio (pasos, max. 1.000) | 23,64 | 947,68 | 967,03 |
| Caidas (valor registrado) | 13,08 | 0,17 | 0,12 |

| Comando | Velocidad alcanzada (% del comando) |
|---|---|
| Avance 0,15 m/s | 53% |
| Avance 0,30 m/s | 58% |
| Avance 0,40 m/s | 49% |
| Retroceso 0,30 m/s | 70% |
| Izquierda 0,25 m/s | 37% |
| Derecha 0,25 m/s | 43% |
| Giro izquierda 0,8 rad/s | 75% |
| Giro derecha 0,8 rad/s | 86% |

Las mediciones de velocidad se obtuvieron en simulación con comandos fijos y sin empujones, con 4 patos simulados por comando y promediando sobre 3,5 s; ningún pato cayó durante la prueba. El autor advierte de que la muestra es pequeña y los valores son aproximados. El valor de caídas es una media por paso de simulación sobre todos los entornos, no un porcentaje ni un recuento por iteración.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño de la red (MLP 512-256-128) la huella es mínima y cabe en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó íntegramente en CPU de un Apple M2 Max con 32 GB, por lo que la inferencia no requiere GPU.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el reducido tamaño de la red, aunque no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (librería declarada en el repositorio), aplicación WonderRL de Hiwonder y las herramientas de simulación de `wonderduck_rl`.
- Latencia y throughput estimados: no disponibles; el control opera a 50 Hz (20 ms por paso), pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wonder Duck Walk v1 | Política RL (MLP 512-256-128) para WonderDuck | no disponible | no aplica (obs. 61 dims a 50 Hz) | Recompensa media 133,16; velocidad alcanzada 37-86% del comando | Apache-2.0 | Hugging Face, ONNX + checkpoint |
| Microduck RL (pollen-robotics) | Política RL para Microduck, proyecto base | no disponible | no disponible | no disponible | no disponible en la información | GitHub `pollen-robotics/microduck_rl` |
| wonderduck_rl (Hiwonder) | Tareas de entrenamiento y modelo del robot WonderDuck | no disponible | no disponible | no disponible | Apache-2.0 (código de entrenamiento) | GitHub `Hiwonder/wonderduck_rl` |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas; la comparativa se limita a la categoría y a la disponibilidad de los proyectos relacionados citados por el autor.

## Limitaciones y advertencias

- No está probada en hardware real: el autor recomienda probarla con el robot sujeto y con el corte de alimentación a mano.
- Camina más despacio de lo comandado, especialmente en desplazamiento lateral (37-43% de la velocidad solicitada).
- Entrenada únicamente en terreno plano; no hay evidencia de funcionamiento en superficies irregulares o con pendientes.
- Específica para WonderDuck: otros robots, incluido el similar Microduck, tienen cuerpos distintos y necesitan su propia política.
- Las métricas de velocidad proceden de una prueba pequeña (4 patos por comando, 3,5 s) y deben tratarse como aproximadas.
- El modelo 3D mostrado en el vídeo pertenece a Hiwonder bajo CC BY-NC-SA 4.0 y no se incluye en el repositorio; la licencia Apache-2.0 cubre solo los archivos de política.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, tool calling ni multilingüismo, y no debe evaluarse con benchmarks de LLM.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo relevante es el fallo de la política ante comandos fuera del rango entrenado o perturbaciones no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisluo5311/wonderduck-walk-v1
- Vídeo de demostración: https://huggingface.co/chrisluo5311/wonderduck-walk-v1/resolve/main/replay.mp4
- Repositorio wonderduck_rl de Hiwonder: https://github.com/Hiwonder/wonderduck_rl
- Repositorio microduck_rl de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Framework mjlab: https://github.com/mujocolab/mjlab
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-NC-SA 4.0 del modelo 3D: https://creativecommons.org/licenses/by-nc-sa/4.0/

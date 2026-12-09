# GinDuck/microduck-roller-sprint-2m-roller-2-m

## Resumen

microduck-roller-sprint-2m-roller-2-m es una política de control por refuerzo (reinforcement learning) entrenada para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es un controlador de locomoción que produce acciones motoras a 50 Hz a partir de observaciones de 61 dimensiones, y se ejecuta sobre ruedas (rollers) en lugar de patas para maximizar la velocidad. Lo publica el usuario GinDuck como segundo checkpoint de su serie "roller", siguiendo una receta de entrenamiento compartida por TheSauceman.

La relevancia de este checkpoint es concreta y acotada: es una política "perpetua" que mantiene la marcha indefinidamente hasta que se le ordena lo contrario, y que según el autor completa el recorrido de prueba en aproximadamente 1,5 a 1,6 segundos. Se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio grafo, lo que simplifica el despliegue en el robot: se alimentan observaciones en bruto y el modelo devuelve las 14 acciones articulares.

El modelo se enmarca en el ecosistema microduck-challenges, un conjunto de retos de entrenamiento con mjlab (entorno de RL basado en MuJoCo). Su tamaño de repositorio es de 0,0 GB según Hugging Face, con 26 descargas y sin likes en el momento de la consulta, lo que indica un artefacto de nicho dentro de una comunidad pequeña de robótica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal de control; topología no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Entorno de entrenamiento | mjlab-microduck 0.1.0 (commit 1efd853be) |
| Task ID | Mjlab-RollerSprint2m-MicroDuck |
| Checkpoint | 5000 |
| Semilla | 1 |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, funciones de activación). Lo que sí se documenta es el pipeline completo de entrenamiento: la política se entrena con mjlab, un framework de RL para robótica construido sobre MuJoCo, dentro del repositorio microduck-challenges (rama `race-2`, commit `b44f7ffc9`). El entrenamiento usa 2048 entornos en paralelo, un máximo de 6000 iteraciones del agente y semilla 1, con registro en TensorBoard bajo el nombre de ejecución `roller-2`. El checkpoint publicado corresponde a la iteración 5000.

Una innovación práctica destacable es que el normalizador de observaciones está integrado ("baked") en el propio `policy.onnx`, de modo que el consumidor no necesita replicar la normalización por separado: se alimentan observaciones crudas. El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas, por lo que repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable pero no idéntica. No se especifica el número de tokens ni composición de dataset, ya que no aplica: el "dataset" es la simulación física del robot sobre ruedas.

## Capacidades

- Locomoción perpetua sobre ruedas: mantiene la marcha de forma indefinida hasta recibir una orden de parada, sin episodios de duración fija.
- Control a 50 Hz con 61 entradas de observación y 14 salidas de acción, adaptado a la morfología del microduck.
- Ejecución de una marcha de sprint orientada a velocidad (el autor reporta 1,5–1,6 s en su recorrido de prueba).
- Despliegue directo en robot mediante `robotctl policy load <slot>`, cargando la política en una ranura del daemon.
- Inferencia autocontenida en ONNX con normalización de observaciones incluida.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de texto, visión o audio: es exclusivamente un controlador motor.

## Casos de uso

- Carreras y competiciones en la Microduck Arena: la política está entrenada específicamente para el reto RollerSprint2m, por lo que se usaría como participante directo en las pruebas cronometradas de la arena, aprovechando su tiempo de ~1,5–1,6 s.
- Demostraciones de locomoción rápida sobre ruedas: útil para vídeos, ferias o material divulgativo donde se quiere mostrar al microduck desplazándose a máxima velocidad de forma continua.
- Base de comparación en experimentos de RL: al estar publicados task_id, commit, semilla e hiperparámetros, sirve como referencia reproducible (cualitativamente) para medir el efecto de cambios en la recompensa o el entorno.
- Punto de partida para fine-tuning: una política que ya resuelve el sprint sobre ruedas puede servir como inicialización para variantes con obstáculos, curvas o terrenos distintos, reduciendo el coste de entrenamiento desde cero.
- Pruebas de integración del stack microduck: cargar esta política en una ranura permite validar el daemon, el pipeline ONNX y el manifiesto de políticas en un robot real antes de desplegar controladores propios.
- Benchmark de hardware de inferencia: al ser un modelo pequeño en ONNX a 50 Hz, es útil para medir latencia del bucle de control en distintas plataformas embebidas que acompañan al microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El único dato de rendimiento aportado por el autor es cualitativo y de su propio entorno: finaliza el recorrido de prueba en aproximadamente 1,5 a 1,6 segundos.

| Metrica | Valor | Fuente |
|---|---|---|
| Tiempo en recorrido de prueba | ~1,5–1,6 s | Pruebas propias del autor |
| Frecuencia de control | 50 Hz | Model card |
| Checkpoint publicado | 5000 | Model card |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un modelo de muy pocos parámetros, probablemente inferible en CPU.
- GPU recomendadas: no especificadas; para entrenamiento, el autor usa GPU (entrenamiento con 2048 entornos paralelos en mjlab), pero no indica modelo.
- Compatibilidad con GPU de consumo: muy probable dada la ausencia de datos de tamaño y el formato ONNX, pero no confirmada en la documentación.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto) y el daemon `robotctl` del ecosistema microduck; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el único requisito conocido es sostener 50 Hz en el bucle de control.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension observacion / accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-roller-sprint-2m-roller-2-m | Política RL sobre ruedas | 61 / 14 | 50 Hz | no disponible | Hugging Face (GinDuck) |
| Otros checkpoints de la serie "roller" de GinDuck | Política RL sobre ruedas | 61 / 14 (presumible) | 50 Hz (presumible) | no disponible | Hugging Face (mismo autor) |
| Políticas del repositorio microduck-challenges | Políticas RL para retos microduck | variable | variable | según repositorio | GitHub (Pollen Robotics) |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación se limita a la categoría y al ecosistema.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una tarea concreta (sprint sobre ruedas en el reto RollerSprint2m) y no se espera que generalice a otras morfologías, terrenos o configuraciones sin reentrenamiento.
- Licencia no disponible: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento no es bit-reproducible; los pesos publicados no pueden regenerarse de forma idéntica.
- Dependencia del ecosistema microduck: el manifiesto sigue el esquema 2 del daemon y la carga se hace vía `robotctl`; fuera de ese stack requiere adaptación manual.
- Sin datos de robustez: no se documentan pruebas ante perturbaciones, cambios de superficie, desgaste de ruedas o variaciones de batería, lo que limita la confianza para uso prolongado en producción.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero tampoco se documenta el comportamiento ante condiciones fuera de distribución.
- Madurez baja: 26 descargas y 0 likes indican un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-m
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/

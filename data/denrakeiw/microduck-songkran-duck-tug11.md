# DenRakEiw/microduck-songkran-duck-tug11

## Resumen

`microduck-songkran-duck-tug11` es una política de control para robots, no un modelo de lenguaje. Se trata de un artefacto de aprendizaje por refuerzo entrenado para la plataforma microduck de Pollen Robotics, un robot cuadrúpedo de pequeno tamano. La política resuelve una tarea concreta de locomotion competitiva denominada TugOfWar (tira y afloja), en la que el robot debe mantener traccion y equilibrio contra un oponente simulado. El autor es el usuario de Hugging Face DenRakEiw y el modelo se publica bajo la libreria `microduck` con pesos en formato ONNX.

El artefacto es una politica perpetua: una vez cargada en una ranura de politica del daemon del robot, se ejecuta de forma continua hasta que se le indique lo contrario. Recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, lo que la situa en el regimen de control reactivo de alta frecuencia tipico de la robótica de patas. El repositorio tiene 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un artefacto de experimentacion mas que un modelo de proposito general.

La relevancia de esta ficha es acotada: no compite en la categoria de modelos de lenguaje ni de vision, sino que documenta un caso de uso de RL aplicado a robótica con un pipeline de entrenamiento reproducible (mjlab + microduck-challenges). No se dispone de informacion sobre licencia, idiomas ni benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo exportada a ONNX (arquitectura de red no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica reactiva; ventana de observacion de 61 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de politicas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio de entrenamiento | 10.5 s |
| Entornos paralelos de entrenamiento | 2048 |
| Iteraciones maximas | 2500 |
| Checkpoint exportado | 18300 |
| Semilla | 54 |

## Arquitectura y entrenamiento

La politica se entrena con aprendizaje por refuerzo en simulacion mediante el framework `mjlab` (version base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre la tarea `Mjlab-TugOfWar-MicroDuck`. El entrenamiento parte de un checkpoint anterior (`model_16100.pt` de la ejecucion `2026-12-05_03-17-35_tw61-c`) y aplica un currículo por etapas sobre pesos de recompensa y rangos de accion, con un coeficiente de entropia que varia entre 0.001 y 0.006. Se emplean 2048 entornos paralelos durante 2500 iteraciones maximas con semilla 54, y el oponente se modela como una mezcla de politicas: `titan-v1/policy.onnx` al 0.7 y `reference` al 0.3, con retardo de inicio de 3 iteraciones y dispersion de retardo de 3.

La innovacion tecnica destacable no esta en la arquitectura de red (no documentada) sino en el diseno del entorno y las recompensas: pesos especificos para `pit-margin-reward` (2.0), `marker-verdict` (50.0), `settle-gap` (10.0), `back-pull` (2.0), `track-linear-velocity` (1.0), `head-pose-tracking` (0.8) y `heading-hold` (0.4), ademas de penalizaciones negativas para `exploded-out` (-100.0). El currículo ajusta `action-rate-weight`, `head-pose-bias-weight`, `com-range` y `head-com-range` en etapas sucesivas. El normalizador de observaciones esta embebido en `policy.onnx`, de modo que el robot debe alimentar observaciones en crudo. El autor advierte que el reentrenamiento con la misma semilla produce una politica comparable pero no identica, ya que el RL en GPU no es reproducible bit a bit entre maquinas.

## Capacidades

- Control locomotor reactivo a 50 Hz para el robot cuadrupedo microduck.
- Ejecucion de una marcha (gait) perpetua cargada en una ranura de politica del daemon.
- Tarea especifica de tira y afloja (TugOfWar): mantener traccion, equilibrio y orientacion contra un oponente.
- Procesamiento de observaciones de 61 dimensiones y emision de 14 acciones continuas.
- Normalizacion de observaciones integrada en el grafo ONNX.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Investigacion en RL para robótica: servir como politica de referencia o baseline en la tarea TugOfWar del repositorio `microduck-challenges`, permitiendo comparar curriculos y pesos de recompensa.
- Despliegue en el robot microduck: cargar la politica en una ranura mediante `robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-tug11` para ejecutar la marcha en hardware real.
- Generacion de oponentes sinteticos: usar la politica como sparring en entrenamientos de otras politicas, tal como el autor hace con `titan-v1`, ajustando la mezcla de oponentes.
- Estudio de robustez frente a perturbaciones: al ser una politica perpetua, permite evaluar deriva y estabilidad en ejecuciones largas sin reinicio de episodio.
- Reproduccion de experimentos: el comando documentado con semilla 54 y commit `6c0b5d452` permite replicar el pipeline y validar resultados de entrenamiento.
- Docencia y divulgacion: ejemplo compacto de pipeline RL simulacion-a-realidad (sim2real) con exportacion ONNX y manifiesto de politica estandarizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es 0.0 GB y la red no esta documentada, por lo que la huella es presumiblemente muy reducida.
- GPU recomendadas: no disponible para inferencia; para reentrenamiento se emplean 2048 entornos paralelos, lo que requiere GPU de datacenter (A100, H100 o similar).
- Cabe en GPU de consumo: probablemente si, dada la ausencia de pesos de gran tamano, pero no confirmado.
- Opciones de despliegue: runtime ONNX en el daemon microduck mediante `robotctl`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: control a 50 Hz (20 ms por ciclo); throughput de entrenamiento no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension obs./accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-songkran-duck-tug11 | Politica RL ONNX (TugOfWar) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| titan-v1 (referenciado como oponente) | Politica RL ONNX | no disponible | no disponible | no disponible | referenciada en el entrenamiento |
| reference (oponente base) | Politica RL | no disponible | no disponible | no disponible | referenciada en el entrenamiento |

No se dispone de datos publicos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto de nicho: solo es util con el robot microduck y el daemon correspondiente; no es un modelo de proposito general.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin benchmarks publicos: el rendimiento real en hardware no esta cuantificado en la informacion disponible.
- Entrenamiento no reproducible bit a bit: misma semilla y comando producen pesos distintos.
- Exportado desde un checkout con cambios sin commitear, lo que puede afectar a la reproducibilidad exacta.
- Tarea muy especifica (TugOfWar): la politica no generaliza a otras tareas sin reentrenamiento.
- Sin informacion sobre sesgos, alucinacion o cobertura idiomatica por no ser un modelo linguistico.
- Riesgo de deriva en ejecucion perpetua: al no terminar por si sola, requiere supervision y un mecanismo externo de parada.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug11
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges

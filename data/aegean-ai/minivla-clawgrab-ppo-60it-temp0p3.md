# aegean-ai/minivla-clawgrab-ppo-60it-temp0p3

## Resumen

MiniVLA es un modelo de vision-lenguaje-accion (VLA) de pequeno tamano desarrollado por aegean-ai, orientado a tareas de control robotico en entornos simulados. La variante concreta `minivla-clawgrab-ppo-60it-temp0p3` es el resultado de un ajuste fino mediante aprendizaje por refuerzo (PPO) sobre una politica previa entrenada por imitacion (behavioral cloning), optimizando una recompensa dispersa de entrega ("sparse delivery reward") en el entorno ClawGrab.

El modelo parte de la familia MiniVLA, disenada para ser ligera y desplegable en hardware modesto, y esta especializada en una unica tarea de manipulacion. Con aproximadamente 916 mil parametros (915.853 segun los pesos en safetensors), se trata de un modelo de escala muy reducida, mas cercano a una politica de control especializada que a un VLM generativo de proposito general. El sufijo del identificador indica 60 iteraciones de PPO y una temperatura de muestreo de 0.3 durante el ajuste.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline de RL sobre politicas VLA pequenas, y como punto de partida para experimentos de investigacion en aprendizaje por refuerzo aplicado a robotica simulada. No esta pensado para uso general ni para tareas fuera de su entorno de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA); detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card es extremadamente escueta y no detalla la arquitectura interna. Por la denominacion MiniVLA y el tamano de los pesos, se trata de una politica que combina percepcion visual y consigna linguistica para producir acciones de control, tipicamente mediante un codificador visual ligero seguido de un modulo de fusion y una cabeza de acciones. No se especifican el numero de capas, la dimension oculta ni el tipo de codificador visual.

El entrenamiento consta de dos fases segun la informacion disponible: una primera fase de behavioral cloning (imitacion supervisada) y una segunda fase de ajuste con PPO contra una recompensa dispersa de entrega en el entorno ClawGrab, ejecutada durante 60 iteraciones con temperatura 0.3. No se indica el numero de tokens, la composicion del dataset, ni si hubo etapas adicionales de RLHF o DPO. La innovacion principal es el propio pipeline de RL sobre una politica VLA de muy bajo parametraje.

## Capacidades

- Control robotico en el entorno ClawGrab: genera acciones a partir de observaciones visuales y una consigna de tarea.
- Percepcion visual integrada para la toma de decisiones de manipulacion.
- Aprendizaje por refuerzo aplicado: la politica ha sido optimizada para maximizar una recompensa de entrega dispersa.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso mas alla del bucle de control del entorno.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales como thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el modelo sirve como politica de referencia para comparar variantes de PPO (temperatura, iteraciones) sobre una misma tarea de manipulacion.
- Reproduccion de experimentos: al estar publicada una variante concreta (60 iteraciones, temperatura 0.3), permite replicar y contrastar resultados frente a otras variantes del mismo autor.
- Baseline en entornos simulados de entrega de objetos: util para medir la mejora de una politica de imitacion tras el ajuste con RL.
- Docencia y divulgacion: ejemplo compacto (menos de un millon de parametros) de un pipeline completo VLA con behavioral cloning y PPO.
- Evaluacion de recompensas dispersas: sirve para estudiar como una politica pequena se comporta cuando la senal de recompensa es escasa y llega tarde.
- Prototipado rapido en simulacion: por su tamano minimo, puede ejecutarse en CPU o GPU de gama baja para iterar sobre el bucle de evaluacion sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una metrica de historial descrita como "list of 7 values", sin valores numericos ni contexto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 915.853 parametros, en fp32 ocupa aproximadamente 3,7 MB de pesos, por lo que la memoria dominante sera la del codificador visual y el runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos embebidos con recursos limitados.
- Opciones de despliegue: el formato safetensors sugiere carga mediante PyTorch o la libreria del proyecto MiniVLA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para una politica VLA de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it-temp0p3 | 915.853 | no disponible | Control VLA en ClawGrab | Apache 2.0 | Hugging Face |
| Otras variantes MiniVLA del mismo autor | no disponible | no disponible | Control VLA en ClawGrab | Apache 2.0 (presumible) | Hugging Face |
| Politicas VLA de mayor escala (p. ej. familias OpenVLA o RT-2) | ordenes de magnitud superior | no disponible | Manipulacion general | variable | variable |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Especializacion extrema: la politica esta entrenada para una unica tarea y un unico entorno (ClawGrab); no generaliza a otras tareas ni dominios.
- Sesgos conocidos: no documentados, pero al derivar de behavioral cloning hereda los sesgos y la distribucion del dataset de imitacion original.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la politica puede producir acciones incorrectas o inseguras fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: no documentadas; no se especifican idiomas ni ventana de contexto.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el uso comercial real esta limitado por la naturaleza de la tarea.
- Caveat para produccion: no debe desplegarse en un robot real sin validacion exhaustiva en simulacion y sin mecanismos de seguridad externos.
- Documentacion insuficiente: la model card no aporta detalles de arquitectura, datos ni evaluacion, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-temp0p3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

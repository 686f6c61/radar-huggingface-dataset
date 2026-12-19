# cagataydev/microduck-ma-022-zipper-merge

## Resumen

`cagataydev/microduck-ma-022-zipper-merge` es una política de control multiagente entrenada mediante refuerzo (MAPPO) para coordinar a cuatro robots bípedos MicroDuck en un entorno de simulación MuJoCo. Forma parte de la colección MicroDuck Multi Agent (posición 22 de 50) y su tarea, denominada "zipper merge", consiste en intercalar cuatro robots que arrancan escalonados en carriles adyacentes hasta formar una única fila recta, intercambiando posiciones sin colisionar entre ellos.

El modelo se presenta como un coordinador de simulación: no es un modelo de lenguaje ni de visión, sino un actor de política (pesos en formato `.npz` cargables con NumPy) acompañado de un crítico central (`.pt`) usado únicamente durante el entrenamiento. El actor comparte parámetros entre los cuatro robots, observa el objetivo local de cada uno, su movimiento, las posiciones y velocidades relativas de sus compañeros, los vectores de objetivo anunciados y un reloj de fase, y emite consignas de rumbo y ritmo a 2,5 Hz que un rastreador de rumbo y la marcha congelada Pollen VelStand convierten en objetivos articulares a 50 Hz.

Su relevancia es acotada pero técnica: sirve como referencia reproducible de coordinación multiagente con restricciones de contacto y plazos estrictos, y como base para estudiar generalización de políticas MAPPO en tareas de formación de filas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pesados se distribuyen como ficheros sueltos enlazados desde la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO (multi-agent PPO) con actor compartido entre 4 robots; no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observación por paso con reloj de fase) |
| Tipos de cuantizacion | no disponible (pesos en `.npz` para NumPy con `allow_pickle=False`; crítico en `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.npz` (actor, cargado con NumPy) y `.pt` (crítico central); archivo fuente `source.tar.gz`; vídeo `replay.mp4` y `episode.json` |

## Arquitectura y entrenamiento

La política sigue un esquema MAPPO con un actor por tarea que comparte parámetros entre los cuatro robots y un crítico central que, durante el entrenamiento, observa las cuatro poses, velocidades y objetivos. Cada robot recibe como entrada su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. El actor opera a 2,5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand (de `pollen-robotics/microduck-policies`) traducen esas consignas en objetivos articulares a 50 Hz. La simulación MuJoCo corre a 200 Hz con retardo de servo y holgura mecánica.

El entrenamiento parte de `cagataydev/microduck-team-crossing` con las nuevas entradas inicialmente ponderadas a cero, y comprende 24 actualizaciones de 24, con 12 mundos de cuatro robots por actualización. La recompensa combina progreso del equipo, checkpoints superados, separación entre robots y equilibrio. La aleatorización física incluye fricción del suelo entre 0,80 y 1,13, tensión de alimentación entre 7,18 y 7,82 V, y variación aleatoria de posición inicial, marcas, orientación y retardo de motor. El runtime declarado usa MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 y la marcha VelStand fijada en `velstand.onnx`.

## Capacidades

- Coordinación multiagente de cuatro robots bípedos en simulación con un actor compartido.
- Formación de fila recta ("zipper merge") a partir de arranques escalonados en carriles adyacentes, con intercambio de posiciones.
- Cumplimiento de checkpoints con plazos: cada robot debe estar a menos de 8,5 cm de su marca en cada instante de control.
- Restricción estricta de contacto: un solo contacto entre robots o un eje vertical muestreado del tronco igual o inferior a 0,75 hace fallar toda la ejecución.
- Control de rumbo y ritmo a 2,5 Hz con seguimiento de rumbo y marcha a 50 Hz.
- Observación de intenciones de compañeros mediante vectores de objetivo anunciados.
- No dispone de generación de texto, razonamiento simbólico, código, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación reproducible de políticas MAPPO: el repositorio incluye `report.json`, `trials.json` y `episode.json`, de modo que un investigador puede reproducir la evaluación sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos idénticos, y comparar variantes de controlador en igualdad de condiciones.
- Estudio de coordinación con restricciones de contacto: la métrica de "runs with contact" (0 en las 16 ejecuciones) y el umbral de verticalidad 0,75 permiten analizar cómo una política aprende a mantener separación sin colisiones en espacios estrechos.
- Línea base para entrenamiento por transferencia: al partir de `microduck-team-crossing` con entradas nuevas a cero, sirve como ejemplo documentado de fine-tuning de una política multiagente a una tarea de formación de fila, útil para diseñar experimentos de curriculum.
- Generación de datos sintéticos de movimiento: ejecutando `multi_runtime.play(Path("."), 22, 1, weights, record=True)` se obtienen trayectorias y poses de cuatro robots con retardos de servo y holgura, aprovechables para entrenar estimadores de estado o modelos de dinámica.
- Validación de rastreadores de rumbo y marchas: al fijar la marcha VelStand y variar el actor, se puede aislar el efecto del coordinador frente al de la capa de locomoción en tareas de formación.
- Docencia y divulgación de RL multiagente: el vídeo de repetición, la coreografía tabulada por tiempos y las coordenadas nominales en centímetros facilitan explicar actor compartido, crítico central y observaciones por agente en un caso concreto.
- Pruebas de robustez a perturbaciones físicas: el rango de fricción (0,80–1,13) y de tensión (7,18–7,82 V) permite barrer condiciones y medir el error máximo medio por marca (5,1 cm declarado para MAPPO).

## Benchmarks y rendimiento

La model card reporta una evaluación sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos, comparando tres controladores:

| Controlador | Equipos superados | Ejecuciones con contacto | Erguidos | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,1 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,2 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,1 cm |

El propio autor advierte de que el empate no demuestra que el entrenamiento haya mejorado el rendimiento. El error máximo se define como la mayor distancia de cualquier robot a su marca cuando vence el plazo, promediada sobre las ejecuciones. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio figura como 0.0 GB y los pesos del actor se distribuyen en un `.npz` pequeño, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; el runtime declarado (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) no exige GPU.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU consumer, e incluso en CPU, dado que el cuello de botella es la simulación física a 200 Hz y no el cálculo de la política a 2,5 Hz.
- Opciones de despliegue: ejecución directa con el archivo `source.tar.gz` y la función `multi_runtime.play(Path("."), 22, 1, weights, record=True)`; carga del actor con NumPy (`allow_pickle=False`) y de la marcha `velstand.onnx` con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; la model card indica que el vídeo de repetición se grabó a 25 fps y que la política emite consignas a 2,5 Hz sobre una simulación a 200 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Nº de agentes | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cagataydev/microduck-ma-022-zipper-merge` | MAPPO, actor compartido | 4 | Zipper merge (formación de fila) | no disponible | Hugging Face, 0 descargas |
| `cagataydev/microduck-team-crossing` | MAPPO (modelo base) | 4 | Team crossing | no disponible | Hugging Face |
| `pollen-robotics/microduck-policies` | Marcha VelStand congelada | 1 por robot | Locomoción bípeda | no disponible | Hugging Face |
| Independent steering (línea base del informe) | Controlador independiente | 4 | Zipper merge | no disponible | Referenciado en la model card |

La comparativa se limita al ecosistema MicroDuck; no se han identificado en la información proporcionada alternativas externas equivalentes de coordinación multiagente para este robot. En la evaluación de 16 semillas, los tres controladores empatan en 16/16 equipos superados, 0 contactos y 16/16 erguidos, con errores máximos medios de 5,1 cm (MAPPO), 5,2 cm (Team Crossing) y 5,1 cm (independent steering).

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no hay muestras de Bluetooth, ensayos en mundo real ni comandos de hardware.
- El actor no pertenece a una ranura de marcha individual; no debe usarse como política de locomoción por robot.
- El empate en la evaluación frente a las líneas base implica que no hay evidencia de mejora por el entrenamiento MAPPO en esta tarea.
- Las diferencias de coma flotante entre máquinas pueden alterar los contactos y, por tanto, el resultado de una ejecución.
- La licencia no está declarada, lo que impide confirmar condiciones de uso comercial o redistribución.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática porque el modelo no procesa lenguaje.
- El alcance es de cuatro robots y una coreografía concreta (checkpoints a 0,0 s, 5,2 s y 12,0 s); no se reporta generalización a otros números de agentes, otras marcas o entornos distintos.
- El repositorio no incluye el crítico como artefacto de inferencia útil: `critic.pt` solo tiene sentido en entrenamiento.
- El SHA-256 del actor está fijado (`ae5e553046e1652111b64c76b03de2b3f581b64008236b3bbb3ac2322b682e70`), por lo que cualquier reentrenamiento o modificación invalida la reproducibilidad declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-022-zipper-merge
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck (marcha VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Vídeo de repetición: https://huggingface.co/cagataydev/microduck-ma-022-zipper-merge/resolve/main/replay.mp4
- Póster del vídeo: https://huggingface.co/cagataydev/microduck-ma-022-zipper-merge/resolve/main/poster.jpg
- Actor seleccionado (`actor.npz`): https://huggingface.co/cagataydev/microduck-ma-022-zipper-merge/resolve/main/actor.npz
- Crítico central (`critic.pt`): https://huggingface.co/cagataydev/microduck-ma-022-zipper-merge/resolve/main/critic.pt
- Archivo fuente (`source.tar.gz`): https://huggingface.co/cagataydev/microduck-ma-022-zipper-merge/resolve/main/source.tar.gz
- Informe de puntuación (`report.json`): https://huggingface.co/cagataydev/microduck-ma-022-zipper-merge/resolve/main/report.json
- Ensayos emparejados (`trials.json`): https://huggingface.co/cagataydev/microduck-ma-022-zipper-merge/resolve/main/trials.json
- Poses de reproducción (`episode.json`): https://huggingface.co/cagataydev/microduck-ma-022-zipper-merge/resolve/main/episode.json

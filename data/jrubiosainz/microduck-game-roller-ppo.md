# jrubiosainz/microduck-game-roller-ppo

## Resumen

Microduck game roller (PPO) es una política de control para robots, no un modelo de lenguaje. Se trata de un fine-tune de la política HannesVonEssen/microduck-running, desarrollada originalmente por HannesVonEssen para el robot MicroDuck de Pollen Robotics, y ajustada por jrubiosainz mediante PPO (Proximal Policy Optimization) para la prueba de 2 metros en patines de la Microduck Arena. El modelo resultante completa el circuito en 1,344 s sobre los semillas oficiales, con 200/200 llegadas y cero caídas en las semillas 1-200.

La relevancia de esta ficha es acotada: no se trata de un modelo generativo ni de propósito general, sino de un artefacto de investigación en aprendizaje por refuerzo aplicado a robótica simulada. Su interés radica en que demuestra que es posible ajustar una política de locomoción con PPO en CPU, sin GPU ni datos nuevos, dentro del propio simulador de la competición (MuJoCo 3.10.0, runner v4). La red mantiene la forma del modelo base (61 → 512 → 256 → 128 → 14, activación ELU) y conserva congelado el normalizador de entrada.

El modelo es explícitamente de simulación únicamente: ignora el comando de velocidad y no debe cargarse en un robot físico. Se distribuye bajo licencia Apache 2.0, en formato ONNX, con un tamaño de repositorio de 0,0 GB (pesos muy ligeros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (MLP) 61 → 512 → 256 → 128 → 14, activación ELU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado en ONNX en precisión original) |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`), manifiesto `manifest.json` schema 2 |
| Frecuencia de control | 50 Hz |
| Entrada | `obs` [1, 61] (observaciones crudas, normalizador integrado) |
| Salida | `actions` [1, 14] |
| Modelo base | HannesVonEssen/microduck-running (revisión `9f45af1f`, iteración 12.195) |
| Simulador | MuJoCo 3.10.0, runner versión 4 |
| Entorno de entrenamiento | microduck-playground@828d950 sobre microduck_rl@d424a0c |

## Arquitectura y entrenamiento

La política es una red MLP de cuatro capas (61 entradas, capas ocultas de 512, 256 y 128, y 14 salidas) con activación ELU, idéntica en forma a la del modelo base. El normalizador de entrada se mantiene congelado y se integra dentro del grafo ONNX, de modo que la política consume observaciones crudas. El entrenamiento se realizó con PPO sobre CPU, dentro del propio runner y la física de la Microduck Arena, sobre el circuito de roller-sprint-2m.

El proceso de ajuste consta de dos ejecuciones encadenadas: la ejecución hr1, cuyas primeras 25 iteraciones entrenaron solo un crítico nuevo hasta la iteración 499; y la ejecución hr3, ramificada desde el checkpoint de la iteración 499 de hr1 con su crítico y estado del optimizador, con una penalización por caída de 50 en lugar de 3 y una semilla aleatoria nueva, cuyas iteraciones 500 a 524 entrenaron solo el crítico. El checkpoint seleccionado es `it01525`, de la ejecución hr3. La función de recompensa combina progreso hacia delante mientras corre el reloj de carrera, penalizaciones pequeñas por velocidad lateral, tasa de guiñada, deriva hacia las paredes y caída, además de un bonus único equivalente a correr a 1,5 m/s por cada paso restante antes del horizonte de 3,7 s cuando el pato cruza la línea. Se usaron 96 copias paralelas del circuito con 64 pasos de control por iteración y la perturbación de inicio propia de la Arena. El comando de velocidad se fija internamente en 1,4 m/s (velocidad lateral y guiñada nulas) escribiéndose en las 13 ranuras de comando de la observación dentro del grafo, por lo que el twist comandado se ignora. No se emplearon GPU, datos nuevos ni cómputo de pago.

## Capacidades

- Locomoción simulada sobre patines en el circuito de 2 m de la Microduck Arena.
- Carrera hacia delante a un ritmo fijo propio, con velocidad interna de 1,4 m/s.
- Estabilidad mantenida: 200/200 llegadas y 0 caídas en las semillas 1-200.
- Robustez a ruido de observación gaussiano: completa 20/20 con σ = 1e-04 y 20/20 con σ = 1e-03.
- Generalización a semillas no vistas: completó 20 semillas reservadas (1001-1020) sin caídas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- No dispone de modo thinking, visión ni audio.
- Ignora el comando de twist: no responde a consignas de velocidad, dirección ni parada.

## Casos de uso

- Investigación en aprendizaje por refuerzo: sirve como referencia reproducible de ajuste fino con PPO sobre una política de locomoción existente, permitiendo estudiar el efecto de cambiar la penalización por caída o la semilla en el rendimiento final.
- Evaluación de robustez en simulación: las filas de ruido de observación (σ = 1e-04 y 1e-03) permiten analizar cómo un gait caótico amplifica diferencias de redondeo entre máquinas, útil para diseñar protocolos de evaluación estables.
- Competición en la Microduck Arena: el modelo es una entrada válida para la prueba de 2 m en patines, con un tiempo de 1,344 s sobre las semillas oficiales.
- Estudio de transferencia sim-a-sim: al derivar de una política base entrenada sin randomización sim-a-real, permite comparar el comportamiento de políticas ajustadas en distintos runners y versiones de física.
- Benchmarking de pipelines de publicación: el repositorio incluye `manifest.json` construido con el código de publicación de `microduck_rl`, lo que lo convierte en un ejemplo práctico de empaquetado de políticas ONNX para el ecosistema de Pollen Robotics.
- Docencia en robótica simulada: como artefacto ligero (repositorio de 0,0 GB, inferencia en CPU a 50 Hz), es adecuado para demostrar el ciclo completo de entrenamiento, selección de checkpoint y evaluación en un simulador MuJoCo.

## Benchmarks y rendimiento

| Evaluación | Resultado | Llegadas |
|---|---|---|
| Semillas 1-5 (conjunto oficial) | 1,344 s (peor 1,38 s) | 5/5 |
| Semillas 1-200 | 1,317 s (p90 1,36 s, peor 1,42 s) | 200/200, 0 caídas |
| Semillas 1-5 con ruido σ = 1e-04, 4 ejecuciones por semilla | rango 1,332–1,352 s | 20/20 |
| Semillas 1-5 con ruido σ = 1e-03, 4 ejecuciones por semilla | rango 1,320–1,336 s | 20/20 |
| Barrido de 18 velocidades comandadas (0,30–2,00 m/s) | 1,34 s en todas (el comando se ignora) | — |

Los tiempos locales son indicativos; la máquina de la Arena puede diferir en algunas centésimas de segundo. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la red es muy pequeña (61 → 512 → 256 → 128 → 14) y el repositorio ocupa 0,0 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó íntegramente en CPU, sin GPU.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido de los pesos.
- Opciones de despliegue: ONNX Runtime (formato nativo `policy.onnx`), integración con el runner de la Microduck Arena y con las herramientas de `microduck_rl`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: control a 50 Hz según la model card; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-game-roller-ppo | no disponible (MLP 61→512→256→128→14) | no aplica | 1,344 s en semillas oficiales; 200/200 llegadas | Apache 2.0 | Hugging Face |
| HannesVonEssen/microduck-running (base) | no disponible (misma forma de red) | no aplica | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Otras entradas de la Microduck Arena | no disponible | no aplica | no disponible | no disponible | Hugging Face Spaces |

No se dispone de datos de benchmarks comparativos entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Política de simulación únicamente: no debe cargarse en un robot MicroDuck físico.
- Ignora el comando de twist: siempre corre hacia delante a su propio ritmo y nunca se detiene por sí sola.
- Entrenada sin randomización sim-a-real; su modelo base tampoco está validado en hardware según su propia model card.
- Los tiempos locales pueden diferir de los de la máquina de la Arena en algunas centésimas de segundo.
- El gait es caótico, lo que amplifica las diferencias de redondeo en coma flotante entre máquinas; por ello se evaluó con ruido de observación como sustituto.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni capacidades multilingües.
- No se documentan sesgos, riesgo de alucinación ni restricciones adicionales de licencia para uso comercial más allá de las condiciones de Apache 2.0.
- El checkpoint seleccionado (`it01525`) es un checkpoint tardío de la ejecución hr3 y no se había presentado previamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-roller-ppo
- Modelo base: https://huggingface.co/HannesVonEssen/microduck-running
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio microduck-playground (commit 828d950): https://github.com/Vottivott/microduck-playground/commit/828d950134e29a8d04cbb51720a22c8729047fb7
- Repositorio microduck_rl (commit d424a0c): https://github.com/pollen-robotics/microduck_rl/commit/d424a0c899f6b33cbd3daeb279913134349c0b63
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
- Perfil del autor: https://huggingface.co/jrubiosainz

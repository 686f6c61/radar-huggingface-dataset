# jrubiosainz/microduck-game-hillclimber

## Resumen

`jrubiosainz/microduck-game-hillclimber` es una política de control para el robot bípedo Microduck de Pollen Robotics, presentada como participante en el evento de subida de 1,5 m de la Microduck Arena. Se trata de un fine-tune del modelo de referencia `pollen-robotics/microduck-sprint-2m-reference` entrenado con PPO (Proximal Policy Optimization) íntegramente en CPU, sin GPU ni datos nuevos, dentro del propio simulador de la Arena (MuJoCo 3.10.0, runner v4).

La red mantiene la arquitectura del modelo base: un perceptrón multicapa de 61 entradas, capas ocultas de 512, 256 y 128 neuronas con activación ELU, y 14 salidas de acción, a 50 Hz. El entrenamiento encadena varias fases sobre los circuitos `sprint-2m` y `hill-climb-1m5`, con un total de más de 8.000 iteraciones de PPO y selección del checkpoint `it04100`.

Su relevancia es doble: por un lado, demuestra que es posible obtener políticas de locomoción competitivas con recursos mínimos (solo CPU) dentro de un entorno de competición estandarizado; por otro, ilustra los límites del fine-tune en simulación, ya que la política ignora por completo la velocidad comandada y no incorpora aleatorización sim-to-real, por lo que no es apta para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (61 → 512 → 256 → 128 → 14, activación ELU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, observación de 61 valores por paso) |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión original) |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`, entrada `obs` `[1, 61]`, salida `actions` `[1, 14]`, 50 Hz) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La política es un MLP de cuatro capas (61 entradas, dos capas ocultas de 512 y 256, una de 128 y 14 salidas) con activación ELU, heredado del modelo de referencia `microduck-sprint-2m-reference` (revisión `3e59e802`). El normalizador de entradas del modelo base se mantiene congelado y queda incorporado dentro del grafo ONNX, de modo que la política consume observaciones en bruto.

El entrenamiento se realizó con PPO en CPU dentro del runner y la física de la Microduck Arena (MuJoCo 3.10.0, versión 4 del runner). La cadena de entrenamiento fue: 375 iteraciones de PPO sobre `sprint-2m`, 3.075 sobre `hill-climb-1m5`, 350 de nuevo sobre `sprint-2m` y 4.100 sobre `hill-climb-1m5` (con reanudación tras un reinicio de máquina). En varias fases se reinició el crítico con 15 o 25 iteraciones de calentamiento. La recompensa combina progreso hacia delante mientras corre el reloj de carrera, penalizaciones pequeñas por velocidad lateral, velocidad angular de guiñada, deriva hacia las paredes y caída, y un bonus único al cruzar la línea equivalente a correr a 1,5 m/s durante los pasos restantes del horizonte de 2,5 s. Se usaron 96 a 192 copias paralelas del circuito por iteración, con 64 pasos de control por iteración y la perturbación de inicio propia de la Arena. La velocidad de avance se fijó internamente en 0,55 m/s, con velocidad lateral, guiñada, cabeza y cuerpo a cero, escribiendo esos 13 valores directamente en los huecos de comando de la observación.

## Capacidades

- Locomoción bípeda en simulación sobre circuitos planos y con pendiente (`hill-climb-1m5`) a 50 Hz.
- Carrera en línea recta a una velocidad fija interna de aproximadamente 0,55 m/s comandada.
- Terminación voluntaria del episodio al cruzar la línea de meta (comportamiento aprendido por el bonus de recompensa).
- Estabilidad ante ruido gaussiano en observaciones (σ = 1e-4 y 1e-3).
- No soporta comandos externos de velocidad, dirección ni parada: la salida ignora el twist comandado.
- No dispone de tool calling, agentes, capacidades multilingües, visión ni audio, al ser una política de control.

## Casos de uso

- Participación en el evento Hill Climb de 1,5 m de la Microduck Arena: el modelo sirve como entrada de referencia con resultados verificados de 200/200 finalizaciones y 0 caídas en seeds 1–200, con tiempo medio de 0,997 s.
- Reproducción de experimentos de RL con CPU: sirve como línea base para investigadores que quieran evaluar cuánto rendimiento se puede alcanzar con PPO en CPU y un presupuesto de cómputo mínimo (sin GPU ni datos adicionales).
- Estudio de estabilidad de políticas ante ruido: las filas de ruido σ = 1e-4 y σ = 1e-3 documentan cómo se comporta la marcha ante diferencias de redondeo flotante, útil como referencia metodológica.
- Comparación entre checkpoints de una cadena de fine-tune: el autor documenta la secuencia completa de runs y la selección del checkpoint `it04100`, lo que permite reproducir y analizar el efecto de reanudaciones y reinicios de crítico.
- Entrenamiento de currículos para locomoción en pendiente: el patrón de alternar `sprint-2m` y `hill-climb-1m5` con reinicios de crítico es un ejemplo reproducible de currículo de entrenamiento.
- Integración en pipelines de evaluación de robótica en simulación: el formato ONNX y `manifest.json` (esquema 2, usando el código de publicación `microduck_rl` de Pollen) permiten cargar la política en el runner de la Arena y ejecutar `arena score --event hill-climb-1m5`.

## Benchmarks y rendimiento

| Evaluación local (runner de la Arena) | Puntuación (no terminar = 60 s) | Media de finalizados | Finalizados |
|---|---|---|---|
| Seeds 1–5 (conjunto oficial) | 1,000 s | 1,000 s (peor 1,00) | 5/5 |
| Seeds 1–200 | 0,997 s | 0,997 s (p90 1,02; peor 1,06) | 200/200, 0 caídas |
| Seeds 1–5 con ruido σ = 1e-4, 4 ejecuciones por seed | rango 0,992–1,000 s | no disponible | 20/20 |
| Seeds 1–5 con ruido σ = 1e-3, 4 ejecuciones por seed | rango 0,992–1,000 s | no disponible | 20/20 |
| Barrido de 18 velocidades comandadas (0,15–1,00 m/s) | 1,00 s en todas | no aplica | 5/5 (seeds 1–5) |

El barrido de velocidades reporta 1,00 s constante porque la política ignora el comando; el runner puntúa en la velocidad más baja del barrido (0,15 m/s). El autor advierte de que los tiempos locales son indicativos y que la máquina de la Arena puede diferir en centésimas de segundo.

## Requisitos de hardware

- Inferencia en CPU: el autor entrenó y ejecuta la política en CPU; una red de 61 → 512 → 256 → 128 → 14 es del orden de cientos de miles de parámetros, por lo que la inferencia a 50 Hz es viable en cualquier CPU moderna.
- VRAM estimada: irrelevante; el modelo está pensado para ejecutarse en CPU dentro del runner de MuJoCo.
- GPU recomendadas: no disponibles; no se ha documentado uso de GPU ni beneficios medidos de usar una.
- Cabe en GPU de consumo: sí, cualquier GPU consumer, aunque no aporta ventaja frente a la CPU para este tamaño de red.
- Opciones de despliegue: runtime ONNX (con el runner de la Microduck Arena) y `microduck_rl` para carga y publicación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de robótica.
- Latencia y throughput: 50 Hz de control; no se han publicado mediciones de latencia ni throughput por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / observación | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-game-hillclimber` | Política MLP ONNX (PPO) | no disponible (MLP 61→512→256→128→14) | 61 entradas, 14 salidas, 50 Hz | 1,000 s en seeds 1–5; 200/200 en seeds 1–200 | no disponible | Hugging Face, 730 descargas |
| `pollen-robotics/microduck-sprint-2m-reference` | Política MLP ONNX (referencia) | misma forma que el fine-tune | 61 entradas, 14 salidas | no disponible en la información proporcionada | el repo base no declara licencia propia | Hugging Face |
| Otras políticas de la Microduck Arena | Políticas de control | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada otros modelos comparables con datos de rendimiento publicados para el mismo evento.

## Limitaciones y advertencias

- No es apta para robot real: la política ignora la velocidad comandada, corre siempre recta a su propio ritmo y nunca se detiene por sí sola; solo se ha ejecutado en simulación y sin aleatorización sim-to-real. El autor pide explícitamente no cargarla en un Microduck físico.
- Licencia no disponible: ni el modelo ni el repo base declaran licencia, por lo que no se puede confirmar el uso comercial.
- Rendimiento dependiente de la máquina: los tiempos locales pueden variar en centésimas de segundo respecto a la máquina de la Arena; la marcha es caótica y amplifica diferencias de redondeo flotante.
- Alcance limitado: solo cubre el circuito `hill-climb-1m5` (plano, pendiente, plano y pendiente) y no responde a comandos externos.
- Sesgos y alucinación: no aplican en el sentido habitual de modelos de lenguaje, al tratarse de una política de control; no hay evaluación de sesgos.
- Contexto e idioma: no aplica; el modelo no procesa texto.
- Caveat de producción: al ser un participante de competición con comando fijo incrustado en el grafo, cualquier integración en un sistema de control real requeriría reentrenamiento con comandos variables y aleatorización de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics (organización): https://huggingface.co/pollen-robotics

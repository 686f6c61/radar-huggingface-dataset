# cagataydev/microduck-smolvla-beacon-varied

## Resumen

MicroDuck SmolVLA Beacon Varied es un modelo de vision-lenguaje-accion (VLA) de robótica desarrollado por el usuario cagataydev, afinado a partir del checkpoint `cagataydev/microduck-smolvla-beacon-paired` y, en última instancia, de LeRobot SmolVLA. Resuelve una tarea concreta de navegación en simulación: un robot con forma de pato (MicroDuck) debe caminar hasta un poste indicado mediante una instrucción en inglés y detenerse mirándolo. La tarea se evalúa en MuJoCo con una cámara sintética de 128 × 128 píxeles, 15 ángulos de articulación y texto tokenizado.

El modelo tiene 450.046.176 parámetros totales (de los cuales se actualizan 180.503.712 durante el afinado, incluyendo el experto de acciones, las proyecciones de estado, el conector visual y las capas de lenguaje 8–14; el codificador visual permanece congelado). Su relevancia radica en que demuestra que un ajuste fino dirigido y un decodificador de un solo paso pueden mejorar drásticamente la generalización a instrucciones reformuladas y escenas nuevas: pasa de 26/64 a 62/64 en instrucciones reformuladas y de 6/32 a 30/32 en escenas reformuladas con ambos colores.

Se distribuye bajo licencia Apache 2.0, en formato safetensors, con la librería LeRobot y pipeline `robotics`. El repositorio ocupa 1,2 GB y las descargas registradas en el Hub son 6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en LeRobot SmolVLA, con codificador visual congelado, capas de lenguaje 8–14 ajustadas y experto de acciones con flow matching |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (instrucciones tokenizadas en ingles; no se declaran otros idiomas) |
| Licencia | Apache 2.0 (el adaptador original y el código de evaluación usan MIT; la geometría del simulador de Pollen Robotics mantiene CC BY-NC-SA 4.0) |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Modelo base | cagataydev/microduck-smolvla-beacon-paired (a su vez derivado de lerobot/smolvla_base) |
| Dataset de entrenamiento | cagataydev/microduck-beacon-demonstrations |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la política oficial LeRobot SmolVLA: recibe una imagen RGB sintética de 128 × 128, 15 ángulos de articulación y una instrucción en inglés tokenizada, y predice comandos de acción mediante un experto de acciones con objetivo de flow matching. No entra ninguna etiqueta numérica de color en la política. El afinado parte del checkpoint `microduck-smolvla-beacon-paired` y actualiza 180.503.712 parámetros (experto de acciones, proyecciones de estado, conector visual y capas de lenguaje 8–14), manteniendo congelado el codificador visual.

El entrenamiento se ejecutó en un nodo H200 durante 2.400 actualizaciones sobre 2.048 demostraciones, con lotes de 48 ejemplos. La composición del lote es específica: los primeros 12 ejemplos son seis pares con peticiones opuestas desde la misma pose inicial; los primeros 36 ejemplos entrenan una estimación directa de velocidad a tiempo de ruido completo con entrada cero; los 12 restantes mantienen el objetivo de flow matching con ruido y tiempo aleatorios. El checkpoint del paso 2.400 fue el de menor error normalizado de comando en escenas de validación separadas. La innovación destacable es el decodificador de un solo paso con tensor de acción inicializado a ceros, que sustituye al decodificador de seis pasos del modelo padre y mejora la generalización.

## Capacidades

- Navegación robótica guiada por lenguaje en simulación: caminar hasta el poste solicitado y detenerse orientado hacia él.
- Comprensión de instrucciones en inglés con 28 plantillas de instrucción durante el entrenamiento y generalización a reformulaciones no vistas.
- Generación de comandos de acción en bloques de ocho comandos a 10 Hz, aplicando dos y volviendo a observar.
- Control de velocidad: el adaptador fija la velocidad lateral a cero, limita la velocidad hacia delante a 0,36 m/s y la velocidad de giro a ±1,52 rad/s, y detiene el robot por debajo de 0,067 m/s.
- Integración con la marcha VelStand de Pollen Robotics a 50 Hz.
- Evaluación en MuJoCo con cámara sintética estabilizada y marcadores virtuales.
- No dispone de tool calling, capacidades de agente multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Investigación en VLA: servir como referencia reproducible para estudiar cómo el ajuste fino con pares de peticiones opuestas mejora la generalización a instrucciones reformuladas, con scripts de evaluación incluidos (`beacon_reproduce.py`).
- Evaluación comparativa de decodificadores: comparar el decodificador de un paso con el de seis pasos del modelo padre sobre las mismas peticiones y poses iniciales, usando los vídeos `comparison.mp4` y los JSON de resultados.
- Banco de pruebas de simulación: validar políticas de navegación a punto objetivo en MuJoCo antes de transferir a hardware, aprovechando las métricas de distancia final, orientación y deriva.
- Estudio de generalización a escenas nuevas: emplear las escenas reservadas (93000, 93001, 97500, 97503) y las peticiones frescas para medir el rendimiento fuera de distribución.
- Docencia en robótica: ilustrar el pipeline completo de LeRobot (dataset de demostraciones, entrenamiento con flow matching, adaptador de evaluación) con un caso de alcance acotado.
- Análisis de fallos de seguridad: el clip `clearance.mp4` documenta dos violaciones de holgura (el tronco terminó a 8,07 cm y 6,35 cm del centro del poste), útil para estudiar modos de fallo en tareas de aproximación.
- Integración en el panel de MicroDuck: el cargador de políticas de articulaciones del panel usa una interfaz distinta, por lo que este checkpoint requiere el adaptador de evaluación incluido.

## Benchmarks y rendimiento

| Modelo y decodificador | Familiar | Reformuladas | Ambos colores en escenas reformuladas |
|---|---:|---:|---:|
| Paired · seis pasos | 53/64 | 26/64 | 6/32 |
| Paired · un paso | 55/64 | 20/64 | 3/32 |
| Varied · un paso | 64/64 | 62/64 | 30/32 |

Comprobación fresca con peticiones y diseños reservados: 28/32 pares completos, 64/64 erguido, rango final mediano de 22,1 cm y 2 violaciones de holgura. Las dos primeras filas usan el mismo checkpoint padre; la fila intermedia cambia el decodificador a un paso con ruido inicial cero; la tercera añade el afinado. La primera fila se evaluó con inferencia en CPU y las pruebas nuevas con GPU.

Criterio de aprobado: el pato debe terminar entre 14 y 30 cm del poste solicitado, dentro de 0,42 radianes de su rumbo, con menos de 3,5 cm de deriva en el último medio segundo; el tronco debe permanecer erguido y a al menos 11,5 cm de cualquiera de los postes. Cada diseño se ejecuta dos veces y ambas peticiones deben acertar para contar como par completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors y un repositorio de 1,2 GB, la inferencia en precisión nativa cabe holgadamente en GPUs de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: el entrenamiento se realizó en un H200; la evaluación puede ejecutarse en CPU (`--device cuda` activa GPU) y el autor señala que el hardware y la precisión numérica pueden afectar al resultado.
- Cabe en GPU de consumo: sí, por tamaño de parámetros, aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot con el adaptador de evaluación incluido (`beacon_reproduce.py`), Python 3.12 y `requirements.txt`; el procesador original y la marcha pública se descargan por separado.
- Latencia y throughput: no disponibles; el decodificador de un paso reduce el coste frente a los seis pasos del modelo padre, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroDuck SmolVLA Beacon Varied (este) | 450.046.176 | no disponible | 64/64 familiar, 62/64 reformuladas, 30/32 ambos colores | Apache 2.0 | Hugging Face, LeRobot |
| MicroDuck SmolVLA Beacon Paired | no disponible | no disponible | 53/64 familiar, 26/64 reformuladas (seis pasos); 55/64 y 20/64 (un paso) | Apache 2.0 (según repositorio padre) | Hugging Face |
| LeRobot SmolVLA base | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, LeRobot |

## Limitaciones y advertencias

- Solo simulación: los resultados se obtienen en MuJoCo con cámara sintética estabilizada y marcadores virtuales; no establecen evitación de obstáculos, transferencia a cámara real ni operación segura en hardware.
- Tarea muy acotada: únicamente navegación a un poste con dos colores y 28 plantillas de instrucción; no hay capacidades generales de lenguaje, visión ni razonamiento.
- Idioma: instrucciones únicamente en inglés tokenizado; no se declara soporte multilingüe.
- Fallos documentados: 2 violaciones de holgura en la comprobación fresca, con el tronco a 8,07 cm y 6,35 cm del centro del poste y el pato aún en movimiento al final.
- Dependencia del adaptador: el cargador de políticas de articulaciones del panel usa una interfaz distinta; hay que usar el adaptador de evaluación que fija un paso de denoising y el tensor de acción a ceros.
- Licencias combinadas: los pesos son Apache 2.0, el adaptador y el código de evaluación MIT, pero la geometría del simulador de Pollen Robotics incluida en el paquete mantiene CC BY-NC-SA 4.0, lo que restringe usos comerciales del simulador.
- Reproducibilidad sensible al hardware: el propio autor advierte que el hardware y la precisión numérica pueden alterar el resultado.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied
- Modelo base: https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired
- Checkpoint padre (revisión concreta): https://huggingface.co/cagataydev/microduck-smolvla-beacon-paired/tree/dcbf4ff06c14001a0a882d72b13771ff76420762
- Dataset de demostraciones: https://huggingface.co/datasets/cagataydev/microduck-beacon-demonstrations
- Colección MicroDuck VLA: https://huggingface.co/collections/cagataydev/microduck-vla-6b25d25d4f572e3dc34f0d03
- SmolVLA base de LeRobot: https://huggingface.co/lerobot/smolvla_base
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio MicroDuck RL: https://github.com/pollen-robotics/microduck_rl
- Vídeo de reproducción: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/resolve/main/replay.mp4
- Comparativa lado a lado: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/resolve/main/comparison.mp4
- Vídeo de fallos de holgura: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/resolve/main/clearance.mp4
- Métricas de entrenamiento: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/training.json
- Resultados frescos: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/fresh/evaluation.json
- Resultados reformulados: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/reworded/evaluation.json
- Resultados familiares: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/familiar/evaluation.json
- Resultados de control: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/control_reworded/evaluation.json
- Peticiones frescas: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/fresh/prompts.json
- Archivo fuente: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/source.tar.gz
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/SHA256SUMS
- Licencia de simulador y créditos: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/licenses/README.md
- Licencia Apache 2.0: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/licenses/Apache-2.0.txt
- Licencia MIT del adaptador: https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied/blob/main/LICENSE
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc

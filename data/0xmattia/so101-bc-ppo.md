# 0xMattia/so101-bc-ppo

## Resumen

SO-101 Pick-and-Place BC + PPO es una política de control robótico entrenada para manipular un brazo SO-101 en el simulador MuJoCo. La desarrolla el autor independiente 0xMattia y resuelve una tarea concreta de pick-and-place: recoger un cubo, sortear un poste y depositarlo en un cuenco sin contacto con el obstáculo. No es un modelo de lenguaje, sino un agente de aprendizaje por refuerzo que combina demostraciones guionizadas con correcciones estilo DAgger y un ajuste fino posterior con PPO.

El modelo se publica como checkpoint de Stable-Baselines3 (formato .zip) y consume 34 observaciones del estado del simulador para emitir tres comandos de desplazamiento cartesiano normalizado y un comando de pinza. El controlador actualiza los objetivos articulares a 25 Hz y fue entrenado con ganancias del brazo kp=100 y kv=2.731, con ajustes propios para la pinza.

Su relevancia es acotada pero clara para la comunidad de robótica open source: ofrece una política reproducible con evaluación determinista sobre 1.000 resets aleatorizados, alcanzando un 98,9 % de colocaciones y un 88,8 % de colocaciones sin contacto. Está licenciada bajo Apache 2.0 y pensada exclusivamente para simulación; el autor advierte que no se ha validado en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (Stable-Baselines3, PPO) con extractor de características propio sobre observaciones de estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de control, ventana de observación de 34 dimensiones) |
| Tipos de cuantizacion | no disponible (checkpoint .zip de SB3) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint `.zip` de Stable-Baselines3 (`best_policy.zip`) más `config.yaml` |
| Entorno de entrenamiento | MuJoCo |
| Frecuencia de control | 25 Hz |
| Observaciones | 34 (estado del simulador) |
| Acciones | 4 (3 desplazamientos cartesianos normalizados + 1 comando de pinza) |
| Ganancias del brazo en entrenamiento | kp=100, kv=2.731 |
| Pasos de entrenamiento | 393.216 (PPO online); checkpoint seleccionado en el paso 376.832 |

## Arquitectura y entrenamiento

La política se construye sobre Stable-Baselines3 y se entrena en dos fases. Primero se generan demostraciones guionizadas y correcciones estilo DAgger con ganancias del brazo kp=100 y kv=2.731; después se aplica un ajuste fino con PPO durante 393.216 pasos online (semilla de entrenamiento 42). El checkpoint final se selecciona en el paso 376.832 usando escenas de validación 42000–42199, priorizando la colocación sin contacto.

El agente recibe 34 observaciones del estado del simulador y emite tres comandos de desplazamiento cartesiano normalizado más un comando de pinza, con actualización de objetivos articulares a 25 Hz. La pinza utiliza ajustes propios distintos de los del brazo. El repositorio incluye el extractor de características de la política y el entorno en un repositorio GitHub complementario. El autor señala que las ganancias de MuJoCo no son ajustes de firmware de servomotor y que la política usa observaciones que el adaptador de hardware actual no proporciona.

## Capacidades

- Control robótico de pick-and-place en simulación MuJoCo: recoger un cubo, sortear un poste y depositarlo en un cuenco.
- Generalización a posiciones de objeto, orientación del cubo, pose del brazo y geometría del poste variadas de forma independiente en evaluación.
- Robustez a cambios de ganancias sin reentrenamiento: 97,2 % de colocaciones a kp=80 y a kp=120 sobre las mismas escenas.
- Ejecución determinista de políticas con semillas controladas para evaluación reproducible.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento; es un agente de control de bajo nivel.

## Casos de uso

- Investigación en aprendizaje por imitación combinado con RL: sirve como referencia reproducible de pipeline BC + DAgger + PPO para tareas de manipulación, con semillas y escenas de validación documentadas.
- Benchmark de políticas de manipulación en MuJoCo: la evaluación determinista sobre 1.000 resets (semillas 190000–190999) permite comparar variantes de ganancias y checkpoints con una métrica clara de colocación sin contacto.
- Estudio de robustez frente a parámetros del controlador: el autor reporta resultados a kp=80, kp=100 y kp=120 sin reentrenamiento, útil para analizar sensibilidad a ganancias.
- Docencia y divulgación en robótica: el script `visualize.py` permite reproducir rollouts con velocidad reducida y avance manual entre escenas, adecuado para demostraciones en clase.
- Desarrollo de entornos y extractores de características: el repositorio complementario incluye el entorno y el extractor, útil como base para experimentos propios de RL robótico.
- Pruebas de concepto de transferencia sim-a-real: aunque no validada en hardware, la política puede servir como punto de partida para estudiar qué observaciones faltan en el adaptador físico del SO-101.
- Automatización de pipelines de evaluación: la verificación con `SHA256SUMS` y la ejecución por CLI facilitan integrar la evaluación en flujos de CI para comparar revisiones.

## Benchmarks y rendimiento

Evaluación determinista sobre 1.000 resets aleatorizados (semillas 190000–190999), con posiciones de objeto, orientación del cubo, pose del brazo y geometría del poste variadas de forma independiente de la selección del checkpoint.

| Métrica | Episodios | Tasa |
|---|---:|---:|
| Colocación | 989 | 98,9 % |
| Colocación sin contacto | 888 | 88,8 % |
| Contacto con el poste | 104 | 10,4 % |

Las colocaciones sin contacto promediaron 2,12 segundos. Sin reentrenamiento, el checkpoint colocó el 97,2 % de los cubos tanto a kp=80 como a kp=120 sobre las mismas escenas. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint es un `.zip` de SB3 de tamaño muy reducido (repositorio de 0,0 GB) y la política se ejecuta en CPU sin problema.
- GPU recomendadas: no se especifican; al ser una política de control de baja dimensión, la CPU es suficiente. Cualquier GPU consumer sirve si se desea paralelizar evaluaciones.
- Cabe en GPU consumer: sí, con requisitos mínimos; el cuello de botella es la simulación MuJoCo, no la inferencia de la red.
- Opciones de despliegue: ejecución local mediante los scripts `evaluate.py` y `visualize.py` del repositorio complementario, con `uv sync --locked`. En macOS se usa `mjpython`; en Linux y Windows, `python`.
- Latencia y throughput estimados: no disponibles de forma agregada; la política opera a 25 Hz de actualización de objetivos articulares y las colocaciones sin contacto promedian 2,12 s por episodio en la evaluación reportada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (políticas de manipulación SO-101 entrenadas con BC + PPO en MuJoCo) en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 Pick-and-Place BC + PPO (0xMattia) | no disponible | no aplica | 98,9 % colocación; 88,8 % sin contacto en 1.000 episodios | Apache 2.0 | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Diseñada exclusivamente para simulación: las ganancias de MuJoCo no son ajustes de firmware de servomotor y la política usa observaciones que el adaptador de hardware actual no proporciona.
- No validada en un SO-101 físico; no hay evidencia de transferencia sim-a-real.
- Depende de la configuración exacta: es necesario descargar `config.yaml` junto con el checkpoint y reproducir las ganancias evaluadas (kp=100, kv=2.731) para obtener los resultados reportados.
- Tarea única y estrecha: solo pick-and-place de un cubo con poste y cuenco; no generaliza a otras tareas de manipulación sin reentrenamiento.
- Tasa de contacto con el poste del 10,4 % en evaluación; no es una política libre de fallos en escenarios aleatorizados.
- Sin información sobre sesgos, alucinación o multilingüismo por no ser un modelo de lenguaje; esas categorías no aplican.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación física limita su uso en producción real.
- Repositorio de tamaño 0,0 GB y 79 descargas: ecosistema pequeño, poca comunidad y escaso soporte externo.

## Enlaces

- Hugging Face: https://huggingface.co/0xMattia/so101-bc-ppo
- Repositorio complementario en GitHub: https://github.com/mattialoszach/so101-pickplace-rl
- Demostración en vídeo (preview): https://huggingface.co/0xMattia/so101-bc-ppo/resolve/kp100/preview.gif
- Licencia Apache 2.0: https://huggingface.co/0xMattia/so101-bc-ppo/blob/main/LICENSE

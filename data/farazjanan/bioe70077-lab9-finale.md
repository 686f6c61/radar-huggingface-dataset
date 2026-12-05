# farazjanan/bioe70077-lab9-finale

## Resumen

Este repositorio, `farazjanan/bioe70077-lab9-finale`, no contiene un modelo de lenguaje: es el nodo de coordinación de una entrega docente de seis agentes de aprendizaje por refuerzo desarrollados por el Dr. Faraz Janan (Imperial College London) para la asignatura BIOE70077. Cada agente resuelve una tarea distinta de control y navegación (Walker2d con PPO, un gridworld de escape, un escenario de guardias, una simulación de multitud, un entorno multiagente de escondite y una carrera con cinco algoritmos). El repositorio índice enlaza los pesos, los entornos, el código de entrenamiento, el script `load_and_run.py` y las model cards de cada entrega.

El interés es fundamentalmente pedagógico y de reproducibilidad: documenta con detalle los hechos de entrenamiento (fechas, hardware, tiempo de cómputo, software) extraídos de los registros del clúster CX3 de Imperial, con trazabilidad explícita en `experiment_cards.json`. No es un modelo generativo, no procesa lenguaje natural ni tiene ventana de contexto, de modo que las métricas habituales de esta ficha (MMLU, HumanEval, cuantización GGUF) no aplican.

En el momento de redactar esta ficha, el autor advierte de que las model cards, loaders, requisitos y licencias están publicados, pero los pesos, el código de entrenamiento y los ficheros de datos grandes se suben en una segunda fase; hasta que un enlace de modelo abra un fichero, ese artefacto no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agentes de aprendizaje por refuerzo (PPO en cinco de los seis entornos; SAC y otros algoritmos en el entorno de carrera). No es un transformer ni un modelo de lenguaje |
| Parametros totales | No disponible (depende de cada agente; no se publica el recuento en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible / no aplica |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | Modelos: CC BY 4.0. Codigo: MIT |
| Formato de pesos | `.zip` (PPO de Stable Baselines en walker y heist), `.pt` (escape, hideseek), `.npz` (rushhour), `.zip` (SAC en race) |

## Arquitectura y entrenamiento

Los agentes se entrenaron con aprendizaje por refuerzo profundo. Cinco de los seis entornos usan PPO (Proximal Policy Optimization): Walker2d, el gridworld de escape, el escenario de guardias, la simulación de multitud y el entorno multiagente de escondite. El entorno de carrera (The Olympics Race) compara cinco algoritmos distintos, entre ellos SAC (Soft Actor-Critic), con semillas fijas (por ejemplo `sac_seed1.zip`). Los entornos y el código de entrenamiento se distribuyen junto con los pesos, lo que permite reproducir los episodios mediante `load_and_run.py`.

Los hechos de entrenamiento (fechas, hardware, duración, cantidad de entrenamiento y software) proceden de los registros del clúster CX3 de Imperial College London, correspondientes a los días 4 y 5 de diciembre de 2026, y cada dato cita su fuente en `experiment_cards.json`. No se detalla en la información disponible el número de pasos de entorno, la composición de los datos ni si se aplicaron técnicas de ajuste fino adicionales.

## Capacidades

- Control continuo y locomoción: el agente Walker (PPO sobre Walker2d) aprende a caminar en un entorno físico simulado.
- Navegación en gridworld: el agente Escape resuelve un laberinto de rejilla.
- Planificación con adversarios: el agente Heist opera con guardias en el entorno.
- Navegación en multitudes: el agente Rush Hour se mueve entre peatones simulados.
- Cooperación y competición multiagente: el agente Hide and Seek se entrena en un escenario multiagente con PPO.
- Comparación de algoritmos: el entorno Race entrena cinco algoritmos distintos para evaluar su rendimiento relativo.
- Reproducibilidad: cada repositorio incluye el entorno, el código de entrenamiento, un loader de un episodio y los datos de evaluación guardados.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, capacidades multilingües, visión ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el paquete permite a estudiantes ejecutar un episodio entrenado con `load_and_run.py` y comparar el comportamiento con el código de entrenamiento incluido.
- Reproducción de experimentos: los registros del clúster CX3 y `experiment_cards.json` permiten auditar fechas, hardware y tiempo de cómputo de cada entrenamiento.
- Benchmarking de algoritmos de RL: el entorno Race, con cinco algoritmos y semillas fijas, sirve para comparar SAC, PPO y alternativas en una misma tarea.
- Estudio de locomoción continua: el agente Walker2d es un punto de partida para investigar políticas de control motor en entornos simulados.
- Investigación en sistemas multiagente: el entorno Hide and Seek permite estudiar dinámicas de cooperación y competición entre agentes entrenados con PPO.
- Simulación de navegación en multitudes: el agente Rush Hour puede usarse como referencia en estudios de planificación de trayectorias entre peatones simulados.
- Material de evaluación para cursos: los datos de evaluación guardados y las model cards permiten calificar y comparar entregas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las model cards de cada repositorio documentan los hechos de entrenamiento (fechas, hardware, tiempo, cantidad y software), pero no se incluyen métricas de recompensa, tasas de éxito ni comparaciones numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de políticas de RL de tamaño reducido, la inferencia cabe con toda probabilidad en CPU, pero no se publica el dato.
- GPU recomendadas: no disponible. El entrenamiento se realizó en el clúster CX3 de Imperial College London, según los registros citados.
- ¿Cabe en GPU de consumo? No disponible; por la naturaleza de los entornos (Walker2d, gridworld, multitudes) es esperable que sí, pero no se confirma en la información proporcionada.
- Opciones de despliegue: ejecución mediante los scripts `load_and_run.py` incluidos en cada repositorio, con los entornos y dependencias correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entornos | Algoritmos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bioe70077-lab9-finale (este paquete) | Agentes RL docentes | Walker2d, gridworld, guardias, multitud, hideseek, carrera | PPO, SAC y otros | CC BY 4.0 (modelos), MIT (código) | Pesos en segunda fase de subida |
| Stable Baselines3 (zoo de referencia) | Librería de algoritmos RL | Múltiples entornos Gymnasium | PPO, SAC, A2C, DQN, etc. | MIT | Pública y estable |
- No se dispone de comparaciones numéricas con otros paquetes de agentes RL en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite prompts conversacionales.
- Los pesos, el código de entrenamiento y los ficheros de datos grandes pueden no estar subidos todavía; el propio autor advierte de que hasta que un enlace abra un fichero, el artefacto no está disponible.
- Los agentes están especializados en un único entorno cada uno; no generalizan a tareas fuera de su dominio de entrenamiento.
- Los resultados dependen de la semilla y de la versión del entorno; la reproducibilidad exacta requiere las dependencias declaradas en cada repositorio.
- El repositorio registra cero descargas y cero likes, por lo que no hay validación externa de la comunidad.
- Licencia CC BY 4.0 para los modelos (permite uso comercial con atribución) y MIT para el código; conviene verificar la atribución exigida en trabajos derivados.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje; los riesgos relevantes son los propios de la simulación (políticas frágiles, sobreajuste al entorno).

## Enlaces

- Repositorio índice: https://huggingface.co/farazjanan/bioe70077-lab9-finale
- The Walker (PPO, Walker2d): https://huggingface.co/farazjanan/bioe70077-lab9-walker
- The Escape (PPO, gridworld): https://huggingface.co/farazjanan/bioe70077-lab9-escape
- The Heist (PPO, guardias): https://huggingface.co/farazjanan/bioe70077-lab9-heist
- Rush Hour (PPO, multitud): https://huggingface.co/farazjanan/bioe70077-lab9-rushhour
- Hide and Seek (PPO multiagente): https://huggingface.co/farazjanan/bioe70077-lab9-hideseek
- The Olympics Race (cinco algoritmos): https://huggingface.co/farazjanan/bioe70077-lab9-race
- Pesos Walker: https://huggingface.co/farazjanan/bioe70077-lab9-walker/resolve/main/model/walker_ppo.zip
- Pesos Escape: https://huggingface.co/farazjanan/bioe70077-lab9-escape/resolve/main/model/escape_ppo_final.pt
- Pesos Heist: https://huggingface.co/farazjanan/bioe70077-lab9-heist/resolve/main/model/heist_ppo.zip
- Pesos Rush Hour: https://huggingface.co/farazjanan/bioe70077-lab9-rushhour/resolve/main/model/rushhour_ppo_final.npz
- Pesos Hide and Seek: https://huggingface.co/farazjanan/bioe70077-lab9-hideseek/resolve/main/model/hideseek_ppo.pt
- Pesos Race (SAC): https://huggingface.co/farazjanan/bioe70077-lab9-race/resolve/main/model/sac_seed1.zip

# assix-research/pacman-ai-ppo

## Resumen

Pac-Man PPO es un agente de aprendizaje por refuerzo entrenado con el algoritmo Proximal Policy Optimization (PPO) mediante la librería Stable-Baselines3 para jugar a una implementación de Pac-Man desarrollada desde cero (clean-room). Lo publica el usuario assix-research y su interés principal no reside en el rendimiento absoluto, sino en la documentación transparente de un hallazgo metodológico sobre el diseño de episodios durante el entrenamiento.

El agente opera sobre un motor propio que reproduce las reglas de la IA de los fantasmas del arcade original (tiles objetivo por fantasma, decisiones solo en cruces, prohibición de revertir dirección, oleadas scatter/chase, modo asustado con PRNG sembrado, salidas de la casa por contador de puntos y Cruise Elroy), sin usar ROM, sprites ni sonidos de Namco. La observación es un vector de 57 floats y el espacio de acciones es discreto con 4 opciones.

Se trata de un artefacto pequeño (repo de 0,0 GB, en la práctica unos pocos MB para el fichero `ppo_pacman.zip`) y de nicho, útil como referencia educativa de RL aplicado a videojuegos y como ejemplo de buenas prácticas de evaluación. No es un modelo de lenguaje ni tiene capacidades de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red MLP (MlpPolicy 256x256) entrenada con PPO de Stable-Baselines3 |
| Parametros totales | no disponible (red pequeña de dos capas de 256 unidades; el conteo exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de 57 floats por paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de Stable-Baselines3) |
| Idiomas soportados | no aplica (agente de control, no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | ZIP de Stable-Baselines3 (`ppo_pacman.zip`) |

## Arquitectura y entrenamiento

El agente usa PPO con una política MLP de dos capas de 256 unidades, learning rate 3e-4, `n_steps` 1024, tamaño de batch 256, gamma 0.99 y coeficiente de entropía 0.01. El entorno es un wrapper de Gymnasium sobre el motor Pac-Man propio: observación de 57 floats y 4 acciones discretas. La función de recompensa combina puntuación dividida por 10, una penalización de -10 por muerte, +20 por superar nivel y -0.01 por paso, lo que incentiva avanzar y limpiar puntos penalizando la inacción.

El entrenamiento se realizó en una NVIDIA DGX Spark (GB10), con un throughput de aproximadamente 4.300 pasos de entorno por segundo y 4 millones de pasos completados en unos 16 minutos. La innovación destacable no es algorítmica sino de diseño de episodios: la versión v1 terminaba cada episodio en la primera muerte, de modo que la política solo veía estados de primer intento con tablero fresco; su puntuación en partida completa (1.670) coincidió casi exactamente con la de un solo intento (1.643), lo que reveló que las vidas 2 y 3 quedaban fuera de distribución. La versión v2 entrena con partidas completas de 3 vidas (muerte = -10 y el juego continúa), lo que elevó la puntuación media a 2.250.

## Capacidades

- Control de agente en un entorno Pac-Man con reglas de fantasmas fieles al arcade (targets por fantasma, decisiones en cruces, sin reversión, scatter/chase, modo asustado, Cruise Elroy).
- Política de acción discreta sobre 4 movimientos a partir de una observación vectorial de 57 floats.
- Aprendizaje por refuerzo con PPO y recompensas densas (puntuación, muertes, niveles, pasos).
- Evaluación determinista reproducible con semillas fijas (100-102) y límite de 180 segundos por partida.
- No soporta tool calling, function calling, agentes multi-paso en lenguaje natural, capacidades multilingües ni modos de razonamiento tipo thinking.
- No procesa visión, audio ni texto: es exclusivamente un agente de control.

## Casos de uso

- Referencia educativa de RL: sirve para ilustrar cómo el diseño de episodios afecta a la distribución de estados que ve la política, con el caso v1 frente a v2 como ejemplo concreto y reproducible.
- Reproducción de experimentos: con el repositorio `pacman-ai` y el fichero `ppo_pacman.zip` se puede cargar el agente y repetir el benchmark determinista con las semillas 100-102.
- Base para comparar algoritmos: al estar entrenado con PPO de Stable-Baselines3 sobre un entorno Gymnasium estándar, permite sustituir el algoritmo (A2C, DQN, SAC discreto) y medir diferencias de puntuación.
- Estudio de ingeniería de recompensas: la combinación de recompensa por puntuación, penalización por muerte y por paso es un caso práctico para analizar cómo el shaping modifica el comportamiento aprendido.
- Desarrollo de motores de juego: el motor clean-room con IA de fantasmas fiel al arcade puede reutilizarse como entorno de pruebas para investigación en RL sin depender de ROMs propietarias.
- Docencia y talleres: el entrenamiento completo en unos 16 minutos en una DGX Spark lo hace viable para sesiones prácticas donde se modifica el entorno o la recompensa y se reentrena.
- Prototipado de evaluación determinista: el esquema de benchmark con semillas fijas y límite temporal es directamente adaptable a otros entornos de RL.

## Benchmarks y rendimiento

Resultados del benchmark determinista publicado por el autor (3 partidas completas, límite de 180 s, semillas 100-102):

| Agente | Puntuación media | Puntos medios / 242 | Notas |
|---|---|---|---|
| Random | 733 | 72 | game over en las 3 partidas |
| Search v1 (lookahead) | 3.430 | 240 | |
| Search v2 (búsqueda más profunda) | 3.640 | 241 | 2 niveles superados |
| PPO v1 (episodios de 1 vida) | 1.670 | 128 | ver hallazgo sobre distribución de estados |
| PPO v2 (episodios de partida completa) | 2.250 | 169 | 4M pasos en DGX Spark; media de evaluación en partida completa 1.803 |

No se han publicado resultados de benchmarks estándar de RL (por ejemplo, retornos normalizados frente a baselines de la literatura) en la información disponible.

## Requisitos de hardware

- Inferencia: al ser una MLP de dos capas de 256 unidades, la carga en memoria es de unos pocos megabytes; cabe en CPU sin problema y en cualquier GPU consumer, incluidas integradas.
- GPU recomendadas: no requiere GPU para inferencia. El entrenamiento documentado se hizo en una NVIDIA DGX Spark (GB10); cualquier GPU con soporte CUDA y suficiente memoria para el entorno (muy poca) sirve para reentrenar.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 4090, RTX 3060, etc.), aunque la inferencia en CPU es suficiente.
- Opciones de despliegue: carga directa con `PPO.load("ppo_pacman.zip")` de Stable-Baselines3 junto al paquete `pacman/` del repositorio. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: el autor reporta aproximadamente 4.300 pasos de entorno por segundo durante el entrenamiento en DGX Spark; no se publican cifras de latencia de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Puntuación media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pac-Man PPO (este) | PPO / MLP 256x256 | Pac-Man clean-room propio | 2.250 (v2) | MIT | Hugging Face + GitHub |
| Search v2 (del mismo repo) | Búsqueda con lookahead | Pac-Man clean-room propio | 3.640 | MIT | GitHub del autor |
| Search v1 (del mismo repo) | Búsqueda con lookahead | Pac-Man clean-room propio | 3.430 | MIT | GitHub del autor |
| Random (baseline del mismo repo) | Aleatorio | Pac-Man clean-room propio | 733 | MIT | GitHub del autor |

No se dispone de comparación con agentes de RL publicados para Pac-Man de otros autores en la información proporcionada; las alternativas listadas son los baselines internos del propio repositorio.

## Limitaciones y advertencias

- Rendimiento inferior a los agentes de búsqueda del mismo repositorio: 2.250 frente a 3.640 de Search v2, es decir, aproximadamente un 38 % menos de puntuación media.
- El agente v1 mostró un fallo de distribución claro (vidas 2 y 3 fuera de distribución); conviene usar la versión v2 para cualquier evaluación en partida completa.
- Entrenado sobre un motor clean-room propio, no sobre el arcade original: los resultados no son directamente comparables con puntuaciones de Pac-Man arcade ni con entornos como ALE/Atari.
- Sin capacidades de lenguaje, visión ni audio; no es adecuado para tareas de NLP ni como modelo general.
- Sesgos conocidos: no documentados por el autor; al ser un agente de control, los riesgos de sesgo social no aplican, pero sí puede haber sobreajuste a las semillas y al motor concretos usados en el entrenamiento.
- Riesgo de sobreajuste al benchmark: solo se reportan 3 partidas con semillas fijas (100-102), lo que limita la significación estadística de las medias publicadas.
- Licencia MIT: permite uso comercial y modificación, pero el proyecto no incluye ROM, sprites ni sonidos de Namco, por lo que no hay riesgo de infracción de propiedad intelectual en ese sentido.
- Repositorio de tamaño 0,0 GB y solo 59 descargas: ecosistema mínimo, sin garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assix-research/pacman-ai-ppo
- Repositorio de código, motor, agentes y benchmark: https://github.com/assix/pacman-ai
- Librería Stable-Baselines3: https://stable-baselines3.readthedocs.io/
- Documentación de PPO en Stable-Baselines3: https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html
- Gymnasium: https://gymnasium.farama.org/

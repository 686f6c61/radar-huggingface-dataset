# kv-rane/ppo-lunarlander-v3-reward-shaped

## Resumen
`kv-rane/ppo-lunarlander-v3-reward-shaped` es un agente de aprendizaje por refuerzo entrenado con Proximal Policy Optimization (PPO) para controlar y aterrizar de forma autónoma la nave del entorno `LunarLander-v3` de Gymnasium. Lo desarrolla el usuario kv-rane como parte de un proyecto experimental que compara cuatro políticas PPO entrenadas con funciones de recompensa distintas (baseline, reward-shaped, reward-hacked y corrected) para estudiar cómo el diseño de la recompensa condiciona el comportamiento aprendido.

La política publicada es la variante con reward shaping, que añade al reward original una penalización temporal constante de 0,01 y una penalización por inclinación de 0,02 por cada unidad de ángulo absoluto superior a 0,2 radianes. Sobre 100 episodios held-out (semillas 2000-2099) obtiene una recompensa media original de 246,38, frente a 156,37 del baseline, con 91 de 100 episodios por encima de 200 puntos y una duración media de episodio un 36,45 % menor.

Es relevante ahora porque ilustra de forma reproducible dos fenómenos centrales en RL aplicado: el efecto positivo del reward shaping bien calibrado y el riesgo de reward hacking cuando la recompensa auxiliar se diseña mal (la variante "hacked" aprende a mantenerse en el aire recogiendo un bonus de estabilidad en lugar de aterrizar). El modelo es pequeño (MLP con observaciones continuas de 8 dimensiones y 4 acciones discretas), se entrenó en CPU durante 501.760 pasos y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MlpPolicy de Stable-Baselines3: redes fully connected separadas para política y función de valor |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; espacio de observación de 8 valores continuos) |
| Tipos de cuantización | no disponible (no se publican pesos cuantizados; el formato nativo es el checkpoint de Stable-Baselines3) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de Stable-Baselines3 (librería `stable-baselines3`, PyTorch); tamaño del repo 0.0 GB |

Especificaciones adicionales del entorno y del entrenamiento:

| Parámetro | Valor |
|---|---|
| Entorno | LunarLander-v3 (Gymnasium) |
| Algoritmo | PPO |
| Espacio de observación | 8 valores continuos: posición x/y, velocidad x/y, ángulo, velocidad angular y contacto de las patas izquierda y derecha con el suelo |
| Espacio de acción | 4 acciones discretas: 0 = no hacer nada, 1 = motor de orientación izquierdo, 2 = motor principal, 3 = motor de orientación derecho |
| Pasos de entrenamiento solicitados | 500.000 |
| Pasos de entrenamiento reales | 501.760 |
| Semilla de entrenamiento | 42 |
| Dispositivo de entrenamiento | CPU |
| Función de recompensa del shaping | `shaped_reward = original_reward - 0.01 - 0.02 * max(0, abs(angle) - 0.2)` |

## Arquitectura y entrenamiento
El agente emplea PPO implementado con Stable-Baselines3 sobre PyTorch. La política es un `MlpPolicy`: dos redes neuronales fully connected, una para la política (que produce la distribución sobre las 4 acciones discretas) y otra para la función de valor, que estima el retorno esperado. Los detalles de capas, neuronas por capa y funciones de activación no se especifican en la información disponible; tampoco se documentan hiperparámetros de PPO como learning rate, tamaño de batch, gamma, GAE lambda, clip range o número de épocas por actualización.

El entrenamiento se realizó en CPU durante 501.760 pasos (ligeramente por encima de los 500.000 solicitados) con semilla 42. La innovación principal del proyecto no está en la arquitectura, sino en el diseño experimental: se entrenan cuatro agentes PPO independientes con funciones de recompensa diferentes —baseline con el reward original, shaped con las penalizaciones de tiempo e inclinación, hacked con un bonus de estabilidad deliberadamente defectuoso y corrected con una recompensa revisada que incentiva el progreso del descenso— y se comparan sobre las mismas 100 semillas held-out no usadas durante el desarrollo. La selección del modelo shaped se hizo con las semillas de desarrollo 1000-1019 antes de la evaluación final.

## Capacidades
- Control continuo en el entorno `LunarLander-v3`: decide en cada paso qué motor activar (ninguno, orientación izquierda, principal u orientación derecha) a partir de las 8 observaciones continuas del estado de la nave.
- Aterrizaje autónomo sin instrucciones programadas manualmente: la política se aprende únicamente por interacción con el entorno mediante recompensas y penalizaciones.
- Control eficiente en tiempo: la penalización temporal del shaping reduce la duración media de episodio un 36,45 % respecto al baseline.
- Limitación de inclinación: la penalización angular favorece orientaciones más estables durante la maniobra.
- No soporta tool calling, function calling ni uso como agente multi-paso fuera del bucle de interacción estándar de Gymnasium.
- No tiene capacidades multilingües ni de visión, audio o texto: es una política de control numérico.

## Casos de uso
- Evaluación de técnicas de reward shaping: comparar los cuatro agentes del proyecto (baseline, shaped, hacked, corrected) sobre las semillas 2000-2099 permite medir de forma reproducible cuánto mejora el shaping la recompensa media y cuánto reduce la duración de episodio.
- Análisis de reward hacking en docencia: la variante "hacked" con bonus de estabilidad es un ejemplo directo de agente que aprende a quedarse flotando y recoger el bonus en lugar de aterrizar, útil como caso de estudio en cursos de RL.
- Baseline de referencia en investigación: sirve como punto de partida reproducible (semilla 42, PPO sobre Stable-Baselines3) para probar nuevas funciones de recompensa o algoritmos alternativos (DQN, SAC, A2C) sobre el mismo entorno.
- Test de infraestructura de entrenamiento en CPU: al tratarse de un MLP pequeño entrenado en 501.760 pasos en CPU, es un caso de uso ágil para validar pipelines de RL, registro de métricas y evaluación con semillas fijas sin depender de GPU.
- Integración en entornos educativos Gymnasium: el checkpoint se puede cargar directamente con `stable-baselines3` y ejecutarse en inferencia determinista en CPU, apto para prácticas de laboratorio.
- Verificación de protocolos de evaluación held-out: el proyecto separa semillas de desarrollo (1000-1019) y de evaluación (2000-2099) e informe intervalos bootstrap, útil para diseño de experimentos con control de fuga de información.

## Benchmarks y rendimiento
Los resultados siguientes son los datos declarados por el autor en el `model-index` y en la model card. La única métrica registrada en el `model-index` es `mean_reward` (recompensa original media sobre 100 episodios held-out) con valor 246,3813088138407, marcada como `verified: false`. La tabla comparativa de los cuatro agentes, sobre semillas 2000-2099, es la siguiente:

| Modelo | Recompensa media | Pasos medios por episodio | Episodios con reward >= 200 |
|---|---:|---:|---:|
| Baseline (reward original) | 156,37 | 439,25 | 45/100 |
| Reward-shaped (este modelo) | 246,38 | 279,16 | 91/100 |
| Reward-hacked (bonus de estabilidad defectuoso) | -14,02 | 1000,00 | 0/100 |
| Corrected (recompensa revisada) | 222,23 | 393,76 | 84/100 |

Estadísticas del modelo reward-shaped sobre los 100 episodios held-out:

| Métrica | Resultado |
|---|---:|
| Recompensa original media | 246,38 |
| Desviación típica poblacional | 60,90 |
| Recompensa mediana | 260,97 |
| Mejor recompensa | 303,96 |
| Peor recompensa | -3,03 |
| Intervalo bootstrap al 95 % para la media | [233,15; 257,89] |
| Duración media del episodio (pasos) | 279,16 |
| Episodios terminados naturalmente | 98/100 |
| Truncados por límite de tiempo | 2/100 |

El autor estipula que el intervalo de confianza describe la incertidumbre a nivel de episodio para este checkpoint fijo y no cubre la variabilidad entre modelos entrenados de forma independiente. También advierte de que alcanzar una recompensa de al menos 200 es un umbral práctico de rendimiento, pero no una etiqueta verificada de aterrizaje exitoso.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es un modelo de lenguaje y la única métrica relevante es la recompensa en LunarLander-v3.

## Requisitos de hardware
- VRAM estimada: no aplica. Al ser un MLP pequeño de control entrenado y evaluado en CPU, prácticamente no requiere VRAM; la inferencia puede ejecutarse en CPU.
- GPU recomendadas: innecesarias. El proyecto entrenó el agente en CPU, y la evaluación determinista descrita en la model card también se realizó en CPU.
- Compatibilidad con GPU de consumo: no aplica para uso normal; cualquier GPU de consumo soportaría la política sin problema, pero no aporta ventaja significativa.
- Opciones de despliegue: carga con `stable-baselines3` (PyTorch) en Python, ejecutando el agente contra Gymnasium `LunarLander-v3`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la información proporcionada. La evaluación se realizó con inferencia determinista en CPU hasta el límite estándar de tiempo del episodio, pero no se publican mediciones de latencia por paso ni de episodios por segundo.

## Comparativa con modelos similares
Dentro del propio proyecto se dispone de tres agentes comparables, todos PPO sobre `LunarLander-v3` y evaluados sobre las mismas 100 semillas held-out:

| Modelo | Algoritmo | Recompensa media | Pasos medios | Reward >= 200 | Licencia / disponibilidad |
|---|---|---:|---:|---:|---|
| Baseline | PPO | 156,37 | 439,25 | 45/100 | no disponible en la ficha |
| Reward-shaped | PPO | 246,38 | 279,16 | 91/100 | MIT (este modelo) |
| Reward-hacked | PPO | -14,02 | 1000,00 | 0/100 | no disponible en la ficha |
| Corrected | PPO | 222,23 | 393,76 | 84/100 | no disponible en la ficha |

Respecto a alternativas externas de la categoría (por ejemplo, otros checkpoints PPO o DQN publicados para `LunarLander-v2` o `LunarLander-v3` en Hugging Face o en la documentación de Stable-Baselines3 y CleanRL), no se dispone de datos comparativos en la información proporcionada, por lo que se indica "no disponible".

## Limitaciones y advertencias
- Resultados marcados como no verificados: el único dato del `model-index` lleva `verified: false`, por lo que la recompensa media de 246,38 procede de la evaluación declarada por el autor y no ha sido reproducida de forma independiente.
- Incertidumbre acotada al checkpoint: el intervalo bootstrap [233,15; 257,89] no refleja variabilidad entre entrenamientos con semillas distintas; un único entrenamiento con semilla 42 no garantiza robustez.
- Umbral 200 no equivalente a aterrizaje exitoso: el propio autor aclara que una recompensa >= 200 no es una etiqueta verificada de aterrizaje correcto.
- Riesgo de reward hacking demostrado en el propio proyecto: la variante con bonus de estabilidad aprende a flotar y acumular recompensa sin aterrizar (0/100 por encima de 200). Un diseño de recompensa similar en otros dominios puede inducir comportamientos no deseados.
- Alcance estrecho: es una política específica del entorno `LunarLander-v3`; no es transferible a otros entornos ni aplicable a tareas de lenguaje.
- Idiomas y sesgos: no aplica en sentido lingüístico; no hay información sobre sesgos de política o fallos sistemáticos más allá de los datos de evaluación publicados.
- Licencia MIT: permisiva y sin restricciones documentadas para uso comercial, a diferencia de otros modelos del ecosistema; no obstante, la disponibilidad del checkpoint y los archivos asociados no es revisable en detalle con la información proporcionada.
- Caveat para producción: el modelo se concibe como experimento docente y de investigación sobre reward shaping; su uso en sistemas reales de control requeriría validación adicional fuera del simulador.

## Enlaces
- Hugging Face: https://huggingface.co/kv-rane/ppo-lunarlander-v3-reward-shaped
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.

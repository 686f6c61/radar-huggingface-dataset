# casareborgia/mujoco-kbf-4ball-rl

## Resumen

`casareborgia/mujoco-kbf-4ball-rl` es un artefacto de aprendizaje por refuerzo (no un modelo de lenguaje) publicado por el usuario casareborgia en Hugging Face. Contiene políticas entrenadas con Stable-Baselines3 para seleccionar tiros en billar coreano a cuatro bandas (4구 당구, reglas KBF), simuladas sobre dos motores físicos: MuJoCo y pooltool. El repositorio incluye una política SAC que emite directamente un tiro, una red de "mapa de puntuación" que evalúa 1.256 tiros candidatos y un planificador de búsqueda por simulación.

El objetivo del proyecto es comparar tres enfoques de decisión bajo las mismas condiciones de partido (5 puntos, máximo 10 entradas, 811 posiciones iniciales aleatorias). La red de mapa de puntuación alcanza una tasa de acierto de aproximadamente el 85% por tiro y gana cerca del 100% de las partidas tras 4 millones de tiros de entrenamiento, mientras que la política SAC ronda el 56-60% de acierto por tiro y gana entre el 89% y el 93% de las partidas tras 1 millón de pasos. El planificador por búsqueda gana todas las partidas a costa de unas 200 simulaciones por tiro.

El interés actual radica en su enfoque de "sim-to-real" mediante aleatorización de dominios físicos (DR-v4, 3,24 millones de parámetros, 12 MB) y en la comparación publicada contra un modelo multimodal de frontera (Gemini 4 Neon) en partidas oficiales a 20 puntos. No es un modelo de propósito general: es un conjunto de pesos y utilidades de investigación para robótica de billar y planificación con modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal PyTorch (política SAC y red de mapa de puntuación); planificador por búsqueda con simulador pooltool |
| Parametros totales | 3,24 millones (variante DR-v4, 12 MB); no disponible para el resto de variantes |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch, sin versiones GGUF publicadas) |
| Idiomas soportados | coreano (ko) e inglés (en) en la documentación; el modelo no procesa lenguaje |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`) gestionados por Stable-Baselines3; repositorio de 0,1 GB |

## Arquitectura y entrenamiento

El proyecto combina tres aproximaciones. La primera es una política SAC entrenada con Stable-Baselines3 sobre pooltool durante 1 millón de pasos (semillas 42 y 43), que mapea el estado de la mesa a un tiro directo sin usar el simulador en tiempo de inferencia. La segunda es una red de mapa de puntuación entrenada con 4 millones de tiros que puntúa 1.256 tiros candidatos y selecciona el centro del intervalo de puntuación más amplio; una variante posterior incorpora cinco tipos de efecto (spin) y una inferencia en dos etapas (gruesa y fina). La tercera es un planificador de búsqueda que prueba unos 200 tiros en el simulador por cada decisión, sin aprendizaje.

El entrenamiento incluye aumentación de ruido de ejecución (ángulo ±0,2°, potencia ±5%), características de ángulo de separación de 90° para reducir faltas (`Spin-v3`), una sonda determinista de error de 6 puntos (`Robust Top-8 Hybrid`) y aleatorización de dominios físicos sobre tres tablas (`default`, `carom_kbf`, `carom_fast`) en la variante `DR-v4`. La documentación reporta también transferencia a WPA 9-Ball (22.535 tiros de entrenamiento ligero) y 8-Ball en cero disparos, con una tasa de falta del 21,1% en el prototipo de 9-Ball frente al 1,8% en 4 bandas.

## Capacidades

- Selección de tiros en billar coreano a cuatro bandas bajo reglas KBF (incluida la modalidad de 20 puntos con banca inicial y bola de año en esquina de 178 mm).
- Política SAC que emite un tiro directamente sin simulador en inferencia.
- Red de mapa de puntuación que evalúa 1.256 tiros candidatos y elige el de mayor intervalo de puntuación.
- Planificación por búsqueda con simulador (pooltool) con aproximadamente 200 simulaciones por tiro.
- Robustez ante ruido de ejecución (ángulo y potencia) y aleatorización de dominios físicos para transferencia entre tablas.
- Transferencia a WPA 9-Ball y 8-Ball (entrenamiento ligero y cero disparos, respectivamente).
- No soporta tool calling, agentes de propósito general, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- **Investigación en planificación con modelo:** comparar políticas sin modelo (SAC) frente a planificadores con simulador en un dominio físico acotado, usando las 811 partidas de referencia como banco de pruebas reproducible.
- **Robótica de billar:** integrar la red de mapa de puntuación (12 MB en DR-v4) como módulo de decisión de bajo coste computacional en un brazo robótico, sustituyendo la búsqueda exhaustiva por inferencia directa.
- **Estudio de sim-to-real:** emplear la aleatorización de dominios DR-v4 sobre tres tablas para analizar la brecha entre simulación y mesa real antes de desplegar hardware.
- **Docencia en aprendizaje por refuerzo:** usar el repositorio como ejemplo completo de entrenamiento SAC con Stable-Baselines3, incluyendo checkpoints, métricas y vídeos de partidas.
- **Evaluación de modelos multimodales frente a planificadores especializados:** replicar el protocolo de partida a 20 puntos contra un LLM multimodal para medir la ventaja de un planificador dedicado en tareas físicas.
- **Desarrollo de asistentes de entrenamiento:** generar recomendaciones de tiro y análisis de faltas (ángulo de separación de 90°) para jugadores humanos a partir del mapa de puntuación.

## Benchmarks y rendimiento

Datos publicados en la model card (partidas a 5 puntos, máximo 10 entradas, 811 posiciones aleatorias):

| Jugador | Tiros de entrenamiento | Acierto por tiro (nivel 0/1/2) | Partidas ganadas (811) | Acierto en partido | Tiros por partida |
|---|---|---|---|---|---|
| SAC v4 (MuJoCo) | decenas de miles | 32,5% / 15,5% / 9,5% | 9 | 13,3% | no disponible |
| SAC pooltool (semilla 42) | 1M | 97,0% / 75,0% / 63,0% | 722 (89,0%) | 55,8% | 9,96 |
| SAC pooltool (semilla 43) | 1M | 93,5% / 76,0% / 65,5% | 755 (93,1%) | 59,5% | 9,46 |
| Mapa de puntuación (1.ª ronda) | 4M | 95,5% / 87,5% / 93,0% | 811 (100%) | 84,7% | 6,21 |
| Búsqueda por simulación | 0 | no disponible | 811 (100%) | 100% | no disponible |

Resultados adicionales: `DR-v4` alcanza 80,8% de acierto y 1,8% de faltas con ruido de ejecución; partida a 20 puntos contra Gemini 4 Neon con resultado 20:1 (modalidad A) y 20:7 (modalidad B); reducción de cómputo de hasta 124 veces frente a `Robust Search` (10,4 frente a 1.611 simulaciones por tiro).

## Requisitos de hardware

- **VRAM estimada:** inferior a 1 GB para inferencia de la red de mapa de puntuación (3,24 M de parámetros, 12 MB en DR-v4); la política SAC es igualmente ligera.
- **GPU recomendadas:** cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; para entrenamiento SAC a 1M de pasos se recomienda RTX 4090, A100 o H100 por el coste de simulación.
- **GPU consumer:** sí, cabe holgadamente en GTX 1650, RTX 3050 y superiores.
- **Despliegue:** PyTorch con Stable-Baselines3; el planificador por búsqueda requiere pooltool y unas 200 simulaciones por tiro, con coste de CPU dominante.
- **Latencia y throughput:** no disponibles de forma agregada; la documentación menciona que el tiempo de cálculo de la búsqueda se excluye de los vídeos comparativos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mujoco-kbf-4ball-rl (este) | RL + planificación para billar KBF | 3,24 M (DR-v4) | no aplica | MIT | Hugging Face |
| Gemini 4 Neon | LLM multimodal de frontera | no disponible | no disponible | propietaria | API |
| Robust Search (línea base del autor) | Planificador por simulación | 0 | no aplica | MIT (en el repo) | Hugging Face |

La comparación con Gemini 4 Neon se limita al dominio del billar a cuatro bandas y la reporta el propio autor; no se dispone de resultados independientes.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, código ni imágenes; su ámbito es exclusivamente la selección de tiros en billar.
- La tasa de falta en el prototipo de 9-Ball es del 21,1%, muy superior al 1,8% en 4 bandas, lo que indica que la separación macro/micro (bolsillos y posición multietapa) aún no está resuelta.
- El planificador por búsqueda requiere unas 200 simulaciones por tiro, lo que limita su uso en tiempo real.
- Los resultados de transferencia a 8-Ball y 9-Ball son preliminares y provienen de un único autor.
- El rendimiento depende de la calibración física de la mesa; la aleatorización DR-v4 mitiga pero no elimina la brecha sim-to-real.
- La licencia MIT permite uso comercial, pero no se han publicado validaciones en mesas físicas reales.
- Riesgo de sobreajuste a las condiciones de evaluación del autor (niveles 0/1/2, semillas concretas); no hay conjuntos de prueba independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/casareborgia/mujoco-kbf-4ball-rl
- Blog técnico en inglés: https://huggingface.co/casareborgia/mujoco-kbf-4ball-rl/blob/main/docs/hf_blog_en.md
- Blog técnico en coreano: https://huggingface.co/casareborgia/mujoco-kbf-4ball-rl/blob/main/docs/hf_blog_ko.md
- Space interactivo: https://huggingface.co/spaces/casareborgia/kbf-4ball-duel
- Versión anterior del repositorio (commit 6f183f4): https://huggingface.co/casareborgia/mujoco-kbf-4ball-rl/tree/6f183f4d47f2a742278e0011879b83befc3dfac5
- Vídeo de primera entrada (pooltool): https://huggingface.co/casareborgia/mujoco-kbf-4ball-rl/resolve/main/media/first_inning_pooltool.mp4
- Vídeo de fallo de la red (semilla 80004): https://huggingface.co/casareborgia/mujoco-kbf-4ball-rl/resolve/main/media/first_inning_pooltool_seed80004.mp4

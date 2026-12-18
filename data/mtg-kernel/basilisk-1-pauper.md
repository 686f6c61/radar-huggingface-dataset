# mtg-kernel/basilisk-1-pauper

## Resumen

Basilisk 1 (`oh2-r2s1-b512`) es una red de política y valor de 1.230.994 parámetros entrenada mediante aprendizaje por refuerzo para jugar a Magic: The Gathering en el formato Pauper. La desarrolla el proyecto mtg-kernel y se ejecuta sobre su motor de reglas de código abierto, mtg-kernel, evaluándose en el banco Spellbench. Es un modelo de investigación en IA para juegos, no un modelo de lenguaje: no genera texto ni mantiene conversaciones.

La arquitectura, denominada `kernel-policy-value-net-8`, usa un tamaño oculto de 64 y embeddings de carta de 16 dimensiones. En cada decisión, el motor le entrega una codificación del estado del juego desde la perspectiva del jugador activo (mano propia, ambos campos de batalla, cementerios, exilio, pila, totales de vida y tamaños de biblioteca) y la red puntúa todas las acciones legales y estima la probabilidad de victoria. No tiene memoria de turnos anteriores.

Su relevancia radica en que demuestra que un entrenamiento puramente auto-jugado, sin datos humanos ni imitación de bots heurísticos, puede superar a heurísticas clásicas y a checkpoints anteriores del mismo proyecto. En el tablero `pauper-ladder-v2` de Spellbench obtiene 1503,8 Elo (anclado a 1000 para el bot aleatorio), por encima del heurístico integrado (1179,7) y de Archon 2 y 3, aunque por debajo de Basilisk 2 (1666,0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `kernel-policy-value-net-8` (red de política y valor, hidden size 64, embeddings de carta de 16 dimensiones) |
| Parametros totales | 1.230.994 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (sin memoria de turnos; el estado se codifica por decisión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint de entrenamiento completo (pesos más estado de Adam); formato de fichero no especificado en la información disponible |

## Arquitectura y entrenamiento

La red es una policy-value network que recibe la codificación del estado observable por el jugador activo y produce, por un lado, una puntuación para cada acción legal (lanzar, activar, atacar, bloquear, elegir objetivo, pasar) y, por otro, una estimación escalar de la probabilidad de ganar. La mano y el orden de la biblioteca del oponente no se muestran, lo que impone información imperfecta. La arquitectura concreta de capas más allá de los parámetros citados (hidden size 64, embeddings de 16 dimensiones) no está detallada en la información disponible.

El entrenamiento parte de una inicialización aleatoria con semilla y usa únicamente la victoria o derrota terminal como recompensa. No emplea datos de partidas humanas ni imitación de bots heurísticos. Las partidas se jugaron contra una mezcla de: el propio modelo actual (30%), un checkpoint fijo anterior de la misma familia (50%) y un checkpoint de RL anterior independiente (20%). Se entrenó sobre nueve mazos de Pauper (Wildfire, Rally, Affinity, Elves, Spy, Burn, CawGates, Faeries y Terror), en ambos asientos, con diez partidas por actualización, ventajas GAE (gamma 1, lambda 0,9), coeficiente de valor 0,5, entropía 0 y tasa de aprendizaje 1e-4. Este checkpoint corresponde a 118.584 pasos de optimizador.

## Capacidades

- Selección de acciones legales en el motor mtg-kernel: lanzar hechizos, activar habilidades, atacar, bloquear, elegir objetivos y pasar.
- Estimación de probabilidad de victoria a partir del estado observable.
- Juego con información imperfecta (no ve la mano ni el orden de biblioteca del oponente).
- Política estocástica (muestreo de la softmax) o determinista (selección argmax), según la configuración del scorer.
- Evaluación en el banco Spellbench (`pauper-ladder-v2`, evaluación 2.1.0).
- No soporta tool calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de agentes de RL en juegos de cartas: sirve como referencia pública y reproducible para comparar nuevas políticas en el tablero `pauper-ladder-v2` de Spellbench, con Elo anclado a 1000 para el bot aleatorio.
- Entrenamiento de modelos posteriores: al ser un checkpoint intermedio de la familia Basilisk, puede usarse como inicialización o como oponente fijo en mezclas de auto-juego, tal como se hizo para entrenar Basilisk 2.
- Investigación en información imperfecta: permite estudiar cómo una red pequeña (1,23 M de parámetros) aprende a jugar sin ver la mano del rival ni el orden de la biblioteca.
- Benchmark de motores de reglas: la carga del checkpoint y su hash de estado sirven para verificar que una build de mtg-kernel y Spellbench es compatible con el modelo.
- Bot de práctica local: mediante el cliente humano de Spellbench se puede jugar partidas contra la política en Pauper, útil para probar mazos y líneas de juego.
- Análisis de estrategia por muestreo: comparar la acción argmax con el muestreo de la softmax permite estudiar la confianza de la política en posiciones concretas.
- Línea base para bots no aprendidos: su Elo (1503,8) frente al heurístico integrado (1179,7) y a gorge-ar8 (1312,8) ofrece una referencia para calibrar bots escritos a mano.

## Benchmarks y rendimiento

Datos del tablero Spellbench `pauper-ladder-v2`, evaluación 2.1.0, ejecución calificada del 2026-11-15, anclada a 1000 Elo para el bot aleatorio uniforme.

| Entrante | Elo (IC 95%) | Partidas |
|---|---|---|
| Basilisk 2 (red posterior de mtg-kernel) | 1666,0 (1600,8 a 1739,0) | 384 |
| Basilisk 1 (este modelo, muestreado) | 1503,8 (1450,5 a 1563,7) | 640 |
| Basilisk 1, mismos pesos, selección argmax | 1503,6 (1444,6 a 1566,9) | 512 |
| Archon 3 (g115) | 1416,0 (1363,0 a 1473,9) | 768 |
| gorge-ar8 (bot no aprendido) | 1312,8 (1266,2 a 1362,3) | 768 |
| Archon 2 (c12) | 1261,9 (1213,9 a 1312,6) | 640 |
| heuristic (integrado en Spellbench) | 1179,7 (1134,3 a 1227,0) | 512 |
| uniform (ancla) | 1000,0 | 384 |

Enfrentamientos directos: 78 victorias frente a 50 derrotas contra Archon 3; 103 frente a 25 contra Archon 2; 31 frente a 97 contra Basilisk 2. Las filas de muestreo y argmax usan los mismos pesos y no son distinguibles entre sí (65 a 63 en sus partidas directas). El Elo es en la escala propia de este tablero y no es comparable con valoraciones de otros tableros o versiones de evaluación.

## Requisitos de hardware

- No se publican requisitos de VRAM ni de GPU en la información disponible; con 1,23 M de parámetros, el modelo es muy pequeño y cabe con holgura en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no disponibles; el procedimiento verificado se ejecutó en Windows 11 x86_64 con Git Bash, sin requisitos de GPU indicados.
- Despliegue: no mediante vLLM, llama.cpp, Ollama o TGI, sino a través del motor mtg-kernel y el scorer de Spellbench. Los pasos verificados usan Rust 1.94.1 (vía rustup y Visual Studio Build Tools con la carga de trabajo "Desktop development with C++"), Python 3.11 o superior (solo biblioteca estándar) y unos 1 GB de disco; la compilación tardó 8 minutos en 4 núcleos.
- Latencia y throughput: no disponibles. El procedimiento verificado se ejecutó en Windows 11 x86_64; otras plataformas no se han probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Elo en `pauper-ladder-v2` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basilisk 1 (este modelo) | 1.230.994 | no disponible (sin memoria de turnos) | 1503,8 | MIT | Hugging Face |
| Basilisk 2 | no disponible | no disponible | 1666,0 | no disponible | Hugging Face |
| Archon 3 (g115) | no disponible | no disponible | 1416,0 | no disponible | Hugging Face |
| Archon 2 (c12) | no disponible | no disponible | 1261,9 | no disponible | Hugging Face |
| Archon 1 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| heuristic (Spellbench) | no aplica (bot heurístico) | no aplica | 1179,7 | no disponible | integrado en Spellbench |

Basilisk 3, el modelo actualmente más fuerte del proyecto mtg-kernel, no está publicado; el proyecto libera todos sus modelos salvo el más reciente.

## Limitaciones y advertencias

- Sin memoria de turnos: cada decisión se toma solo con el estado observable actual, lo que limita el razonamiento sobre planes a largo plazo.
- Información imperfecta: no ve la mano del oponente ni el orden de su biblioteca, por lo que sus estimaciones de victoria son aproximadas.
- Elo específico del tablero: las cifras no son comparables con las de otros tableros ni con versiones de evaluación distintas.
- Entrenado solo en nueve mazos de Pauper; el comportamiento fuera de ese conjunto de mazos no está documentado.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades multilingües ni de tool calling.
- Riesgo de sobreajuste a los oponentes de la mezcla de entrenamiento (auto-juego, checkpoint fijo y checkpoint de RL anterior).
- Licencia MIT, permisiva para uso comercial, pero el contenido es fan no oficial y no está afiliado, respaldado ni patrocinado por Wizards of the Coast; Magic: The Gathering y los nombres de cartas son marcas de Wizards of the Coast.
- Procedimiento verificado únicamente en Windows 11 x86_64 con Git Bash; otras plataformas no se han probado.
- La coincidencia movimiento a movimiento entre los commits `92ec2393db34bea805a85991163458b9ff890f57` (pasos verificados) y `d11d986d9db790425584512de1757d240a8553ff` (ejecución calificada) no se probó.
- En PowerShell la redirección `>` escribe en UTF-16 y rompe el catálogo; hay que usar Git Bash.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mtg-kernel/basilisk-1-pauper
- Basilisk 2: https://huggingface.co/mtg-kernel/basilisk-2-pauper
- Archon 1: https://huggingface.co/mtg-kernel/archon-1-pauper
- Archon 2: https://huggingface.co/mtg-kernel/archon-2-pauper
- Archon 3: https://huggingface.co/mtg-kernel/archon-3-pauper
- Motor de reglas mtg-kernel: https://github.com/jackmaiorino/mtg-kernel
- Banco de evaluación Spellbench: https://github.com/jackmaiorino/spellbench
- Datos del tablero `pauper-ladder-v2` (instantánea 2026-11-15): https://github.com/jackmaiorino/spellbench/tree/main/benchmarks/pauper-ladder-v2/snapshots/2026-11-15
- Git for Windows: https://git-scm.com/download/win
- rustup: https://rustup.rs

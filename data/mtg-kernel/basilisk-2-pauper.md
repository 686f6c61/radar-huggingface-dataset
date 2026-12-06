# mtg-kernel/basilisk-2-pauper

## Resumen

Basilisk 2 (`chains-a-c4-u1048576`) es una red de política y valor para jugar a Magic: The Gathering en formato Pauper, desarrollada por el proyecto mtg-kernel. No es un modelo de lenguaje: es un agente de aprendizaje por refuerzo de 1.230.994 parámetros que opera sobre el motor de reglas de código abierto mtg-kernel y que, en cada decisión, puntúa todas las acciones legales (lanzar hechizos, activar habilidades, atacar, bloquear, elegir objetivos o pasar) y estima la probabilidad de victoria. Continúa el entrenamiento de Basilisk 1 con la misma arquitectura e interfaz.

El modelo se entrena exclusivamente mediante self-play, sin datos humanos ni imitación de bots heurísticos: la única recompensa es ganar o perder la partida. Este checkpoint corresponde al seed 4 de una tanda de seis semillas independientes, seleccionado por un criterio fijado de antemano (su rendimiento contra Basilisk 1 en el panel de test del proyecto). Es relevante porque documenta de forma reproducible la escalada de rendimiento de una familia de agentes de juego y porque se publica el checkpoint completo de entrenamiento (pesos más estado de Adam), no solo los pesos de inferencia.

En el tablero Spellbench `pauper-ladder-v3` alcanza 1547,6 Elo (IC 95%: 1491,6–1608,0), frente a los 1444,3 de Basilisk 1, lo que supone una mejora sustancial dentro de la misma familia. El modelo se distribuye con licencia MIT y el proyecto mantiene la política de publicar todos los modelos excepto el mejor actual (Basilisk 3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `kernel-policy-value-net-8` (red de política y valor, hidden size 64, embeddings de carta de 16 dimensiones) |
| Parametros totales | 1.230.994 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el modelo no tiene memoria de turnos anteriores y recibe solo la codificación del estado actual |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye con pesos completos más estado de Adam |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; opera sobre representaciones del motor) |
| Licencia | MIT |
| Formato de pesos | checkpoint de entrenamiento completo (pesos más estado de Adam); cinco ficheros de pesos verificados con `SHA256SUMS` |

## Arquitectura y entrenamiento

La red es una arquitectura propietaria del proyecto denominada `kernel-policy-value-net-8`, con tamaño oculto 64 y embeddings de carta de 16 dimensiones. En cada decisión recibe una codificación del estado del juego desde la perspectiva del jugador activo: mano propia, ambos campos de batalla, ambos cementerios, exilio, pila, totales de vida y tamaños de biblioteca. La mano y el orden de la biblioteca del oponente no se muestran. La red puntúa cada acción legal y devuelve además una estimación de la probabilidad de victoria. No tiene memoria de turnos anteriores.

El entrenamiento partió de Basilisk 1 y aplicó aprendizaje por refuerzo durante 1.048.576 actualizaciones adicionales de diez partidas cada una (unos 10,5 millones de partidas), hasta 1.167.160 pasos de optimizador desde la inicialización aleatoria con semilla. La única recompensa es la victoria o derrota terminal. Los oponentes fueron la propia red actual (30%), un checkpoint fijo anterior de la misma familia (50%; un ancestro de Basilisk 1, Archon 3, entrenado 3.240 actualizaciones más) y Archon 1 (20%). Se usaron nueve barajas de Pauper (Wildfire, Rally, Affinity, Elves, Spy, Burn, CawGates, Faeries y Terror), ambas posiciones, ventajas GAE (gamma 1, lambda 0,9), coeficiente de valor 0,5, entropía 0 y tasa de aprendizaje 1e-4, sin cambios durante la ejecución ni schedule de learning rate. Se ejecutaron seis semillas independientes; este checkpoint es la semilla 4 en exactamente 1.048.576 actualizaciones, elegida como la mejor de las seis según el criterio predefinido.

## Capacidades

- Juego de Magic: The Gathering en formato Pauper sobre el motor mtg-kernel, con selección de acciones legales en cada punto de decisión.
- Puntuación de todas las acciones legales: lanzar hechizos, activar habilidades, atacar, bloquear, elegir objetivos y pasar.
- Estimación de probabilidad de victoria a partir del estado actual de la partida.
- Selección de acción por muestreo de la softmax (`sampled-wide-v1`), que es la configuración evaluada; también admite selección por argmax (`argmax-first-v1`) mediante configuración local del scorer, aunque esa variante no fue evaluada para este modelo.
- Juego con información imperfecta: no ve la mano ni el orden de la biblioteca del oponente.
- Sin capacidades de lenguaje natural, visión, audio, tool calling ni razonamiento multi-paso más allá de la política de juego.
- Sin memoria de turnos anteriores: cada decisión se toma únicamente con la codificación del estado presente.

## Casos de uso

- Evaluación de agentes de juego: sirve como referencia reproducible en el tablero Spellbench `pauper-ladder-v3` para comparar nuevas políticas bajo un protocolo fijo (emparejamientos con intercambio de asientos, sin mulligans).
- Investigación en aprendizaje por refuerzo con self-play: el checkpoint incluye el estado de Adam, lo que permite reanudar el entrenamiento exactamente desde este punto y estudiar la dinámica de la familia Basilisk.
- Baseline para bots de Magic: al ser un agente entrenado sin datos humanos, es un punto de comparación útil frente a bots heurísticos como gorge-ar8 o el heurístico integrado de Spellbench.
- Estudio de información imperfecta: el modelo opera sin ver la mano del oponente, lo que lo hace adecuado para analizar cómo una política aprende a decidir con información parcial.
- Desarrollo sobre el motor mtg-kernel: al compartir arquitectura, entradas y formato de fichero con Basilisk 1, se puede integrar en pipelines existentes del motor y del cliente humano.
- Reproducibilidad de resultados: los cinco ficheros de pesos están verificados con `SHA256SUMS` y la identidad de evaluación se reproduce con la función de Spellbench, lo que permite auditar los resultados publicados.
- Análisis de selección de acción: comparar muestreo softmax frente a argmax permite estudiar el efecto de la estocasticidad en el rendimiento de la política.

## Benchmarks y rendimiento

Resultados en el tablero Spellbench `pauper-ladder-v3`, evaluación 3.0.0, snapshot 2026-11-26, anclado de modo que el bot aleatorio uniforme vale 1000 Elo. Cada enfrentamiento juega un par con intercambio de asientos sobre cada emparejamiento ordenado de ocho barajas (las de entrenamiento sin Terror), sin mulligans.

| Entrante | Elo (IC 95%) | Partidas |
|---|---|---|
| Basilisk 3 (red posterior, sin paquete de publicación) | 1619,5 (1561,1–1681,0) | 384 |
| **Basilisk 2 (este modelo, muestreado)** | **1547,6 (1491,6–1608,0)** | 384 |
| Basilisk 1, selección argmax | 1446,3 (1396,1–1499,8) | 768 |
| Basilisk 1 (muestreado) | 1444,3 (1397,3–1493,6) | 896 |
| Basilisk 1 con búsqueda (16.000 transiciones, 4 workers) | 1398,7 (1343,1–1458,3) | 384 |
| Archon 3 (g115) | 1365,1 (1318,0–1413,7) | 1024 |
| gorge-ar8 (bot no aprendido) | 1284,6 (1243,3–1329,7) | 768 |
| Archon 2 (c12) | 1245,1 (1201,6–1290,5) | 640 |
| heurístico (integrado en Spellbench) | 1163,4 (1120,1–1206,0) | 512 |
| uniforme (ancla) | 1000,0 | 384 |

Enfrentamientos directos: 84 victorias frente a 44 contra Basilisk 1, 82 frente a 46 contra Basilisk 1 con selección argmax y 94 frente a 34 contra Archon 3. El snapshot del 2026-11-26 no incluye enfrentamiento entre Basilisk 2 y Basilisk 3. En el tablero anterior `pauper-ladder-v2` (evaluación 2.1.0, snapshot 2026-11-15) obtuvo 1666,0 (1600,8–1739,0), frente a los 1503,8 de Basilisk 1. Estos Elo son propios de cada tablero y no son comparables entre tableros ni versiones de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 1.230.994 parámetros y pesos en precisión completa, el modelo ocupa del orden de unos pocos megabytes, pero la model card no publica cifras de VRAM ni de latencia.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna es sobradamente suficiente, aunque el dato no está confirmado en la documentación.
- Cabe en GPU consumer: sí por tamaño de parámetros, aunque no se especifica una lista concreta de modelos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo se ejecuta a través del motor mtg-kernel y del cliente de Spellbench, con los binarios del motor construidos para la release de Basilisk 1 desde el commit indicado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Elo (pauper-ladder-v3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basilisk 2 (este modelo) | 1.230.994 | estado actual, sin memoria | 1547,6 | MIT | publicada |
| Basilisk 1 | misma arquitectura (hereda formato) | estado actual, sin memoria | 1444,3 (muestreado) | MIT | publicada |
| Archon 3 | no disponible | estado actual, sin memoria | 1365,1 | MIT | publicada |
| Basilisk 3 | no disponible | no disponible | 1619,5 | no disponible | no publicada |

Basilisk 2 comparte arquitectura, entradas y formato de fichero con Basilisk 1, del que es continuación directa. Frente a Archon 3, el modelo muestra una ventaja clara en enfrentamiento directo (94 a 34). Basilisk 3, red posterior del mismo proyecto, supera a este modelo en el tablero pero no se distribuye.

## Limitaciones y advertencias

- El modelo no tiene memoria de turnos anteriores: cada decisión depende solo de la codificación del estado presente, lo que limita el razonamiento sobre planes a largo plazo.
- Juega exclusivamente Pauper y con las nueve barajas de entrenamiento; su comportamiento fuera de ese conjunto de barajas o formato no está documentado.
- La entrada no incluye la mano del oponente ni el orden de su biblioteca, por lo que la política opera bajo información imperfecta por diseño.
- El checkpoint es el fichero completo de entrenamiento (pesos más estado de Adam), no una versión optimizada para inferencia; su tamaño de repo figura como 0,0 GB en Hugging Face.
- La selección por argmax (`argmax-first-v1`) no fue evaluada para este modelo; solo está evaluada la selección por muestreo (`sampled-wide-v1`).
- Los valores de Elo son específicos de cada tablero y versión de evaluación y no son comparables entre sí ni con Elo de ajedrez.
- No se han documentado sesgos, riesgos de alucinación ni restricciones de uso comercial más allá de la licencia MIT; el contenido es fan no oficial y no está afiliado ni patrocinado por Wizards of the Coast.
- La verificación end-to-end de los pasos de ejecución se documenta para Basilisk 1 en Windows 11 x86_64 (Git Bash); para este paquete se confirman la coincidencia de `SHA256SUMS`, la identidad de evaluación y la carga del paso 3, pero no se detalla el resto del procedimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mtg-kernel/basilisk-2-pauper
- Repositorio del motor: https://github.com/mtg-kernel/mtg-kernel
- Datos del tablero Spellbench: https://github.com/jackmaiorino/spellbench/tree/main/benchmarks/pauper-ladder-v3/snapshots/2026-11-26
- Basilisk 1: https://huggingface.co/mtg-kernel/basilisk-1-pauper
- Archon 1: https://huggingface.co/mtg-kernel/archon-1-pauper
- Archon 2: https://huggingface.co/mtg-kernel/archon-2-pauper
- Archon 3: https://huggingface.co/mtg-kernel/archon-3-pauper

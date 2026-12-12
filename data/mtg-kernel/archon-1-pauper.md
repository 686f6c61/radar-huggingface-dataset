# mtg-kernel/archon-1-pauper

## Resumen

Archon 1 (identificador `a48`) es una red de política y valor para jugar a Magic: The Gathering en el formato Pauper, desarrollada por el proyecto mtg-kernel. No es un modelo de lenguaje: es un agente de aprendizaje por refuerzo de aproximadamente 1,23 millones de parámetros que opera sobre el motor de reglas de código abierto mtg-kernel y el banco de evaluación Spellbench. Su función es seleccionar acciones legales en un estado de partida dado, sin búsqueda ni heurísticas externas.

El modelo se entrenó desde inicialización aleatoria con el resultado terminal de la partida (victoria o derrota) como única señal de recompensa, sin datos humanos ni imitación de bots heurísticos. Corresponde a la fase 1, linaje a, bloque 48, tras 8.800 pasos de optimizador. Se entrenó con seis de los ocho mazos del tablero más el mazo Terror, y nunca vio los mazos Spy ni CawGates.

Su relevancia es acotada pero concreta: es la primera generación pública de la familia Archon y sirve como referencia histórica de la progresión del proyecto, cuyos sucesores Basilisk 1 y Basilisk 2 ya son públicos. En el tablero `pauper-kernel-v2` de Spellbench (instantánea del 28 de octubre de 2026, con el bot aleatorio uniforme anclado en 1000 Elo) obtuvo 1178,7 Elo con 896 partidas puntuadas, por debajo de los modelos posteriores de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor `kernel-policy-value-net-8` (tamaño oculto 64, embeddings de carta de 16 dimensiones) |
| Parametros totales | ~1,23 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada basada en estado de partida, no en secuencia de texto) |
| Tipos de cuantizacion | no disponible; pesos en coma flotante de 32 bits (`parameters.f32le`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | JSON de punto de control (pesos más estado de Adam) y fichero de parámetros `parameters.f32le`; configuración de scorer en JSON |

## Arquitectura y entrenamiento

La red es una política-valor de tamaño reducido con capa oculta de 64 unidades y representaciones de carta de 16 dimensiones, integrada en el motor mtg-kernel mediante el binario `spellbench_scorer_v1`. La entrada es el estado de la partida codificado por el motor y la salida es una distribución sobre acciones legales, de la que se muestrea directamente (`sampled-wide-v1`) sin búsqueda en árbol ni rollout. El fichero publicado es el punto de control completo de entrenamiento, incluyendo el estado del optimizador Adam, y es exactamente el que carga la entrada puntuada en Spellbench.

El entrenamiento es aprendizaje por refuerzo puro desde inicialización sembrada (`engineering-fresh-initialization-002-a`), con recompensa binaria al final de la partida y sin datos de partidas humanas ni imitación de bots heurísticos. Se realizaron 8.800 pasos de optimizador. El conjunto de mazos de entrenamiento cubre seis de los ocho mazos del tablero más Terror, lo que deja fuera Spy y CawGates y explica parte de su generalización limitada frente a mazos no vistos.

## Capacidades

- Selección de acciones legales en partidas de Magic: The Gathering, formato Pauper, sobre el motor mtg-kernel.
- Estimación de valor de estado y política de acción en una única pasada, sin búsqueda.
- Juego completo de partidas con mazos del tablero `pauper-kernel-v2` (con las limitaciones de generalización indicadas).
- Muestreo estocástico de acciones desde la softmax de la red, lo que introduce variabilidad de partida a partida.
- Integración con el scorer de Spellbench mediante configuración JSON y verificación de estado del modelo por hash.
- No soporta tool calling, function calling, razonamiento multi-paso explícito, capacidades multilingües ni modalidades de texto, visión o audio.

## Casos de uso

- Evaluación comparativa de agentes de refuerzo en juegos de cartas: sirve como línea base de la familia Archon en el tablero `pauper-kernel-v2` de Spellbench, con Elo y intervalo de confianza reproducibles mediante el punto de control publicado.
- Reproducción de resultados de investigación: al incluir el estado de Adam y los hashes de verificación, permite reejecutar el entrenamiento y comprobar que los pesos cargados coinciden con los puntuados.
- Estudio de aprendizaje por refuerzo desde cero: es un caso documentado de entrenamiento con recompensa terminal escasa y sin datos humanos, útil para analizar curvas de aprendizaje y estabilidad.
- Desarrollo y prueba del motor mtg-kernel: el bot ejerce de cliente del motor y del scorer, por lo que sirve para validar reglas, catálogos de cartas y el puente `agent_bridge_v1`.
- Generación de datos de partidas para análisis: al jugar de forma autónoma contra otros bots del banco, produce trazas de partidas utilizables para estudiar decisiones y resultados por mazo.
- Docencia y divulgación sobre IA en juegos: su tamaño de 1,23 millones de parámetros y su dependencia de un único binario lo hacen adecuado para demostraciones reproducibles en un equipo de sobremesa.
- Comparación de linajes de modelos: permite contrastar Archon 1 con Archon 2, Archon 3 y Basilisk 1 bajo el mismo tablero y protocolo de puntuación.

## Benchmarks y rendimiento

Resultados en el tablero Spellbench `pauper-kernel-v2`, instantánea del 28 de octubre de 2026, con el bot aleatorio uniforme anclado en 1000 Elo. Archon 1 jugó 896 partidas puntuadas.

| Entrante | Elo (IC 95%) |
|---|---|
| Basilisk 1 (red posterior de mtg-kernel) | 1431,0 (1350,1 a 1521,2) |
| Archon 3 (g115) | 1381,1 (1315,4 a 1462,7) |
| gorge-ar8 (bot no aprendido) | 1259,6 (1181,2 a 1348,6) |
| Archon 2 (c12) | 1211,2 (1150,9 a 1287,9) |
| Archon 1 (a48) | 1178,7 (1114,4 a 1254,0) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos son de ~1,23 millones de parámetros en coma flotante de 32 bits, con estado de Adam incluido en el punto de control.
- GPU recomendadas: no se especifica ninguna; el flujo verificado usa el scorer nativo del motor en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se requiere aceleración por hardware.
- Despliegue: binario `spellbench_scorer_v1` compilado con Rust 1.94.1 (fijado por el repositorio) y cliente Python 3.11 o superior que usa solo la biblioteca estándar; el bot se comunica con la arena por stdin.
- Espacio en disco: aproximadamente 1 GB para el motor, Spellbench y dependencias; la compilación tardó 8 minutos en 4 núcleos según la model card.
- Latencia y throughput: no disponibles. El entorno verificado es Windows 11 x86_64 con Git Bash; otras plataformas no se han probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Elo (pauper-kernel-v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archon 1 (a48) | ~1,23 M | no aplica | 1178,7 | MIT | Público en Hugging Face |
| Archon 2 (c12) | no disponible | no aplica | 1211,2 | no disponible | Referenciado en la model card |
| Archon 3 (g115) | no disponible | no aplica | 1381,1 | no disponible | Referenciado en la model card |
| Basilisk 1 | no disponible | no aplica | 1431,0 | no disponible | Público en Hugging Face |
| Basilisk 2 | no disponible | no aplica | no disponible | no disponible | Público en Hugging Face |
| gorge-ar8 (bot no aprendido) | no disponible | no aplica | 1259,6 | no disponible | Referenciado en la model card |

Basilisk 3, el modelo superior actual del proyecto, no está publicado. No se dispone de datos de parámetros ni de licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Generalización limitada: nunca se entrenó con los mazos Spy ni CawGates, por lo que su rendimiento frente a ellos no está validado.
- Entrada puntuada sin búsqueda: el resultado de 1178,7 Elo corresponde a muestreo directo de la softmax; añadir búsqueda cambiaría las condiciones de la evaluación.
- Dependencia estricta del entorno: requiere el motor mtg-kernel en el commit `92ec2393db34bea805a85991163458b9ff890f57` y el catálogo `pauper-v2-catalog.json` con hash `af8e1b914d76ed6d30318403c6d434fc4d3a651a68d7e37c79c9d09c68cc457e`; otros entornos no están probados.
- Verificación por hash: la carga correcta se comprueba con el estado de modelo `774e936da26468358257774fe41ae94578265b331d2edb49d017c0835b08699a`; un punto de control movido o alterado provoca salida con código 1.
- Ficheros de configuración con rutas absolutas de otra máquina: `weights/a48.scorer.json` y `weights/play-import-a.json` deben copiarse y corregirse en `local/` antes de ejecutar.
- Uso comercial: la licencia del modelo es MIT, pero Magic: The Gathering y los nombres de cartas son marcas de Wizards of the Coast; el proyecto se declara contenido no oficial no afiliado ni patrocinado.
- Sesgos y alucinación: no aplican en el sentido habitual de modelos de lenguaje, pero la política puede sobreajustarse a los mazos vistos y tomar decisiones subóptimas en estados poco representados.
- Reproducibilidad parcial: los binarios compilados no serán idénticos byte a byte a los puntuados; la comprobación de estado del modelo es el mecanismo que vincula los pesos a la puntuación.
- Modelo histórico: sus sucesores Archon 2, Archon 3 y Basilisk 1 obtienen Elo superior en el mismo tablero, por lo que no es la opción recomendada para uso nuevo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mtg-kernel/archon-1-pauper
- Repositorio del motor mtg-kernel: https://github.com/jackmaiorino/mtg-kernel
- Repositorio de Spellbench: https://github.com/jackmaiorino/spellbench
- Datos del tablero pauper-kernel-v2: https://github.com/jackmaiorino/spellbench/tree/main/benchmarks/pauper-kernel-v2
- Basilisk 1: https://huggingface.co/mtg-kernel/basilisk-1-pauper
- Basilisk 2: https://huggingface.co/mtg-kernel/basilisk-2-pauper
- Git for Windows: https://git-scm.com/download/win
- rustup: https://rustup.rs

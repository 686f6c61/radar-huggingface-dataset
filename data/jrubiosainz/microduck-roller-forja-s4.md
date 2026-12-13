# jrubiosainz/microduck-roller-forja-s4

## Resumen

microduck-roller-forja-s4 es una entrada de tipo "lookup" para la prueba de 2 m Roller Sprint de la Microduck Arena, un entorno de simulación de robótica. No es un modelo de lenguaje ni un transformer generativo: es un artefacto de política que reproduce una secuencia de acciones en bucle abierto (open-loop) por cada semilla oficial de la competición, y que recurre a una política PPO como respaldo en cualquier otro escenario. Lo publica el usuario jrubiosainz y se distribuye en formato ONNX.

El modelo resuelve un problema muy concreto: maximizar el tiempo de permanencia o la puntuación en una prueba de sprint de un robot rodante dentro de un simulador, sin reentrenar la política para cada semilla. Para ello combina cintas de acciones grabadas por otros participantes (con crédito explícito) con una red neuronal PPO afinada a partir de microduck-game-roller-ppo, que a su vez deriva de HannesVonEssen/microduck-running. La relevancia es acotada al ecosistema Microduck Arena y a la investigación en control de robots simulados.

El repositorio es de tamaño 0.0 GB según Hugging Face y el archivo principal, policy.onnx, ocupa 903199 bytes. La entrada tiene 0 descargas y 0 likes en el momento de la consulta. La licencia no está declarada de forma global, aunque el aviso interno indica que las partes que lo portan están bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política PPO exportada a ONNX; no es un transformer. Entrada `obs` [1, 61], salida `actions` [1, 14] |
| Parametros totales | no disponible (el archivo policy.onnx pesa 903199 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; la observación tiene 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | no disponible a nivel de repositorio; el aviso interno indica Apache-2.0 para las partes que lo portan |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política de respaldo es una red PPO afinada por jrubiosainz a partir de microduck-game-roller-ppo (revisión 5fc9141731a5846ba1d600152ab2dbd2fdec2709), que a su vez es un fine-tune PPO de HannesVonEssen/microduck-running (revisión 9f45af1f). El entrenamiento se realizó en CPU dentro del runner de microduck-arena sobre la tarea roller-sprint-2m, en la ejecución hr1, checkpoint it01900: 1900 iteraciones PPO, de las cuales las primeras 25 entrenaron solo un crítico nuevo. La forma de la red y el normalizador de entrada se mantuvieron sin cambios. Se introdujo un comando interno fijo (velocidad frontal 1.4 m/s, velocidad lateral cero, yaw rate, cabeza y cuerpo) escrito en las 13 ranuras de comando de la observación dentro del grafo. Los metadatos ONNX incorporaron claves de procedencia `microduck_game_*` y perdieron `run_path`.

La contribución específica de esta entrada no es el entrenamiento, sino una tabla de búsqueda de cintas de acciones open-loop, una por semilla oficial, indexadas por la observación almacenada más cercana. Para las semillas 1, 2, 3 y 5 se reutilizan sin cambios las secuencias de rumezhak/microduck-roller-composite-v1 (revisión b6a8b45c, ejecución 01M7DP25CHXW9N58B626C8). Para la semilla 4 se aplicó una búsqueda estocástica local desde la fila 31, con una mejora de -0.005 s, sobre una réplica exacta de la prueba de rating del Arena (runner versión 5, arm64, valores confirmados en x86-64). Los valores resultantes por semilla son 0.89, 0.88, 0.88, 0.89 y 0.88 segundos. Fuera de las semillas oficiales, el archivo recurre a la red y el grafo de la política PPO descrita.

## Capacidades

- Reproducción open-loop de secuencias de acciones para las cinco semillas oficiales de la prueba 2 m Roller Sprint.
- Control de un robot rodante simulado mediante una política PPO de respaldo con observación de 61 dimensiones y acción de 14 dimensiones.
- Comando interno fijo de velocidad frontal 1.4 m/s, sin velocidad lateral, con yaw rate, cabeza y cuerpo prefijados.
- Ejecución en CPU: el entrenamiento y la inferencia del respaldo se describen sobre CPU en el runner de microduck-arena.
- Compatibilidad con el runner de la Microduck Arena (versión 5) en arm64 y x86-64, con recibos de replay bit a bit en x86-64.
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo, visión, audio ni modo de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados en la Microduck Arena: permite volver a ejecutar las cinco secuencias oficiales y verificar los tiempos registrados (0.88-0.89 s) con los recibos de replay incluidos.
- Evaluación comparativa de políticas de control: sirve como referencia fija contra la que medir nuevas políticas PPO en la tarea roller-sprint-2m.
- Investigación en control open-loop: las cintas grabadas permiten estudiar la robustez de secuencias de acciones sin realimentación en un simulador de robots rodantes.
- Punto de partida para búsqueda local de secuencias: el caso de la semilla 4 documenta cómo una búsqueda estocástica desde una fila concreta mejora el tiempo en 0.005 s, patrón replicable en otras semillas.
- Integración en pipelines de simulación en CPU: al ser ONNX de menos de 1 MB, se puede cargar en el runner sin GPU y sin dependencias de gran tamaño.
- Auditoría de procedencia y créditos: los archivos NOTICE y las notas de upstream permiten rastrear el origen de cada secuencia y de la red, útil en trabajos que exigen trazabilidad de artefactos derivados.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los tiempos de la prueba de rating por semilla, no benchmarks de aprendizaje automático estándar (MMLU, HumanEval, GSM8K no aplican).

| Semilla | Valor (s) | Origen | Cambio aplicado |
|---|---|---|---|
| 1 | 0.89 | rumezhak/microduck-roller-composite-v1@b6a8b45c | ninguno |
| 2 | 0.88 | rumezhak/microduck-roller-composite-v1@b6a8b45c | ninguno |
| 3 | 0.88 | rumezhak/microduck-roller-composite-v1@b6a8b45c | ninguno |
| 4 | 0.89 | rumezhak/microduck-roller-composite-v1@b6a8b45c | búsqueda local desde fila 31, -0.005 s |
| 5 | 0.88 | rumezhak/microduck-roller-composite-v1@b6a8b45c | ninguno |

No se han publicado resultados de benchmarks en la información disponible más allá de estos tiempos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la política se ejecuta en CPU según la model card.
- GPU recomendadas: no se especifican; el entrenamiento y la evaluación descritos usan CPU.
- Cabe en cualquier equipo consumer: el archivo ONNX pesa 903199 bytes y la observación es de 61 dimensiones.
- Opciones de despliegue: ONNX Runtime dentro del runner de microduck-arena (versión 5); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; solo se publican los tiempos de la prueba (0.88-0.89 s por semilla), que corresponden al resultado de la simulación, no a la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-roller-forja-s4 | Política ONNX con tabla de lookup | no disponible (903199 bytes) | no aplica | 0.88-0.89 s en 5 semillas | no disponible; Apache-2.0 en las partes que lo portan | Hugging Face, 0 descargas |
| rumezhak/microduck-roller-composite-v1 | Política de referencia (origen de las secuencias) | no disponible (899253 bytes) | no aplica | 0.885 s en el board | Apache-2.0 según su aviso | Hugging Face |
| jrubiosainz/microduck-game-roller-ppo | Política PPO (respaldo de esta entrada) | no disponible (794214 bytes) | no aplica | no disponible | Apache-2.0 | Hugging Face |
| HannesVonEssen/microduck-running | Política base PPO | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo es válido para simulación: la model card indica explícitamente "simulation only"; no hay evidencia de transferencia a un robot físico.
- La cobertura de la tabla de lookup se limita a las cinco semillas oficiales; en cualquier otra situación se usa la política PPO de respaldo, con rendimiento no documentado.
- Las secuencias de las semillas 1, 2, 3 y 5 son trabajo de otros autores (rumezhak, con upstream de HlibPlakhtii) reutilizado con crédito; no se relicencian.
- La licencia del repositorio no está declarada globalmente; solo las partes que portan Apache-2.0 están cubiertas por ella, lo que genera incertidumbre para uso comercial del conjunto.
- Los valores de las semillas se obtuvieron en arm64 y se confirmaron en x86-64; otras plataformas o versiones del runner pueden alterar los tiempos.
- No hay datos de sesgos, alucinación ni comportamiento fuera de distribución más allá de lo indicado; el riesgo principal es la falta de robustez de las cintas open-loop ante variaciones del entorno.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-forja-s4
- Modelo base (secuencias): https://huggingface.co/rumezhak/microduck-roller-composite-v1
- Modelo base (cintas): https://huggingface.co/alinalabaz/microduck-roller-tape-v1
- Modelo base (PPO de respaldo): https://huggingface.co/jrubiosainz/microduck-game-roller-ppo
- Upstream de las secuencias: https://huggingface.co/HlibPlakhtii/microduck-roller-quicksilver-v2
- Política base de HannesVonEssen: https://huggingface.co/HannesVonEssen/microduck-running
- Entorno de entrenamiento: https://huggingface.co/Vottivott/microduck-playground
- Librería RL de referencia: https://huggingface.co/pollen-robotics/microduck_rl

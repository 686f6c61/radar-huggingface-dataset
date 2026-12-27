# jrubiosainz/microduck-tug-r192-7812414f

## Resumen

`microduck-tug-r192-7812414f` es una policy neuronal para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, diseñada específicamente como participante en la competición Tug of War de la Microduck Arena (un espacio de Hugging Face gestionado por Pollen Robotics). El modelo no controla un robot físico: su único propósito es generar secuencias de acciones para un agente simulado en MuJoCo dentro del benchmark competitivo.

Se trata de un modelo de tipo merge/remix construido a partir de veinte policies o bout anteriores de distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck y el propio jrubiosainz). Sobre cada uno de los cinco bouts de rating evaluados, el autor aplica una búsqueda local que modifica unas pocas acciones cerca del final de la trayectoria, conservando el cambio solo cuando mejora la puntuación en el código oficial de la Arena. El resultado es una media de 169.009807 cm en los cinco seeds de rating, con incrementos marginales sobre los mejores bouts publicados previamente.

Su relevancia radica en el ecosistema Microduck, un marco comunitario para entrenar y comparar policies robóticas ligeras exportadas a ONNX. Este modelo ilustra una estrategia de mejora por búsqueda sobre políticas ya existentes en lugar de entrenamiento desde cero, lo que reduce drásticamente el coste computacional. El repositorio apenas ocupa 0,0 GB y se distribuye en formato ONNX con la librería `microduck`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (policy de control continuo por pasos, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (el repositorio no declara licencia propia; incluye texto Apache-2.0 de alexhegit y avisa de que las demás fuentes no declaran licencia) |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repositorio | 0,0 GB |
| Relacion con modelos base | merge (veinte policies fuente) |
| SHA-256 de la policy | `7812414f0708f1c2d2c266f2322c302b15cc352e60fe101b0f826a03af3fb642` |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red (capas, dimensiones, tipo de red). Por el contexto del ecosistema Microduck y el uso de ONNX Runtime en MuJoCo, se trata de una policy de control que mapea observaciones del entorno a acciones continuas por paso. El autor indica explícitamente que las primeras 26 acciones de cada bout no se modifican y que su búsqueda solo altera unas pocas acciones cerca del final de la trayectoria.

El entrenamiento combina dos mecanismos. Por un lado, el modelo base para todos los bouts de copa es `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez deriva de `songkran-duck-tug14` de DenRakEiw, más un ajuste menor del autor. Por otro lado, cada bout de rating parte del mejor bout publicado para ese seed y el autor aplica una búsqueda local que propone cambios en valores de acción, los reproduce con el código oficial de la Arena y los conserva solo si la puntuación mejora. No hay información sobre número de tokens, dataset o técnicas como RLHF/DPO, al no ser un modelo de lenguaje.

## Capacidades

- Generación de secuencias de acciones de control para el agente simulado en el entorno Tug of War de la Microduck Arena.
- Ejecución de cinco bouts de rating (seeds 1 a 5) con puntuaciones de 168,55801 a 169,46935 cm.
- Ejecución de bouts de copa mediante la policy base `microduck-tug-cup8-a66-g66-centre`.
- Reproducibilidad verificada en dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Integración con el runner 5 de la Arena y con el espacio de Hugging Face `microduck-arena`.
- No dispone de capacidades de generación de texto, razonamiento verbal, código, matemáticas, visión, audio, tool calling, agentes, multilingüismo ni modo de razonamiento.

## Casos de uso

- Participación en la Microduck Arena (Tug of War): el modelo actúa como policy de un participante en el benchmark comunitario, ejecutándose en el runner oficial con MuJoCo y ONNX Runtime.
- Evaluación comparativa de políticas: investigadores pueden medir la puntuación media de 169,009807 cm frente a otras policies publicadas en el mismo entorno.
- Estudios de búsqueda local sobre políticas: el modelo documenta una metodología reproducible de optimización de acciones finales con verificaciones por replay, útil como referencia para experimentos similares.
- Reproducción de resultados: el SHA-256 y el recibo `x86-replay-receipt.json` permiten validar de forma determinista las puntuaciones en una máquina x86_64.
- Punto de partida para nuevos merges: otros autores pueden usar esta policy como base, tal como el propio jrubiosainz hizo con veinte fuentes anteriores.
- Validación de cadenas de herramientas (numpy, MuJoCo, ONNX Runtime): el modelo sirve como caso de prueba para verificar que un entorno de simulación produce trazas idénticas en dos procesos separados.

## Benchmarks y rendimiento

| Bouts de rating | Resultado (cm) | Origen |
|---|---|---|
| Seed 1 | 169,07094 | `alinalabaz/microduck-tug-rating-v57`; sin cambios |
| Seed 2 | 169,12693 | `DenRakEiw/microduck-git-pull-force-v17zj-169009` (169,12692 cm) + 0,000012 cm |
| Seed 3 | 168,82381 | `alinalabaz/microduck-tug-rating-v23` (168,82331 cm) sobre `DenRakEiw/microduck-git-pull-force-v16-169004` + 0,000495 cm |
| Seed 4 | 169,46935 | `DenRakEiw/microduck-git-pull-force-v17zm-169009`; misma puntuación, 10 valores de acción ajustados |
| Seed 5 | 168,55801 | `alinalabaz/microduck-tug-rating-v49`; + 0,000006 cm |
| Media | 169,009807 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo se exporta a ONNX, lo que sugiere un peso muy reducido apto para CPU.
- GPU recomendadas: no especificadas; al ejecutarse con ONNX Runtime sobre MuJoCo, se puede usar tanto en CPU x86_64 (verificado en dos procesos Linux) como en GPU con el backend correspondiente de ONNX Runtime.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño nulo del repositorio indica que cabe holgadamente en cualquier GPU de consumo si se usa el backend GPU de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a policies robóticas).
- Latencia y throughput: no disponibles.
- Entorno verificado: runner 5 de la Microduck Arena, dos procesos independientes con traza y resultados idénticos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media rating) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r192-7812414f` | no disponible | no aplica | 169,009807 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v57` | no disponible | no aplica | 169,07094 cm (seed 1) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | no disponible | no aplica | 169,46935 cm (seed 4) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | no disponible | no aplica | 168,55801 cm (seed 5) | no disponible | Hugging Face |

No se dispone de comparativas frente a policies de otras familias fuera del ecosistema Microduck ni de métricas estandarizadas para estos modelos.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Rendimiento marginal: los incrementos sobre las policies fuente son del orden de 0,000006 a 0,000495 cm, por lo que la mejora práctica frente a sus bases es mínima.
- Licencias: el repositorio no declara licencia propia; alexhegit aporta texto Apache-2.0, pero el resto de fuentes (alinalabaz, DenRakEiw, rumezhak, GinDuck y jrubiosainz) no declaran licencia y el autor indica que no pidió permiso previo a los autores originales. Riesgo legal no resuelto para uso comercial.
- Dependencias frágiles: la reproducibilidad está ligada a versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, Linux x86_64, runner 5); cambios de versión podrían alterar las puntuaciones.
- Alcance muy restringido: solo implementa el entorno Tug of War de la Microduck Arena en cinco seeds de rating y los bouts de copa; no tiene capacidades generales.
- Ausencia de documentación técnica: sin detalles de arquitectura, parámetros ni cuantización, lo que dificulta el análisis interno o la reutilización fuera del entorno de la Arena.
- Sesgos y alucinación: no aplica en el sentido de modelos de lenguaje; no obstante, cualquier desplazamiento fuera del entorno evaluado (por ejemplo, en un runner distinto) debe validarse por replay antes de darlo por válido.
- Fuentes heterogéneas: al ser un merge de veinte políticas sin licencia clara, la trazabilidad de autoría en producción requiere revisión manual del archivo `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r192-7812414f
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Policy base destacada: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente del seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v57
- Fuente del seed 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zj-169009
- Fuente del seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente del seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v49

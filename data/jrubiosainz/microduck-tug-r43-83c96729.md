# jrubiosainz/microduck-tug-r43-83c96729

## Resumen

`jrubiosainz/microduck-tug-r43-83c96729` es una política neuronal en formato ONNX publicada por el usuario de Hugging Face jrubiosainz como entrada para la competición **Tug of War** de la Microduck Arena, un entorno de simulación de robótica gestionado por Pollen Robotics. No es un modelo de lenguaje: es una policy de control entrenada para maximizar la distancia de arrastre en episodios simulados de forcejeo ("tug of war") del robot Microduck. El problema que resuelve es, por tanto, la generación de una secuencia de acciones motrices que maximice el score en un entorno físico simulado (MuJoCo), no la predicción de tokens.

El modelo se construye como un **merge** de 20 políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), combinado con una búsqueda local propia sobre los últimos pasos de cada bout de rating. Destaca por su enfoque de "remix con trabajo propio": para cada uno de los cinco seeds de rating parte del mejor bout publicado y ajusta un número pequeño de valores de acción (entre 15 y 146 según el seed) al final del episodio, manteniendo intactas las primeras 26 acciones. El resultado reportado es una media de **169.006959 cm** sobre los cinco seeds, con replay verificado en dos procesos Linux x86_64 independientes.

La relevancia actual es acotada: se trata de una entrada de arena de simulación, no de un controlador para un robot físico, y su interés principal es metodológico (búsqueda local en acciones terminales sobre políticas ya entrenadas) más que de aplicación productiva. El repositorio ocupa 0.0 GB y no declara licencia ni idiomas, y el propio autor desaconseja su uso fuera del entorno de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal en formato ONNX (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0.0 GB |
| Pipeline | robotics |
| Libreria | microduck |
| Relacion con modelos base | merge de 20 políticas |
| SHA-256 de la policy | `83c96729685d020408fc498d32ef0455c352db20723f496af0dd85c598d8bd22` |
| Entorno de evaluacion | Microduck Arena (Tug of War), runner 5: numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna de la red neuronal (capas, número de parámetros, tipo de policy network) más allá de que se distribuye como grafo ONNX ejecutable con ONNX Runtime 1.24.4. El modelo es un **merge** de 20 políticas publicadas en la Microduck Arena: `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, las series `alinalabaz/microduck-tug-rating-v7` a `v38`, las series `DenRakEiw/microduck-git-pull-force-*` y `microduck-songkran-duck-tug14`, `rumezhak/microduck-tug-cup7-tug14-search-own`, y las variantes ROCm de `alexhegit` y `jrubiosainz`.

El entrenamiento no es convencional: no hay datos de entrenamiento en el sentido de un corpus. La Model Card describe un **procedimiento de búsqueda local sobre episodios completos**. Para cada uno de los cinco seeds de rating, se parte del mejor bout publicado y se ajustan un número reducido de valores de acción cerca del final del episodio (15 acciones en el seed 1, 146 en el seed 2). Cada modificación se reproduce con el código oficial de la Arena y se conserva solo si mejora el score; las primeras 26 acciones de cada bout no se tocan. El resultado reportado es una media de 169.006959 cm sobre los cinco seeds, con mejora marginal sobre los puntos de partida (entre 0.000024 cm y 0.000489 cm según el seed). El resto de bouts de la competición (todos los de cup) los ejecuta la red de `microduck-tug-cup8-a66-g66-centre`.

La verificación se realizó en dos procesos Linux x86_64 independientes del runner 5 de la Arena, con idénticos resultados y trazas; el recibo está en `x86-replay-receipt.json`.

## Capacidades

- Generación de secuencias de acción motriz para el robot Microduck en el entorno de simulación Tug of War.
- Control de forcejeo ("tug of war") optimizado para maximizar la distancia de arrastre en centímetros.
- Ejecución sobre ONNX Runtime, lo que permite despliegue en CPU sin dependencias de framework de deep learning.
- Replay determinista: los cinco resultados de rating y la traza son reproducibles entre procesos independientes.
- Búsqueda local terminal sobre políticas existentes: metodología transferible a otras policies de la Arena.
- No soporta tool calling, ni agentes, ni capacities multilingües, ni visión, ni audio, ni generación de texto. No es un modelo de lenguaje.

## Casos de uso

- **Evaluación de políticas de control en simulación**: usar el modelo como línea base o contrincante en la Microduck Arena para medir el score en centimetros de arrastre sobre los cinco seeds de rating y comparar con nuevas políticas.
- **Investigación en búsqueda local sobre políticas**: el método de ajuste de las acciones terminales (posteriores a la 26ª) sirve como referencia reproducible para experimentar con optimización local sobre episodios ya evaluados, con validación mediante replay sobre el código oficial.
- **Reproducción de resultados de la Arena**: integrar el modelo en un pipeline de verificación que ejecute ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y compare la SHA-256 de la policy y las trazas con las publicadas.
- **Benchmarking de técnicas de merge de políticas**: comparar el merge de 20 políticas base frente a cada una de ellas por separado en el mismo entorno simulado, aislando la contribución de la búsqueda terminal.
- **Docencia en robótica simulada**: ejemplo de policy en ONNX ejecutable en CPU, útil para mostrar el ciclo completo de simulación, evaluación y replay en un entorno de bajo coste computacional.
- **Prototipado de arena de competición**: servir como caso de estudio de formato de participación (bouts por seed, tabla de fuentes, créditos y avisos de licencia) para otras competiciones de simulación.

## Benchmarks y rendimiento

Datos de la Model Card sobre los cinco bouts de rating de Tug of War:

| Rating bout | Resultado (cm) | Origen y mejora |
|---|---|---|
| Seed 1 | 169.05816 | desde `alinalabaz/tug-rating-v35` (169.05816 cm); mismo score, 15 valores de acción ajustados |
| Seed 2 | 169.12675 | desde `DenRakEiw/git-pull-force-v17b-169006` (169.12675 cm); mismo score, 146 valores de acción ajustados |
| Seed 3 | 168.82380 | desde `alinalabaz/tug-rating-v23` (168.82331 cm, sobre `DenRakEiw/git-pull-force-v16-169004`); mejora de 0.000489 cm |
| Seed 4 | 169.46830 | desde `DenRakEiw/git-pull-force-v17i-169006` (169.46826 cm); mejora de 0.000036 cm |
| Seed 5 | 168.55779 | desde `alinalabaz/tug-rating-v38` (168.55776 cm); mejora de 0.000024 cm |
| Media | 169.006959 | — |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el modelo se ejecuta en ONNX Runtime sobre CPU. El tamaño del repositorio es 0.0 GB, lo que sugiere pesos de muy pequeño tamaño, pero no se publican cifras concretas.
- **GPU recomendadas**: ninguna requerida; la ejecución de referencia se hizo en Linux x86_64 CPU con ONNX Runtime 1.24.4 y MuJoCo 3.10.0.
- **Consumer GPU**: no aplica; cabe en CPU, no hay requisito de GPU.
- **Opciones de despliegue**: ONNX Runtime (versión de referencia 1.24.4), entorno MuJoCo (3.10.0) y el código de la Microduck Arena. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- **Latencia y throughput**: no disponibles. El replay se realizó en dos procesos independientes del runner 5 con resultados idénticos, pero sin publicar tiempos.

## Comparativa con modelos similares

Comparativa con las políticas base citadas en la Model Card (todas de la Microduck Arena, mismo tipo de tarea):

| Política | Parametros | Contexto | Score seed 1 (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r43-83c96729` | no disponible | no aplica | 169.05816 | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v35` | no disponible | no aplica | 169.05816 | no declarada | HF |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | no disponible | no aplica | 169.12675 (seed 2) | no declarada | HF |
| `alinalabaz/microduck-tug-rating-v38` | no disponible | no aplica | 168.55776 (seed 5) | no declarada | HF |
| `alexhegit/microduck-tug-rocm` | no disponible | no aplica | no disponible | Apache-2.0 | HF |

Las diferencias de score entre este modelo y sus fuentes son marginales (del orden de 10⁻⁴–10⁻⁵ cm), por lo que su aportación sobre las políticas base es mínima. `alexhegit/microduck-tug-rocm` es la única de las fuentes con licencia declarada (Apache-2.0).

## Limitaciones y advertencias

- **Solo simulación**: la Model Card indica explícitamente "Simulation only" y "Not a controller for a real robot". No debe usarse en un robot físico.
- **Licencia no disponible y riesgo legal**: los modelos base distintos de `alexhegit` no declaran licencia; la Model Card advierte de que no se relicencia trabajo ajeno y de que no se pidió permiso a los autores. Si algún autor presenta una objeción, el repositorio se expone a una reclamación.
- **Mejora marginal**: frente a las políticas base, las ganancias son del orden de 0.000024–0.000489 cm, lo que puede no compensar la complejidad del merge.
- **No es un modelo de lenguaje**: no tiene capacidades de generación de texto, razonamiento, código, tool calling ni multilingüismo; cualquier extrapolación de ese tipo es incorrecta.
- **Sesgos**: no hay información sobre sesgos; al ser una política de control, la noción de sesgo se traduce en posibles sobreajustes a los seeds concretos de rating y en la no generalización a otros episodios.
- **Dependencia del entorno**: los resultados solo son reproducibles con MuJoCo 3.10.0, ONNX Runtime 1.24.4 y numpy 2.4.1 en Linux x86_64; otros entornos pueden dar resultados distintos.
- **Contexto de uso acotado**: es una entrada de competición de la Microduck Arena, no un componente reutilizable en pipelines de robótica industrial sin validación adicional.
- **Ausencia de benchmarks estándar**: no hay métricas fuera de los cinco bouts de rating, por lo que la evaluación externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r43-83c96729
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal (cup): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v35
- Fuente seed 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Fuente seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Fuente seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v38
- Autor citado con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm

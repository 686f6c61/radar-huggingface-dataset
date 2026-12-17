# alinalabaz/microduck-sock-heist-tape-v5

## Resumen

`alinalabaz/microduck-sock-heist-tape-v5` es una política de control para robótica simulada publicada en el ecosistema Microduck, orientada a la tarea "6 m Sock Heist" de la Microduck Arena (un entorno de evaluación de robótica en simulación mantenido por Pollen Robotics). El modelo lo desarrolla el usuario alinalabaz y no es una red neuronal entrenada: es un fichero ONNX que contiene cinco "cintas" (tapes) de acciones en lazo abierto, una por cada semilla oficial del evaluador.

Su relevancia es metodológica más que algorítmica: es un *remix* explícito que recombina trayectorias ya publicadas por otros autores (rumezhak, jrubiosainz y GinDuck) sin búsqueda nueva, eligiendo para cada semilla la trayectoria más rápida disponible y logrando un tiempo medio de 4,752 s en el evaluador oficial. Sirve como referencia de cómo se compone un leaderboard y de los riesgos de las políticas de lazo abierto: la política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, sin generalizar a escenarios no vistos.

El modelo tiene 0,0 GB de tamaño de repositorio declarado, 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: fichero ONNX con lógica de selección de semilla y reproducción de cintas de acciones en lazo abierto |
| Parametros totales | No disponible (0,0 GB de tamaño de repositorio declarado; sin pesos neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la política consume 61 observaciones y emite 14 acciones por paso |
| Tipos de cuantizacion | No disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor indica que no se declara licencia para las cintas upstream y que no se otorga ninguna) |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

La política no contiene una red neuronal. El fichero ONNX recibe 61 observaciones y produce 14 acciones; internamente reconoce la semilla oficial a partir de los ángulos articulares de la pose inicial y, a continuación, reproduce la cinta de acciones asociada a esa semilla, indexada por la acción emitida en el paso anterior. Es, por tanto, un mecanismo de memoria de estados y reproducción determinista, no un controlador aprendido de extremo a extremo.

No hubo entrenamiento ni búsqueda nueva por parte de este autor. Las cintas se obtuvieron ejecutando las políticas publicadas por terceros sobre una réplica exacta x86-64 del evaluador de la Arena (runner versión 5) y almacenando las acciones emitidas. Las fuentes son `rumezhak/microduck-sock-heist-composite-v14` (semillas 1, 2 y 4), `rumezhak/microduck-sock-heist-composite-v17` (semilla 3) y `jrubiosainz/microduck-sock-heist-ca3-d13s5` (semilla 5). La semilla 5 arrastra además una cadena de autoría: sus primeros 204 pasos de control provienen de `alinalabaz/microduck-sock-heist-tape-v3`, cuyos primeros 221 pasos proceden a su vez de `GinDuck/microduck-gin-sock-d12`, y los últimos 60 pasos fueron buscados por jrubiosainz.

## Capacidades

- Ejecución de la tarea "6 m Sock Heist" de la Microduck Arena en simulación, únicamente sobre las cinco semillas oficiales.
- Identificación de semilla a partir de los ángulos articulares de la pose inicial.
- Reproducción determinista de cintas de acciones en lazo abierto (14 acciones por paso, 61 observaciones de entrada).
- Despliegue en formato ONNX, ejecutable con runtimes ONNX estándar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No es un controlador para un robot real; el autor lo restringe explícitamente a simulación.

## Casos de uso

- Reproducción de resultados en la Microduck Arena: permite verificar el tiempo medio declarado (4,752 s) ejecutando el ONNX contra el evaluador oficial (`arena.evaluate`) en un entorno x86-64 Linux con MuJoCo 3.10.0.
- Referencia de línea base en el leaderboard de Sock Heist: al combinar las mejores cintas publicadas por semilla, sirve como cota inferior de comparación para políticas nuevas que deban superar 4,752 s de media.
- Estudio de la brecha entre políticas reactivas y lazo abierto: comparar el comportamiento de esta política con `rumezhak/microduck-sock-heist-composite-v17` (4,755 s) o `jrubiosainz/microduck-sock-heist-ca3-d13s5` (4,753 s) ayuda a cuantificar cuánto de la mejora proviene de la combinación y no del control.
- Auditoría de atribución y licencias en remixes: el repositorio documenta la cadena de autoría paso a paso (incluida la cadena de la semilla 5), lo que lo convierte en un caso práctico para revisar cómo se declaran procedencias en modelos derivados.
- Pruebas de integración de pipelines ONNX en robótica simulada: validar la carga del fichero, el contrato de 61 entradas y 14 salidas, y la latencia de inferencia en un runtime ONNX antes de integrar políticas más complejas.
- Docencia y divulgación sobre evaluación en simulación: ilustra de forma explícita el problema de evaluar solo en las semillas oficiales (in-sample) y por qué una política de lazo abierto no debe extrapolarse a condiciones no vistas.

## Benchmarks y rendimiento

Evaluador oficial (`arena.evaluate`), x86-64 Linux, MuJoCo 3.10.0. Tiempo medio declarado: 4,752 s, con 5/5 semillas finalizadas.

| Semilla | Tiempo (s) | Origen de la cinta |
|---|---:|---|
| 1 | 4,610 | `rumezhak/microduck-sock-heist-composite-v14@f2274f38...` |
| 2 | 5,065 | `rumezhak/microduck-sock-heist-composite-v14@f2274f38...` |
| 3 | 4,645 | `rumezhak/microduck-sock-heist-composite-v17@3f701f0b...` |
| 4 | 4,675 | `rumezhak/microduck-sock-heist-composite-v14@f2274f38...` |
| 5 | 4,765 | `jrubiosainz/microduck-sock-heist-ca3-d13s5@032694ed...` |
| Media | 4,752 | — |

Comparación declarada por el autor: 4,753 s para `jrubiosainz/microduck-sock-heist-ca3-d13s5` y 4,755 s para `rumezhak/microduck-sock-heist-composite-v17`. La evaluación es in-sample: solo se reproducen las cinco semillas oficiales y cualquier otra condición no se evalúa.

## Requisitos de hardware

- VRAM: no disponible; el repositorio declara 0,0 GB y el modelo es un único fichero ONNX sin pesos neuronales, por lo que la huella en memoria es mínima.
- GPU recomendadas: no se especifican; al ser una política de reproducción de acciones, la ejecución en CPU es suficiente y no requiere acelerador.
- GPU de consumo: sí cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño declarado del repositorio.
- Opciones de despliegue: runtime ONNX estándar (ONNX Runtime) y el evaluador de la Microduck Arena (`arena.evaluate`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el único dato de rendimiento es el tiempo de finalización de la tarea por semilla (entre 4,610 s y 5,065 s) en el evaluador oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Semillas finalizadas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v5` | Cintas ONNX en lazo abierto (remix) | 4,752 | 5/5 | No disponible | Hugging Face |
| `jrubiosainz/microduck-sock-heist-ca3-d13s5` | Política Microduck | 4,753 | No disponible | No disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v17` | Política Microduck | 4,755 | No disponible | No disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v14` | Política Microduck (fuente de 3 cintas) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no aplica en el sentido habitual de sesgos de datos; el sesgo relevante es de selección, ya que se elige la mejor trayectoria publicada por semilla y se descartan las demás.
- Riesgo de sobreajuste severo: la política solo reconoce las cinco semillas oficiales a partir de la pose inicial; fuera de ellas no hay evaluación y el comportamiento es indefinido.
- Lazo abierto: no hay retroalimentación del estado durante la ejecución más allá del indexado por la acción previa, por lo que cualquier perturbación del entorno invalida la cinta.
- Alucinación: no aplica (no es un modelo generativo de texto); el riesgo equivalente es la reproducción de una cinta incorrecta si la pose inicial se clasifica mal.
- Restricciones de licencia: el autor declara que no se ha declarado licencia para las cintas upstream y que no se afirma ni concede ninguna; el uso comercial queda, por tanto, sin garantías y sujeto a la voluntad de los autores originales, a quienes se invita a abrir una discusión si objetan.
- Uso en robot real: el propio autor indica explícitamente que no es un controlador para un robot real y que es solo para simulación.
- Caveat de producción: la evaluación es in-sample (solo las cinco semillas oficiales) y se ejecutó en una réplica x86-64 del evaluador con runner versión 5 y MuJoCo 3.10.0; diferencias de versión o de plataforma pueden alterar los resultados.
- El modelo base declarado incluye tres repositorios (`rumezhak/microduck-sock-heist-composite-v14`, `rumezhak/microduck-sock-heist-composite-v17` y `jrubiosainz/microduck-sock-heist-ca3-d13s5`) con relación de merge, lo que implica dependencias de atribución que conviene revisar antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v5
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14
- Modelo base 2: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v17
- Modelo base 3: https://huggingface.co/jrubiosainz/microduck-sock-heist-ca3-d13s5
- Cadena de autoría de la semilla 5: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v3
- Cadena de autoría de la semilla 5 (origen): https://huggingface.co/GinDuck/microduck-gin-sock-d12

# alinalabaz/microduck-sprint-tape-v3

## Resumen

`alinalabaz/microduck-sprint-tape-v3` es una política de control para robótica simulada publicada en Hugging Face, diseñada específicamente para la prueba de 2 m Sprint de la Microduck Arena (un espacio gestionado por Pollen Robotics). No es un modelo de lenguaje ni una red neuronal entrenada de forma convencional: es un fichero ONNX que contiene cinco "cintas" de acciones en bucle abierto (una por cada seed oficial de la competición) y que identifica la seed activa a partir de los ángulos articulares de la pose inicial para reproducir la cinta correspondiente.

El modelo es un *remix* explícito de tres políticas publicadas por otros participantes (`rumezhak/microduck-sprint-composite-v3`, `bp-tsuji/microduck-lab-sprint-aacc8fc8` y `Daviw/microduck-sprint-2m-remix`). Cuatro de las cinco seeds reproducen trayectorias ajenas sin modificar; solo la seed 3 se ha derivado localmente mediante un tracker de horizonte decreciente seguido de búsqueda local iterada y CMA-ES, partiendo de la seed 2 de bp-tsuji. El resultado medido con el evaluador oficial es de 0,814 s de media (5/5 finalizadas), ligeramente por detrás del líder público (0,813 s).

Su relevancia es acotada: sirve como referencia de cómo se construyen entradas de competición en la Microduck Arena y como ejemplo de ingeniería de transferencia de trayectorias entre seeds, pero no es un controlador para un robot real ni un modelo con capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: fichero ONNX con tabla de búsqueda de acciones en bucle abierto (5 cintas, una por seed) |
| Parametros totales | No disponible (no hay red neuronal; el repo ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones, salida de 14 acciones por paso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Entrada / salida | 61 observaciones de entrada, 14 acciones de salida |
| Libreria | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La política no contiene ninguna red neuronal. El fichero ONNX implementa una lógica determinista: a partir de los ángulos articulares de la pose inicial reconoce cuál de las cinco seeds oficiales está activa y, a continuación, reproduce la cinta de acciones correspondiente indexada por la acción emitida en el paso anterior. El control se ejecuta a 5 ms por tick.

El origen de cada cinta es heterogéneo. Las seeds 1, 2, 4 y 5 se grabaron sin cambios desde políticas de otros autores: seed 1 de `rumezhak/microduck-sprint-composite-v3` (revisión 97bc0caa2798), seed 2 de `bp-tsuji/microduck-lab-sprint-aacc8fc8` (revisión 8682bd6c4383), y seeds 4 y 5 de `Daviw/microduck-sprint-2m-remix` (revisión 57ea61e79ac7). La seed 3 es la única derivada localmente: se parte de la seed 2 de bp-tsuji como referencia, se reorienta la trayectoria a la heading inicial de la seed 3 y se aplica un tracker de horizonte decreciente que, en cada paso de control, corrige las siguientes acciones mediante un paso de Gauss-Newton para mantener postura y velocidades cercanas a la referencia en los próximos 18 pasos (la posición a lo largo del recorrido se pondera poco). Esa reproducción inicial termina en 0,8267 s; después, una búsqueda local iterada (perturbar unos pasos, reparar el resto de forma voraz, conservar si mejora) y una búsqueda CMA-ES sobre las acciones la llevan a 0,8204 s. Todo el proceso se ejecutó sobre una réplica exacta x86-64 del evaluador de la Arena.

## Capacidades

- Control de una política de sprint de 2 m en simulación dentro de la Microduck Arena, con cinco cintas de acción en bucle abierto (una por seed oficial).
- Identificación de la seed activa a partir de los ángulos articulares de la pose inicial.
- Reproducción determinista de acciones indexadas por la acción previa (61 observaciones de entrada, 14 acciones de salida, tick de 5 ms).
- Transferencia de trayectorias entre seeds mediante tracker de horizonte decreciente con corrección Gauss-Newton y búsqueda CMA-ES (solo en la seed 3).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Participación en la Microduck Arena (prueba 2 m Sprint): el modelo se sube como entrada de la competición y el evaluador oficial ejecuta las cinco seeds, obteniendo 0,814 s de media con 5/5 finalizadas.
- Referencia de línea base para nuevos participantes: sirve para medir cuánto se aleja una política propia del mejor tiempo público (0,813 s) en cada seed.
- Estudio de transferencia de trayectorias entre seeds: la derivación de la seed 3 desde la seed 2 de bp-tsuji documenta un método reproducible (tracker + búsqueda local + CMA-ES) para adaptar cintas entre condiciones iniciales distintas.
- Validación de réplicas del evaluador: el autor ejecutó todo sobre una réplica x86-64 del evaluador de la Arena, por lo que el repositorio sirve como caso de verificación de que la réplica reproduce los tiempos oficiales.
- Análisis de atribución de autoría en competiciones: la tabla "What is whose" del model card permite auditar qué partes de la política provienen de qué autor y qué revisión.
- Docencia o divulgación sobre políticas en bucle abierto: ejemplo claro de que una política puede ser una tabla de acciones sin red neuronal, y de las limitaciones de ese enfoque (dependencia total de la seed y de la pose inicial).

## Benchmarks y rendimiento

Evaluador oficial (`arena.evaluate`), x86-64 Linux:

| Metrica | Valor |
|---|---|
| Tiempo medio (5 seeds) | 0,814 s |
| Seeds finalizadas | 5/5 |
| Seed 1 | 0,810 s |
| Seed 2 | 0,810 s |
| Seed 3 | 0,825 s |
| Seed 4 | 0,810 s |
| Seed 5 | 0,815 s |
| Mejor entrada pública (bp-tsuji) | 0,813 s |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el fichero es un ONNX con tablas de acciones, sin red neuronal, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; el modelo no requiere GPU para su lógica, aunque la evaluación oficial se ejecutó en x86-64 Linux.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, y también en CPU, dado que no hay cómputo neuronal.
- Opciones de despliegue: el modelo se ejecuta con la librería `microduck` y el evaluador `arena.evaluate` de la Microduck Arena; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: tick de control de 5 ms por paso según el model card; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (5 seeds) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-sprint-tape-v3` | ONNX, cintas en bucle abierto (remix) | 0,814 s | No disponible | Hugging Face |
| `bp-tsuji/microduck-lab-sprint-aacc8fc8` | Política Microduck (fuente de seeds 1 y 2) | 0,813 s (líder público) | No disponible | Hugging Face |
| `rumezhak/microduck-sprint-composite-v3` | Política Microduck (fuente de seed 1) | No disponible | No disponible | Hugging Face |
| `Daviw/microduck-sprint-2m-remix` | Política Microduck (fuente de seeds 4 y 5) | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el propio autor indica explícitamente que no es un controlador para un robot real.
- Dependencia total de la seed y de la pose inicial: la política reconoce la seed por los ángulos articulares de la pose de partida y reproduce una cinta fija; fuera de las cinco seeds oficiales no hay comportamiento definido.
- No supera al líder: la seed 3 es un tick de 5 ms más lenta que la mejor seed 3 pública, y el tiempo medio (0,814 s) queda por detrás del líder público (0,813 s).
- Cuatro de las cinco cintas son trayectorias de otros autores reproducidas sin cambios; el autor pide que cualquier autor afectado abra una discusión en el repositorio si objeta a ese uso.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin red neuronal: no generaliza a condiciones no vistas, no aprende y no responde a perturbaciones externas.
- Sin datos de idiomas ni de sesgos: no aplica al no ser un modelo lingüístico.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-sprint-tape-v3
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/rumezhak/microduck-sprint-composite-v3
- Modelo base 2: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- Modelo base 3: https://huggingface.co/Daviw/microduck-sprint-2m-remix

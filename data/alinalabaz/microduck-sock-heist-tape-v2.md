# alinalabaz/microduck-sock-heist-tape-v2

## Resumen

sock-heist-tape-v2 es una política de control para robótica simulada publicada por el usuario alinalabaz en Hugging Face, concebida como entrada para la competición Microduck Arena, en la prueba de 6 metros denominada Sock Heist. No se trata de un modelo de lenguaje ni de una red neuronal entrenada: es un único archivo ONNX que implementa una política de lazo abierto basada en la reproducción de trayectorias pregrabadas (tapes) de otros participantes. Recibe 61 observaciones y emite 14 acciones.

El modelo es explícitamente un remix. Recombina por semilla las trayectorias publicadas por otros dos modelos: rumezhak/microduck-sock-heist-composite-v14 (semillas 1 a 4) y GinDuck/microduck-gin-sock-c19 (semilla 5). Sobre tres de esas semillas se aplicó una búsqueda estocástica local sobre una réplica exacta del evaluador de la Arena, con mejoras inferiores al milisegundo.

Es relevante únicamente como artefacto de competición y como ejemplo de ingeniería de políticas deterministas en entornos simulados: demuestra que una tabla de acciones indexada por pose inicial y acción previa puede igualar a políticas entrenadas. El autor advierte que no es un controlador para un robot real y que no supera a la mejor entrada pública.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de lazo abierto basada en tablas de acciones (tapes); sin red neuronal |
| Parametros totales | no disponible (el autor indica que no contiene red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (61 observaciones de entrada, 14 acciones de salida) |
| Tipos de cuantizacion | no disponible (formato ONNX, sin cuantización documentada) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política no contiene una red neuronal. Su funcionamiento se describe en la model card: identifica la semilla oficial a partir de los ángulos articulares de la pose inicial y, a continuación, reproduce la cinta de acciones correspondiente a esa semilla, indexando por la acción emitida en el paso anterior. El archivo ONNX encapsula cinco cintas de acción en lazo abierto, una por cada semilla oficial.

No hubo entrenamiento en el sentido habitual. Las cintas se grabaron a partir de las políticas de rumezhak/microduck-sock-heist-composite-v14 y GinDuck/microduck-gin-sock-c19. En las semillas 1, 3 y 4 se aplicó una búsqueda estocástica local sobre una réplica exacta del evaluador de la Arena (runner versión 5, x86-64). Según el autor, esa búsqueda desplazó el tiempo de cruce muy por debajo de un milisegundo y no alteró el tick de 5 ms con el que la Arena mide, por lo que el mérito de esas semillas permanece en las fuentes originales.

## Capacidades

- Control de política en simulación para la tarea Sock Heist de Microduck Arena (recorrido de 6 metros).
- Reconocimiento de semilla a partir de la pose inicial (ángulos articulares).
- Reproducción determinista de trayectorias en lazo abierto, una por semilla oficial (5 semillas).
- Entrada de 61 observaciones y salida de 14 acciones por paso.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no es un modelo de lenguaje).
- Sin modo thinking, visión ni audio.
- Ejecución en formato ONNX, apta para inferencia ligera.

## Casos de uso

- Participación en Microduck Arena (prueba Sock Heist): sirve como entrada lista para evaluar con `arena.evaluate`, con un tiempo medio medido de 4,758 s y 5/5 terminadas.
- Referencia de línea base en competiciones de robótica simulada: permite comparar políticas entrenadas frente a una reproducción determinista de trayectorias ajenas.
- Estudio de ingeniería de remixes: ilustra cómo recombinar políticas publicadas por semilla y documentar la autoría de cada cinta.
- Docencia sobre políticas en lazo abierto: ejemplo mínimo de política sin red neuronal que resuelve una tarea de control en MuJoCo.
- Pruebas de reproducibilidad de evaluadores: al depender del runner versión 5 y de MuJoCo 3.10.0, sirve para validar réplicas del entorno de evaluación.
- Análisis de sensibilidad al tick de simulación: útil para estudiar cómo mejoras sub-milisegundo no alteran la medición a 5 ms.

## Benchmarks y rendimiento

| Métrica | sock-heist-tape-v2 | rumezhak/microduck-sock-heist-composite-v14 |
|---|---:|---:|
| Tiempo medio (s), evaluador oficial | 4,758 | 4,757 |
| Semillas completadas | 5/5 | no disponible |

Medición con `arena.evaluate`, x86-64 Linux, MuJoCo 3.10.0. Tiempos por semilla reportados por el autor: 4,610 s (semilla 1), 5,065 s (semilla 2), 4,650 s (semilla 3), 4,675 s (semilla 4) y 4,790 s (semilla 5). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: mínima; el artefacto es un único archivo ONNX con tablas de acciones, sin pesos de red neuronal.
- GPU recomendadas: no requiere GPU; la inferencia puede ejecutarse en CPU x86-64.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime; el evaluador de referencia es `arena.evaluate` (runner versión 5) sobre MuJoCo 3.10.0 en Linux x86-64.
- Latencia y throughput: no disponibles; la Arena mide con tick de 5 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Semillas | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| alinalabaz/microduck-sock-heist-tape-v2 | Remix de tapes, ONNX | 5/5 | 4,758 | no disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v14 | Política base (fuente de semillas 1-4) | no disponible | 4,757 | no disponible | Hugging Face |
| GinDuck/microduck-gin-sock-c19 | Política base (fuente de semilla 5) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- No supera a la mejor entrada pública; el propio autor lo señala.
- Política en lazo abierto: no reacciona a perturbaciones ni a desviaciones del estado; reproduce cintas fijas.
- Dependencia de la pose inicial para identificar la semilla; fuera de las cinco semillas oficiales el comportamiento no está definido en la información disponible.
- El reconocimiento de semilla y la reproducción están ligados al evaluador de la Arena (runner versión 5) y a MuJoCo 3.10.0; cambios de versión pueden invalidar los resultados.
- Crédito de autoría compartido: la mayor parte de las trayectorias proviene de otros modelos; las mejoras locales son inferiores al milisegundo.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Riesgo de sobreajuste a las semillas oficiales; sin capacidad de generalización documentada.
- Sin datos de sesgos, alucinación o multilingüismo por no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v2
- Modelo base 1: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14
- Modelo base 2: https://huggingface.co/GinDuck/microduck-gin-sock-c19
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena

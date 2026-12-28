# alinalabaz/microduck-tug-rating-v149

## Resumen

`alinalabaz/microduck-tug-rating-v149` es una política neuronal en formato ONNX para el juego de simulación Tug of War de la Microduck Arena, un espacio de Hugging Face mantenido por Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: es un agente entrenado para ganar combates de fuerza ("tug") dentro de un simulador, y el autor lo publica como entrada de ranking para la arena. La ficha se actualiza diariamente con nuevas rondas de rating.

El modelo es un remix de 2026-12-28: las luchas de rating semilla 3 parten ahora de `jrubiosainz/microduck-tug-r959 search remix`, y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v148` del mismo autor. El rating declarado es de 169.719658 cm, frente a los 169.716934 cm de la versión v148 y los 169.719656 cm del líder en el momento de la construcción.

La relevancia es acotada: sirve para seguir la evolución de una competición distribuida de políticas de control, donde varios autores (`jrubiosainz`, `DenRakEiw`, `rumezhak`, `alinalabaz`) encadenan búsquedas locales sobre las cintas publicadas por los demás. El repositorio tiene un tamaño de 0,0 GB y cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en ONNX, librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Autor | alinalabaz |
| Repositorio base | merge de la familia `microduck-tug-*` (ver enlaces) |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (número de capas, dimensiones, función de activación ni entrada/salida). Lo que sí se detalla es el proceso de obtención: en un combate de "cup" la política es una red afinada mediante aprendizaje por refuerzo contra el campo de participantes del cup en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por `rumezhak`. La política resultante es la misma que la de `tug-rating-v7` a `tug-rating-v19` en su primer tramo.

Para las rondas de rating, el autor aplica búsqueda local sobre las cintas ya publicadas por otros autores (`jrubiosainz`, `DenRakEiw`), con ganancias de entre 0,00000 y 0,0004 cm por lote de cinco luchas. La red subyacente de v149 es exactamente la de v148; solo cambia el punto de partida de las luchas de rating (seed 3) y, por tanto, la clasificación declarada. El campo `base_model` cuenta con 99 entradas de linaje con relación `merge`, que documentan la cadena de versiones anteriores.

## Capacidades

- Política de control para el juego Tug of War de la Microduck Arena (simulación).
- Predicción de acciones dentro de un simulador físico gestionado por la librería `microduck`.
- Exportación a ONNX para inferencia ligera.
- Participación como entrada de ranking (rating) en la arena.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No debe utilizarse como controlador de un robot físico: el autor lo advierte explícitamente ("Simulation only. Not a controller for a real robot").

## Casos de uso

- Clasificación y seguimiento de políticas en la Microduck Arena: publicar y actualizar diariamente un rating (en cm) permite comparar el desempeño de los agentes de distintos autores y detectar qué cadena de búsqueda local mejora más.
- Investigación sobre búsqueda local iterativa: reproducible la cadena de remezclas (partir de las cintas de otro autor, aplicar búsqueda local y volver a publicar) para estudiar el efecto de la colaboración secuencial en el rendimiento de agentes de control.
- Benchmarking de refuerzo contra un campo competitivo: el procedimiento de siete ejecuciones consecutivas contra el campo del cup es un protocolo concreto para evaluar métodos de RL en entornos físicos simulados.
- Experimentación con exportación ONNX: el formato permite integrar la política en pipelines de inferencia ligeros sin el entorno de entrenamiento original.
- Estudio de linaje de modelos: las 99 entradas de `base_model` y la cadena de versiones `tug-r296` a `tug-r959` sirven como caso de estudio de procedencia de modelos en el Hub.
- Educación en robótica simulada: usar el espacio `microduck-arena` de Pollen Robotics como banco de pruebas para enseñar control y RL sin hardware.
- Reproducción de experimentos de "search remix": replicar el atajo de partir de `jrubiosainz/microduck-tug-r959 search remix` como semilla y medir la ganancia del propio método de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el rating de la arena, que se compara con versiones previas y con el líder en el momento de la construcción:

| Entrada | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v149` | 169,719658 |
| `alinalabaz/microduck-tug-rating-v148` | 169,716934 |
| `jrubiosainz/microduck-tug-r959 search remix` (líder al construir) | 169,719656 |

Las diferencias son del orden de milésimas de centímetro y deben interpretarse con cautela dado el proceso de búsqueda y el cambio de semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se publica el tamaño ni el número de parámetros).
- GPU recomendadas: no disponible; por el tamaño aparente y el formato ONNX, debería ejecutarse en CPU y en cualquier GPU consumer, incluidas RTX 4090, pero no está confirmado.
- Cabe en GPU consumer: probablemente sí, dada la ausencia de datos que indiquen lo contrario; no confirmado.
- Opciones de despliegue: ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v149` | ONNX | 169,719658 | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v148` | ONNX | 169,716934 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r959 search remix` | no disponible | 169,719656 | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | no disponible | Hugging Face (base de la red del cup) |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | no disponible | no disponible | Hugging Face (base de la anterior) |

Todos los modelos comparables pertenecen a la misma familia `microduck-tug-*` en el Hub; no se dispone de alternativas externas a esta competición.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje); el riesgo real es el sobreajuste a las cintas de rating concretas y la fragilidad de las diferencias de rating de milésimas de centímetro.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni idiomas.
- Restricciones de licencia: la licencia no está publicada en la información disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- El autor advierte explícitamente de que el modelo es solo para simulación y no es un controlador para un robot real.
- La red subyacente de v149 es idéntica a la de v148: la actualización es de rating, no de política, lo que significa que no se debe esperar una mejora funcional en combate de cup.
- El campo `base_model` está limitado a 100 entradas por el Hub; el linaje completo requiere consultar las fichas anteriores del autor.
- El modelo depende de la librería `microduck` y del entorno de la Microduck Arena; no hay garantía de uso fuera de ese ecosistema.

## Enlaces

- Modelo: https://huggingface.co/alinalabaz/microduck-tug-rating-v149
- Espacio de la arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de la red de cup: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de la anterior: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Semilla de rating (líder al construir): https://huggingface.co/jrubiosainz/microduck-tug-r959-f6191dde
- Versión previa del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v148

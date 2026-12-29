# jrubiosainz/microduck-sock-heist-relay106-remix-787c8f8a

## Resumen
`microduck-sock-heist-relay106-remix-787c8f8a` es una entrada de la competición Microduck Arena (prueba "6 m Sock Heist"), publicada por el usuario jrubiosainz en Hugging Face el 29 de diciembre de 2026. No es un modelo de lenguaje ni una red neuronal entrenada desde cero: es una política de control para simulación, distribuida en formato ONNX y etiquetada con el pipeline `robotics` y la librería `microduck`.

La model card es explícita: se trata de un remix "sin nada nuevo propio". Las cinco trayectorias que componen la política son ejecuciones publicadas por otros jugadores y reproducidas sin cambios, combinadas mediante una búsqueda de la fila más cercana (nearest-row lookup), una idea tomada de `a1rb4Ck/microduck-heist`. El artefacto resultante tiene como modelos base tres entradas anteriores: dos del propio autor (`sock-heist-relay98-remix-2e60e8b8` y `sock-heist-relay105-remix-13d5f32a`) y una de DenRakEiw (`sockrates-v21-remix-4371`).

Su relevancia es acotada y muy específica: sirve como referencia reproducible de un envío de arena con tiempos verificados (media de 4,372 s sobre los cinco arranques oficiales) y cuenta con un recibo de repetición (`x86-replay-receipt.json`) y un hash SHA-256 de la política. No es un controlador para un robot real ni un caminante general, según advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por reproducción de acciones grabadas con búsqueda de fila más cercana (nearest-row lookup); no es un transformer ni una red entrenada de nuevo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (las fuentes declaran no tener licencia y no se relicencia nada) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| Modelos base | `jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8`, `jrubiosainz/microduck-sock-heist-relay105-remix-13d5f32a`, `DenRakEiw/microduck-sockrates-v21-remix-4371` |
| Relacion con modelos base | merge |
| SHA-256 de la politica | `787c8f8a08fb5bba90cb667ff5501a4abdd1baec184054705faf70c762b301d3` |

## Arquitectura y entrenamiento
No hay entrenamiento en sentido convencional. La política selecciona, para cada estado observado, la fila más parecida de un conjunto de trayectorias grabadas y reproduce la acción asociada. Las trayectorias provienen de envíos previos publicados por otros participantes: tres de ellas arrancan de `sock-heist-relay105-remix-13d5f32a` (semillas 2, 3 y 5), una de `sock-heist-relay98-remix-2e60e8b8` (semilla 1) y una de `DenRakEiw/microduck-sockrates-v21-remix-4371` (semilla 4). El autor indica que, salvo pequeños cambios propios, los tiempos son idénticos a los de los envíos de origen.

El detalle técnico más relevante es la trazabilidad: el repositorio incluye un fichero `NOTICE` que fija cada fuente a su revisión exacta, un fichero `CREDITS` con la autoría de cada ejecución y un `x86-replay-receipt.json` que documenta la medición. La media de 4,372 s se ha medido dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos tiempos y la misma traza en ambas ejecuciones.

Tiempos por semilla declarados en la model card:

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,215 | `jrubiosainz/sock-heist-relay98-remix-2e60e8b8` |
| 2 | 4,670 | `jrubiosainz/sock-heist-relay105-remix-13d5f32a` |
| 3 | 4,275 | `jrubiosainz/sock-heist-relay105-remix-13d5f32a` |
| 4 | 4,330 | `DenRakEiw/sockrates-v21-remix-4371` |
| 5 | 4,370 | `jrubiosainz/sock-heist-relay105-remix-13d5f32a` |
| Media | 4,372 | — |

## Capacidades
- Reproducción de cinco trayectorias de movimiento previamente grabadas, correspondientes a los cinco arranques oficiales de la prueba "6 m Sock Heist" de Microduck Arena.
- Ejecución de la política en formato ONNX mediante ONNX Runtime (versión 1.24.4 en las mediciones del autor).
- Búsqueda de la fila más cercana sobre un conjunto fijo de acciones grabadas para seleccionar la acción a aplicar.
- Simulación física en MuJoCo (versión 3.10.0 en las mediciones del autor), limitada al entorno de la Arena.
- Reproducibilidad verificable: el repositorio incluye recibo de repetición y hash SHA-256 de la política.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think, ya que no es un modelo generativo.

## Casos de uso
- Reproducción de resultados de competición: sirve para replicar exactamente los tiempos de un envío de Microduck Arena sobre los cinco arranques oficiales, usando el runner 5 y el recibo incluido como referencia de validación.
- Verificación de pipelines de simulación: al fijar versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y un hash de política, permite comprobar que un entorno de ejecución reproduce los mismos tiempos y la misma traza antes de evaluar otros envíos.
- Auditoría de merge de políticas: el `NOTICE` con revisiones pinneadas y el listado de fuentes permiten rastrear qué trayectoria aporta cada semilla y a quién corresponde la autoría.
- Estudio de técnicas de recuperación por vecino más cercano en control: como referencia práctica de la idea de nearest-row lookup heredada de `a1rb4Ck/microduck-heist`, aplicada a un caso con métricas cerradas.
- Banco de pruebas para cargadores ONNX: el artefacto es un caso pequeño (repo de 0,0 GB) y con salida verificable, útil para validar carga, precisión de ejecución y determinismo de ONNX Runtime en un entorno controlado.
- Documentación de atribución y licencias en trabajos derivados: el caso ilustra cómo declarar fuentes sin licencia y advertencias de redistribución, con una nota explícita de que no se relicencia nada y de que no se pidió permiso previo a los autores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K y similares) porque el artefacto no es un modelo de lenguaje. La única métrica disponible es la de la competición:

| Metrica | Valor | Condiciones |
|---|---:|---|
| Tiempo medio "6 m Sock Heist" | 4,372 s | 5 arranques oficiales, Linux x86_64, runner 5 |
| Semilla 1 | 4,215 s | — |
| Semilla 2 | 4,670 s | — |
| Semilla 3 | 4,275 s | — |
| Semilla 4 | 4,330 s | — |
| Semilla 5 | 4,370 s | — |
| Repeticiones | 2 | Mismos tiempos y traza en ambas |
| Entorno de medida | numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 | — |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,0 GB, por lo que no cabe esperar requisitos de memoria de GPU significativos.
- GPU recomendadas: no disponible; la política es una tabla de acciones con búsqueda de vecino más cercano y no necesariamente requiere GPU.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño del artefacto no se esperan limitaciones de memoria.
- Opciones de despliegue: carga directa de ONNX con ONNX Runtime; ejecución dentro del runner de Microduck Arena sobre MuJoCo. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible; solo se documentan los tiempos de recorrido de la prueba (media de 4,372 s), no la latencia de inferencia.
- Entorno validado: Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; no hay datos de otros sistemas.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Contexto de prueba | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `jrubiosainz/microduck-sock-heist-relay106-remix-787c8f8a` | Remix ONNX, nearest-row lookup | 4,372 | 5 arranques oficiales | no disponible | Publicado en HF; 0 descargas, 0 likes |
| `jrubiosainz/microduck-sock-heist-relay105-remix-13d5f32a` | Envio previo del autor | no disponible en la informacion | 5 arranques oficiales | no disponible | Publicado en HF; base de 3 semillas del presente remix |
| `jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8` | Envio previo del autor | no disponible en la informacion | 5 arranques oficiales | no disponible | Publicado en HF; base de la semilla 1 |
| `DenRakEiw/microduck-sockrates-v21-remix-4371` | Envio de otro autor | no disponible en la informacion | 5 arranques oficiales | no disponible | Publicado en HF; base de la semilla 4 |
| `a1rb4Ck/microduck-heist` | Referencia de la idea de nearest-row lookup | no disponible en la informacion | no disponible | no disponible | Referenciado en la model card y en `CREDITS` |

No hay comparativa con modelos de lenguaje ni con backbones de robótica estándar: la información disponible solo cubre envíos de la misma competición.

## Limitaciones y advertencias
- Solo para simulación: el autor advierte de forma explícita que no es un controlador para un robot real.
- Entrada atada a la competición: reproduce acciones grabadas sobre los cinco arranques oficiales de "6 m Sock Heist"; no es un caminante general y no se ha evaluado fuera de esos arranques.
- Sin contribución técnica propia: todas las ejecuciones son de otros jugadores, reproducidas sin cambios; los tiempos coinciden con los de los envíos de origen salvo "pequeños cambios" declarados por el autor.
- Licencias: según la model card, las fuentes no declaran licencia y no se relicencia nada de su trabajo; no se pidió permiso a los autores antes de publicar el remix. El campo de licencia del repositorio figura como "no disponible", lo que deja el uso comercial sin garantías.
- Tamaño de artefacto declarado como 0,0 GB y ausencia de ficheros visibles en la información suministrada: conviene verificar en el repositorio que los pesos ONNX y los ficheros `NOTICE`, `CREDITS` y `x86-replay-receipt.json` están efectivamente presentes y descargables.
- Reproducibilidad dependiente del entorno: las mediciones fijan versiones concretas de numpy, MuJoCo y ONNX Runtime; no hay datos de reproducción en otras versiones, arquitecturas ni sistemas operativos.
- Sesgos y alucinación: no aplica en el sentido habitual; el riesgo equivalente es la dependencia de las trayectorias fuente y de la heurística de vecino más cercano, que puede degradarse si el estado se aleja de los datos grabados.
- Sin datos de idiomas, cuantización ni benchmarks convencionales: no debe emplearse como modelo de propósito general.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay106-remix-787c8f8a
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8
- Modelo base 2: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay105-remix-13d5f32a
- Modelo base 3: https://huggingface.co/DenRakEiw/microduck-sockrates-v21-remix-4371
- Referencia de la técnica de nearest-row lookup: https://huggingface.co/a1rb4Ck/microduck-heist

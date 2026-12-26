# jrubiosainz/microduck-sock-heist-tide2-815928ba

## Resumen

`sock-tide II remix` es una política de robótica simulada publicada por el usuario jrubiosainz en Hugging Face como entrada para la competición Microduck Arena 6 m Sock Heist, un entorno de MuJoCo en el que un robot cuadrúpedo de tamaño reducido ("microduck") debe alcanzar una serie de objetivos en el menor tiempo posible.

El modelo no es un controlador entrenado desde cero ni una política general: es un remix que reproduce sin cambios cinco trayectorias publicadas por otros participantes (alinalabaz, rumezhak y el propio autor) y las selecciona mediante un grafo de búsqueda por fila más cercana (*nearest-row lookup*), idea inspirada en el trabajo de a1rb4Ck. El único componente propio es ese mecanismo de búsqueda y reproducción; el rendimiento (una media de 4,615 s sobre los cinco *starts* oficiales) pertenece a los autores citados.

Su relevancia es anecdótica pero ilustrativa: documenta una estrategia de competición basada en *replay* de acciones y plantea de forma explícita el debate sobre licencias cuando las trayectorias fuente no declaran ninguna. El repositorio ocupa 0,0 GB y no incluye información sobre arquitectura de red neuronal, parámetros o longitudes de contexto al uso, porque no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como red neuronal; politica basada en grafo de busqueda por fila mas cercana (nearest-row lookup) sobre trayectorias grabadas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de simulacion con cinco posiciones iniciales fijas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de roboticas, sin capacidades linguisticas) |
| Licencia | No disponible (las fuentes declaran no tener licencia; el autor no relicencia) |
| Formato de pesos | ONNX (ejecucion con ONNX Runtime) |

## Arquitectura y entrenamiento

No se describe entrenamiento alguno. La política funciona como un sistema de reproducción determinista: dado el estado inicial, un grafo de búsqueda por fila más cercana identifica la trayectoria grabada correspondiente y reproduce la secuencia de acciones almacenada. El componente propio del autor es exclusivamente ese grafo de búsqueda; las cinco trayectorias provienen sin modificación de entradas publicadas por terceros.

Según la model card, la media de 4,615 s se midió dos veces en Linux x86_64 con el *runner* 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniéndose tiempos e *trace* idénticos. El SHA-256 de la política indicado es `815928bac244f3fa3a59d7196348ff750c3fdc0f85e5ff53d02ce2d04458b410`. Los ficheros `x86-replay-receipt.json` y `NOTICE` contienen el recibo de reproducción y las revisiones exactas de cada fuente.

## Capacidades

- Reproducción de cinco trayectorias grabadas sobre los cinco *starts* oficiales del entorno Microduck Arena 6 m Sock Heist.
- Selección de trayectoria mediante búsqueda por fila más cercana en un grafo de consulta.
- Ejecución en simulación MuJoCo con ONNX Runtime.
- No es un caminante general: no generaliza fuera de las cinco posiciones iniciales oficiales.
- No es un controlador para robot físico.
- No dispone de generación de texto, razonamiento, código, visión, *tool calling*, *function calling*, modo de pensamiento ni capacidades multilingües.

## Casos de uso

- Replicación de resultados de la Microduck Arena: el modelo se ejecuta con el *runner* 5 para verificar que las cinco trayectorias producen los tiempos declarados (4,495 s, 4,935 s, 4,500 s, 4,495 s y 4,650 s).
- Reproducibilidad de experimentos en simulación: el recibo `x86-replay-receipt.json` y el SHA-256 de la política permiten comprobar de forma exacta que una ejecución posterior coincide con la publicada.
- Estudio de métodos de *replay* por vecino más cercano: sirve como referencia mínima de un sistema de control por memoria que compara el estado actual con filas de un grafo de consulta, frente a políticas entrenadas con aprendizaje por refuerzo.
- Enseñanza y demostración de entornos de referencia en roboticas simuladas: ilustra cómo se estructura una entrada de competición (política, créditos, `NOTICE`, recibo de tiempos).
- Auditoría de atribución de autoría: el `CREDITS` y el `NOTICE` permiten rastrear qué tiempo pertenece a qué autor y en qué revisión.
- Base de partida para nuevas entradas de la Arena: su grafo de búsqueda puede reutilizarse como *scaffold* para probar otras trayectorias de mayor velocidad sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales en la información disponible. El único dato de rendimiento es el resultado en el propio entorno de competición:

| Seed | Tiempo (s) | Fuente |
|---|---:|---|
| 1 | 4,495 | alinalabaz, `tape-v12`, sin cambios, a través del `sock-tide remix` |
| 2 | 4,935 | alinalabaz, `tape-v12`, sin cambios, a través del `sock-tide remix` |
| 3 | 4,500 | `microduck-sock-heist-tape-v13` de alinalabaz, sin cambios |
| 4 | 4,495 | rumezhak, `composite-v20`, sin cambios, a través del `sock-tide remix` |
| 5 | 4,650 | `microduck-sock-heist-tape-v13` de alinalabaz, sin cambios |
| Media | 4,615 | Medido dos veces en Linux x86_64 con el runner 5 |

## Requisitos de hardware

- Inferencia en CPU: el *runner* de la Arena se ejecutó en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; no se indica GPU.
- VRAM estimada: no disponible (el repositorio ocupa 0,0 GB y el modelo se ejecuta con ONNX Runtime en CPU).
- GPU recomendadas: no disponibles.
- ¿Cabe en GPU de consumo? No hay datos específicos; por el tamaño del repositorio y la naturaleza de la carga, el cuello de botella es la simulación física, no el modelo.
- Opciones de despliegue: ONNX Runtime, junto con el *runner* de la Arena para la simulación MuJoCo. No constan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y *throughput*: no medidas en la información disponible; los tiempos de la tabla son de éxito de tarea en simulación, no de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entradas | Resultado en la Arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sock-tide II remix` (este) | Replay por consulta de vecino más cercano sobre trayectorias ajenas | Cinco *starts* oficiales fijos | Media 4,615 s | No disponible en las fuentes | Repo Hugging Face de 0,0 GB, 0 descargas, 0 *likes* |
| `alinalabaz/microduck-sock-heist-tape-v13` | Trayectoria grabada original | Cinco *starts* | Origen de los seeds 3 y 5 (4,500 s y 4,650 s) | No disponible | Repo de alinalabaz |
| `jrubiosainz/microduck-sock-heist-tide-fe6ff63f` | Modelo base del remix | No disponible | No disponible | No disponible | Repo de jrubiosainz |
| `rumezhak` `composite-v20` | Trayectoria grabada | No disponible | Origen del seed 4 (4,495 s) | No disponible | No disponible |

No se ha encontrado ningún benchmark ni comparativa con políticas entrenadas con **aprendizaje por refuerzo** en la información proporcionada, de modo que no es posible comparar el rendimiento de este *replay* frente a una política general.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones grabadas sobre las cinco posiciones iniciales oficiales y no generaliza fuera de ellas.
- El rendimiento no es propio: todas las trayectorias son de otros autores y se reproducen sin cambios; la velocidad corresponde a los autores citados en `CREDITS`.
- Licencia: las fuentes no declaran licencia y el autor no relicencia su trabajo; además, según la model card, no se pidió permiso a los autores antes de publicar la entrada.
- Riesgo de objeción de autoría: la model card invita a abrir una *discussion* si algún autor se opone.
- Repositorio con 0 descargas y 0 *likes*: no hay evidencia de validación independiente por parte de la comunidad.
- Sin datos de sesgo, alucinación ni idiomas aplicables a este modelo.
- En producción de roboticas: no debe desplegarse en hardware físico ni utilizarse como política de control en escenarios distintos a la Arena 6 m Sock Heist.

## Enlaces

- [Hugging Face: jrubiosainz/microduck-sock-heist-tide2-815928ba](https://huggingface.co/jrubiosainz/microduck-sock-heist-tide2-815928ba)
- [Modelo base 1: jrubiosainz/microduck-sock-heist-tide-fe6ff63f](https://huggingface.co/jrubiosainz/microduck-sock-heist-tide-fe6ff63f)
- [Modelo base 2: alinalabaz/microduck-sock-heist-tape-v13](https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v13)
- [Inspiración del método de búsqueda: a1rb4Ck/microduck-heist](https://huggingface.co/a1rb4Ck/microduck-heist)
- Ficheros mencionados en la model card: `CREDITS`, `NOTICE`, `x86-replay-receipt.json` (no se han encontrado enlaces directos en la búsqueda web)
- Modelo citado: `rumezhak` `composite-v20` (no se ha encontrado enlace directo en la búsqueda web)

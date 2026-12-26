# jrubiosainz/microduck-sock-heist-relay8-remix-5c16696a

## Resumen

microduck-sock-heist-relay8-remix es una política de control robótico en simulación publicada por el usuario jrubiosainz dentro del ecosistema Microduck Arena (prueba "6 m Sock Heist"). No es un modelo de lenguaje ni un controlador para robots reales: es un artefacto ONNX que reproduce trayectorias de acciones grabadas sobre los cinco puntos de inicio oficiales del entorno. Se trata de un remix derivado mediante merge de alinalabaz/microduck-sock-heist-tape-v16, con una mejora propia limitada a una de las cinco semillas.

El interés técnico del modelo es reducido pero documentado: el autor reporta un tiempo medio de 4,587 s en los cinco arranques oficiales, verificado dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y con un recibo de replay (`x86-replay-receipt.json`) y un hash SHA-256 de política. Su relevancia es de nicho, como ejemplo de política de imitación por lookup de fila más cercana aplicada a un benchmark de locomoción simulado.

No se dispone de información sobre arquitectura de red, número de parámetros, longitud de contexto ni idiomas, ya que no se trata de un modelo generativo y la model card no los detalla. El tamaño del repositorio declarado es 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en simulación; formato ONNX, lógica de lookup de fila más cercana según los créditos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de la política no documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (las fuentes declaran no tener licencia; el autor indica que no relicencia el trabajo de terceros) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | alinalabaz/microduck-sock-heist-tape-v16 (relación: merge) |
| Hash SHA-256 de la política | 5c16696a634110780d4812dc94f9a9cf753ae788659077d9632813960d631219 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal. Lo único que se puede inferir del texto es que se trata de una política que "reproduce acciones grabadas" (*tape*) sobre los cinco arranques oficiales del entorno Sock Heist, y que la idea de lookup de fila más cercana procede de a1rb4Ck/microduck-heist. El artefacto se distribuye en ONNX y se ejecuta con ONNX Runtime dentro del runner de la Arena (MuJoCo como simulador físico).

El proceso de construcción es un merge sobre alinalabaz/microduck-sock-heist-tape-v16 combinado con una búsqueda propia del autor que solo altera la semilla 1. Según la tabla de la model card, la semilla 1 pasa de 4,455 s (valor heredado del modelo base) a 4,450 s, una mejora de 5 ms; las semillas 2, 3, 4 y 5 (4,905 s, 4,470 s, 4,490 s y 4,620 s) se mantienen sin cambios respecto al modelo base. El tiempo medio resultante es de 4,587 s. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Reproducción de trayectorias de acciones grabadas en el entorno simulado Microduck Arena "6 m Sock Heist".
- Cobertura de los cinco puntos de inicio oficiales del benchmark, con tiempos por semilla documentados.
- Ejecución en ONNX Runtime sobre MuJoCo 3.10.0 con numpy 2.4.1.
- Verificación reproducible mediante recibo de replay (`x86-replay-receipt.json`) y hash SHA-256 de la política.
- No es un caminante general: no generaliza fuera de los cinco arranques oficiales.
- No es un controlador para robot real (la propia model card lo indica explícitamente).
- Sin capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Replay de benchmarking en la Arena: ejecutar la política con el runner 5 sobre los cinco arranques oficiales para obtener tiempos comparables con otras entradas del "6 m Sock Heist" y comprobar el recibo `x86-replay-receipt.json`. Es adecuado porque el autor publica la configuración exacta (versiones de numpy, MuJoCo y ONNX Runtime) y el hash de la política.
- Reproducción de resultados en CI de simulación: integrar el artefacto ONNX en un pipeline que lance MuJoCo con el runner de la Arena y valide que el tiempo medio (4,587 s) y las cinco semillas coinciden dentro de tolerancia, detectando regresiones al cambiar de versión de ONNX Runtime.
- Punto de partida para fusión de políticas: usar este modelo como base en experimentos de merge sobre el mismo entorno y comparar la derivada frente a las cinco semillas de referencia, dado que la model card documenta el origen de cada tiempo.
- Comparación de estrategias de lookup: contrastar el enfoque de fila más cercana de a1rb4Ck/microduck-heist con la política tape heredada de alinalabaz/microduck-sock-heist-tape-v16 en el mismo escenario, midiendo el impacto en tiempo de ejecución por semilla.
- Análisis de sensibilidad de la búsqueda: aislar el efecto de la búsqueda propia del autor sobre una sola semilla (5 ms en la semilla 1) frente a las cuatro restantes, como caso de estudio de cómo un merge de bajo presupuesto modifica el resultado del benchmark.
- Material didáctico sobre políticas de imitación en entornos físicos simulados: mostrar cómo una cinta de acciones grabadas combinada con lookup de vecino más cercano puede resolver una tarea de locomoción de 6 m sin un modelo generativo.
- Auditoría de trazabilidad de artefactos: usar `NOTICE` y `CREDITS` para seguir cada fuente hasta su revisión exacta y verificar el hash de la política antes de desplegarla en una réplica del entorno.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (tiempo de finalización de la prueba "6 m Sock Heist", medido dos veces en Linux x86_64 con el runner 5):

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,450 | Base alinalabaz/sock-heist-tape-v16 (4,455 s); búsqueda propia del autor lo reduce 5 ms |
| 2 | 4,905 | Base alinalabaz/sock-heist-tape-v16; sin cambios |
| 3 | 4,470 | Base alinalabaz/sock-heist-tape-v16; sin cambios |
| 4 | 4,490 | Base alinalabaz/sock-heist-tape-v16; sin cambios |
| 5 | 4,620 | Base alinalabaz/sock-heist-tape-v16; sin cambios |
| Media | 4,587 | Calculada sobre las cinco semillas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la model card no detalla el artefacto ONNX, por lo que la huella en memoria no se puede derivar.
- GPU recomendadas: no disponible. La model card solo acredita ejecuciones en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin especificar hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime dentro del runner 5 de Microduck Arena, sobre MuJoCo 3.10.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible más allá del tiempo de finalización de la prueba (4,450–4,905 s por semilla, media de 4,587 s), que corresponde a la duración del episodio de la Arena, no a latencia de inferencia aislada.
- Aceleradores hardware específicos: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / escenario | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-sock-heist-relay8-remix | Política ONNX de control en simulación | Sock Heist, 5 arranques oficiales | Media 4,587 s; semilla 1 en 4,450 s | Licencia no disponible | 0 descargas, 0 likes |
| alinalabaz/microduck-sock-heist-tape-v16 | Política base | Sock Heist, 5 arranques oficiales | Semilla 1 en 4,455 s; resto idéntico al remix | Licencia no disponible | No disponible |
| a1rb4Ck/microduck-heist | Política con lookup de fila más cercana | Sock Heist | No disponible | Licencia no disponible | No disponible |

No hay datos comparativos de parámetros, contexto o rendimiento más allá de los tiempos de la prueba Sock Heist indicados en la model card del remix.

## Limitaciones y advertencias

- Solo simulación: no es un controlador para un robot real; la model card lo advierte de forma explícita.
- No es un caminante general: reproduce acciones sobre los cinco arranques oficiales, sin capacidad de generalización más allá de ellos.
- La licencia de las fuentes no está declarada; el autor indica que no relicencia el trabajo de terceros y que no solicitó permiso previo a los autores originales, ofreciendo abrir una discusión si alguien objeta. Esto introduce incertidumbre legal para uso derivado.
- Partes del artefacto provienen de terceros (alinalabaz, a1rb4Ck y quienes aparecen en `CREDITS`), y `NOTICE` fija cada fuente a su revisión; cualquier reutilización debe respetar esta trazabilidad.
- El crédito y los tiempos de las semillas 2 a 5 mantienen el resultado del modelo base; solo el 5 ms de mejora en la semilla 1 es aportación propia.
- El recibo de replay se hizo en Linux x86_64 con versiones concretas de numpy, MuJoCo y ONNX Runtime; otras combinaciones pueden variar el resultado.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas por no tratarse de un modelo de lenguaje.
- Los datos de parámetros, licencia e idiomas figuran como no disponibles, lo que impide estimar coste de despliegue o compatibilidad productiva.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay8-remix
- Modelo base: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v16
- Referencia técnica mencionada (lookup de fila más cercana): a1rb4Ck/microduck-heist (se cita en la model card; no se proporciona URL directa)
- Documentos citados en la model card: `x86-replay-receipt.json`, `NOTICE`, `CREDITS` (ubicados en el repositorio)

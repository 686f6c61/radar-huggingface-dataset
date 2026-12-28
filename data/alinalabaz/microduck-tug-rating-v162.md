# alinalabaz/microduck-tug-rating-v162

## Resumen

`microduck-tug-rating-v162` es una política de control entrenada para la prueba de Tug of War de la Microduck Arena, un entorno de simulación de robótica impulsado por la librería `microduck` de Pollen Robotics. Lo publica el usuario `alinalabaz` el 28 de diciembre de 2026 como un "remix" de una cadena larga de políticas anteriores, y su función concreta es maximizar la distancia de arrastre (medida en centímetros) en combates simulados de la arena.

El modelo no es un modelo de lenguaje: es una política de robótica en formato ONNX, con pipeline `robotics`, pensada exclusivamente para simulación. La model card advierte de forma explícita de que no es un controlador para un robot real. Su relevancia es acotada pero clara dentro del ecosistema Microduck: forma parte de una competición comunitaria de refinamiento iterativo donde cada autor parte de las políticas publicadas por otros y aplica búsqueda local o aprendizaje por refuerzo para mejorar la puntuación.

La versión v162 se construye sobre la red de `tug-rating-v161` (idéntica "respuesta por respuesta") y sustituye las fuentes de los combates de calibración de semilla 4 por el `tug-r1047 search remix` de `jrubiosainz`. El resultado declarado es una puntuación de rating de 169,721926 cm, frente a los 169,721599 cm de v161 y los 169,721891 cm del remix de `jrubiosainz`. Los parámetros, la arquitectura interna y la longitud de contexto no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en ONNX; se infiere red neuronal, sin confirmar tipo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-28T17:12:14Z |
| Fecha de actualizacion | 2026-12-28T17:12:18Z |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de la red: no se indica número de capas, tipo de capa, dimensión de las observaciones ni de las acciones. Lo que sí se documenta es el proceso de construcción. La red subyacente es, literalmente, la de `tug-rating-v161`, sin cambios ("answer for answer"), por lo que en un combate de copa este fichero se comporta exactamente igual que v161.

El entrenamiento declarado para la cadena de la que deriva es aprendizaje por refuerzo: la model card indica que el autor ajustó una red mediante RL contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por `rumezhak`. Además, los cinco combates de rating parten de combates publicados por `jrubiosainz` y se han mejorado por turnos mediante búsqueda local del autor y de `DenRakEiw`, cada uno partiendo de las grabaciones publicadas por el otro. La mejora atribuida a la búsqueda local sobre la fuente de cada combate se sitúa entre 0,00000 y 0,0004 cm. No se documenta composición de dataset, número de tokens (no aplica), ni uso de RLHF o DPO.

## Capacidades

- Control de política para la prueba de Tug of War en la Microduck Arena (simulación).
- Generación de comandos de control a partir de observaciones del entorno simulado, en formato ONNX.
- Participación en combates de "copa" del entorno, con comportamiento equivalente al de `tug-rating-v161`.
- Calibración de rating mediante combates de semilla 4, con fuentes documentadas por combate.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta ningún modo especial (thinking, visión, audio).

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como entrada de referencia para medir el rating de otras políticas de Tug of War, ya que su puntuación (169,721926 cm) está documentada y es reproducible en simulación.
- Experimentación con búsqueda local sobre políticas: el rango de ganancia documentado (0,00000 a 0,0004 cm por combate) permite estimar cuánto margen ofrece el refinamiento local sobre grabaciones ya publicadas.
- Reproducción de investigaciones comunitarias: al indicar la fuente de cada combate de semilla 4, permite reconstruir la cadena de mejora entre `alinalabaz`, `jrubiosainz` y `DenRakEiw`.
- Punto de partida para futuros remixes: al ser un merge con linaje documentado (más de un centenar de `base_model`), sirve como base para nuevas políticas que quieran partir de una red ya ajustada con RL.
- Validación de entornos de simulación: al ser una política con comportamiento fijo y bien definido en combates de copa, puede usarse como agente estático para comprobar la reproducibilidad del simulador `microduck`.
- Docencia sobre cadenas de mejora iterativa: ilustra un caso real de colaboración abierta sobre políticas pequeñas sin publicación de hiperparámetros de arquitectura.
- No se recomienda su uso en robótica física: la model card lo desaconseja explícitamente ("Not a controller for a real robot").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son las puntuaciones de rating de la arena:

| Politica | Rating (cm) |
|---|---|
| microduck-tug-rating-v162 (este modelo) | 169,721926 |
| microduck-tug-rating-v161 | 169,721599 |
| jrubiosainz/microduck-tug-r1047 search remix | 169,721891 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 0,0 GB y no se publican parámetros; en la práctica el modelo es muy pequeño).
- GPU recomendadas: no disponible; al ser una política pequeña en ONNX, la inferencia por CPU es viable en principio, sin datos publicados.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso solo en CPU, aunque no se documenta.
- Opciones de despliegue: librería `microduck` (librería declarada del modelo) y ejecución de ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Relacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-rating-v162 (este) | Política ONNX para Tug of War | 169,721926 | Red de v161; combates de semilla 4 desde `jrubiosainz` r1047 | no disponible | Hugging Face, 0 descargas |
| microduck-tug-rating-v161 (del mismo autor) | Política ONNX para Tug of War | 169,721599 | Red subyacente de este modelo | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r1047 search remix | Política ONNX para Tug of War | 169,721891 | Fuente de los combates de semilla 4 de este modelo | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política de copa | no disponible | Base del ajuste RL de la cadena | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica "Simulation only" y "Not a controller for a real robot". No debe desplegarse en hardware físico.
- Mejora marginal: la puntuación (169,721926 cm) supera a v161 y al remix de `jrubiosainz` en el orden de 10⁻⁶ y 10⁻⁵ cm respectivamente; la ganancia práctica es mínima.
- Comportamiento en copa idéntico a v161: la red es la misma, por lo que este fichero no aporta mejoras en combates de copa.
- Sin datos de arquitectura ni de parámetros: imposible auditar la red o estimar su coste computacional con la documentación disponible.
- Licencia no disponible: no se puede asumir uso comercial libre ni redistribución; conviene contactar con el autor antes de reutilizarlo.
- Sesgos y alucinación: no aplican conceptos propios de modelos de lenguaje; el riesgo aquí es un rendimiento fuera de la distribución de la arena o ante perturbaciones no vistas en entrenamiento.
- Cadena de dependencias extensa y parcialmente no documentada: la lista de `base_model` está limitada a 100 entradas por la plataforma y el linaje más antiguo solo se referencia en las cards de entradas anteriores del autor.
- Sin resultados de benchmarks externos ni validación por terceros; todos los datos provienen de la propia model card.
- Cero descargas y cero "likes" en el momento de la consulta: sin evidencia de uso comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v162
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados (selección de los más relevantes, todos en Hugging Face):
  - https://huggingface.co/jrubiosainz/microduck-tug-r1047-e050b20b
  - https://huggingface.co/jrubiosainz/microduck-tug-r1045-9c74a72e
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009

# alinalabaz/microduck-tug-rating-v121

## Resumen

`microduck-tug-rating-v121` es una política de control para robots simulados (pipeline `robotics`) publicada por el usuario `alinalabaz` en Hugging Face, concebida como entrada para la competición Tug of War de la Microduck Arena (pollen-robotics). El modelo está exportado en formato ONNX y su librería asociada es `microduck`. Se trata de un remix de una cadena muy larga de modelos previos: los `base_model` declarados ascienden a más de un centenar de repositorios de otros autores (`jrubiosainz`, `DenRakEiw`, `rumezhak`), con relación `merge`.

Según la model card, la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v120`; lo que cambia en esta versión es el origen de los cuatro combates de rating (seed 4), que arrancan desde el remix de búsqueda de `jrubiosainz/microduck-tug-r753`. El rating declarado es de 169,196328 cm, frente a 169,196266 cm de la versión v120 y 169,196322 cm del citado `tug-r753`, es decir, mejoras del orden de 0,00006 a 0,0001 cm obtenidas por búsqueda local.

La relevancia de la ficha es acotada: no es un modelo de lenguaje sino una política de control para una simulación, con cero descargas y cero likes en el momento de la consulta y un tamaño de repositorio declarado de 0,0 GB. La información técnica disponible en la model card es muy escasa más allá de la cadena de linaje y los ratings.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para robótica simulada; librería `microduck`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (exportación ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna: únicamente indica que el modelo es una política (`microduck-policy`) para la tarea Tug of War de la Microduck Arena y que se distribuye en ONNX bajo la librería `microduck`. Tampoco detalla número de capas, dimensión de las observaciones, acciones ni datos de entrenamiento.

El proceso de construcción sí está parcialmente documentado. La red es la misma que la de `tug-rating-v120`, sin cambios ("answer for answer"). Lo que varía en la v121 es el punto de partida de los combates de rating de seed 4, que ahora parten de `jrubiosainz/microduck-tug-r753 search remix`, el líder en el momento de construir el modelo. El autor describe además una optimización por búsqueda local encadenada entre él mismo y `DenRakEiw`, cada uno partiendo de las grabaciones ("tapes") publicadas por el otro, con ganancias declaradas de entre 0,00000 y 0,0001 cm.

Para los combates de copa, la model card indica que esta política es una red ajustada por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. No se especifican hiperparámetros, número de pasos, recompensa ni algoritmo de RL.

## Capacidades

- Control de política para la tarea simulada Tug of War de Microduck Arena.
- Exportación en ONNX, lista para inferencia con el runtime de la librería `microduck`.
- Encadenamiento de remixes: la política puede rastrearse hasta más de cien modelos base declarados.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling ni agentes.
- No tiene capacidades multilingües, de visión, audio ni modo de pensamiento.
- La model card advierte explícitamente de que es "simulation only" y que no es un controlador para un robot real.

## Casos de uso

- Evaluación en Microduck Arena: el uso previsto es presentar la política como entrada en la competición Tug of War del Space `pollen-robotics/microduck-arena`, donde se enfrenta a otras políticas con el rating declarado de 169,196328 cm.
- Reproducción de experimentos de búsqueda local: permite a otros autores partir de esta política como semilla y aplicar su propia búsqueda de hiperparámetros o de política, tal como hacen `jrubiosainz` y `DenRakEiw` en la cadena de remixes.
- Investigación en optimización de políticas de control simulado: sirve como ejemplo de encadenamiento de merges y búsqueda local con ganancias medidas en centímetros.
- Benchmark de pipelines de RL para robótica simulada: se puede usar como referencia de rendimiento frente a `tug-rating-v120` (169,196266 cm) y `tug-r753` (169,196322 cm).
- Integración en entornos de simulación propios: al estar en ONNX y con librería `microduck`, puede cargarse en un bucle de simulación compatible para medir la política frente a un campo de oponentes.
- Estudio de trazabilidad de modelos: la lista de `base_model` permite reconstruir la genealogía completa de más de un centenar de repositorios, útil como caso de estudio de linaje y merges en el Hub.
- No se recomienda su uso en robótica física: la propia model card lo desaconseja explícitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es el rating en la Microduck Arena:

| Métrica | Valor |
|---|---|
| Rating Microduck Arena (Tug of War) | 169,196328 cm |
| Rating `tug-rating-v120` | 169,196266 cm |
| Rating `jrubiosainz/microduck-tug-r753 search remix` | 169,196322 cm |
| Ganancia declarada de la búsqueda local | 0,00000 a 0,0001 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara un tamaño de 0,0 GB y no se detallan parámetros ni tamaño del ONNX.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo ONNX de tamaño no especificado, en principio sería ejecutable en CPU, pero no hay datos de latencia.
- Opciones de despliegue: inferencia mediante la librería `microduck` sobre el archivo ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican, al no ser un modelo de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Rating Microduck Arena | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v121` | Política ONNX, remix | 169,196328 cm | no disponible | 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v120` | Política ONNX | 169,196266 cm | no disponible | no disponible |
| `jrubiosainz/microduck-tug-r753` | Política, search remix | 169,196322 cm | no disponible | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base de la rama de copa | no disponible | no disponible | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política base | no disponible | no disponible | no disponible |

Los datos de parámetros, contexto y rendimiento de las alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente: "Simulation only" y "Not a controller for a real robot". No debe emplearse en robótica física.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribución.
- Idiomas no disponibles: no es un modelo de lenguaje, por lo que las métricas de idioma no son aplicables.
- Riesgo de sobreajuste a la simulación y al campo de oponentes de la copa: la política se ajustó por RL contra ese campo concreto.
- El rendimiento declarado depende del entorno de la Microduck Arena; no hay datos de generalización a otros escenarios.
- El modelo no ha sido publicado con resultados de benchmarks independientes ni con número de descargas o likes que permitan validar su calidad.
- La mejora frente a `tug-rating-v120` es de 0,000062 cm en el rating declarado, un margen muy pequeño que puede estar dentro del ruido de la evaluación.
- El repositorio declara un tamaño de 0,0 GB, lo cual es coherente con un archivo de pesos muy pequeño, pero no se especifica su contenido exacto.
- La lista de `base_model` en la cabecera está truncada por el límite de 100 entradas del Hub; la propia model card remite a fichas anteriores para los pasos más antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v121
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `jrubiosainz/microduck-tug-r753`: https://huggingface.co/jrubiosainz/microduck-tug-r753
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14

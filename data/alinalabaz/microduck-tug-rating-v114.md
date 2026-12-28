# alinalabaz/microduck-tug-rating-v114

## Resumen
`microduck-tug-rating-v114` es una política neuronal publicada por `alinalabaz` para la competición Tug of War de la Microduck Arena (Pollen Robotics), una simulación de robots tipo microduck. El modelo es un derivado por fusión (`base_model_relation: merge`) de un linaje muy extenso de políticas `microduck-tug`, y su tarjeta indica explícitamente que es solo de simulación y que no sirve como controlador para robots reales.

La publicación es una "rating refresh" fechada el 2026-12-28: los combates de rating de las semillas 1, 2 y 5 parten del `tug-r691 search remix` de `jrubiosainz`. La tarjeta reporta una puntuación de rating de 169,195623 cm, frente a 169,195489 cm de `tug-rating-v113` y 169,195572 cm del citado remix de `jrubiosainz`. La red subyacente es, "answer for answer", la de `tug-rating-v113`, por lo que en un combate de copa se comporta exactamente igual.

Por su naturaleza (una política de control para una tarea concreta de simulación, con formato ONNX y librería `microduck`), no debe evaluarse con los criterios de un LLM: no hay ventana de contexto, ni idiomas, ni tool calling. Las cifras de descargas y likes son 0 y el tamaño del repositorio de pesos es 0,0 GB, lo que sugiere que no hay artefactos de pesos persistidos en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal en formato ONNX (librería `microduck`, pipeline `robotics`); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (librería `microduck`; tamaño del repo 0,0 GB) |

Metadatos del Hub: ID `alinalabaz/microduck-tug-rating-v114`, descargas 0, likes 0, creación 2026-12-28T04:12:40Z, actualización 2026-12-28T04:14:19Z, región `us`, `base_model_relation: merge`.

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura de la red (capas, dimensiones o tipo de modelo). Sí se sabe que el artefacto se distribuye como modelo ONNX dentro de la librería `microduck` y que el pipeline asignado es `robotics`.

Sobre el entrenamiento, la tarjeta describe un proceso de fusión y búsqueda: los cinco combates de rating parten de combates publicados por `jrubiosainz` y han sido mejorados sucesivamente por búsqueda local del autor y de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro. La ganancia de la búsqueda del autor sobre cada fuente se sitúa entre 0,00000 y 0,0007 cm. Además, en un combate de copa, la política es una red afinada por refuerzo (RL) contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`. No se especifican número de tokens, composición de dataset ni técnicas de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades
- Control de política para la tarea Tug of War de la Microduck Arena (simulación).
- Participación en combates de rating (semillas 1, 2 y 5) y en combates de copa.
- Meseta de rendimiento: la red es idéntica, respuesta por respuesta, a la de `tug-rating-v113`.
- Mejora derivada de búsqueda local sobre política base, con ganancias declaradas de 0,00000 a 0,0007 cm.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No introduce innovaciones técnicas de decodificación, atención lineal ni modo de razonamiento; no aplica.

## Casos de uso
- Participación en la Microduck Arena: inscripción directa en la competición Tug of War del Space de Pollen Robotics, donde el modelo compite como entrada de simulación.
- Combates de rating por semillas: reproducir los combates de rating de las semillas 1, 2 y 5 partiendo del `tug-r691 search remix` de `jrubiosainz`, tal como describe la tarjeta.
- Combates de copa: usar la red afinada por RL contra el campo de la copa (siete ejecuciones) como política de referencia en el formato de copa de la arena.
- Línea base de comparación: al ser la red idéntica a `tug-rating-v113`, sirve para aislar el efecto del remix de arranque sobre el rating sin cambiar la política.
- Investigación en búsqueda evolutiva de políticas: aprovechar la cadena de remixes y búsquedas locales sucesivas entre autores para estudiar cómo se acumulan mejoras pequeñas en rating.
- Evaluación reproducible de fusiones: usar el linaje y la relación de merge declarada para verificar cómo se propaga el rendimiento de remixes anteriores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo de rendimiento es el rating de Tug of War declarado en la tarjeta, comparado con sus referencias:

| Modelo | Rating (cm) | Nota |
|---|---|---|
| microduck-tug-rating-v114 | 169,195623 | Rating de la tarjeta |
| jrubiosainz/microduck-tug-r691 (search remix) | 169,195572 | Líder al construirse el modelo; fuente de los combates de semillas 1, 2 y 5 |
| microduck-tug-rating-v113 | 169,195489 | Red subyacente idéntica |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark de lenguaje.

## Requisitos de hardware
- VRAM estimada: no disponible. El tamaño del repositorio de pesos es 0,0 GB y no se listan ficheros de modelo, por lo que no puede estimarse la huella de memoria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el formato es ONNX con librería `microduck`; no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Uso previsto: simulación en la Microduck Arena; la tarjeta advierte de que no es un controlador para robot real.

## Comparativa con modelos similares

| Modelo | Relación | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v114 | Entrada evaluada | 169,195623 | No disponible | Hub, 0 descargas, 0 likes |
| jrubiosainz/microduck-tug-r691 (search remix) | Fuente de combates | 169,195572 | No disponible | Hub |
| alinalabaz/microduck-tug-rating-v113 | Red idéntica | 169,195489 | No disponible | Hub |

Faltan datos de parámetros, contexto y licencia para todos los modelos de la comparativa, por lo que la comparación se limita al rating declarado. No se dispone de alternativas comparables fuera de este linaje.

## Limitaciones y advertencias
- Uso solo en simulación: la tarjeta declara "Not a controller for a real robot"; no debe desplegarse en hardware real.
- Sin licencia disponible: no puede asumirse permiso de uso comercial, modificación o redistribución.
- Sin pesos visibles en el repositorio (0,0 GB) ni descargas: la disponibilidad real del artefacto no está garantizada.
- Red idéntica a `tug-rating-v113`: no aporta cambios de política, solo de calendario de rating y arranque de combates.
- Mejora de búsqueda marginal (0,00000 a 0,0007 cm): no cabe esperar ganancias significativas frente a las fuentes.
- El linaje de `base_model` está truncado a 100 entradas por límite del Hub; las etapas anteriores quedan en las tarjetas de entradas previas.
- No aplica a tareas de lenguaje: no hay idiomas, contexto, tool calling ni modo de razonamiento, y no cabría atribuirle sesgos o alucinaciones en ese sentido.
- Sin benchmarks: no existe evidencia de rendimiento más allá del rating de simulación declarado.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v114
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base mencionada, `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base mencionada, `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Remix de referencia, `jrubiosainz/microduck-tug-r691-43825a1c`: https://huggingface.co/jrubiosainz/microduck-tug-r691-43825a1c
- Entrada previa, `alinalabaz/microduck-tug-rating-v113` (referida en la tarjeta): URL no disponible
- Papers, blogs y repositorios adicionales: no disponibles

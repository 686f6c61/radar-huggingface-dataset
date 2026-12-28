# alinalabaz/microduck-tug-rating-v168

## Resumen

`microduck-tug-rating-v168` es una política de control para robótica publicada por el usuario `alinalabaz` en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. Se trata de una entrada para la competición Tug of War de la Microduck Arena, un entorno de simulación asociado a Pollen Robotics. El autor advierte de forma explícita en la model card que el modelo es solo para simulación y que no es un controlador para un robot real.

El repositorio se describe como un *remix* con una parte propia: las cinco rondas de rating (los *bouts*) parten de publicaciones de `jrubiosainz`, y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v167`. El objeto de este release es una actualización diaria de la puntuación de rating, que pasa a 169,723121 cm frente a los 169,722966 cm de `tug-rating-v167` y los 169,723108 cm del líder previo. La ganancia atribuida a la búsqueda local del autor en cada bout es muy pequeña, del orden de 0,00000 a 0,0004 cm.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo de propósito general, sino un artefacto de una arena de simulación con 0 descargas y 0 *likes* en el momento de la consulta, y con el repositorio vacío en cuanto a tamaño (0,0 GB). Su interés técnico reside en documentar el formato de publicación de políticas de la Microduck Arena (exportación ONNX, linaje de `base_model` masivo, cadena de bouts) más que en unas capacidades de inferencia aprovechables fuera de ese entorno.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación; etiquetas `microduck-policy`, `microduck-arena`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según la etiqueta `onnx`; el tamaño del repositorio figura como 0,0 GB) |

Metadatos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID | `alinalabaz/microduck-tug-rating-v168` |
| Autor | `alinalabaz` |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Región | `us` |
| Descargas | 0 |
| Likes | 0 |
| Creado | 2026-12-28T18:36:23Z |
| Actualizado | 2026-12-28T18:36:33Z |
| Relación con modelos base | `merge` |
| Número de entradas `base_model` | Más de 100 (el Hub limita la lista a 100) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red: no indica número de capas, dimensiones, tipo de red neuronal ni función de pérdida. Lo que sí documenta es el procedimiento de construcción en dos planos. En el plano de la arena, el archivo es una entrada de rating con cinco *bouts* cuyas semillas y orígenes se detallan en una tabla que la card referencia pero cuyo contenido no se incluye en la información disponible. Cada bout parte de un *tape* publicado por `jrubiosainz` y se refina después mediante búsqueda local, en turnos alternos, del propio autor y de `DenRakEiw`, cada uno partiendo de las grabaciones publicadas por el otro.

En el plano de la red, el autor indica que la política usada en los *cup bouts* se obtuvo por aprendizaje por refuerzo frente al campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es un ajuste de la última capa de `DenRakEiw/microduck-songkran-duck-tug14`. La red de `tug-rating-v7` a `tug-rating-v19` sería la primera de esas ejecuciones. Para esta versión, la red es exactamente la de `tug-rating-v167`, por lo que el cambio publicado es únicamente la puntuación de rating.

El linaje declarado es extenso: el campo `base_model` incluye más de cien repositorios, entre ellos `jrubiosainz/microduck-tug-cup7-rocm-*`, la serie `jrubiosainz/microduck-tug-rXXXX-*` (desde `r240` hasta `r1093`) y `rumezhak/microduck-tug-cup7-tug14-search-own`. La card explica que el límite de 100 entradas impuesto por el Hub obliga a dejar fuera los pasos más antiguos de la cadena, que quedan documentados en las cards de versiones anteriores.

## Capacidades

- Control de políticas en el entorno de simulación Tug of War de la Microduck Arena, como participante de la categoría de rating.
- Participación en *cup bouts* contra el campo de la copa, con un comportamiento descrito como idéntico, respuesta por respuesta, al de `tug-rating-v167`.
- Exportación en ONNX, según la etiqueta del repositorio.
- Publicación en formato de entrada de arena con tabla de procedencia de bouts y puntuación de rating en centímetros.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, *tool calling*, uso de agentes ni multilingüismo.

## Casos de uso

- Evaluación dentro de la Microduck Arena: la política puede cargarse como participante en la arena de simulación de Pollen Robotics para reproducir su puntuación de rating de 169,723121 cm y compararla con otras entradas del mismo *leaderboard*.
- Réplica de resultados de `tug-rating-v167`: al compartir red, el modelo sirve para verificar que un cambio de rating no altera el comportamiento en *cup bouts*, lo que resulta útil para auditar el procedimiento de puntuación de la arena.
- Punto de partida para *fine-tuning* por refuerzo: la card documenta que la red se obtuvo ajustando la última capa de un modelo previo y entrenando en siete ejecuciones consecutivas, de modo que este repositorio puede servir como inicialización para nuevas rondas de búsqueda.
- Estudio de linajes de modelos en el Hub: con más de cien entradas `base_model` y relación `merge`, el artefacto es un caso práctico para analizar cómo se documenta una cadena de derivaciones larga cuando se alcanza el límite de 100 referencias.
- Integración en pipelines de simulación con ONNX Runtime: el formato etiquetado `onnx` permite cargar la política en un *runtime* ONNX para ejecutar los bouts en local, sin depender del *Space* de la arena.
- Referencia metodológica para competiciones de *search-and-remix*: la tabla de ganancias por bout (0,00000 a 0,0004 cm) y la alternancia entre autores ilustra un esquema reproducible de búsqueda local cooperativa sobre grabaciones publicadas.
- Documentación de artefactos de solo simulación: sirve como ejemplo de *caveat* explícito en la model card ("not a controller for a real robot") para proyectos que publican políticas entrenadas en simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la puntuación de rating de la arena:

| Métrica | Valor |
|---|---|
| Rating de la arena | 169,723121 cm |
| Rating de `tug-rating-v167` (versión anterior del mismo autor) | 169,722966 cm |
| Rating de `jrubiosainz/microduck-tug-r1093 search remix` (líder al construir esta versión) | 169,723108 cm |
| Ganancia de la búsqueda local por bout | 0,00000 a 0,0004 cm |
| Rondas de RL frente al campo de la copa | 7 ejecuciones consecutivas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio figura con un tamaño de 0,0 GB y no se publican parámetros ni tamaño de los pesos ONNX.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al no conocerse el tamaño del modelo no puede confirmarse.
- Opciones de despliegue: ejecución en la Microduck Arena (Space de Pollen Robotics) y carga del artefacto ONNX mediante un *runtime* compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y *throughput* estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating | Relación con este modelo | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v168` | Entrada de rating (Microduck Arena) | 169,723121 cm | Este modelo | no disponible |
| `alinalabaz/microduck-tug-rating-v167` | Entrada de rating | 169,722966 cm | Misma red, procedencia de bouts anterior | no disponible |
| `jrubiosainz/microduck-tug-r1093` (search remix) | Entrada de rating | 169,723108 cm | Fuente de las rondas de la semilla 4 | no disponible |

No se dispone de información sobre otros modelos comparables fuera del ecosistema Microduck; no disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es solo para simulación y que no es un controlador para un robot real. No debe emplearse en hardware físico.
- El repositorio no contiene pesos utilizables más allá del contexto de la arena: el tamaño figura como 0,0 GB y las descargas son 0.
- La licencia no está declarada, por lo que no puede asumirse ningún permiso de uso comercial ni de redistribución.
- No hay información sobre sesgos, riesgos de alucinación ni limitaciones de contexto o idioma, porque el artefacto no es un modelo de lenguaje. Cualquier expectativa de capacidades textuales es infundada.
- La puntuación de rating es específica de la arena y de su procedimiento de medida en centímetros; no es comparable con métricas estándar de modelos de lenguaje ni de robótica.
- Dado que la red es idéntica a la de `tug-rating-v167`, la diferencia de comportamiento en *cup bouts* es nula; las diferencias observadas entre versiones provienen del procedimiento de rating, no de la política.
- El linaje de más de cien modelos base está truncado por el límite del Hub: la trazabilidad completa depende de las cards de versiones anteriores.
- El repositorio se creó y actualizó en un intervalo de 10 segundos el 2026-12-28, dentro de una cadena de publicación diaria automatizada, lo que conviene tener en cuenta al evaluar su estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v168
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado en la card: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base citado en la card: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Serie de modelos base de `jrubiosainz`: https://huggingface.co/jrubiosainz/microduck-tug-r1093-f01c0e15
- Repositorio hermano del mismo autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v167

# alinalabaz/microduck-tug-rating-v192

## Resumen

`alinalabaz/microduck-tug-rating-v192` es una política neuronal de simulación publicada por el usuario alinalabaz en Hugging Face, pensada exclusivamente como entrada para la competición de Tug of War de la Microduck Arena (un espacio de Hugging Face vinculado a Pollen Robotics). No es un modelo de lenguaje: su `pipeline_tag` es `robotics`, la librería declarada es `microduck` y los tags incluyen `microduck-policy`, `microduck-arena`, `onnx` y `robotics`. El modelo se describe explícitamente como "Simulation only" y el propio autor advierte de que "no es un controlador para un robot real".

La versión v192 es un refresco diario de la calificación (rating) del 29 de diciembre de 2026 y se presenta como un "remix": según la model card, solo cambian las cintas de rating ("rating tapes") respecto a la entrada anterior `tug-rating-v191`, mientras que la red subyacente es idéntica "respuesta por respuesta", de modo que en un combate de copa se comporta exactamente igual que v191. La puntuación declarada es de 169,726923 cm, ligeramente superior a los 169,726824 cm de v191 y a los 169,726887 cm del `tug-r1264 search remix` de jrubiosainz.

Su relevancia es acotada pero clara dentro de su nicho: documenta un flujo de trabajo de búsqueda local iterativa y ajuste fino por refuerzo (siete ejecuciones encadenadas contra el campo de la copa) sobre políticas heredadas de terceros, con un grafo de dependencias muy extenso (`base_model_relation: merge` con más de 100 entradas `base_model`). El tamaño del repositorio es de 0,0 GB y el modelo no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal para simulación robótica (librería `microduck`); topología concreta no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible; el tag `onnx` sugiere exportación a ONNX, sin detalle de precisión |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible |
| Formato de pesos | ONNX (según tag); no se detalla el resto de artefactos |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red más allá de señalar que es una política para la arena Microduck y que se exporta en ONNX. Sin embargo, sí detalla el proceso de construcción. La red subyacente se obtuvo mediante ajuste fino por refuerzo en siete ejecuciones consecutivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es el `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. Sobre esa base se añadieron mejoras de búsqueda local iterativa que, según la card, aportan ganancias de entre 0,00000 y 0,0016 cm por combate.

Los cinco combates de rating proceden de combates publicados por jrubiosainz y han sido refinados alternativamente por la búsqueda local del autor y la de DenRakEiw, cada uno partiendo de las cintas publicadas por el otro. La versión v192 mantiene la red de v191 sin cambios y solo sustituye las cintas de rating por más búsqueda local sobre los mismos combates. No se aportan datos de número de tokens, composición de dataset, RLHF ni DPO, que no aplican a este tipo de política.

## Capacidades

- Control de política en el entorno simulado de Tug of War de la Microduck Arena (combates y "cup bouts").
- Reproducción determinista del comportamiento de `tug-rating-v191` en combates de copa, según la propia model card.
- Exportación en formato ONNX, lo que facilita la integración en runtimes de inferencia estándar.
- Competición contra el campo de políticas de la arena, con puntuación expresada en centímetros.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: se sube el archivo como entrada de la competición Tug of War y se compara su rating (169,726923 cm) con el de otras políticas del mismo día, como `tug-rating-v191` o el `tug-r1264 search remix` de jrubiosainz.
- Línea base de ablación: al mantener la red idéntica a v191 y cambiar solo las cintas de rating, permite medir el efecto aislado de la búsqueda local adicional sobre la puntuación.
- Reproducción de experimentos de RL iterativo: quien investigue ajuste fino por refuerzo con encadenamiento de siete ejecuciones contra un campo fijo puede usar esta política como referencia documentada del procedimiento.
- Estudio de cadenas de "merge" y derivados en el Hub: el modelo sirve para ilustrar cómo se registran linajes muy largos (`base_model` con más de 100 entradas) y cómo se documenta su procedencia en la model card.
- Pruebas de integración con ONNX en pipelines de simulación: el artefacto ONNX puede cargarse en un runtime de inferencia para validar el bucle de simulación antes de incorporar la política a una arena.
- Auditoría de robustez de rating: al conocerse que los combates de rating provienen de terceros y han sido refinados por búsqueda local, es un caso útil para estudiar cuánto puede desplazarse una puntuación con cambios mínimos en las cintas.
- Experimentación docente sobre réplicas no oficiales: sirve como ejemplo de réplica de competición que debe quedar claramente etiquetada como "solo simulación" y no como controlador real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la puntuación de rating declarada en la model card, que se compara en la tabla siguiente con las cifras mencionadas en el propio texto:

| Política | Rating declarado (cm) | Red subyacente | Fecha de referencia |
|---|---|---|---|
| alinalabaz/microduck-tug-rating-v192 | 169,726923 | Igual que tug-rating-v191 | 2026-12-29 |
| alinalabaz/microduck-tug-rating-v191 | 169,726824 | Propia de v191 | Anterior a 2026-12-29 |
| jrubiosainz/tug-r1264 search remix | 169,726887 | No disponible | Líder al construir v192 |
| Otros modelos | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB, lo que indica artefactos de tamaño muy reducido, pero no se detallan parámetros ni precisión.
- GPU recomendadas: no disponible. Al tratarse de una política para simulación y estar exportada en ONNX, no requiere GPUs de centro de datos como A100 o H100 para el tamaño implícito del repositorio; no obstante, no hay datos para afirmarlo.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si se ejecuta en CPU o en GPU de consumo.
- Opciones de despliegue: carga mediante la librería `microduck` y el runtime ONNX; el modelo está pensado para la Microduck Arena de Hugging Face Spaces. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v192 | Política de simulación (ONNX) | No disponible | No aplica | Rating 169,726923 cm | No disponible | Pública en el Hub |
| alinalabaz/microduck-tug-rating-v191 | Política de simulación | No disponible | No aplica | Rating 169,726824 cm | No disponible | Pública en el Hub |
| jrubiosainz/tug-r1264 search remix | Política de simulación | No disponible | No aplica | Rating 169,726887 cm | No disponible | Pública en el Hub |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política de simulación | No disponible | No aplica | No disponible | No disponible | Pública en el Hub |
| DenRakEiw/microduck-songkran-duck-tug14 | Política de simulación | No disponible | No aplica | No disponible | No disponible | Pública en el Hub |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Sin licencia declarada en la información disponible, lo que impide asumir permisos para uso comercial o redistribución.
- No se declaran sesgos, idiomas ni restricciones de contenido, porque no aplican a una política de control.
- Riesgo de sobreajuste a las cintas de rating: la puntuación depende de combates concretos y de cintas refinadas por búsqueda local; el propio autor acota la mejora a 0,00000-0,0016 cm, por lo que las diferencias entre v191 y v192 son marginales.
- Comportamiento idéntico a v191 en combates de copa: la red es la misma "respuesta por respuesta", de modo que no cabe esperar cambios de estrategia, sólo de rating.
- Linaje muy complejo: más de 100 entradas `base_model` con relación `merge`, lo que dificulta la trazabilidad completa de los pesos.
- Ausencia total de datos técnicos de arquitectura, parámetros, cuantizaciones y requisitos de hardware en la información disponible.
- Repositorio sin descargas ni "likes" en el momento de la consulta: no hay evidencia externa de uso o validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v192
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base original: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Repositorio referenciado por la card (combates): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2

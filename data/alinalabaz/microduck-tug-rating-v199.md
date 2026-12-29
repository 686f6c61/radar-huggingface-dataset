# alinalabaz/microduck-tug-rating-v199

## Resumen
`microduck-tug-rating-v199` es una política neuronal para la competición Tug of War de la Microduck Arena, un entorno de simulación de robótica gestionado en Hugging Face Spaces por Pollen Robotics. La publica el usuario alinalabaz como entrada diaria de rating (actualización del 29 de diciembre de 2026) y se deriva por fusión de decenas de políticas previas de los usuarios jrubiosainz, rumezhak y DenRakEiw. El propio autor advierte que es un modelo "solo de simulación" y que no sirve como controlador de un robot real.

Su relevancia radica en que documenta un flujo de trabajo de optimización iterativa sobre un entorno de arena: cada versión mejora una métrica de distancia (cm) obtenida en combates de rating, y la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v198`. Eso convierte al modelo en un ejemplo de ingeniería de leaderboard más que en un modelo de lenguaje: el interés está en la metodología de búsqueda y fusión, no en capacidades generativas. No hay información sobre arquitectura, número de parámetros ni contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (según el tag `onnx`; el tamaño del repositorio es de 0,0 GB) |

Otros metadatos relevantes: librería `microduck`, pipeline `robotics`, etiquetas `microduck`, `microduck-policy`, `microduck-arena`, `robotics`, `onnx`. Relación con el modelo base: `merge`.

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna de la red (capas, dimensiones, tipo de transformer o de red de política). Lo que sí se detalla es el procedimiento de obtención: la red subyacente procede de `tug-rating-v198`, sin cambios, y el modelo se presenta como una "fusión" (remix) cuyos cinco combates de rating parten de los combates publicados por jrubiosainz (`tug-r1441 search remix`), mejorados por turnos mediante búsqueda local propia y de DenRakEiw.

Para el combate de copa, la política es una red ajustada por aprendizaje por refuerzo contra el campo de copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. No se indican volúmenes de datos, número de tokens, composición del dataset ni si hubo RLHF o DPO. La única cifra de rendimiento mencionada es la ganancia de la búsqueda local sobre la fuente de cada combate: entre 0,00000 y 0,0001 cm.

## Capacidades
- Política de control para el entorno simulado Tug of War de la Microduck Arena (pipeline `robotics`).
- Participación en combates de rating (cinco combates documentados) y en combates de copa.
- Ejecución en formato ONNX, coherente con el despliegue en Spaces de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documentan capacidades de control de robots reales; el autor lo excluye explícitamente.

## Casos de uso
- Evaluación comparativa en la Microduck Arena: servir como entrada de rating para medir la distancia (cm) obtenida en combates simulados frente a otras políticas publicadas.
- Línea base reproducible de fusión de políticas: al derivar por merge de un linaje largo y documentar cada fuente, permite auditar cómo evoluciona una métrica a lo largo de versiones (`v198`, `v199`, `r1441`, etc.).
- Experimentos de búsqueda local en entornos de simulación: el modelo ilustra un ciclo de búsqueda sobre parámetros de políticas ya publicadas, con ganancias medidas en el rango de 0,00000 a 0,0001 cm.
- Benchmark de pipelines de RL para robótica simulada: el ajuste por refuerzo en siete ejecuciones consecutivas contra un campo de copa sirve como caso de estudio de entrenamiento iterativo.
- Docencia y divulgación sobre modelos de política en Hugging Face: el uso de etiquetas, lineage `base_model` y relación `merge` es un ejemplo de trazabilidad de artefactos.
- Integración en herramientas de la comunidad microduck: al exportarse en ONNX, puede cargarse en los runners compatibles con la librería `microduck` para reproducir los combates documentados.
- No se recomienda su uso en robótica física ni en tareas fuera de la simulación descrita.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la distancia de rating: 169,757007 cm para este modelo, frente a 169,755894 cm de `tug-rating-v198` y 169,756997 cm de `tug-r1441 search remix` (el líder en el momento de construirlo).

| Modelo | Métrica de rating (cm) | Nota |
|---|---|---|
| `alinalabaz/microduck-tug-rating-v199` | 169,757007 | Este modelo |
| `alinalabaz/microduck-tug-rating-v198` | 169,755894 | Red subyacente idéntica |
| `jrubiosainz/microduck-tug-r1441` (search remix) | 169,756997 | Líder al construir este modelo |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de pesos de 0,0 GB sugiere que cabría en hardware muy modesto, pero no se confirma.
- Opciones de despliegue: formato ONNX y librería `microduck`; el autor menciona el entorno de la Microduck Arena en Hugging Face Spaces como destino de ejecución. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Relación con este modelo | Rating (cm) | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v199` | Política microduck (ONNX) | Este modelo | 169,757007 | no disponible |
| `alinalabaz/microduck-tug-rating-v198` | Política microduck | Red subyacente idéntica | 169,755894 | no disponible |
| `jrubiosainz/microduck-tug-r1441` (search remix) | Política microduck | Fuente de los combates de rating | 169,756997 | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política microduck | Punto de partida del ajuste por RL para copa | no disponible | no disponible |

Las diferencias de rating entre los tres primeros modelos son inferiores a 0,002 cm, por lo que la comparativa en rendimiento es marginal y debe interpretarse con cautela.

## Limitaciones y advertencias
- El autor declara explícitamente: "Simulation only" y "Not a controller for a real robot". No debe emplearse en robótica física.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribución.
- Idiomas no disponibles y ausencia total de capacidades lingüísticas: no es un modelo de lenguaje.
- Arquitectura, parámetros y contexto no documentados: imposible estimar requisitos de cómputo con precisión.
- Las ganancias de la búsqueda local son del orden de 0,0001 cm como máximo, lo que está por debajo de la precisión útil de la mayoría de evaluaciones; las mejoras entre versiones pueden ser ruido.
- La red subyacente es idéntica a la de `tug-rating-v198`, de modo que en combates de copa el comportamiento es exactamente el mismo; el cambio afecta solo a los combates de rating.
- El linaje depende de decenas de repositorios de terceros (jrubiosainz, rumezhak, DenRakEiw) cuyas licencias y condiciones no se detallan.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validación por la comunidad.
- Sesgos conocidos y riesgo de alucinación: no aplica en el sentido habitual, pero no hay información sobre sesgos de política ni sobre robustez fuera de la distribución de la arena.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v199
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base citado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-r1441-acd04831
- Modelo predecesor: https://huggingface.co/alinalabaz/microduck-tug-rating-v198

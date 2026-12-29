# alinalabaz/microduck-tug-rating-v194

## Resumen
`alinalabaz/microduck-tug-rating-v194` es una política neuronal para el modo Tug of War de la Microduck Arena, una competición en simulación organizada en torno al robot Microduck de Pollen Robotics. Lo publica el usuario alinalabaz en Hugging Face como entrada de arena, con la etiqueta de pipeline `robotics` y soporte de exportación a ONNX. El modelo combina una red de control (procedente de una cadena de ajuste por refuerzo sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`) con una tabla de rating específica de victorias y derrotas generada para la sesión del 29 de diciembre de 2026.

La relevancia de esta ficha es metodológica más que de producto: el avatar es un "remix" que sustituye únicamente las tablas de rating de la edición anterior (`tug-rating-v193`) por otras obtenidas a partir de los combates de rating de la semilla 4, partiendo del `tug-r1268 search remix` de jrubiosainz. El autor declara explícitamente que la red subyacente es idéntica a la de `v193` "respuesta por respuesta", de modo que en un combate de copa el comportamiento es exactamente el mismo y la única diferencia es la valoración declarada (169,727101 cm frente a 169,727024 cm de `v193` y 169,727073 cm del modelo líder en el momento de construirlo).

El repositorio tiene un tamaño de 0,0 GB y cero descargas y cero "likes" en el momento de la consulta, lo que indica un artefacto ligero de competición, no un modelo de propósito general. No hay información sobre parámetros, arquitectura interna, idiomas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para control robótico; etiqueta de librería `microduck`, pipeline `robotics`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona exportación a ONNX; no se detallan precisiones) |
| Idiomas soportados | no disponibles (modelo de control, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible en la información; el tag `onnx` sugiere formato ONNX, pero no se confirma el contenido del repositorio |

## Arquitectura y entrenamiento
No se publica la arquitectura interna de la red (capas, dimensión de las observaciones o de las acciones, tipo de red). Lo que sí se documenta es el linaje del entrenamiento: la red se obtuvo ajustando por refuerzo contra el conjunto de oponentes ("cup field") en siete ejecuciones sucesivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. No se indican número de tokens, composición de datos ni uso de RLHF o DPO, que no aplican a este tipo de política.

La parte específica de esta versión es la tabla de rating: los cinco "rating bouts" de la semilla 4 arrancan del `tug-r1268 search remix` de jrubiosainz y se han mejorado iterativamente mediante búsqueda local del autor y de DenRakEiw, partiendo cada uno de las grabaciones publicadas por el otro. La ganancia declarada de la búsqueda local sobre la fuente de cada combate se sitúa entre 0,00000 y 0,0006 cm, lo que da una idea de la granularidad de las mejoras perseguidas. El texto de la model card queda truncado en la información disponible, por lo que no se puede reconstruir el detalle completo de cada combate.

## Capacidades
- Control de un robot simulado Microduck en la tarea Tug of War (tirar del adversario) dentro de la Microduck Arena.
- Participación como entrada de competición: la tarjeta indica explícitamente que es "simulation only" y no un controlador para un robot real.
- Exportación a ONNX, según los tags del repositorio, orientada a la ejecución dentro del simulador o del entorno de la arena.
- Comportamiento idéntico al de `tug-rating-v193` en combates de copa, por reutilizar la misma red.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso
- Evaluación comparativa de políticas en la Microduck Arena: el modelo sirve como rival de referencia en combates de copa frente a otras entradas del espacio `microduck-arena`, con la ventaja de que su red coincide con la de `v193` y permite aislar el efecto de la tabla de rating.
- Investigación en ajuste por refuerzo sobre entornos de simulación: el linaje documentado (siete ejecuciones de RL encadenadas desde `tug-cup7-tug14-search-own`) permite reproducir y comparar estrategias de mejora incremental.
- Búsqueda local sobre políticas de control: la ganancia declarada por combate (0,00000 a 0,0006 cm) ofrece una referencia cuantitativa del retorno marginal de la búsqueda en esta tarea.
- Remezcla de artefactos de competición: el patrón de sustituir solo las tablas de rating manteniendo la red fija es reutilizable para publicar variantes sin reentrenar, siempre que se documente el origen de cada combate.
- Verificación de cadenas de fusión en el Hub: el modelo declara más de un centenar de entradas `base_model` con `base_model_relation: merge`, útil como caso de estudio de cómo se documenta la procedencia de pesos en modelos derivados.
- Integración en pipelines de simulación con ONNX: la exportación a ONNX permite cargar la política en entornos de inferencia estándar dentro del simulador, sin depender de frameworks de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado es la valoración de la arena: 169,727101 cm, frente a 169,727024 cm de `tug-rating-v193` y 169,727073 cm del `tug-r1268 search remix` de jrubiosainz, que era el líder cuando se construyó esta versión. No hay cifras de MMLU, HumanEval, GSM8K ni equivalentes, que además no aplicarían a una política de control.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y no se publican parámetros, de modo que no se puede calcular el consumo de memoria.
- GPU recomendadas: no disponible. No hay indicación de requisitos de GPU para la ejecución en la arena.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar ni descartar. Dado el tamaño nulo declarado del repositorio, es plausible que la inferencia sea muy ligera, pero no hay dato que lo respalde.
- Opciones de despliegue: el tag `onnx` apunta a ejecución mediante ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Rating declarado | Red | Licencia | Uso |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v194` (este) | Remix de `v193` | 169,727101 cm | Igual que `v193` | no disponible | Simulación |
| `alinalabaz/microduck-tug-rating-v193` | Versión anterior | 169,727024 cm | Base de la actual | no disponible | Simulación |
| `jrubiosainz/microduck-tug-r1268` (search remix) | Fuente de los rating bouts | 169,727073 cm | Distinta | no disponible | Simulación |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Origen del ajuste por RL | no disponible | Base del entrenamiento | no disponible | Simulación |

La diferencia entre las tres valoraciones citadas es inferior a una milésima de centímetro, por lo que la comparativa debe leerse como una jerarquía muy ajustada dentro de una misma familia de políticas.

## Limitaciones y advertencias
- Solo simulación: la model card advierte literalmente de que no es un controlador para un robot real; no debe transferirse a hardware físico sin validación previa.
- Sin licencia declarada: no se especifica licencia, por lo que no se puede asumir permiso de uso comercial ni redistribución; hay que consultar al autor antes de cualquier uso fuera de la arena.
- Red sin cambios: en combates de copa el comportamiento es idéntico al de `tug-rating-v193`, así que esta versión no aporta mejora de control, solo de valoración.
- Dependencia estricta del entorno: el rendimiento está definido frente al "cup field" de la Microduck Arena; fuera de ese conjunto de oponentes no hay garantía de comportamiento.
- Documentación incompleta: la model card está truncada en la información disponible, sin tamaño de red, arquitectura ni detalle completo de los cinco combates.
- Descargas y adopción nulas en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Riesgo de sobreajuste a la arena: siete ejecuciones de RL encadenadas contra un campo concreto de rivales pueden producir políticas muy especializadas que no generalicen a otras configuraciones del simulador.
- Sin datos de idioma, contexto ni cuantización: no procede evaluarlo como modelo de lenguaje ni asumir capacidades de ese tipo.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v194
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuente del ajuste por RL: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de la cadena de RL: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Versión anterior con la misma red: https://huggingface.co/alinalabaz/microduck-tug-rating-v193
- Semilla de los rating bouts: https://huggingface.co/jrubiosainz/microduck-tug-r1268-e7d95ad2

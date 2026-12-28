# alinalabaz/microduck-tug-rating-v151

## Resumen

`alinalabaz/microduck-tug-rating-v151` es una política entrenada por aprendizaje por refuerzo para la prueba de "Tug of War" del Microduck Arena, un entorno de simulación promovido por Pollen Robotics. La publica el usuario alinalabaz y se distribuye como exportación ONNX etiquetada como `microduck-policy` y `microduck-arena`, con `pipeline_tag: robotics`. El autor advierte de forma explícita de que es un modelo de simulación y no un controlador para un robot real.

El modelo es un remix de la red de `tug-rating-v150` (misma red, respuesta por respuesta) cuyos cinco combates de rating parten de la política `tug-r974 search remix` de jrubiosainz. La cadena de linaje incluye más de cien repositorios base (los modelos `microduck-tug-r*` de jrubiosainz, `microduck-songkran-duck-tug14` y `microduck-git-pull-force-v17*` de DenRakEiw, y `microduck-tug-cup7-tug14-search-own` de rumezhak), con relación `merge`.

Su relevancia es acotada pero concreta: sirve como referencia de rating reproducible en el leaderboard del arena (169,719871 cm en esta versión, frente a 169,719869 cm del líder del momento y 169,719722 cm de la versión anterior del propio autor), y permite estudiar cómo se encadenan búsquedas locales y remixes sucesivos en un entorno competitivo de simulación. Los datos de arquitectura, tamaño y contexto no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de red neuronal exportada a ONNX para el entorno Microduck Arena) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico simulado, sin interfaz de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según el tag `onnx` y la librería `microduck`) |
| Librería | microduck |
| Tarea (pipeline) | robotics |
| Relación con modelos base | merge |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, dimensiones, función de activación ni mecanismo de decisión). Lo que sí se documenta es el procedimiento de obtención: refinamiento por aprendizaje por refuerzo de la red ganadora de `tug-rating-v150`, sin cambios en la red en sí ("answer for answer"), y sustitución de los cinco combates de rating (semilla 4) por los correspondientes a la política `tug-r974 search remix` de jrubiosainz. Para los combates de copa, la política es una red ajustada por RL contra el campo de la cup7 en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada).

La cadena de remixes documentada refleja un ciclo iterativo entre autores: cada uno parte de las grabaciones publicadas por los demás y aplica búsqueda local, con una ganancia declarada de entre 0,00000 y 0,0005 cm por búsqueda sobre la base heredada. No se indican datos de entrenamiento supervisado, número de pasos RL, hiperparámetros ni composición de entornos de entrenamiento.

## Capacidades

- Generación de acciones de control en el simulador del Microduck Arena (modalidad Tug of War).
- Evaluación en combates de rating con semilla 4, trazable a la política base de cada combate.
- Evaluación en combates de copa (cup7) contra el campo de oponentes de esa competición.
- Reproducción determinista del comportamiento de `tug-rating-v150` en combates de copa, según declara el autor.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación reproducible en el leaderboard del arena: cargar la política en el espacio `microduck-arena` para obtener la puntuación de rating con semilla 4 (169,719871 cm) y compararla con otras entradas, sabiendo que la cadena de combates está documentada por fuente.
- Análisis de linaje y remixes: comprobar cómo evoluciona la puntuación entre `tug-rating-v150` (169,719722 cm), esta versión y la política líder `tug-r974 search remix` (169,719869 cm), útil para estudios de convergencia en búsqueda local sobre entornos simulados.
- Referencia de línea base para nuevas políticas: usar este modelo como oponente fijo en combates de copa, ya que el autor declara que se comporta exactamente igual que `tug-rating-v150` en ese récord.
- Pruebas de integración de la librería `microduck`: verificar que un pipeline de carga ONNX y ejecución de episodios funciona de extremo a extremo con una política publicada.
- Experimentos de RL comparativa: partir de este checkpoint como inicialización para reproducir las siete ejecuciones de ajuste contra el campo cup7 documentadas por el autor.
- Docencia o divulgación sobre evaluación competitiva en simulación: ejemplo real de un arena abierto con cientos de versiones encadenadas y métricas de puntuación explícitas.
- Auditoría de reproducibilidad: contrastar las tablas de fuente de cada combate publicadas por el autor con los repositorios base del linaje.

## Benchmarks y rendimiento

| Metrica | Valor | Comparacion |
|---|---|---|
| Rating (semilla 4) | 169,719871 cm | `tug-rating-v150`: 169,719722 cm; `jrubiosainz/tug-r974 search remix`: 169,719869 cm |
| Ganancia de búsqueda local declarada | 0,00000 a 0,0005 cm | sobre la base heredada por combate |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no son aplicables a este tipo de política).

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño, pero no se publica el tamaño exacto de los pesos.
- GPU recomendadas: no disponible. Por la naturaleza del artefacto (ONNX de una política de simulación), es razonable esperar ejecución en CPU, pero no está confirmado en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; no hay datos de memoria.
- Opciones de despliegue: la librería declarada es `microduck`; el uso previsto es el espacio `microduck-arena` de Hugging Face Spaces. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (semilla 4) | Relación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v151` | Política Microduck Arena | 169,719871 cm | remix | no disponible | pública en HF |
| `alinalabaz/microduck-tug-rating-v150` | Política Microduck Arena | 169,719722 cm | base de la red | no disponible | pública en HF |
| `jrubiosainz/microduck-tug-r974` (search remix) | Política Microduck Arena | 169,719869 cm | fuente de los combates | no disponible | pública en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política Microduck Arena | no disponible | base del ajuste de copa | no disponible | pública en HF |

No se dispone de comparativas con políticas de otras plataformas ni con modelos de lenguaje, al tratarse de una categoría distinta.

## Limitaciones y advertencias

- El autor indica explícitamente que es solo simulación y que no es un controlador para un robot real; no debe trasladarse a hardware físico sin validación.
- Licencia no disponible: no puede asumirse permiso de uso comercial ni de redistribución.
- Las ganancias de evaluación son marginales (del orden de 0,0002 cm frente a la versión anterior y 0,000002 cm frente al líder), por lo que la superioridad práctica es dudosa y probablemente ruido numérico.
- El modelo hereda el comportamiento exacto de `tug-rating-v150` en combates de copa; en ese récord no aporta mejora funcional.
- La cadena de linaje supera el límite de 100 entradas `base_model` del Hub, de modo que la trazabilidad completa depende de las tarjetas de versiones anteriores.
- Sin información sobre sesgos, alucinación, idiomas ni contexto más allá de lo indicado; las advertencias de este tipo no son aplicables a esta política.
- Metadatos incompletos: 0 descargas y 0 likes en el momento de la consulta, sin documentación técnica de la red.
- El procedimiento depende de los repositorios base de terceros y de la semilla 4; cualquier cambio en el entorno del arena invalida las comparaciones.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v151
- Espacio Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-r974-7c7898f3
- Modelo base de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de origen: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14

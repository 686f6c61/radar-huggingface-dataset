# jrubiosainz/microduck-tug-r554-d91676f3

## Resumen
`microduck-tug-r554-d91676f3` es una política neuronal de simulación publicada por el usuario `jrubiosainz` para el entorno Tug of War de la Microduck Arena, un espacio de Hugging Face asociado a Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot real: es una política entrenada y fusionada para competir en un benchmark de robótica simulada donde el objetivo medible es arrastrar una cuerda la mayor distancia posible en centímetros.

El modelo se distribuye en formato ONNX dentro del ecosistema `microduck` y etiquetado con los pipelines `robotics`, `microduck-policy` y `microduck-arena`. Se trata de una fusión (merge) de diecinueve modelos base publicados por varios autores (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit` y el propio `jrubiosainz`), sobre los que el autor aplica una búsqueda local de acciones para mejorar el resultado de cada combate de rating.

Su relevancia es experimental y acotada: documenta un método de refinamiento de bajo coste (rejugar combates en el simulador y aceptar cambios solo si mejoran la puntuación) que alcanza una media de 169.088581 cm en cinco semillas. El repositorio no ocupa espacio (0.0 GB reportados), no tiene descargas ni likes y fue creado el 27 de diciembre de 2026, por lo que debe considerarse un artefacto efímero de competición más que un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal en formato ONNX (librería `microduck`); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics (Microduck Arena, prueba Tug of War) |
| Tipo de artefacto | merge de 19 modelos base con búsqueda local de acciones |
| Hash SHA-256 de la política | `d91676f3ffc0e02fe210b28c94181579d6f836180080e0cc17c5510fbc336753` |
| Entorno de ejecución | Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 (Runner 5 de la Arena) |
| Uso previsto | exclusivamente simulación |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red (capas, dimensiones, función de activación ni tipo de entrada/salida). Lo único verificable es que se exporta como grafo ONNX y se ejecuta con ONNX Runtime sobre MuJoCo 3.10.0, lo que indica una política de control que produce acciones discretas o continuas por paso de simulación. El modelo es un merge: combina pesos de diecinueve repositorios base, con la relación `base_model_relation: merge` declarada en los metadatos.

El procedimiento de refinamiento descrito en la model card es una búsqueda local sobre la secuencia de acciones: los primeros 26 acciones de cada combate no se tocan, y las modificaciones se concentran cerca del final. Cada candidato se rejuega con el código propio de la Arena y solo se conserva si la puntuación mejora. La ganancia declarada por semilla es muy desigual: desde 0.000077 cm en la semilla 3 (169.19082 → 168.93782 con origen en `tug-rating-v88`) hasta 0.085908 cm en la semilla 2 (169.13251 → 169.21842 con origen en `tug-rating-v66`). En la semilla 5 el resultado es idéntico (168.55823 cm) y solo se ajustan 6 valores de acción. Para el resto de combates (todos los de copa) se usa la red de `microduck-tug-cup8-a66-g66-centre`, que es un ajuste de `alinalabaz` sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez sobre `DenRakEiw/microduck-songkran-duck-tug14`.

## Capacidades
- Control de política para la prueba Tug of War en la Microduck Arena, en entorno simulado MuJoCo.
- Generación de secuencias de acciones en formato ONNX, reproducible con ONNX Runtime.
- Rejuego determinista: dos procesos Linux x86_64 independientes en el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza, con recibo en `x86-replay-receipt.json`.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, tool calling ni capacidades de agente; los tags `microduck-policy` y `microduck-arena` delimitan su alcance.
- No es un controlador válido para un robot físico, según advierte explícitamente la propia model card.

## Casos de uso
- Investigación en optimización de políticas por búsqueda local: el repositorio sirve como ejemplo reproducible de refinamiento de bajo coste (ajuste de pocas acciones al final de la trayectoria) validado contra el simulador oficial.
- Reproducción de resultados en benchmarks de arena: con el SHA-256 publicado y el entorno fijado (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) se pueden replicar los cinco combates de rating en Linux x86_64.
- Análisis de sensibilidad a semillas: la tabla de cinco semillas permite estudiar cuánto varía la puntuación (168.55823 a 169.47047 cm) y qué proporción de la mejora aporta el merge frente a la búsqueda.
- Estudios de fusión de modelos de política: los diecinueve modelos base y la relación de merge facilitan analizar el efecto de combinar pesos de autores distintos en una misma tarea de control.
- Educación en evaluación en simulación: adecuado para docencia sobre la diferencia entre métricas de arena y capacidad generalizable en robótica.
- Referencia para diseño de pipelines ONNX de robótica: sirve de plantilla mínima de exportación y ejecución de una política ONNX en un simulador con aleatoriedad controlada por semilla.
- Registro histórico de inteligencia colectiva en Hugging Face: documenta cómo una comunidad de autores encadena ajustes (`tug14` → `cup7` → `cup8` → `rating`) sobre un mismo entorno.

## Benchmarks y rendimiento
La model card aporta resultados propios de la Arena: la distancia en centímetros alcanzada por combate de rating.

| Semilla | Resultado (cm) | Modelo base de partida | Puntuación base (cm) | Mejora de la búsqueda (cm) |
|---|---|---|---|---|
| 1 | 169.25797 | `alinalabaz/tug-rating-v88` | 169.19082 | 0.067145 |
| 2 | 169.21842 | `alinalabaz/tug-rating-v66` | 169.13251 | 0.085908 |
| 3 | 168.93782 | `alinalabaz/tug-rating-v88` | 168.93774 | 0.000077 |
| 4 | 169.47047 | `DenRakEiw/git-pull-force-v17zm-169009` | 169.46935 | 0.001121 |
| 5 | 168.55823 | `alinalabaz/tug-rating-v90` | 168.55823 | 0.0 |
| Media | 169.088581 | — | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio reporta 0.0 GB y el tamaño real del grafo ONNX no se indica.
- GPU recomendadas: no disponible; el autor valida sobre Linux x86_64 con ONNX Runtime 1.24.4 y numpy 2.4.1, sin especificar acelerador.
- Compatibilidad con GPU de consumo: no confirmada. Existen variantes del ecosistema etiquetadas ROCm (`jrubiosainz/microduck-tug-cup7-rocm-*`, `alexhegit/microduck-tug-rocm`), lo que sugiere que se ha probado ejecución en AMD, pero este repositorio concreto no lo documenta.
- Opciones de despliegue: ONNX Runtime sobre el runner de la Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles; solo se declara determinismo en la reproducción.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado (cm) | Mejora frente al base | Licencia |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r554-d91676f3` | Merge + búsqueda local | 169.088581 (media de 5 semillas) | Hasta 0.085908 cm | no disponible |
| `alinalabaz/microduck-tug-rating-v88` | Política de rating | 169.19082 (semilla 1) y 168.93774 (semilla 3) | Base de dos semillas | no disponible |
| `alinalabaz/microduck-tug-rating-v66` | Política de rating | 169.13251 (semilla 2) | Base | no disponible |
| `alinalabaz/microduck-tug-rating-v90` | Política de rating | 168.55823 (semilla 5) | Base | no disponible |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política de rating | 169.46935 (semilla 4) | Base | no disponible |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política de copa | no disponible | — | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de copa | no disponible | — | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política base | no disponible | — | no disponible |
| `alexhegit/microduck-tug-rocm` | Política base | no disponible | — | Apache-2.0 |

La comparativa se limita a los repositorios citados en la model card; no hay datos externos de benchmarks para situarlos frente a políticas de robótica de otras familias.

## Limitaciones y advertencias
- Solo simulación: la propia model card indica que no es un controlador para un robot real; cualquier extrapolación a hardware no está respaldada.
- Rendimiento sobreajustado a la arena: la búsqueda se valida únicamente con el código del simulador y con cinco semillas, con mejoras de fracciones de milímetro a centésimas de centímetro (mínimo 0.000077 cm, máximo 0.085908 cm), dentro del ruido esperable de una métrica sensible.
- Ambigüedad en la semilla 3: la tabla declara un resultado de 168.93782 cm partiendo de 168.93774 cm, mientras que el texto cita 169.19082 cm como origen de `tug-rating-v88`; conviene tomar el dato con cautela.
- Fusiones sin controles de contaminación: al ser un merge de diecinueve repositorios, no hay información sobre solapamiento de datos de entrenamiento entre las fuentes.
- Licencias: los modelos de `alinalabaz`, `DenRakEiw`, `rumezhak`, `GinDuck` y el propio `jrubiosainz` no declaran licencia; solo `alexhegit` figura como Apache-2.0. El autor no re-licencia esos trabajos y reconoce que no pidió permiso previo a los autores. Uso comercial no garantizado.
- Sesgos conocidos: no disponibles; sin datos sobre variedad de inicializaciones o condiciones de entorno más allá de las cinco semillas de rating.
- Reproducibilidad dependiente del entorno: la reproducción exige las versiones concretas de numpy, MuJoCo y ONNX Runtime y el runner 5 de la Arena; fuera de ese entorno los resultados podrían no coincidir.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competición, no un modelo respaldado por mantenimiento estable.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r554-d91676f3
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal para los combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Bases de rating citadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v88 · https://huggingface.co/alinalabaz/microduck-tug-rating-v66 · https://huggingface.co/alinalabaz/microduck-tug-rating-v90
- Base de la semilla 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Cadena de cupos: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own · https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Repositorio con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm

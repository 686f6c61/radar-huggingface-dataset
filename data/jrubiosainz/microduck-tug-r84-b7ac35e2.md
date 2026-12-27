# jrubiosainz/microduck-tug-r84-b7ac35e2

## Resumen
`jrubiosainz/microduck-tug-r84-b7ac35e2` es una política entrenada para la modalidad Tug of War de la Microduck Arena, un espacio de simulación de robótica en MuJoCo alojado en Hugging Face. El modelo lo publica el usuario `jrubiosainz` como una "search remix" que parte de las mejores políticas publicadas para cada semilla y aplica una búsqueda propia sobre las últimas acciones de cada combate (rating bout) para mejorar la puntuación.

De cada combate de rating, las primeras 26 acciones quedan intactas y solo se modifican unas pocas acciones cerca del final, que se revalidan con el código propio de la arena y se conservan si la puntuación mejora. El resultado es una media de 169,007072 cm entre las cinco semillas de rating. Todas las demás modalidades (incluidas las de copa) las juega la red de su modelo base `microduck-tug-cup8-a66-g66-centre`.

El interés actual está en el ecosistema Microduck Arena, donde la comunidad publica políticas derivadas por fine-tuning y merges sucesivos. Este repositorio documenta de forma explícita la cadena de dependencias y los resultados de cada semilla, con un recibo de replicación en Linux x86_64, pero no es un controlador para un robot real: solo funciona en simulación.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | política neuronal de control (red para simulación robótica MuJoCo); arquitectura interna exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; la política actúa por pasos de simulación) |
| Tipos de cuantizacion | no disponible (formato ONNX, cuantización no especificada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (los modelos base declarados no especifican licencia; solo el trabajo de `alexhegit` es Apache-2.0) |
| Formato de pesos | ONNX (inferencia con ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento
El artefacto es una política para la tarea Tug of War de Microduck Arena, ejecutada en MuJoCo 3.10.0 con ONNX Runtime 1.24.4 sobre numpy 2.4.1 en el runner Linux x86_64 de la arena (runner 5). El modelo procede de una cadena de merges y fine-tunings: parte de `DenRakEiw/songkran-duck-tug14`, pasa por `rumezhak/tug-cup7-tug14-search-own`, `alinalabaz/tug-cup8` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, entre otros, y combina veinte modelos base declarados con relación de merge.

El entrenamiento propiamente dicho combina fine-tuning de políticas existentes y una búsqueda de acciones sobre las trayectorias. La descripción del autor indica que cada combate de rating arranca del mejor combate publicado para esa semilla (por ejemplo, `git-pull-force-v17t-169007` para la semilla 1, `git-pull-force-v17b-169006` para la semilla 2, `tug-rating-v23` para la semilla 3, `git-pull-force-v17i-169006` para la semilla 4 y `git-pull-force-v17r-169007` para la semilla 5); la búsqueda ajusta valores de acción al final del combate (5, 0, 0, 0 y 34 valores en cada semilla, o una mejora de 0,000054, 0,000489, 0,000101 y 0,000000 cm según el caso) y se conserva si el replay con el código de la arena mejora la puntuación.

## Capacidades
- Control de política para la simulación Tug of War de la Microduck Arena.
- Regeneración reproducible de cinco combates de rating sobre las semillas 1 a 5, con los resultados documentados en la model card.
- Ejecución determinista verificada: dos procesos x86_64 separados en el runner de la arena produjeron los mismos resultados y la misma traza (recibo `x86-replay-receipt.json`).
- Reutilización de la red de `microduck-tug-cup8-a66-g66-centre` para el resto de combates, incluidas las modalidades de copa.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni soporte multilingüe.

## Casos de uso
- Evaluación de políticas en la Microduck Arena: el modelo sirve como candidato en la modalidad Tug of War para comparar puntuaciones medias con otras políticas publicadas.
- Reproducción de experimentos de búsqueda de acciones: el recibo de replicación y la descripción de los ajustes permiten comprobar cómo la búsqueda local sobre las acciones finales mejora la puntuación en cada semilla.
- Baseline para fine-tuning en robótica simulada: la cadena de merges y fine-tunings sucesivos sirve de punto de partida para experimentar con nuevas políticas derivadas.
- Investigación en optimización de políticas por búsqueda: los ajustes acotados a las últimas acciones (0 a 34 valores por semilla) son un caso de estudio de optimización local de bajo coste.
- Validación de pipelines de inferencia ONNX en robótica: el modelo permite comprobar el funcionamiento de un pipeline ONNX Runtime + MuJoCo en un entorno reproducible.
- Docencia y talleres de simulación: la simplicidad de la tarea Tug of War, con puntuaciones en centímetros por semilla, facilita explicar evaluación, merges de modelos y control en simulación.

## Benchmarks y rendimiento
Los datos de la model card son los resultados de la arena para cada semilla:

| Semilla | Puntuación (cm) | Origen del combate | Ajuste de la búsqueda |
|---|---|---|---|
| 1 | 169,05842 | `DenRakEiw/git-pull-force-v17t-169007` (169,05842 cm) | misma puntuación, 5 valores de acción ajustados |
| 2 | 169,12681 | `DenRakEiw/git-pull-force-v17b-169006` (169,12675 cm) | +0,000054 cm |
| 3 | 168,82380 | `alinalabaz/tug-rating-v23` (168,82331 cm), basado en `git-pull-force-v16-169004` | +0,000489 cm |
| 4 | 169,46836 | `DenRakEiw/git-pull-force-v17i-169006` (169,46826 cm) | +0,000101 cm |
| 5 | 168,55797 | `DenRakEiw/git-pull-force-v17r-169007` (168,55797 cm) | misma puntuación, 34 valores de acción ajustados |
| Media | 169,007072 | — | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Inferencia ejecutada en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 (runner 5 de la arena).
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el peso del fichero ONNX, pero el entorno de referencia es CPU.
- GPU recomendadas: no disponibles; no se indican requisitos de GPU ni se menciona aceleración CUDA o ROCm en la model card (aunque algunos modelos base de la cadena incluyen variantes `rocm`).
- Cabe en GPU de consumo: no se especifica; el patrón de ejecución del runner es CPU.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.24.4) y simulación en MuJoCo (3.10.0), con numpy 2.4.1; se emplea la librería `microduck`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r84-b7ac35e2` | no disponible | no aplica | media de 169,007072 cm en 5 semillas | no disponible | Hugging Face, ONNX |
| `DenRakEiw/microduck-git-pull-force-v17t-169007` | no disponible | no aplica | 169,05842 cm (semilla 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | no disponible | no aplica | 168,82331 cm (semilla 3) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-cup8` | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Diseñado exclusivamente para simulación: la model card advierte de que no es un controlador para un robot real.
- Los cambios de la búsqueda son marginales: en las semillas 1 y 5 la puntuación no mejora y en las restantes la ganancia es inferior a 0,0005 cm.
- Las primeras 26 acciones de cada combate no se modifican respecto a las políticas base; las mejoras dependen de ajustes casi exclusivamente finales.
- Licencias: los modelos base distintos de `alexhegit` no declaran licencia y el autor indica que no está relicenciando trabajo ajeno ni pidió permiso a los autores; si algún autor lo solicita, pide abrir una discusión en el repositorio. Uso comercial no está concedido de forma explícita.
- La creación y actualización del repositorio son del 26 de diciembre de 2026 y las descargas y likes son 0, por lo que no hay evidencia pública de uso en producción.
- No se dispone de información sobre sesgos, arquitectura de red detallada, tiempos de inferencia ni número de parámetros, lo que dificulta evaluar el modelo fuera de la arena.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r84-b7ac35e2
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de la cadena de copa: jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base de la cadena: DenRakEiw/microduck-git-pull-force-v17t-169007
- Modelo base de la cadena: alinalabaz/microduck-tug-rating-v23
- Modelo base de la cadena: rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base original de la cadena: DenRakEiw/microduck-songkran-duck-tug14
- Modelo base con licencia Apache-2.0: alexhegit/microduck-tug-rocm

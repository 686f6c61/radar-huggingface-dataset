# jrubiosainz/microduck-tug-r50-81602baf

## Resumen
`microduck-tug-r50-81602baf` es una política neuronal en formato ONNX publicada por el usuario de Hugging Face jrubiosainz, etiquetada como `microduck-policy` y `robotics`, y pensada exclusivamente para la competición Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje ni un controlador válido para un robot real: la model card lo declara explícitamente como "simulation only".

El modelo es un remix obtenido combinando el trabajo de varios autores (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit) y añadiendo sobre él un ajuste propio. En cada uno de los cinco "rating bouts" parte de la mejor puntuación publicada para esa semilla y aplica una búsqueda local que modifica un pequeño número de acciones al final de la secuencia, conservando el cambio solo si la puntuación mejora al reproducirlo con el código de la Arena.

Su relevancia es acotada: sirve como referencia de política entrenada y evaluada en un entorno MuJoCo concreto (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con resultados verificables y trazabilidad de revisiones. No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX para control robótico en simulación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; la model card no especifica cuantizaciones) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje) |
| Licencia | no disponible para el modelo; el trabajo de alexhegit es Apache-2.0; el resto de fuentes no declara licencia |
| Formato de pesos | ONNX (etiqueta `onnx`, librería `microduck`, pipeline `robotics`) |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura interna (tipo de red, número de capas, dimensiones de entrada y salida o parámetros). El repositorio tiene 0.0 GB de tamaño y la model card no describe el diseño de la red. La etiqueta `onnx` y la librería `microduck` indican que la inferencia se realiza mediante ONNX Runtime, y la evidencia de reproducción menciona un trace determinista y una huella SHA-256 del policy (`81602baf4f7d013dd70dc0ff2b2d5f879a3ea090a754d541aab33dff9c5e0c4d`).

El entrenamiento y su procedencia se describen como un merge (`base_model_relation: merge`) sobre veinte checkpoints de cinco autores distintos. Sobre esa base, el autor aplica una búsqueda de ajuste: cada rating bout arranca del mejor resultado publicado para su semilla y se modifican algunas acciones (por ejemplo, 146 valores de acción en el seed 2 o 8 en el seed 5), dejando intactas las primeras 26 acciones de cada bout. Los cinco bouts (semillas 1 a 5) puntúan 169.05822, 169.12675, 168.82380, 169.46831 y 168.55785 cm, con una media de 169.006988 cm. Todos los demás bouts, incluidos los de copa, los ejecuta la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades
- Control de política en simulación para la tarea Tug of War de la Microduck Arena (entorno MuJoCo).
- Ejecución determinista: dos procesos Linux x86_64 independientes en el runner 5 de la Arena producen los mismos cinco resultados y el mismo trace.
- Ajuste local verificable de acciones al final de cada bout, con reproducción sobre el código de la Arena.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe.
- No se ha publicado ninguna capacidad adicional fuera del dominio de la competición.

## Casos de uso
- Reproducción de resultados en la Microduck Arena: se carga la política ONNX en el runner con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 para verificar los cinco bouts y el trace con el hash SHA-256 indicado.
- Punto de partida para nuevas búsquedas de política: el autor documenta qué acciones se ajustaron en cada semilla, lo que permite continuar la búsqueda local desde este checkpoint como base.
- Benchmark interno de políticas Tug of War: la media de 169.006988 cm y las puntuaciones por semilla sirven como línea base cuantitativa frente a nuevas variantes.
- Auditoría de procedencia de merges: la model card y el fichero `NOTICE` listan cada fuente con su revisión exacta, útil para revisar la ascendencia de una política antes de publicar derivados.
- Integración en pipelines de evaluación automatizada de la Arena: el formato ONNX y la naturaleza determinista facilitan la ejecución repetible en entornos de CI con Linux x86_64.
- Estudio de ajuste fino supervisado en políticas de control: comparar el efecto de cambiar 8 o 146 valores de acción frente a las puntuaciones originales de cada fuente.
- Ensayo de políticas en competiciones de copa: los bouts de copa usan la red de `microduck-tug-cup8-a66-g66-centre`, por lo que este modelo no los cubre y no es una opción para esos escenarios.

## Benchmarks y rendimiento
La model card proporciona las puntuaciones por semilla en la Microduck Arena (no son benchmarks estándar de LLM). Se muestran a continuación:

| Bout | Puntuacion (cm) | Fuente de partida | Cambio aportado por esta busqueda |
|---|---|---|---|
| Seed 1 | 169.05822 | alinalabaz `tug-rating-v41` (169.05822) | +0.000006 cm |
| Seed 2 | 169.12675 | DenRakEiw `git-pull-force-v17b-169006` (169.12675) | misma puntuacion, 146 valores de accion ajustados |
| Seed 3 | 168.82380 | alinalabaz `tug-rating-v23` (168.82331) | +0.000489 cm |
| Seed 4 | 169.46831 | DenRakEiw `git-pull-force-v17i-169006` (169.46826) | +0.000054 cm |
| Seed 5 | 168.55785 | DenRakEiw `git-pull-force-v17l-169006` (168.55785) | misma puntuacion, 8 valores de accion ajustados |
| Media | 169.006988 | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; no se indica el tamaño del checkpoint ni los parámetros (el repo informa de 0.0 GB).
- GPU recomendadas: no disponible; es una política ONNX de inferencia en simulación, sin requisitos publicados de GPU.
- Ejecución en GPU de consumo: no se especifica; el entorno de evidencia usa dos procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.24.4) dentro del runner de la Microduck Arena.
- Latencia y throughput: no disponibles; el modelo ejecuta una secuencia de acciones por episodio y el trace es determinista, pero no se publican tiempos.

## Comparativa con modelos similares
No disponible. La información no permite una comparativa cuantitativa con otras políticas de Tug of War de la Arena más allá de los bouts de partida documentados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `microduck-tug-r50-81602baf` | no disponible | no disponible | media 169.006988 cm en 5 bouts | no disponible | Hugging Face (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v41` | no disponible | no disponible | 169.05822 cm (seed 1) | no disponible | Hugging Face (fuente de partida) |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | no disponible | no disponible | 169.12675 cm (seed 2) | no disponible | Hugging Face (fuente de partida) |
| `alinalabaz/microduck-tug-rating-v23` | no disponible | no disponible | 168.82331 cm (seed 3) | no disponible | Hugging Face (fuente de partida) |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el modelo no procesa lenguaje, por lo que no aplican sesgos lingüísticos, pero no se han analizado sesgos de comportamiento en el entorno de simulación.
- Riesgo de alucinación: no disponible en el sentido habitual; el riesgo aplicable es que la política actúe mal fuera de las condiciones simuladas, por lo que se declara "simulation only" y "not a controller for a real robot".
- Limitaciones de contexto o idioma: no aplica; no se especifica ninguna ventana de contexto ni idiomas.
- Restricciones de licencia: el modelo no declara licencia propia; al menos una fuente (alexhegit) es Apache-2.0 con texto incluido, mientras que el resto de fuentes no declara licencia. El autor indica que no se relicencia el trabajo de terceros y que no consultó a los autores antes de publicar. Para uso comercial habría que revisar el fichero `NOTICE` y la normativa aplicable a cada fuente.
- Caveat para producción: no hay evidencia de uso fuera de la Arena; el repositorio tiene 0 descargas y 0 likes, y la fecha de creación coincide con la de actualización (2026-12-26).
- El modelo solo reproduce los bouts de clasificación; los bouts de copa los juega la red de `microduck-tug-cup8-a66-g66-centre`.
- La mejora aportada en puntuación es marginal en tres de los cinco bouts (+0.000006 cm, +0.000054 cm, +0.000489 cm) y nula en dos, por lo que el rendimiento es prácticamente el de las fuentes originales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r50-81602baf
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuente `alinalabaz/microduck-tug-rating-v41`: https://huggingface.co/alinalabaz/microduck-tug-rating-v41
- Fuente `alinalabaz/microduck-tug-rating-v23`: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente `DenRakEiw/microduck-git-pull-force-v17b-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Fuente `DenRakEiw/microduck-git-pull-force-v17i-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Fuente `DenRakEiw/microduck-git-pull-force-v17l-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17l-169006
- Ficheros de evidencia citados: `x86-replay-receipt.json` y `NOTICE` en el repositorio del modelo.

# jrubiosainz/microduck-tug-r309-5bd273a5

## Resumen
`jrubiosainz/microduck-tug-r309-5bd273a5` es una política neuronal entrenada para la prueba de "Tug of War" del Microduck Arena, un entorno de simulación robótica publicado por Pollen Robotics en Hugging Face Spaces. El modelo pertenece a la familia Microduck y se distribuye con la librería `microduck` y el pipeline `robotics`, con pesos en formato ONNX. Su innovación principal no es arquitectónica, sino de búsqueda: parte de las mejores puntuaciones publicadas por otros autores (DenRakEiw, alinalabaz, rumezhak) para cada semilla y aplica un ajuste fino sobre un pequeño número de acciones al final de cada combate, conservando la mejora únicamente si la repetición con el código oficial del Arena da una puntuación superior.

El modelo logra una media de 169,011350 cm en la prueba de rating, con un rango de 168,55804 cm a 169,47001 cm en las cinco semillas. Es relevante para desarrolladores e investigadores que trabajen en control robótico por aprendizaje por refuerzo y en la reproducción de experimentos en entornos simulados, especialmente en el contexto de los rascacielos de políticas locales del Microduck Arena. Se trata explícitamente de una política para simulación y no de un controlador válido para un robot físico.

La ficha refleja que el dato técnico más destacado y verificable es el identificador SHA-256 de la política (`5bd273a5f6afd5e445a63d42b48e1161efba834a751784b004374fc34d47f43c`), que permite replicar los resultados en dos procesos Linux x86_64 independientes con NumPy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para política de control robótico (familia Microduck, detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de control robótico, sin procesamiento de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes declaran ausencia de licencia salvo el trabajo de alexhegit, que es Apache-2.0) |
| Formato de pesos | ONNX |

Datos adicionales disponibles: identificador de repositorio `jrubiosainz/microduck-tug-r309-5bd273a5`, biblioteca `microduck`, `pipeline_tag: robotics`, tamaño del repositorio 0,0 GB, fecha de creación y actualización 2026-12-27, descargas 0 y likes 0.

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red (número de capas, ancho, tipo de capa o función de activación). Lo que sí documenta es que se trata de una política discreta que emite acciones paso a paso en el entorno Tug of War del Microduck Arena, y que la variante presentada se obtiene mediante una búsqueda local sobre las acciones finales de cada combate. El entrenamiento base proviene de una cadena de modelos publicados por terceros: los pesos de `rumezhak/microduck-tug-cup7-tug14-search-own` (construido sobre `DenRakEiw/microduck-songkran-duck-tug14`) fueron ajustados por `alinalabaz` en `microduck-tug-cup8` y posteriormente por `jrubiosainz` en `microduck-tug-cup8-a66-g66-centre`. Esa red se usa para el resto de combates, es decir, todos los de tipo copa.

En cuanto al procedimiento de mejora, la model card indica que la búsqueda de `r309` modifica unas pocas acciones cerca del final de cada combate, las reproduce con el código oficial del Arena y conserva el cambio si la puntuación sube. Las 26 primeras acciones de cada combate no se tocan. Se conservan los resultados de las cinco semillas: semilla 1 (169,07238 cm, mejora de 0,000942 cm sobre el mejor publicado por DenRakEiw), semilla 2 (169,13251 cm, sin cambios sobre alinalabaz), semilla 3 (168,82381 cm, mejora de 0,000495 cm), semilla 4 (169,47001 cm, mejora de 0,000662 cm) y semilla 5 (168,55804 cm, con 25 valores de acción ajustados). No se documentan datos de entrenamiento, número de tokens, épocas, ni procesos de RLHF o DPO.

## Capacidades
- Control robótico simulado: genera acciones discretas paso a paso para la prueba Tug of War del Microduck Arena.
- Reproducibilidad verificada: el SHA-256 de la política y los resultados se validaron en dos procesos Linux x86_64 independientes.
- Ejecución mediante ONNX Runtime: los pesos se cargan y ejecutan con la librería `microduck` sobre ONNX, compatible con el ecosistema de despliegue de ONNX.
- Remezcla de políticas: la model card documenta explícitamente la trazabilidad de las fuentes base por semilla, indicando autor, identificador y puntuación de partida.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, agentes ni multilingüismo, al tratarse de una política de control para simulación.

## Casos de uso
- Reproducción de experimentos de aprendizaje por refuerzo: sirve para verificar resultados publicados en el Microduck Arena aplicando el SHA-256 de la política y la cadena de dependencias (NumPy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) para obtener las cinco puntuaciones documentadas.
- Búsqueda local sobre políticas: el procedimiento de ajustar unas pocas acciones finales y reproducir el combate puede trasladarse a otros entornos simulados para mejorar políticas existentes con bajo coste computacional.
- Referencia en competiciones de simulación robótica: la media de 169,011350 cm permite fijar un punto de partida cuantificado para futuras candidaturas en el Arena.
- Auditoría de trazabilidad de modelos derivados: el listado de 20 modelos base y la relación de fusión sirven para auditar el historial de fuentes y sus licencias.
- Investigación sobre cadenas de dependencia de políticas: la combinación de pesos de DenRakEiw, alinalabaz, jrubiosainz y rumezhak es un caso documentado de ensamblaje de redes de control.
- Despliegue en entornos de simulación ligeros: al publicarse en ONNX y ejecutarse con ONNX Runtime, puede integrarse en pipelines de validación automática en máquinas Linux x86_64 sin GPU dedicada documentada.

## Benchmarks y rendimiento
La model card proporciona los resultados oficiales de la prueba de rating del Microduck Arena para las cinco semillas reproducidas. A continuación se resume la tabla:

| Semilla | Puntuación (cm) | Origen de la base | Mejora de la búsqueda |
|---|---|---|---|
| Seed 1 | 169,07238 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm) | +0,000942 cm |
| Seed 2 | 169,13251 | alinalabaz `tug-rating-v66` (169,13251 cm) | 0 cm |
| Seed 3 | 168,82381 | alinalabaz `tug-rating-v23` (168,82331 cm) | +0,000495 cm |
| Seed 4 | 169,47001 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | +0,000662 cm |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm) | 25 acciones ajustadas, misma puntuación |
| **Media** | **169,011350** | — | — |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware
- VRAM estimada: no disponible en la documentación; el repositorio ocupa 0,0 GB y la ejecución se documenta con ONNX Runtime 1.24.4, por lo que la huella de memoria parece reducida, aunque no se cuantifica.
- GPU recomendadas: no disponibles.
- Cabida en GPU de consumo: no confirmada; la verificación se realizó en Linux x86_64 con procesador y ONNX Runtime, sin datos de GPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 con la librería `microduck` y el entorno de simulación MuJoCo 3.10.0.
- Latencia y throughput: no disponibles.
- Requisitos confirmados: Python con NumPy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, en Linux x86_64. Se recomienda el code runner 5 del Arena para replicar resultados.

## Comparativa con modelos similares
La información disponible no incluye comparativas de benchmark entre este modelo y alternativas de terceros, más allá de las puntuaciones heredadas que documenta la propia model card.

| Modelo | Tipo | Puntuación media documentada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r309-5bd273a5` | Política ONNX para Microduck Arena | 169,011350 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base para Microduck Arena | 169,13251 cm (semilla 2) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política base para Microduck Arena | 169,07144 cm (semilla 1) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política base para Microduck Arena | 169,46935 cm (semilla 4) | no disponible | Hugging Face |

## Limitaciones y advertencias
- El propio autor declara: "Simulation only" y "Not a controller for a real robot". No debe emplearse en robots físicos.
- Licencia no disponible: las fuentes declaran ausencia de licencia; solo el trabajo de alexhegit es Apache-2.0. No se relicencia el trabajo de los demás autores (Hugging Face Terms of Service, "Your Content"), y no se solicitó permiso previo a los autores originales; se recomienda contactar con ellos mediante el espacio de discusión del repositorio.
- No hay datos de sesgos ni riesgo de alucinación al no tratarse de un modelo lingüístico; sin embargo, la política puede fallar en contextos del entorno distintos a los combates documentados.
- La mejora sobre las bases es de décimas de milímetro (entre 0,000495 cm y 0,000942 cm en dos semillas) y nula en la semilla 5, donde se ajustan 25 acciones sin variación de puntuación; el margen de mejora es muy reducido.
- El resto de combates (los de tipo copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, no la red propia de este repositorio, por lo que el comportamiento completo depende de otro modelo con su propia licencia no disponible.
- La cadena de procedencia acumula 20 modelos base y modelos de fusión con licencias no declaradas, lo que complica la reutilización comercial.
- No hay información sobre número de parámetros, arquitectura o coste computacional, lo que limita el análisis de eficiencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r309-5bd273a5
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Bases principales citadas: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre, https://huggingface.co/alinalabaz/microduck-tug-rating-v66, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Ficheros de evidencia mencionados: `x86-replay-receipt.json` y `NOTICE` (en el repositorio del modelo)

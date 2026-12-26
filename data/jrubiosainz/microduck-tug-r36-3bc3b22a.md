# jrubiosainz/microduck-tug-r36-3bc3b22a

## Resumen

`microduck-tug-r36-3bc3b22a` es una política de control entrenada para la prueba de "Tug of War" de Microduck Arena, un entorno de simulación de robótica con robots tipo pato. Lo publica el usuario de Hugging Face `jrubiosainz` y se distribuye con la librería `microduck` y pesos en formato ONNX. No es un modelo de lenguaje: es una red de política que genera acciones de control a partir de observaciones del entorno simulado.

Técnicamente se trata de un merge que combina el resultado de búsquedas propias sobre políticas ya publicadas por otros autores (`alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit`) con la red de la política `microduck-tug-cup8-a66-g66-centre`. Su relevancia es acotada: es un remix de una competición de simulación, marcado explícitamente por el autor como "simulation only" y no apto como controlador de un robot real.

El modelo declara 5 combates de rating con una media de 169,006875 cm y un SHA-256 de política `3bc3b22a75c236ee5298e213843d69c3f2b141152feef29578e7d87e91667277`. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política de robótica para el entorno Microduck Arena; arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, no de texto) |
| Licencia | No disponible en el repositorio; el autor indica que ninguno de los modelos base declara licencia salvo `alexhegit` (Apache-2.0, texto incluido en `NOTICE`) |
| Formato de pesos | ONNX |
| Libreria | `microduck` |
| Pipeline | `robotics` |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la politica | `3bc3b22a75c236ee5298e213843d69c3f2b141152feef29578e7d87e91667277` |
| Relacion con modelos base | `merge` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no se indica el número de capas, el tipo de red, el tamaño de la entrada ni el número de acciones de salida. Se sabe que el modelo se exporta como grafo ONNX y se ejecuta con ONNX Runtime, y que fue entrenado o refinado mediante búsqueda sobre los pesos de políticas preexistentes.

El procedimiento de construcción es un merge entre 20 modelos base más una búsqueda propia sobre acciones concretas. Cada combate de rating parte del mejor resultado publicado para esa semilla y la búsqueda del autor modifica un número reducido de valores de acción cerca del final del combate, manteniendo intactas las primeras 26 acciones de cada uno. Los cambios solo se conservan si la repetición en el código de la Arena obtiene una puntuación mayor.

Los resultados de esa búsqueda sobre las cinco semillas son los siguientes:

| Semilla | cm | Origen del combate | Aportacion de la busqueda |
|---|---|---|---|
| Seed 1 | 169,05785 | `alinalabaz/tug-rating-v32` | Sin cambios |
| Seed 2 | 169,12675 | `DenRakEiw/git-pull-force-v17b-169006` | 107 valores de acción ajustados, misma puntuación |
| Seed 3 | 168,82380 | `alinalabaz/tug-rating-v23` sobre `DenRakEiw/git-pull-force-v16-169004` | +0,000489 cm |
| Seed 4 | 169,46824 | `DenRakEiw/git-pull-force-v17c-169006` | +0,000328 cm |
| Seed 5 | 168,55773 | `alinalabaz/tug-rating-v31` | 12 valores de acción ajustados, misma puntuación |

Media agregada: 169,006875 cm. El resto de combates del modelo (incluidos todos los de la fuzzy "cup") los juega la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de `alinalabaz` sobre `rumezhak/tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/songkran-duck-tug14`.

La evidencia de reproducibilidad la aporta el autor con dos procesos Linux x86_64 independientes ejecutados en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que produjeron los mismos cinco resultados y la misma traza, documentado en `x86-replay-receipt.json`.

## Capacidades

- Generación de acciones de control para el robot simulado en la prueba de Tug of War de Microduck Arena.
- Ejecución en tiempo real dentro del simulador Mujoco (MuJoCo 3.10.0) mediante ONNX Runtime.
- Reproducibilidad determinista: el autor aporta recibo de replay con trazas idénticas en dos procesos.
- Policy de rating: obtiene 169,006875 cm de media en las cinco semillas evaluadas.
- Policy de cup: los combates fuera del rating se resuelven con la red de `microduck-tug-cup8-a66-g66-centre`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multilingües o de visión. Es un controlador de baja dimensión orientado a una tarea concreta.

## Casos de uso

- Evaluación de políticas de competición: el modelo sirve como referencia o línea base en Microduck Arena para comparar políticas nuevas en las cinco semillas de rating, ya que el autor documenta las semillas, los tokens de resultado y la traza de replay.
- Reproducción de experimentos de búsqueda de políticas: sirve para validar pipelines de búsqueda por ajuste de acciones finales frente a las puntuaciones de partida documentadas (169,05785 cm, 169,12675 cm, etc.).
- Atribución y trazabilidad en merges de modelos: el repositorio incluye `NOTICE` con la revisión exacta de cada uno de los 20 modelos base, útil como ejemplo de procedimiento de merge trazable.
- Investigación sobre ensamblaje de políticas (policy merging) en robótica simulada: comparar una política de rating y una de cup bajo el mismo runtime ONNX permite estudiar el efecto de mezclar expertos por tarea.
- Pruebas de integración de ONNX Runtime en runners de competición: el autor documenta versiones exactas de numpy, MuJoCo y ONNX Runtime, lo que permite usar el repo como caso de test de compatibilidad en un runner Linux x86_64.
- Benchmark interno de un harness de evaluación: `x86-replay-receipt.json` es un ejemplo utilizable de recibo de ejecución determinista para diseñar tests de reproducibilidad en simuladores MuJoCo.
- Docencia o divulgación sobre competiciones de simulación: el modelo muestra el flujo completo (simulación, búsqueda, replay, ranking) sin necesidad de hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento es la puntuación de la competición de Tug of War:

| Metrica | Resultado |
|---|---|
| Seed 1 | 169,05785 cm |
| Seed 2 | 169,12675 cm |
| Seed 3 | 168,82380 cm |
| Seed 4 | 169,46824 cm |
| Seed 5 | 168,55773 cm |
| Media | 169,006875 cm |
| Aportacion media de la busqueda propia | +0,000163 cm (media de los cinco combates, cambios no nulos en Seeds 3 y 4) |

No hay tabla comparativa con otras políticas en la información disponible, aunque la propia model card identifica los modelos base como referencias superadas o igualadas en algunos casos.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 0,0 GB y no consta el número de parámetros; el peso en disco de un ONNX de política de MuJoCo suele ser del orden de kilobytes a megabytes, pero no se ha publicado.
- GPU recomendadas: no disponibles. El autor valida la ejecución en Linux x86_64 en CPU mediante ONNX Runtime 1.24.4 con numpy 2.4.1, sin mencionar GPU.
- Ejecución en GPU de consumo: no disponible; no se documenta soporte CUDA ni ROCm en esta model card, aunque entre los modelos base hay referencias a `rocm` (por ejemplo, `alexhegit/microduck-tug-rocm` y `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`).
- Opciones de despliegue: ONNX Runtime en Python (numpy 2.4.1, ONNX Runtime 1.24.4) dentro de MuJoCo 3.10.0, sobre el código de Microduck Arena en Hugging Face Spaces. No hay referencias a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El autor únicamente indica que dos procesos separados reproducen los mismos resultados en el runner 5 de la Arena.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r36-3bc3b22a` | Merge + búsqueda propia | 169,006875 cm (media de 5 semillas) | No disponible | Público en HF desde 2026-12-26 |
| `alinalabaz/microduck-tug-rating-v32` | Policy de rating | Mejor resultado base usado en Seed 1 (169,05785 cm) | No disponible | Público en HF |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Policy de rating | Mejor resultado base usado en Seed 2 (169,12675 cm) | No disponible | Público en HF |
| `alinalabaz/microduck-tug-rating-v31` | Policy de rating | Mejor resultado base usado en Seed 5 (168,55773 cm) | No disponible | Público en HF |

Los modelos base funcionan como comparables directos, ya que todos se evalúan con el mismo código de la Arena y en las mismas semillas. La comparativa con otras families (modelos de lenguaje o de otras tareas) no está disponible y no sería significativa dado el dominio.

## Limitaciones y advertencias

- Restricción de uso explícita: el autor indica literalmente "Simulation only" y "Not a controller for a real robot". No debe emplearse para controlar hardware físico.
- Licencias: los 20 modelos base, salvo `alexhegit/microduck-tug-rocm` (Apache-2.0, con texto incluido en `NOTICE`), no declaran licencia. El autor indica que no re-licencia el trabajo ajeno y que no pidió permiso previo a los autores; si algún autor objeta, debe abrir una discusión en el repositorio. Esto introduce riesgo legal en un uso derivado o comercial.
- Ausencia de licencia del propio repositorio: no se declara una licencia para esta ficha de modelo, por lo que no consta autorización explícita de uso comercial.
- Ishikawa/comunicación: el field de idioma está vacío y la pipeline es `robotics`; no procede evaluar sesgos lingüísticos ni de alucinación en el sentido de un LLM, pero sí existe riesgo de generalización limitada a las semillas evaluadas y de sobreajuste a las cinco trazas de rating.
- Cambios mínimos concentrados al final del combate: la búsqueda del autor solo modifica acciones cerca del final y deja intactas las primeras 26; la mejora es frágil (del orden de milésimas de centímetro en Seed 3 y Seed 4, y sin mejora efectiva en Seed 1 y Seed 5) y puede no transferir a cambios del simulador o a nuevas semillas.
- Los resultados de cup dependen de la red de `microduck-tug-cup8-a66-g66-centre`, no del merge completo; cualquier degradación de esa base afecta a este repositorio.
- No se documenta la arquitectura interna, el número de parámetros ni el tamaño real de los pesos (repo de 0,0 GB), lo que dificulta estimar costes de ejecución fuera del entorno de la Arena.
- Los resultados del autor proceden de dos procesos en un único runner (el 5); instalaciones en otras versiones de MuJoCo u ONNX Runtime no están validadas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r36-3bc3b22a
- Space de Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v32
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v31
- Modelo base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/alexhegit/microduck-tug-rocm
- Repositorio de la libreria `microduck`: no disponible

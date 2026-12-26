# jrubiosainz/microduck-tug-r38-c67e2574

## Resumen

`jrubiosainz/microduck-tug-r38-c67e2574` es una política de control para robótica simulada, entrenada para la competición Tug of War de la Microduck Arena de Pollen Robotics. Lo desarrolla el usuario de Hugging Face jrubiosainz como entrada en dicha competición, no como controlador para un robot físico. Se distribuye en formato ONNX y se etiqueta con el pipeline `robotics` y la librería `microduck`.

El modelo es un remix construido por fusión (`base_model_relation: merge`) de veinte políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Su entrenamiento no sigue un proceso convencional de preentrenamiento en texto: consiste en una búsqueda local sobre las acciones finales de cada combate ("bout") de evaluación, conservando los cambios solo cuando la puntuación medida en la propia Arena mejora. Las primeras 26 acciones de cada combate permanecen sin tocar.

Su relevancia es acotada pero concreta: documenta el estado del arte en una tarea de control de simulación específica, con evidencia reproducible (recepción `x86-replay-receipt.json` y SHA-256 de la política) y una media de 169,006909 cm en sus cinco combates de evaluación. No dispone de datos de arquitectura interna, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en formato ONNX; no se detalla la topología de la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de la simulación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | no disponible (los orígenes mezclados declaran licencias distintas; alexhegit es Apache-2.0, el resto no declara licencia y no se relicencia) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se proporciona la arquitectura interna de la red, ni el número de parámetros, ni la composición de los datos de entrenamiento. Lo que sí se documenta es el procedimiento de construcción: el modelo es una fusión de veinte políticas base, entre ellas `microduck-tug-rating-v33` de alinalabaz, `microduck-git-pull-force-v17b-169006` y variantes de DenRakEiw, `microduck-tug-cup7-tug14-search-own` de rumezhak, `microduck-songkran-duck-tug14` de DenRakEiw y `microduck-tug-rocm` de alexhegit.

El ajuste propio consiste en una búsqueda sobre un número reducido de valores de acción cerca del final de cada combate, validada mediante repetición en el código de la Arena. En las semillas 2 y 5 la puntuación no cambia pero se ajustan 107 y 14 valores de acción, respectivamente; en las semillas 1, 3 y 4 la mejora es de 0,000018, 0,000489 y 0,000328 cm. Todos los demás combates, incluidos los del torneo de copa, los ejecuta la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Control de política en simulación para la tarea Tug of War de Microduck Arena.
- Generación de acciones de control sobre las observaciones de la simulación, en formato ONNX.
- Ejecución reproducible: dos procesos independientes en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) sobre el runner 5 de la Arena produjeron los mismos cinco resultados y la misma traza.
- Especialización en una tarea muy concreta: no se documentan capacidades de razonamiento general, código, matemáticas, visión, tool calling, agentes, multilingüismo ni modo de pensamiento.
- Ajuste fino local de acciones finales de combate como técnica de mejora de puntuación.

## Casos de uso

- Evaluación comparativa en Microduck Arena: sirve como entrada de referencia para medir políticas rivales en la tarea Tug of War, ya que la propia Arena ejecuta el combate con su código y su runner.
- Reproducción de resultados de investigación en control: el repositorio incluye `x86-replay-receipt.json` y el SHA-256 de la política (`c67e257432b096db6704572eab6616fcbee03d1717f1d0c5491f613b9ae30694`), lo que permite validar la reproducibilidad de un experimento de fusión de políticas.
- Punto de partida para búsquedas locales adicionales: el método descrito (ajustar unas pocas acciones finales y conservar solo las mejoras) puede reutilizarse sobre esta política para intentar superar sus puntuaciones en las cinco semillas.
- Estudio de fusiones de modelos en entornos de simulación: con veinte modelos base documentados en la model card, es un caso práctico para analizar cómo se combinan políticas procedentes de autores distintos.
- Integración en pipelines de simulación con ONNX Runtime: al exportarse en ONNX, puede cargarse en un bucle de MuJoCo sin dependencias de un framework de aprendizaje profundo completo.
- Auditoría de licencias en modelos derivados: el repositorio incluye un `NOTICE` con las revisiones exactas de cada fuente, útil como ejemplo de trazabilidad de atribución en modelos fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son las puntuaciones de los cinco combates de evaluación en Microduck Arena:

| Combate (semilla) | Puntuacion (cm) | Origen y aportacion de la busqueda |
|---|---|---|
| Seed 1 | 169,05802 | Parte de `tug-rating-v33` de alinalabaz (169,05800 cm); la busqueda añade 0,000018 cm |
| Seed 2 | 169,12675 | Parte de `git-pull-force-v17b-169006` de DenRakEiw (169,12675 cm); misma puntuacion, 107 valores de accion ajustados |
| Seed 3 | 168,82380 | Parte del combate de `tug-rating-v23` de alinalabaz (168,82331 cm); la busqueda añade 0,000489 cm |
| Seed 4 | 169,46824 | Parte de `git-pull-force-v17c-169006` de DenRakEiw (169,46791 cm); la busqueda añade 0,000328 cm |
| Seed 5 | 168,55773 | Parte de `tug-rating-v31` de alinalabaz (168,55773 cm); misma puntuacion, 14 valores de accion ajustados |

Media de los cinco combates: 169,006909 cm.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere un artefacto de muy pequeño tamaño, pero no se publica el desglose de pesos.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no confirmada; el modelo se ha validado en CPU sobre Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin indicación de aceleración por GPU.
- Opciones de despliegue: ONNX Runtime sobre el código de Microduck Arena; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponible. Los únicos datos de entorno son las versiones de software del runner 5 de la Arena.

## Comparativa con modelos similares

No se dispone de una tabla comparativa propia; las alternativas conocidas son los modelos base citados en la model card, con los que este se fusiona y compite en la misma Arena.

| Modelo | Relacion con este modelo | Puntuacion documentada (cm) | Licencia |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v33` | Fuente de Seed 1 | 169,05800 | no declarada |
| `DenRakEiw/microduck-git-pull-force-v17b-169006` | Fuente de Seed 2 | 169,12675 | no declarada |
| `alinalabaz/microduck-tug-rating-v23` | Fuente de Seed 3 (sobre `git-pull-force-v16-169004`) | 168,82331 | no declarada |
| `DenRakEiw/microduck-git-pull-force-v17c-169006` | Fuente de Seed 4 | 169,46791 | no declarada |
| `alinalabaz/microduck-tug-rating-v31` | Fuente de Seed 5 | 168,55773 | no declarada |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Ejecuta todos los combates de copa | no disponible | no declarada |
| `alexhegit/microduck-tug-rocm` | Fuente del remix | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- Ámbito restringido: el propio autor advierte que es únicamente para simulación y "no es un controlador para un robot real". No debe usarse en un robot físico.
- Licencias: los orígenes mezclados no declaran licencia salvo alexhegit (Apache-2.0, cuya licencia se incluye). Ningún trabajo ajeno se relicencia aquí y el autor indica que no pidió permiso previo a los demás autores; cualquier objeción debe plantearse en la discusión del repositorio.
- Ausencia de especificaciones: no hay datos de arquitectura, parámetros, cuantización ni entrenamiento, lo que impide estimar coste de inferencia o requisitos de memoria de antemano.
- Mejoras marginales: la búsqueda añade como máximo 0,000489 cm sobre sus fuentes, y en dos semillas no mejora la puntuación, aunque cambia decenas de valores de acción. El beneficio real de la contribución propia es muy pequeño.
- Dependencia del entorno de evaluación: los resultados se han validado sobre el runner 5 de la Arena con versiones concretas de numpy, MuJoCo y ONNX Runtime; otras versiones o entornos pueden producir trazas distintas.
- No es un modelo de lenguaje: no tiene capacidades multilingües, de generación de texto ni de razonamiento general, por lo que no es comparable en las tareas habituales de evaluación de LLM.
- Sin garantías de generalización: el ajuste se hace sobre semillas concretas de la Arena y no se documenta comportamiento en semillas no observadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r38-c67e2574
- Microduck Arena (entorno de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `alinalabaz/microduck-tug-rating-v33`: https://huggingface.co/alinalabaz/microduck-tug-rating-v33
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-git-pull-force-v17b-169006`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Modelo base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm

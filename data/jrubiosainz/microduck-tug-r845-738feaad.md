# jrubiosainz/microduck-tug-r845-738feaad

## Resumen

`microduck-tug-r845-738feaad` es una política de control para robots simulados publicada por el usuario jrubiosainz dentro del ecosistema Microduck. Se trata de un modelo de la categoría *microduck-policy* y *microduck-arena* orientado a la competición Tug of War de la Microduck Arena, una arena de simulación gestionada en Hugging Face Spaces por Pollen Robotics. El modelo NO es un controlador para un robot físico: su propia model card indica explícitamente que es solo para simulación.

Técnicamente es un *remix* o fusión de políticas: sus pesos derivan de 20 modelos base de otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), con una relación `base_model_relation: merge`. La contribución propia es una búsqueda local que ajusta un número reducido de valores de acción cerca del final de cada *bout* (combate) de rating, manteniendo intactas las primeras 26 acciones de cada uno. El modelo se publica en formato ONNX y se ejecuta con la librería `microduck` sobre ONNX Runtime.

Su relevancia es acotada pero concreta: sirve como caso de estudio de optimización evolutiva o de búsqueda local sobre políticas de robótica simulada dentro de la Microduck Arena, y como referencia reproducible (incluye SHA-256 de la política y un recibo de repetición en dos procesos Linux x86_64 independientes). El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere que los pesos no están subidos o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de robótica ONNX; no se especifica si es MLP, transformer ni otro tipo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ONNX; no se detalla la precisión de los pesos) |
| Idiomas soportados | no aplicable (modelo de robótica, no de lenguaje) |
| Licencia | no disponible; las fuentes declaran que no relicencian a los autores originales, y la obra de alexhegit es Apache-2.0 |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB |
| SHA-256 de la politica | `738feaad46b1b51b6712b691337c61590e8653a1e5310b195fc29d89cbb81f40` |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la política (ni número de capas, ni tipo de red, ni dimensión de entrada/salida). Lo que sí se documenta es el procedimiento de entrenamiento o de construcción: el modelo es un *merge* de 20 políticas publicadas por otros autores, y su ajuste propio proviene de una búsqueda que modifica un pequeño número de valores de acción al final de cada *bout* de rating.

El proceso de búsqueda funciona así, según la model card: cada *bout* de rating parte del mejor resultado publicado para esa semilla concreta; la búsqueda cambia algunas acciones cerca del final del combate, lo reproduce con el código propio de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada *bout* nunca se tocan. Los cinco *bouts* de rating corresponden a las semillas 1 a 5, con puntuaciones de 169.71931, 169.23400, 169.62671, 170.29193 y 169.32160 cm, y una media de 169.638710 cm. En el caso de la semilla 5, la puntuación coincide con la fuente y la búsqueda solo ajusta 7 valores de acción.

El resto de *bouts*, incluidos todos los de tipo *cup*, se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez es un *fine-tuning* de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido sobre `songkran-duck-tug14` de DenRakEiw, con un pequeño ajuste adicional de jrubiosainz. No se documenta número de tokens, composición de datos, RLHF ni DPO, porque no aplica a este tipo de modelo.

La reproducibilidad se respalda con dos procesos Linux x86_64 separados ejecutados en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), que produjeron los mismos cinco resultados y la misma traza; el recibo está en `x86-replay-receipt.json`.

## Capacidades

- Generación de acciones de control para el entorno simulado Tug of War de la Microduck Arena, en formato ONNX ejecutable con la librería `microduck`.
- Reproducción determinista de resultados de *bout* en Linux x86_64 con ONNX Runtime, numpy y MuJoCo en versiones especificadas.
- Participación en dos modalidades de la Arena: *rating bouts* (semillas 1 a 5 con política propia) y *cup bouts* (delegados a la red de `microduck-tug-cup8-a66-g66-centre`).
- No soporta generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, function calling ni comportamiento de agentes: no es un modelo de lenguaje.
- No soporta capacidades multilingües ni thinking mode.
- No es un controlador para robot real; la model card excluye explícitamente su uso físico.

## Casos de uso

- Evaluación reproducible de políticas de robótica simulada: el modelo puede servir como referencia en experimentos de la Microduck Arena, dado que incluye SHA-256 de la política y un recibo de repetición en dos procesos independientes que confirma resultados idénticos.
- Estudio de búsqueda local sobre políticas intermedias: documenta un método concreto (modificación de acciones al final del combate con validación por re-ejecución) que se puede replicar como línea base en investigación sobre optimización evolutiva de controladores.
- Comparación de estrategias de *merge* de modelos: al derivar de 20 políticas base con relación `merge`, sirve para analizar cómo afecta la combinación de pesos de distintos autores en una misma tarea de control.
- Benchmark interno de la Arena: los cinco *rating bouts* con puntuaciones de 169.23400 a 170.29193 cm permiten usar el modelo como umbral cuantitativo para nuevas entradas en la competición Tug of War.
- Prueba de despliegue ONNX con `microduck`: útil para validar pipelines de inferencia con ONNX Runtime sobre MuJoCo dentro del conjunto de versiones indicado (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Reproducción de *cup bouts* mediante la red de `microduck-tug-cup8-a66-g66-centre`: permite ejecutar el resto de combates del modelo cuando la política principal no se usa directamente.
- Documentación de trazabilidad de licencias: el repositorio incluye un `NOTICE` con las revisiones exactas de cada fuente y el texto de la licencia Apache-2.0 de alexhegit, lo que permite auditar el origen de cada componente.

## Benchmarks y rendimiento

La única métrica documentada es la distancia de *bout* en la Microduck Arena:

| Semilla | Distancia (cm) | Fuente base | Incremento de la busqueda (cm) |
|---|---|---|---|
| Seed 1 | 169.71931 | `alinalabaz/tug-rating-v123` (169.71912) | 0.000191 |
| Seed 2 | 169.23400 | `alinalabaz/tug-rating-v66` (169.13251) | 0.101489 |
| Seed 3 | 169.62671 | `alinalabaz/tug-rating-v88` (168.93774) | 0.688970 |
| Seed 4 | 170.29193 | `alinalabaz/tug-rating-v116` (169.47455) | 0.817382 |
| Seed 5 | 169.32160 | `alinalabaz/tug-rating-v130` (169.32160) | 0.0 (7 valores de acción ajustados) |
| **Media** | **169.638710** | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y no se detalla la precisión de los pesos ONNX; en todo caso, el tamaño de una política de este tipo suele ser muy reducido, pero no hay dato confirmado.
- GPU recomendadas: no especificadas. La evidencia de ejecución documentada proviene de dos procesos Linux x86_64, lo que indica ejecución en CPU con ONNX Runtime y MuJoCo.
- Cabida en GPU de consumo: no se indica restricción ni se menciona GPU alguna; el pipeline es `robotics` sobre ONNX.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, según el entorno exacto de la Arena. No se listan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r845-738feaad` | no disponible | no aplica | 169.638710 cm (media de 5 ratings) | no disponible; no relicencia fuentes ajenas | ONNX en Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | no disponible | no aplica | 169.71912 cm (seed 1) | no disponible | ONNX en Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | no disponible | no aplica | 169.13251 cm (seed 2) | no disponible | ONNX en Hugging Face |
| `alinalabaz/microduck-tug-rating-v116` | no disponible | no aplica | 169.47455 cm (seed 4) | no disponible | ONNX en Hugging Face |

La comparativa se limita a las políticas fuente de las que parten los *rating bouts*, ya que no consta la existencia de modelos comparables de otra familia en la información disponible.

## Limitaciones y advertencias

- El modelo es solo para simulación: la model card afirma que no es un controlador para un robot real. No debe desplegarse en hardware físico.
- La licencia no está disponible. Varias fuentes declaran no tiene licencia; el autor indica que no relicencia el trabajo de los autores originales y que no les consultó antes de publicar la entrada. Si algún autor original objeta, pide abrir una discusión en el repositorio.
- El repositorio pesa 0.0 GB, lo que puede indicar que los pesos ONNX no están incluidos o son inexistentes; conviene verificar antes de usarlo en producción.
- La contribución propia es muy pequeña en algunos *bouts* (0.000191 cm en la semilla 1) y el rendimiento depende en gran medida de las políticas base de terceros.
- El modelo solo está validado en el entorno exacto de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, Linux x86_64). Cambios de versión o de plataforma pueden alterar los resultados.
- No hay documentación arquitectónica, ni de parámetros, ni de cuantización; auditar su comportamiento interno no es posible con la información pública.
- No aplica sesgo idiomático ni riesgo de alucinación en el sentido habitual, pero tampoco hay métricas de generalización más allá de las cinco semillas de *rating* documentadas.

## Enlaces

- Repositorio principal: https://huggingface.co/jrubiosainz/microduck-tug-r845-738feaad
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base directo del *cup*: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base `tug-cup7-tug14-search-own` de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `songkran-duck-tug14` de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base Apache-2.0 de alexhegit: https://huggingface.co/alexhegit/microduck-tug-rocm
- Políticas de alinalabaz citadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v123 , https://huggingface.co/alinalabaz/microduck-tug-rating-v66 , https://huggingface.co/alinalabaz/microduck-tug-rating-v88 , https://huggingface.co/alinalabaz/microduck-tug-rating-v116 , https://huggingface.co/alinalabaz/microduck-tug-rating-v130

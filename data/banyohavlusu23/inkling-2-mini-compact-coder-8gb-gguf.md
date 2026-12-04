# banyohavlusu23/Inkling-2-Mini-Compact-Coder-8GB-GGUF

## Resumen

Inkling-2-Mini-Compact-Coder-8GB es una cuantizacion GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario banyohavlusu23, orientada a ejecutar un modelo de codigo y uso agentico integramente en una GPU de 8 GB de VRAM manteniendo una ventana de contexto de 128K tokens. El paquete incluye dos artefactos: el modelo cuantizado en formato UD-IQ1_S con poda de expertos (de 128 a 100 por capa) y un adaptador LoRA de rango 16 entrenado sobre las propias soluciones del modelo base a problemas de Codeforces del dataset deepmind/code_contests.

El problema que resuelve es concreto: los modelos MoE de gran tamano no caben en GPUs de consumo, y las cuantizaciones agresivas degradan la calidad en tareas de edicion de codigo multiarchivo. Esta version combina una cuantizacion de muy baja precision con un LoRA de atencion que recupera parte de la capacidad perdida, segun las mediciones del autor, pasando de 6/15 a 12/15 tareas de edicion de repositorio completadas correctamente frente al mismo modelo sin el adaptador.

La relevancia actual esta en que demuestra un patron de despliegue para agentes de codigo locales: 6,33 GB de pesos, KV cache q4_0, 145 tok/s de lectura de prompt y 49 tok/s de generacion corta en una RTX 4060 Laptop. La licencia es Apache 2.0 y los pesos se distribuyen en formato GGUF para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la del modelo base Inkling-2-Mini); cuantizacion GGUF con poda de expertos 128 a 100 por capa |
| Parametros totales | 8.749.056 (dato de safetensors del repo); el modelo base es MoE, tamano total no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K), verificado por el autor con KV cache q4_0 en 8 GB |
| Tipos de cuantizacion | UD-IQ1_S (Unsloth) con poda de expertos; KV cache q4_0; LoRA en GGUF separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo 6,33 GB) + LoRA GGUF (17,5 MB) para llama.cpp `--lora` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es una arquitectura Mixture of Experts segun los tags y la model card; esta version parte de la cuantizacion UD-IQ1_S de Unsloth y aplica una poda de expertos guiada por la energia del imatrix de codigo: se conservan 100 de los 128 expertos por capa, dejando el resto de tensores sin modificar. El resultado son 6,33 GB de pesos que caben en 8 GB de VRAM junto con una KV cache q4_0 de 128K tokens, con un pico medido de 7.869 MiB sin desbordar a memoria del sistema.

El LoRA es de rango 16 y alpha 32, aplicado solo a las proyecciones de atencion (q, k, v, output y gate), y se entreno sobre los pesos ya cuantizados, no sobre el modelo en alta precision. El dataset son 209 soluciones generadas por Inkling-2-Mini (UD-Q8_K_XL) a problemas de Codeforces de deepmind/code_contests, filtradas para conservar unicamente las que pasaban los tests del problema: 323K tokens en total, con los tokens especiales preservados. Entrenamiento de 1 epoca (105 pasos), learning rate 5e-5 con warmup y decaimiento lineal, longitud maxima 5.120. El LoRA se distribuye como archivo separado porque sus cambios de peso son menores que un paso de cuantizacion de los tensores de atencion y se perderian al fusionar y recuantizar.

## Capacidades

- Generacion de codigo en ingles, con enfasis en resolucion de problemas de programacion competitiva y edicion de repositorios.
- Edicion de codigo multiarchivo: devuelve los archivos modificados completos a partir de la tarea y el contenido del repositorio.
- Uso agentico nativo con formato de tool calling propio de Inkling: `list_files`, `read_file`, `write_file`, `search` y `run_tests`, hasta 14 turnos por tarea.
- Razonamiento multi-paso en bucles de agente con ejecucion de tests como realimentacion.
- Contexto largo efectivo: edicion de un repositorio de 114K tokens resuelta 3/3 en las pruebas del autor.
- Modo de esfuerzo configurable (low, medium) que modula el presupuesto de razonamiento.
- Capacidades multilingues limitadas al ingles segun la model card.
- Sin soporte declarado de vision ni audio.

## Casos de uso

- Agente de correccion de bugs en local: el modelo opera sobre un repositorio con las herramientas `read_file`, `search` y `run_tests`, aplica parches y valida con la suite de tests; en la prueba del autor resolvio 17/20 tareas de sandbox en 21 minutos en una RTX 4060 Laptop.
- Asistente de edicion multiarchivo en el IDE: recibe la descripcion de la tarea mas los archivos relevantes y devuelve cada archivo modificado, lo que encaja con pipelines de revision de codigo donde se necesita el contenido completo y no un diff parcial.
- Refactorizaciones sobre ficheros grandes: con 128K de contexto puede cargar modulos extensos o varios archivos de un mismo paquete y mantener coherencia entre ellos, como demuestra la tarea de edicion de 114K tokens resuelta 3/3.
- Generacion de tests y parches en CI/CD: integrado via llama-server con `--jinja` para plantillas de tool calling, puede ejecutarse como paso de un pipeline que propone cambios y los valida contra la suite antes de abrir una pull request.
- Entorno de aprendizaje y practica de programacion competitiva: resuelve problemas estilo AtCoder con un presupuesto de 16K tokens por respuesta (10/52 en los problemas mas recientes y 22/38 en los antiguos, segun el autor).
- Despliegue en portatiles y estaciones con GPU de 8 GB: al caber integramente en una RTX 4060 Laptop con KV cache q4_0, permite agentes de codigo sin conexion ni coste de API.
- Prototipado de agentes con herramientas propias: el formato de tool calling y el bucle de hasta 14 turnos sirven de base para experimentar con agentes que ejecutan comandos y leen resultados.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion (no son benchmarks oficiales del modelo base). Edicion de repositorio: 5 tareas x 3 intentos, esfuerzo low, temperatura 0.7, 128K de contexto, misma RTX 4060 Laptop.

| Modelo | Tamano | Completadas | Tests ocultos | Edicion 114K | tok/s (corto / largo) |
|---|---:|---:|---:|---:|---|
| Compact-Coder-8GB (este) | 6,33 GB | 12/15 | 99/111 | 3/3 | 46 / 26 |
| Unsloth UD-IQ1_S | 7,76 GB | 10/15 | 88/111 | 3/3 | 31 / 21 |
| ISTA-DASLab GSQ-RCO IQ2_S | 8,98 GB | 10/15 | 91/111 | 3/3 | 30 / 22 |
| drofn 8GB-64K | 6,62 GB | 8/15 | 70/111 | 3/3 | 47 / 26 |
| Este modelo sin el LoRA | 6,33 GB | 6/15 | 80/111 | 3/3 | 50 / 27 |

Agente con tool calling nativo: 20 repositorios de sandbox, un intento, esfuerzo medium.

| Modelo | Tamano | Resueltas | Multiarchivo | Correccion de bugs | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Compact-Coder-8GB (este) | 6,33 GB | 17/20 | 6/6 | 11/14 | 21 min |
| ISTA-DASLab GSQ-RCO IQ2_S | 8,98 GB | 19/20 | 6/6 | 13/14 | 26 min |
| Unsloth UD-IQ1_S | 7,76 GB | 17/20 | 5/6 | 12/14 | 31 min |
| drofn 8GB-64K | 6,62 GB | 16/20 | 6/6 | 10/14 | 24 min |
| Este modelo sin el LoRA | 6,33 GB | 15/20 | 5/6 | 10/14 | 37 min |

Programacion competitiva (estilo LiveCodeBench, AtCoder), una respuesta por problema, presupuesto de 16.384 tokens, temperatura 0.6, esfuerzo medium.

| Configuracion | 52 problemas recientes | 38 problemas antiguos |
|---|---:|---:|
| Con LoRA | 10 | 22 |
| Sin LoRA | 10 | 23 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 6,33 GB de pesos; pico medido de 7.869 MiB con contexto de 128K y KV cache q4_0 en una RTX 4060 Laptop de 8 GB, sin desbordamiento a memoria del sistema.
- GPU recomendadas: RTX 4060 Laptop (8 GB) como objetivo de diseno; cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, 3070, 4060 Ti, 4070) puede ejecutarlo con margen si se reduce el contexto o se usa una KV cache mas agresiva.
- Cabe en GPU consumer: si, con 8 GB de VRAM usando `-ngl 99`, `-fa on`, `-ctk q4_0 -ctv q4_0` y `-ub 16`.
- Despliegue: llama.cpp b12843 o superior con `--lora` y `--jinja`; Ollama mediante Modelfile con `FROM` y `ADAPTER`; llama-server para exposicion como API.
- Rendimiento medido por el autor en RTX 4060 Laptop: lectura de prompt de 127K a 145 tok/s; generacion de 49 tok/s en contexto corto y 25 tok/s a 127K. La carga del LoRA cuesta entre un 5 y un 10 por ciento de velocidad.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Edicion de repositorio | Agente | Licencia |
|---|---:|---|---|---|---|
| Compact-Coder-8GB (este) | 6,33 GB | 128K | 12/15 | 17/20 | Apache 2.0 |
| Unsloth UD-IQ1_S (mismo base) | 7,76 GB | 128K | 10/15 | 17/20 | Apache 2.0 (heredada) |
| ISTA-DASLab GSQ-RCO IQ2_S (mismo base) | 8,98 GB | 128K | 10/15 | 19/20 | Apache 2.0 (heredada) |
| drofn 8GB-64K (mismo base) | 6,62 GB | 64K | 8/15 | 16/20 | Apache 2.0 (heredada) |

Las tres alternativas son cuantizaciones del mismo modelo base Inkling-2-Mini, por lo que la comparacion mide el efecto de la estrategia de cuantizacion y del LoRA, no diferencias de arquitectura. No se dispone de datos de benchmarks frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente el idioma `en`; el rendimiento en castellano no esta evaluado.
- La cuantizacion UD-IQ1_S es de muy baja precision (1 bit efectivo en la mayor parte de tensores); la calidad fuera de tareas de codigo puede degradarse de forma notable respecto al modelo base.
- La poda de expertos de 128 a 100 por capa es irreversible y elimina capacidad del modelo original; no se han publicado evaluaciones de su impacto en tareas generales.
- Los benchmarks presentados son mediciones del autor sobre un conjunto propio de tareas y una unica GPU; no son comparables con resultados de terceros ni con evaluaciones estandar.
- El LoRA no mejora la resolucion de problemas de programacion competitiva (10 frente a 10 y 22 frente a 23) y en el 75 por ciento de los problemas mas recientes el modelo agota el presupuesto de 16K tokens sin terminar.
- Riesgo de alucinacion en APIs y firmas de funciones no presentes en el repositorio; conviene validar los cambios con tests antes de aceptarlos.
- El adaptador LoRA debe cargarse como archivo separado; fusionarlo y recuantizar elimina la mayor parte de su efecto.
- Requiere llama.cpp b12843 o superior y el flag `--jinja` para el formato de tool calling; versiones anteriores pueden romper el bucle de agente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados publicados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (deepmind/code_contests) tienen sus propias condiciones que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/banyohavlusu23/Inkling-2-Mini-Compact-Coder-8GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/deepmind/code_contests
- Cuantizacion de origen (Unsloth UD-IQ1_S): no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada

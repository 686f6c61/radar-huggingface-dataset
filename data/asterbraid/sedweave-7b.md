# asterbraid/sedweave-7b

## Resumen

Sedweave 7B es un ajuste fino LoRA del modelo Qwen2.5-Coder-7B-Instruct especializado en una tarea muy concreta: traducir una peticion en ingles de procesamiento de texto, junto con una entrada representativa, a un unico comando `sed` ejecutable. Lo desarrolla el usuario asterbraid y se distribuye con licencia Apache 2.0. El modelo no pretende ser un asistente general, sino un generador de comandos de shell fiable y offline para automatizacion de texto en entornos locales.

La relevancia practica esta en su contrato de salida estricto: emite un comando `sed` desnudo, sin nombre de fichero, pipeline, Markdown ni explicaciones, lo que facilita su integracion en scripts y pipelines. Frente al modelo base, que obtiene un 0% de acierto en los conjuntos reales evaluados, Sedweave 7B alcanza un 92,9% de validez y un 59,5% de correccion exacta en el conjunto de desarrollo real, y un 97,3% de validez con un 64,9% de correccion en el conjunto congelado.

El modelo tiene 7.615.616.512 parametros, se distribuye en safetensors y GGUF (Q4_K_M y Q8_0), y esta pensado para inferencia local sin clave de API. Su tamano y su naturaleza especializada lo sitúan como una herramienta de nicho para desarrolladores y administradores de sistemas que quieren automatizar transformaciones de texto con `sed` de forma verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (BF16), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Sedweave 7B parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de la familia Qwen2, y se entrena mediante LoRA con rango 32, alpha 64 y dropout 0.05, aplicado a las proyecciones de atencion y MLP. Tras el entrenamiento, el adaptador se fusiona en los pesos ordinarios de Transformers para permitir inferencia local offline. El entrenamiento usa una epoca con decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia 1024, con optimizacion en FP32 por estabilidad numerica y exportacion en BF16.

El conjunto de datos combina 30.600 filas sinteticas (generadas por gramatica a partir de 34 familias de tareas) y 942 repeticiones de 157 ejemplos reales de entrenamiento procedentes de preguntas de Stack Overflow disjuntas. Cada comando de referencia del dataset se ejecuto con GNU sed sobre dos entradas, lo que aporta una verificacion de ejecucion real. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares peticion-entrada-comando.

## Capacidades

- Generacion de comandos `sed` a partir de una peticion en ingles y una entrada de ejemplo.
- Contrato de salida estricto: un unico comando `sed` sin nombre de fichero, pipeline, Markdown ni explicacion.
- Verificacion de ejecucion: los comandos generados se pueden ejecutar con GNU sed y comparar su salida con la esperada.
- Cobertura de 34 familias de tareas sinteticas (sustitucion, borrado, impresion de lineas, transformaciones de patrones, etc.).
- Inferencia local offline sin clave de API.
- Soporte de CLI incluida en el repositorio y de un Space de demostracion.
- Compatibilidad con llama.cpp y Ollama mediante builds GGUF.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Automatizacion de limpieza de logs: dado un fichero de log y una peticion como "elimina las lineas que contengan DEBUG", el modelo genera el comando `sed` adecuado para integrarlo en un pipeline de procesamiento por lotes.
- Generacion de scripts de transformacion en CI/CD: el modelo produce comandos `sed` verificables que se pueden insertar en Makefiles o scripts de despliegue, reduciendo errores de sintaxis manual.
- Asistencia a administradores de sistemas: traduccion de peticiones en lenguaje natural a comandos `sed` para tareas repetitivas sobre configuraciones y ficheros de texto.
- Ensenanza y documentacion: generacion de ejemplos de comandos `sed` a partir de descripciones, util para materiales didacticos o para explicar transformaciones de texto.
- Procesamiento de datos tabulares en texto plano: extraccion o sustitucion de columnas y patrones en ficheros CSV o TSV mediante comandos `sed` generados y ejecutados localmente.
- Herramienta de escritorio offline: integracion en utilidades locales que necesitan transformar texto sin enviar datos a servicios externos, gracias a que el modelo corre en local con GGUF.
- Preprocesamiento en pipelines de NLP: normalizacion de texto (sustituciones, eliminacion de lineas, reordenacion) antes de pasos posteriores de analisis.

## Benchmarks y rendimiento

Resultados de generacion greedy, una prediccion por fila. "Valido" significa que `sed` ejecuta el comando sobre la entrada principal; "correcto" exige igualdad exacta de salida en la entrada principal y en la secundaria.

| Modelo | Sintetico valido | Sintetico correcto | Real dev valido | Real dev correcto | Real congelado valido | Real congelado correcto |
|---|---:|---:|---:|---:|---:|---:|
| Sedweave 0.5B | 100,0% (1700/1700) | 100,0% (1700/1700) | 71,4% (30/42) | 23,8% (10/42) | 89,2% (33/37) | 18,9% (7/37) |
| Sedweave 1.5B | 100,0% (1700/1700) | 100,0% (1700/1700) | 90,5% (38/42) | 52,4% (22/42) | 97,3% (36/37) | 35,1% (13/37) |
| Qwen2.5-Coder-7B-Instruct (base) | — | — | 0,0% (0/42) | 0,0% (0/42) | 0,0% (0/37) | 0,0% (0/37) |
| **Sedweave 7B** | **100,0% (1700/1700)** | **100,0% (1700/1700)** | **92,9% (39/42)** | **59,5% (25/42)** | **97,3% (36/37)** | **64,9% (24/37)** |

Precision con cuantizacion (llama.cpp, decodificacion determinista, sin cache de prompt):

| Formato | Dev valido | Dev correcto | Congelado valido | Congelado correcto |
|---|---:|---:|---:|---:|
| Transformers | 92,9% (39/42) | 59,5% (25/42) | 97,3% (36/37) | 64,9% (24/37) |
| Q8_0 GGUF | 92,9% (39/42) | 57,1% (24/42) | 97,3% (36/37) | 64,9% (24/37) |
| Q4_K_M GGUF | 90,5% (38/42) | 59,5% (25/42) | 100,0% (37/37) | 62,2% (23/37) |

Rendimiento en CPU (8 hilos, cinco generaciones cortas identicas, decodificacion determinista):

| Formato | Tiempo en frio | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 210,07 s | 13,84 s | 43,46 GiB |
| Q4_K_M GGUF / llama.cpp | 9,08 s | 1,85 s | 7,54 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB para los pesos, mas overhead de activaciones y contexto.
- VRAM estimada para GGUF Q8_0: aproximadamente 8-9 GB.
- VRAM estimada para GGUF Q4_K_M: aproximadamente 4-5 GB, con un pico de memoria de proceso de 7,54 GiB medido en CPU.
- GPU recomendadas: A100, H100, L40S para BF16; RTX 4090, RTX 3090 o RTX 4080 para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando Q4_K_M; en 12-16 GB con Q8_0.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server`), Ollama (mediante `Modelfile`), text-generation-inference (tag `text-generation-inference`).
- Latencia y throughput: en CPU con 8 hilos, mediana en caliente de 1,85 s con Q4_K_M y 13,84 s con Transformers para peticiones cortas; no se han publicado datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedweave 7B | 7,6B | no disponible | Generacion de comandos `sed` | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Sedweave 1.5B | no disponible | no disponible | Generacion de comandos `sed` | Apache 2.0 | Hugging Face |
| Sedweave 0.5B | no disponible | no disponible | Generacion de comandos `sed` | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7,6B | no disponible | Generacion de codigo general | Apache 2.0 | Hugging Face |

Las variantes 0.5B y 1.5B del mismo autor son las alternativas mas directamente comparables en la misma tarea; el modelo base Qwen2.5-Coder-7B-Instruct sirve como referencia de partida, aunque sin ajuste especifico obtiene un 0% de acierto en los conjuntos reales evaluados. No se dispone de comparacion con otros modelos especializados en generacion de comandos `sed`.

## Limitaciones y advertencias

- El modelo solo genera comandos `sed`; no es un asistente general ni responde a preguntas fuera de esa tarea.
- Solo soporta ingles como idioma de entrada.
- Los conjuntos de evaluacion reales son pequenos (42 y 37 tareas) y no representativos; los resultados deben interpretarse con cautela.
- La correccion exacta en datos reales ronda el 60-65%, por lo que se recomienda validar y ejecutar los comandos con supervision antes de usarlos en produccion.
- Riesgo de alucinacion en peticiones ambiguas o fuera de las 34 familias de tareas entrenadas.
- La longitud de contexto no esta documentada, lo que limita la planificacion de entradas largas.
- El CLI y el Space ejecutan comandos con `sedweave.execution.run_sed`, que incluye una guarda de seguridad; el uso directo sin esa guarda requiere precaucion.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen2.5-Coder-7B-Instruct para uso comercial.
- No soporta tool calling, agentes multi-paso ni razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-7b
- Dataset sintetico: https://huggingface.co/datasets/asterbraid/sedweave-data
- Dataset real: https://huggingface.co/datasets/asterbraid/sedweave-real-data
- Variante 0.5B: https://huggingface.co/asterbraid/sedweave-0.5b
- Demo (Space): https://huggingface.co/spaces/asterbraid/sedweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct

# BartolomeoDiaz/cogcore-0.6b-720m

## Resumen

CogCore 0.6B (720M tokens) es un ajuste fino del modelo base Qwen/Qwen3-0.6B-Base (596.049.920 parametros) desarrollado por BartolomeoDiaz. El modelo esta especializado en trazar la ejecucion de funciones Python paso a paso para predecir el valor de retorno de una llamada (modo forward) o, a la inversa, encontrar una llamada que devuelva un valor dado (modo backward). No es un modelo conversacional: funciona con prompts en crudo y decodificacion greedy.

El entrenamiento combino un 50% de trazas de ejecucion de CPython (70% forward, 30% backward) con un 50% de texto de FineWeb-Edu, durante 720M tokens en dos etapas de 360M con AdamW y una tasa de aprendizaje pico de 2e-5. El modelo se distribuye en safetensors fp32 y en un GGUF F16 para llama.cpp, con licencia Apache 2.0.

Su relevancia radica en que aborda una tarea concreta de razonamiento sobre codigo (prediccion de salida y busqueda inversa de entrada) evaluada en CRUXEval, con resultados medidos y reproducibles, en un tamano de 0.6B parametros que cabe en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (safetensors), F16 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 ficheros `model-0000{1..5}-of-00005.safetensors`, fp32) y GGUF F16 (`cogcore-0.6b-720m-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only de aproximadamente 596M de parametros. El ajuste fino se realizo durante 720M tokens en dos etapas de 360M tokens cada una, con optimizador AdamW y tasa de aprendizaje pico de 2e-5. La composicion del dataset fue un 50% de trazas de ejecucion de funciones Python (70% en direccion forward y 30% en backward), provenientes de funciones de KodCode-V1, kernels de algoritmos escritos a mano y programas generados, y un 50% de texto de FineWeb-Edu.

La innovacion principal es el formato de prompt estructurado para dos tareas simetricas: en forward se presenta `### Program` con el codigo fuente y `### Input` con la llamada, y el modelo genera `### Trace` con el paso a paso y `### Output` con el valor. En backward se presenta `### Program` y `### Output`, y el modelo responde con `### Input`. El autor proporciona siete ejemplos en formato de entrenamiento exacto (`examples/training_examples.jsonl`) y un script `example.py` que ejecuta la funcion para verificar la respuesta.

## Capacidades

- Prediccion de salida de funciones Python (forward): genera una traza paso a paso de la ejecucion y el valor de retorno final.
- Busqueda inversa de entrada (backward): dado un programa y un valor de salida, encuentra una llamada que lo produzca.
- Razonamiento sobre codigo con estado mutable: sigue bucles, asignaciones y recursiones en la traza.
- Generacion de texto general, heredada del entrenamiento con FineWeb-Edu.
- No es un modelo conversacional ni de chat: requiere prompts en crudo y decodificacion greedy.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.

## Casos de uso

- Verificacion de funciones en pipelines de test: dado un programa y una llamada, el modelo predice la salida; el script `example.py` ejecuta la funcion y compara, util como oraculo rapido en CI antes de ejecutar codigo no confiable.
- Generacion de casos de prueba por busqueda inversa: dado un valor de salida esperado, el modelo propone una llamada de entrada que lo produce, lo que ayuda a construir tests unitarios.
- Depuracion asistida de codigo Python: la traza paso a paso permite inspeccionar el estado intermedio de una funcion sin ejecutarla, util en entornos donde no se puede ejecutar codigo.
- Ensenanza de algoritmos: la traza generada muestra la evolucion de variables en funciones como el algoritmo de Euclides (ejemplo de la model card), sirviendo como material didactico.
- Analisis estatico de funciones pequenas: integrar el modelo en un linter o analizador que infiera el comportamiento de funciones puras antes de ejecutarlas.
- Prototipado de sistemas de razonamiento sobre codigo: como base de 0.6B para experimentar con trazas de ejecucion en investigacion, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

Resultados en CRUXEval (784 items por suite, juzgados ejecutando la respuesta, decodificacion greedy, dos ejemplos resueltos por pregunta, 10 repeticiones con semillas 1-10):

| Suite | Media | Rango | Acuerdo con semilla 1 |
|---|---|---|---|
| CRUXEval-O (prediccion de salida) | 68,84 | 68,75-68,88 | 99,6-99,9 |
| CRUXEval-I (prediccion de entrada) | 50,46 | 50,00-50,64 | 99,2-99,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,4 GB en fp32 (596M parametros x 4 bytes) mas overhead de activaciones y KV cache; en F16 GGUF, aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; el modelo cabe en GPU consumer como RTX 3060, RTX 4060, RTX 4090, y tambien en CPU via llama.cpp con el GGUF F16.
- Despliegue: transformers (safetensors fp32), llama.cpp (GGUF F16), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repo ocupa 3,6 GB, correspondiente a los cinco shards fp32 mas el GGUF F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore 0.6B | 596M | no disponible | Trazas de ejecucion Python (forward/backward) | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3-0.6B-Base | ~0,6B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | ~0,6B | no disponible | Chat y generacion general | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otros modelos especializados en trazas de ejecucion en la informacion proporcionada. CogCore no es conversacional y esta especializado en una tarea concreta, mientras que Qwen3-0.6B-Base y Qwen3-0.6B son modelos de proposito general.

## Limitaciones y advertencias

- No es un modelo de chat: los prompts deben seguir el formato exacto `### Program`, `### Input`/`### Output`, y la decodificacion debe ser greedy.
- Riesgo de alucinacion en trazas: el modelo puede generar pasos intermedios plausibles pero incorrectos; el autor recomienda verificar ejecutando la funcion con `example.py`.
- El script `example.py` ejecuta codigo Python: solo debe usarse con codigo de confianza.
- El rendimiento en CRUXEval-I (50,46%) es considerablemente inferior al de CRUXEval-O (68,84%), lo que limita la fiabilidad de la busqueda inversa.
- Longitud de contexto e idiomas soportados no estan documentados.
- El modelo esta orientado a Python; no se documenta soporte para otros lenguajes.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B-Base impone sus propios terminos que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/BartolomeoDiaz/cogcore-0.6b-720m
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Fichero de ejemplos de entrenamiento: `examples/training_examples.jsonl` (en el repositorio del modelo)
- Script de verificacion: `example.py` (en el repositorio del modelo)
- No se encontraron otros enlaces (papers, blogs, demos) en la informacion disponible.

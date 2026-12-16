# BartolomeoDiaz/cogcore-0.6b-360m

## Resumen

CogCore 0.6B (360M tokens) es un modelo de lenguaje de 596 millones de parametros desarrollado por BartolomeoDiaz, obtenido mediante fine-tuning de Qwen/Qwen3-0.6B-Base sobre 360 millones de tokens. Su proposito es especializado y poco comun: trazar la ejecucion de funciones Python paso a paso para predecir el valor de retorno de una llamada (**forward**) o, a la inversa, encontrar una llamada que devuelva un valor dado (**backward**).

El modelo resuelve el problema de razonamiento sobre ejecucion de programas, una tarea evaluada por benchmarks como CRUXEval, donde obtiene un 66,14 % en prediccion de salida (CRUXEval-O) y un 48,94 % en prediccion de entrada (CRUXEval-I). Es relevante porque demuestra que un modelo de 0,6B de parametros, entrenado con una mezcla del 50 % de trazas de ejecucion de CPython y un 50 % de texto de FineWeb-Edu, puede abordar tareas de ejecucion simbolica con una reproducibilidad muy alta (acuerdo por item del 99,2–100 % entre semillas).

Se distribuye en safetensors (F16, reconstruido exactamente desde el GGUF) y en GGUF para llama.cpp, con licencia Apache 2.0. No es un modelo de chat: requiere prompts en formato crudo con secciones `### Program`, `### Input`, `### Trace`, `### Output` y `### Find`, y decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (safetensors y GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F16) y GGUF (F16, para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base, un transformer decoder-only de 596 millones de parametros, y se somete a un fine-tuning sobre 360 millones de tokens. La mezcla de entrenamiento es un 50 % de trazas de ejecucion de funciones Python (70 % en direccion forward y 30 % en direccion backward) y un 50 % de texto de FineWeb-Edu. Las funciones de las trazas provienen de KodCode-V1, kernels de algoritmos escritos a mano y programas generados.

El entrenamiento emplea AdamW con un learning rate pico de 2e-5. No se menciona RLHF, DPO ni tecnicas de alineacion. La innovacion principal no esta en la arquitectura sino en la formulacion de la tarea: el modelo aprende a emitir una traza intermedia (`### Trace`) antes de la respuesta final, lo que actua como razonamiento en cadena sobre la ejecucion del programa. El autor proporciona siete ejemplos en el formato exacto de entrenamiento en `examples/training_examples.jsonl`.

## Capacidades

- Prediccion de salida de funciones Python (forward): dado el codigo y una llamada, genera la traza de ejecucion y el valor de retorno.
- Prediccion de entrada (backward): dado el codigo y un valor de salida, encuentra una llamada que lo produzca.
- Trazado paso a paso de la ejecucion de funciones Python, incluyendo bucles y recursion (el ejemplo de la model card usa el algoritmo de Euclides para el MCD).
- Generacion de codigo y texto general, heredada del modelo base y del 50 % de FineWeb-Edu.
- No es un modelo de chat: no soporta formato conversacional ni etiquetas think.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado como tal; el razonamiento multi-paso se limita al trazado interno de la ejecucion.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de trazado explicito (`### Trace`) y decodificacion greedy determinista.

## Casos de uso

- Verificacion de funciones en pipelines de CI/CD: dado un fragmento de codigo y una llamada concreta, el modelo predice el retorno y permite contrastarlo con la ejecucion real para detectar regresiones sin ejecutar codigo en entornos no confiables.
- Generacion de tests unitarios: en modo backward, dado un valor de salida esperado, el modelo propone una llamada de entrada que lo produce, util para construir casos de prueba.
- Tutoria de programacion: el modelo emite la traza paso a paso de una funcion, lo que sirve para explicar a estudiantes como evoluciona el estado de las variables en bucles y recursion.
- Analisis estatico asistido: integrado en un linter o revisor de codigo, puede señalar llamadas cuyo retorno previsto no coincide con el esperado por el desarrollador.
- Educacion en algoritmos: con funciones como el MCD, ordenacion o busqueda, el modelo genera trazas legibles que documentan el comportamiento del algoritmo.
- Evaluacion de modelos de razonamiento sobre codigo: sirve como modelo de referencia pequeno y reproducible para comparar tecnicas de prompting o fine-tuning en tareas CRUXEval.
- Prototipado de asistentes de depuracion: el formato de salida estructurado (`### Trace`, `### Output`) facilita el parseo en herramientas de depuracion automatizada.

## Benchmarks y rendimiento

Evaluacion en CRUXEval (784 items por suite), juzgada ejecutando la respuesta, con decodificacion greedy, dos ejemplos resueltos por pregunta y diez repeticiones con semillas 1–10:

| Suite | Media | Rango | Acuerdo por item con semilla 1 |
|---|---|---|---|
| CRUXEval-O (prediccion de salida) | 66,14 | 65,94–66,33 | 99,6–100,0 % |
| CRUXEval-I (prediccion de entrada) | 48,94 | 48,72–49,23 | 99,2–99,7 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en F16 (596M parametros), mas overhead de activaciones y cache KV; en cuantizaciones de 8 o 4 bits (no documentadas por el autor) bajaría a unos 0,6–0,3 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien cabe en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU mediante llama.cpp.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), y cualquier runtime compatible con GGUF como Ollama o LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CRUXEval-O / I | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore 0.6B (360M tokens) | 596M | no disponible | 66,14 / 48,94 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-0.6B-Base (modelo base) | 596M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas especializadas en ejecucion de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base Qwen3-0.6B-Base en CRUXEval en la informacion proporcionada, por lo que no es posible cuantificar la mejora del fine-tuning frente al base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con un 50 % de FineWeb-Edu, puede heredar sesgos del texto web.
- Riesgo de alucinacion: el modelo puede generar trazas plausibles pero incorrectas; el autor recomienda verificar ejecutando la funcion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no estan disponibles; el entrenamiento se centra en Python y texto en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el modelo base Qwen3-0.6B-Base tambien es Apache 2.0.
- No es un modelo de chat: usar prompts conversacionales produce resultados degradados; hay que respetar el formato crudo con secciones `###`.
- Decodificacion greedy recomendada: el muestreo puede degradar la reproducibilidad.
- El script `example.py` ejecuta codigo Python arbitrario para verificar respuestas; solo debe usarse con codigo de confianza.
- El modelo tiene un unico like y 728 descargas, lo que indica una validacion comunitaria muy limitada; no hay evaluaciones independientes.
- El repositorio ocupa 2,4 GB, desproporcionado para un modelo de 596M parametros, probablemente por incluir varias copias de pesos (safetensors y GGUF).

## Enlaces

- Hugging Face: https://huggingface.co/BartolomeoDiaz/cogcore-0.6b-360m
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- CRUXEval (benchmark referenciado): no disponible en la informacion proporcionada
- Repositorio de codigo o paper: no disponible en la informacion proporcionada

# flintglass/Gemma-4-26B-A4B-PrismPytest-GGUF

## Resumen

Gemma-4-26B-A4B-PrismPytest-GGUF es un ajuste fino del modelo base google/gemma-4-26b-a4b-it, desarrollado por el usuario flintglass, especializado en la generacion de tests unitarios de Python con pytest. Se distribuye como un unico archivo GGUF en cuantizacion Q4_K_M (15,64 GB), pensado para su ejecucion con llama.cpp y Ollama, y esta publicado bajo licencia Apache-2.0.

El modelo parte de una arquitectura MoE de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos, lo que permite mantener una calidad de generacion alta con un coste de inferencia reducido. Segun la model card, el ajuste se ha realizado sobre el corpus sintetico flintglass/PrismPytest-Hard-Corpus con verificacion de ejecucion real de pytest y mutantes, lo que lo hace relevante para equipos que quieren automatizar la generacion de tests sin depender de APIs externas.

La propuesta de valor principal es el rendimiento en un benchmark propio de generacion de tests con ejecucion en vivo: el modelo reporta un 57,40 % de All-Pass@1 (pasar la implementacion de referencia y matar los 3 mutantes ocultos) frente al 22,80 % del modelo base, con una reduccion del 44,2 % en tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Gemma-4, con 26B totales y ~4B activos |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (indicado como "4B Active" en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma-4-26B-A4B-IT: 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, lo que reduce el coste computacional frente a un modelo denso de tamano equivalente. El ajuste fino se ha realizado sobre el dataset flintglass/PrismPytest-Hard-Corpus, un corpus sintetico orientado a la generacion de tests de pytest para modulos Python.

El proceso de entrenamiento incluye verificacion por ejecucion real: cada test generado se ejecuta con pytest contra la implementacion de referencia y contra tres mutantes con bugs ocultos, y la seleccion de checkpoints se hace solo con validacion. La model card indica que el hard_test cubre dominios no vistos y mutantes ocultos, y recomienda validar el modelo en repositorios propios y pipelines de CI. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de tests unitarios de Python con pytest, con enfasis en tests que detectan bugs reales (mutation testing).
- Generacion de codigo Python en general, heredada del modelo base Gemma-4.
- Razonamiento multi-paso orientado a la construccion de casos de prueba (fixtures, parametrizacion, aserciones).
- Conversacion multi-turno (tag "conversational" en los metadatos del Hub).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que permite servir el modelo mediante infraestructura compatible con la API de Hugging Face.
- Soporte para ejecucion local con llama.cpp y Ollama.
- Capacidad de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de tests en CI/CD: el modelo puede recibir un modulo Python y devolver un archivo test_solution.py ejecutable con pytest, integrable como paso previo al merge para aumentar la cobertura sin intervencion manual.
- Mutation testing asistido: al estar entrenado para matar mutantes, es adecuado para generar tests que detecten bugs introducidos deliberadamente, util en pipelines de calidad que miden la tasa de mutantes muertos.
- Refactorizacion con red de seguridad: antes de modificar codigo legacy, generar tests con el modelo para fijar el comportamiento actual y detectar regresiones.
- Documentacion viva de APIs: generar tests que actuen como especificacion ejecutable de funciones y clases, utiles en proyectos con documentacion escasa.
- Formacion y revision de codigo: usar el modelo para proponer tests en pull requests y que los revisores comparen con los suyos, acelerando la revision.
- Prototipado de suites de pruebas en entornos sin acceso a APIs externas: al ser un GGUF local, se puede desplegar en estaciones de trabajo o servidores internos con Ollama, sin enviar codigo propietario a terceros.
- Evaluacion comparativa de modelos: el benchmark propio incluido en la model card permite reproducir la evaluacion con pytest real en entornos de investigacion.

## Benchmarks y rendimiento

La model card publica resultados de un benchmark propio de generacion de tests con ejecucion en vivo (hard_test, n = 500 modulos / 2.000 ejecuciones de pytest, temperatura 0,0, 1-shot sin feedback):

| Modelo | All-Pass@1 (Ref + 3/3 mutantes) | Pasa referencia | Tasa de mutantes muertos | pytest valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismPytest (este modelo) | 57,40 % | 75,20 % | 68,73 % | 98,60 % | 770,5 |
| Base google/gemma-4-26b-a4b-it | 22,80 % | 26,20 % | 25,00 % | 52,40 % | 1381,4 |
| Gemma-4-31B-IT (zero-shot) | 67,20 % | 72,60 % | 70,80 % | 97,40 % | 1335,3 |
| Qwen3.8-27B (zero-shot) | 43,80 % | 47,60 % | 46,33 % | 92,40 % | 2711,6 |
| Qwen3.6-35B-A3B (zero-shot) | 29,80 % | 32,20 % | 31,33 % | 82,40 % | 3121,3 |
| GPT-OSS-120B (zero-shot) | 27,00 % | 32,40 % | 30,60 % | 94,60 % | 1129,8 |
| DeepSeek-V3.2 (zero-shot) | 19,80 % | 21,40 % | 20,87 % | 97,20 % | 2177,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los resultados anteriores son del benchmark propio del autor y deben interpretarse con cautela al ser un conjunto sintetico.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB para el archivo Q4_K_M de 15,64 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs de 16 GB puede requerir reducir contexto o descargar capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama (ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismPytest-GGUF:Q4_K_M), endpoints compatibles con la API de Hugging Face; vLLM y TGI no estan confirmados para este formato GGUF en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismPytest-GGUF | 26B MoE / ~4B activos | no disponible | 57,40 % | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it (base) | 26B MoE / ~4B activos | no disponible | 22,80 % | Apache-2.0 (segun base) | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 67,20 % | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 43,80 % | no disponible | no disponible |

La comparativa se limita al benchmark propio del autor; no hay datos de benchmarks estandar que permitan una comparacion independiente.

## Limitaciones y advertencias

- El benchmark publicado es propio y sintetico (hard_test con dominios no vistos y mutantes ocultos); el autor recomienda validar en repositorios multi-archivo y pipelines de CI propios.
- El modelo esta orientado a Python y pytest; su rendimiento en otros lenguajes o frameworks de testing no esta documentado.
- Solo se declara soporte de ingles (en); el comportamiento en castellano u otros idiomas no esta evaluado.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos de mayor bit-depth; no se publican comparativas con otras cuantizaciones.
- Riesgo de alucinacion en APIs o comportamiento de librerias no vistas durante el entrenamiento; los tests generados deben ejecutarse siempre antes de aceptarlos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma-4 puede tener terminos adicionales que conviene revisar antes de desplegar en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas sobre modulos muy grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPytest-GGUF
- Modelo original ajustado (no GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPytest
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPytest-Hard-Corpus
- Modelo base: google/gemma-4-26b-a4b-it (referenciado en la model card; enlace directo no proporcionado en la informacion disponible)

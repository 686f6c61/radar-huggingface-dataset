# jerheff/gemma-4-E2B-it-oQ4e

## Resumen

gemma-4-E2B-it-oQ4e es una cuantizacion mixta de precision calibrada en formato MLX del modelo google/gemma-4-E2B-it, desarrollada por el usuario jerheff. El modelo base pertenece a la familia Gemma 4 de Google y es un modelo multimodal any-to-any, es decir, capaz de procesar y generar distintas modalidades (texto, vision y audio), tal como refleja la composicion de sus pesos: 4.632B parametros en el modelo de lenguaje, 0.167B en el modulo de vision y 0.305B en el de audio.

Esta version concreta aplica la tecnica oQ (oMLX v0.8.5.dev1), una cuantizacion de precision mixta que asigna distintos anchos de bit a distintos tensores segun su sensibilidad, logrando un promedio efectivo de 5.837 bits por peso. El checkpoint completo ocupa 3.468 GiB, lo que lo hace manejable en hardware Apple Silicon con memoria unificada, y esta pensado para inferencia local mediante el stack MLX.

Su relevancia radica en que permite ejecutar un modelo multimodal de algo mas de 5.000 millones de parametros en equipos de consumo con una perdida de calidad controlada, manteniendo una licencia Apache 2.0 en el repositorio (sujeta, no obstante, a la licencia Gemma 4 del modelo original). Es una opcion practica para desarrolladores que quieran prototipar aplicaciones multimodales en local sin depender de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal any-to-any de la familia Gemma 4) |
| Parametros totales | 5.104.297.539 (5.104B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: affine 4/5/6/8 bits grupo 64 y BF16; promedio efectivo 5.837 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta a la licencia Gemma 4) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it es un modelo multimodal any-to-any de la familia Gemma 4 de Google. La distribucion de pesos del checkpoint cuantizado revela tres componentes claramente diferenciados: un modelo de lenguaje de 4.632B parametros, un modulo de vision de 0.167B y un modulo de audio de 0.305B, lo que confirma su naturaleza multimodal con entrada y salida en multiples modalidades.

Esta version no ha sido reentrenada, sino cuantizada. La tecnica oQ de oMLX aplica precision mixta calibrada: el 68.264% de los pesos (3.484B) se almacena en affine 4 bits con grupo 64, el 19.898% (1.016B) en 5 bits, el 1.502% (0.077B) en 6 bits, el 1.079% (0.055B) en 8 bits y el 9.256% (0.472B) se conserva en BF16 sin cuantizar. Esta asignacion selectiva busca preservar la calidad en las capas mas sensibles mientras reduce el peso de las menos criticas. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (variante -it, instruida).
- Procesamiento de vision: el checkpoint incluye un modulo visual de 0.167B parametros.
- Procesamiento de audio: incluye un modulo de audio de 0.305B parametros.
- Modalidad any-to-any: el pipeline declarado es any-to-any, lo que implica entrada y salida en multiples modalidades.
- Capacidades de razonamiento, codigo y matematicas: no disponibles de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Prototipado multimodal local en Apple Silicon: gracias a su tamano de 3.468 GiB y al formato MLX, el modelo puede ejecutarse en un Mac con memoria unificada suficiente para experimentar con entradas de texto, imagen y audio sin depender de servicios cloud.
- Asistentes de escritorio con vision: se puede integrar en aplicaciones de escritorio que necesiten describir imagenes, responder preguntas sobre capturas de pantalla o analizar documentos escaneados, aprovechando el modulo de vision incluido.
- Transcripcion y analisis de audio: el modulo de audio de 0.305B permite construir herramientas que procesen notas de voz o clips de audio y generen resumenes o respuestas textuales en local.
- Investigacion sobre cuantizacion: el checkpoint sirve como caso de estudio para evaluar el impacto de la precision mixta oQ (4/5/6/8 bits y BF16) en la calidad de un modelo multimodal, comparandolo con el modelo base en BF16.
- Aplicaciones de accesibilidad: un asistente local capaz de interpretar imagenes y audio puede ayudar a usuarios con discapacidad visual o auditiva, manteniendo los datos en el dispositivo.
- Educacion y demos offline: entornos sin conectividad o con requisitos de privacidad estrictos pueden desplegar el modelo para demos interactivas de IA multimodal en ferias, aulas o entornos air-gapped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3.468 GiB de pesos en disco; en inferencia se necesita memoria adicional para el contexto y las activaciones, por lo que se recomienda al menos 8-16 GB de memoria unificada en funcion de la longitud de contexto.
- Hardware objetivo: Apple Silicon con memoria unificada (el formato es MLX, libreria especifica de Apple), como chips de la serie M con 16 GB o mas.
- GPU NVIDIA: no aplicable directamente, ya que el checkpoint esta en formato MLX y no en GGUF ni safetensors estandar para CUDA.
- Opciones de despliegue: MLX y oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-it-oQ4e (este) | 5.104B | no disponible | MLX safetensors | apache-2.0 (sujeta a Gemma 4) | Cuantizacion mixta oQ, multimodal, solo Apple Silicon |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors | Gemma 4 | Modelo base en precision completa, mayor calidad y tamano |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Gemma 4 | No se dispone de datos de alternativas comparables en la informacion |

No se dispone de informacion suficiente para comparar con modelos de otras familias en terminos de rendimiento.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad respecto al modelo base en BF16; el promedio de 5.837 bits/peso implica degradacion en tareas sensibles a la precision.
- El checkpoint esta en formato MLX y solo es ejecutable en hardware Apple Silicon mediante la libreria MLX; no es portable a CUDA sin reconversion.
- El campo de idiomas no esta informado, por lo que no se puede garantizar cobertura multilingue concreta.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad de esta cuantizacion concreta.
- Aunque el repositorio declara apache-2.0, el uso queda sujeto a la licencia Gemma 4 de Google; es imprescindible revisar sus terminos antes de un uso comercial.
- El modelo tiene solo 42 descargas y 0 likes, por lo que carece de validacion comunitaria amplia; conviene evaluarlo en el caso de uso concreto antes de produccion.
- No se dispone de datos sobre longitud de contexto, tool calling ni capacidades de agente, lo que limita su uso en pipelines complejos sin verificacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jerheff/gemma-4-E2B-it-oQ4e
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta oQ / oMLX: https://github.com/jundot/omlx

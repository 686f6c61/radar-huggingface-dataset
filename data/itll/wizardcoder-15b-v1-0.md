# ITLL/WizardCoder-15B-V1.0

## Resumen

WizardCoder-15B-V1.0 es un modelo de lenguaje especializado en generación de código, desarrollado por el equipo WizardLM (Microsoft Research) y republicado en Hugging Face bajo el identificador ITLL/WizardCoder-15B-V1.0. Se construye mediante fine-tuning del modelo base StarCoder de BigCode (15.500 millones de parámetros) aplicando la metodología Evol-Instruct, que genera instrucciones de complejidad creciente de forma automática para entrenar al modelo en tareas de programación. El resultado es un modelo capaz de resolver problemas de generación de código a partir de descripciones en lenguaje natural.

El modelo emplea una arquitectura transformer de tipo GPT BigCode, con atención multi-query y una ventana de contexto de 8.192 tokens, lo que lo sitúa en la gama de modelos de código de tamaño medio de la generación de 2023. Su relevancia radica en que demostró que el fine-tuning con instrucciones evolutivas podía llevar a un modelo de 15B a superar en HumanEval a modelos significativamente mayores de la misma época, estableciendo un precedente para las técnicas de destilación de instrucciones aplicadas al código.

La ficha corresponde a una republicación del checkpoint original de WizardLM, por lo que los datos técnicos y de rendimiento proceden de la model card original y del paper asociado (arXiv:2306.08568).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT BigCode), atención multi-query |
| Parametros totales | 15.500 millones (15B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con cuantizaciones estándar de la comunidad: GPTQ, GGUF, AWQ, aunque no declaradas por el autor) |
| Idiomas soportados | no disponible (entrenado principalmente en inglés y lenguajes de programación) |
| Licencia | bigscience-openrail-m (OpenRAIL-M) |
| Formato de pesos | safetensors / pytorch (repositorio de 31 GB) |

## Arquitectura y entrenamiento

WizardCoder-15B-V1.0 parte del modelo StarCoderBase de BigCode, un transformer decoder-only de 15B parámetros con atención multi-query y ventana de contexto de 8.192 tokens, preentrenado sobre un corpus masivo de código de The Stack (más de 80 lenguajes de programación). Sobre esta base, el equipo de WizardLM aplicó Evol-Instruct, una técnica que consiste en reescribir y complicar iterativamente instrucciones semilla mediante un LLM para generar un dataset de instrucciones de código de dificultad creciente. El fine-tuning se realizó sobre ese conjunto evolucionado, sin que la model card proporcione el número exacto de tokens de entrenamiento ni detalles sobre el uso de RLHF o DPO.

La innovación principal es la metodología Evol-Instruct aplicada al dominio del código: en lugar de recopilar instrucciones humanas, se generan instrucciones cada vez más complejas (añadiendo restricciones, casos límite, requisitos de razonamiento o de formato) que fuerzan al modelo a aprender patrones de resolución más elaborados. El paper reporta que este enfoque permitió al modelo de 15B alcanzar un pass@1 de 57,3 en HumanEval, superando a modelos de mayor tamaño de la época como StarCoder-15B base y acercándose a alternativas de 34B.

## Capacidades

- Generación de código a partir de descripciones en lenguaje natural, en múltiples lenguajes de programación (Python, Java, C++, JavaScript, etc., heredados del corpus de StarCoder).
- Completado de código y autocompletado en entornos de desarrollo.
- Explicación y documentación de fragmentos de código.
- Traducción entre lenguajes de programación.
- Razonamiento sobre algoritmos y estructuras de datos.
- Generación de tests unitarios y casos de prueba.
- Capacidad de seguir instrucciones de formato y restricciones dentro del prompt (gracias al fine-tuning Evol-Instruct).
- No dispone de soporte nativo de tool calling ni function calling declarado en la model card.
- No dispone de modo de razonamiento explícito (thinking mode) ni capacidades de visión o audio.
- Capacidades multilingües en lenguaje natural no documentadas; el foco es el código y el inglés técnico.

## Casos de uso

- Asistente de programación en IDE: integrado mediante la API de transformers o un servidor de inferencia, el modelo puede completar funciones y sugerir implementaciones a partir de comentarios o firmas de funciones, aprovechando su contexto de 8.192 tokens para mantener el archivo abierto como referencia.
- Generación de tests unitarios: dado un módulo de código, el modelo puede producir casos de prueba con pytest o JUnit, útil en pipelines de integración continua para aumentar la cobertura de forma semiautomática.
- Migración de código entre lenguajes: traducción de fragmentos de Python a Java o de C++ a Rust en tareas de modernización de bases de código legacy, con revisión humana posterior.
- Documentación automática: generación de docstrings y comentarios explicativos para funciones y clases en repositorios con poca documentación, como paso previo a la incorporación de nuevos desarrolladores.
- Enseñanza de programación: generación de explicaciones paso a paso de algoritmos y ejercicios resueltos para plataformas educativas, con la ventaja de que el modelo está afinado para seguir instrucciones detalladas.
- Prototipado rápido de scripts: generación de scripts de automatización (procesamiento de ficheros, scraping, tareas de administración de sistemas) a partir de una descripción en lenguaje natural, reduciendo el tiempo de arranque en tareas puntuales.
- Generación de consultas SQL y código de análisis de datos: a partir de esquemas de bases de datos y descripciones de negocio, el modelo puede proponer consultas y transformaciones, adecuado para equipos de analítica que no dominan SQL avanzado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index). El valor de pass@1 en HumanEval figura como no verificado.

| Benchmark | Metrica | WizardCoder-15B-V1.0 | WizardCoder-34B-V1.0 | WizardCoder-Python-13B-V1.0 | WizardCoder-3B-V1.0 |
|---|---|---|---|---|---|
| HumanEval | pass@1 | 59,8 | 73,2 | 64,0 | 34,8 |
| HumanEval+ | pass@1 | 52,4 | 64,6 | no disponible | no disponible |
| MBPP | pass@1 | no disponible | 73,2 | no disponible | no disponible |
| MBPP+ | pass@1 | no disponible | 59,9 | no disponible | no disponible |

Nota: el model-index del repositorio declara 0,573 (57,3) en HumanEval pass@1, mientras que la tabla de la model card original reporta 59,8 para este mismo checkpoint. Se recogen ambos valores; la discrepancia no está explicada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 31 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 40 GB para contexto corto y 48-80 GB para contexto largo.
- VRAM estimada en cuantización de 8 bits: en torno a 16-18 GB, viable en una RTX 4090 (24 GB) para contextos moderados.
- VRAM estimada en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): en torno a 9-11 GB, cabe en GPUs de consumo como RTX 3090, RTX 4080, RTX 4090 y RTX 4070 Ti.
- GPU recomendadas para producción en precisión completa: A100 40/80 GB, H100 80 GB, L40S 48 GB.
- GPU de consumo: RTX 4090 (24 GB) en 8 bits o 4 bits; RTX 3090 (24 GB) en 4 bits; RTX 4060 Ti 16 GB en 4 bits con contexto reducido.
- Opciones de despliegue: transformers (nativo), text-generation-inference (TGI, etiqueta endpoints_compatible), vLLM, llama.cpp (requiere conversión a GGUF), Ollama (si existe conversión comunitaria), servidores compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WizardCoder-15B-V1.0 | 15B | 8.192 | 59,8 (52,4 en HumanEval+) | OpenRAIL-M | Hugging Face (republicado por ITLL) |
| StarCoderBase-15B | 15B | 8.192 | 33,6 (referencia de la época) | OpenRAIL-M | BigCode / Hugging Face |
| WizardCoder-Python-13B-V1.0 | 13B | 16.384 | 64,0 | Llama 2 | WizardLM / Hugging Face |
| WizardCoder-34B-V1.0 | 34B | 16.384 | 73,2 | Llama 2 | WizardLM / Hugging Face |
| DeepSeek-Coder-33B-instruct | 33B | 16.384 | 78,7 | DeepSeek License | DeepSeek / Hugging Face |

La comparativa muestra que WizardCoder-15B-V1.0 supera claramente a su base StarCoderBase-15B, pero queda por debajo de los modelos de 13B y 34B basados en Llama 2 de la misma familia y de alternativas posteriores como DeepSeek-Coder-33B-instruct. Los datos de StarCoderBase-15B y DeepSeek-Coder-33B-instruct proceden de la tabla de la model card original; el resto son valores declarados por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre The Stack, el modelo puede reproducir sesgos presentes en el código público, incluidas prácticas de programación obsoletas, patrones inseguros o código con licencias incompatibles.
- Riesgo de alucinación: puede generar APIs, funciones de librerías o firmas de métodos inexistentes, especialmente en lenguajes o frameworks poco representados en el corpus. Requiere verificación mediante compilación y tests.
- Limitaciones de contexto: la ventana de 8.192 tokens puede resultar insuficiente para repositorios grandes o tareas que requieran múltiples archivos; no hay mecanismos de recuperación integrados.
- Idiomas: no hay documentación sobre capacidades multilingües en lenguaje natural; el rendimiento en instrucciones en castellano no está garantizado.
- Licencia: OpenRAIL-M impone restricciones de uso (cláusulas de uso aceptable) y obligaciones de atribución; es necesario revisar los términos antes de un uso comercial. No es una licencia permisiva tipo Apache 2.0 o MIT.
- Caveat de producción: el checkpoint está republicado por un tercero (ITLL) con 0 descargas y 0 likes en el momento de la ficha; se recomienda verificar la integridad de los pesos frente al repositorio original de WizardLM antes de desplegarlo.
- El modelo no incluye salvaguardas específicas de seguridad para generación de código malicioso; en entornos de producción conviene añadir filtros de salida y revisión humana.
- Discrepancia de benchmarks: el model-index declara 57,3 en HumanEval mientras la tabla de la model card reporta 59,8; conviene tratar ambos valores con cautela y validar con evaluaciones propias.

## Enlaces

- Repositorio en Hugging Face (esta ficha): https://huggingface.co/ITLL/WizardCoder-15B-V1.0
- Repositorio original del modelo: https://huggingface.co/WizardLM/WizardCoder-15B-V1.0
- Página del proyecto WizardLM: https://wizardlm.github.io/
- Repositorio GitHub de WizardLM: https://github.com/nlpxucan/WizardLM
- Paper de WizardCoder (Evol-Instruct para código): https://arxiv.org/abs/2306.08568
- Paper de WizardLM (Evol-Instruct): https://arxiv.org/abs/2304.12244
- Paper de WizardMath: https://arxiv.org/abs/2308.09583
- Repositorio de Hugging Face de WizardLM: https://huggingface.co/WizardLM
- Cuenta de Twitter del proyecto: https://twitter.com/WizardLM_AI
- Comunidad Discord: https://discord.gg/VZjjHtWrKs
- Acuerdo de licencia BigCode OpenRAIL-M: https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement
- Leaderboard EvalPlus: https://evalplus.github.io/leaderboard.html
- Repositorio del benchmark HumanEval: https://github.com/openai/human-eval

# LABORATORI-RAZZULLIX/Qwen4-35B-A3B-GGUF

## Resumen

RAZ-Qwen4-35B-A3B es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por LABORATORI-RAZZULLIX. Se trata de una conversión orientada a inferencia local con llama.cpp, pensada para ejecutar un modelo de tipo mixture of experts (MoE) con 35 mil millones de parametros totales y 3 mil millones de parametros activos por token. El formato GGUF y el comando de referencia incluido en la model card (llama-server con `-fa on` y `--jinja`) indican que el objetivo es el despliegue en hardware de consumo o en servidores modestos sin necesidad de infraestructura de datacenter.

El modelo base, Qwen4-35B-A3B, pertenece a la familia Qwen4 y sigue el patron de eficiencia de los MoE con pocos parametros activos, lo que reduce el coste computacional por token manteniendo una capacidad de representacion asociada a los 35B totales. La model card reporta evaluaciones en tareas de razonamiento matematico y de codigo (GSM8K, MATH-500, CRUXEval-O, MMLU-Pro) con el modo de razonamiento activado y `reasoning_effort=high`.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion concreta con muy poca traccion (0 descargas, 0 likes en el momento de la consulta), y por otro permite evaluar el rendimiento del modelo base a traves de las cifras de referencia BF16 publicadas. La licencia Apache 2.0 facilita el uso comercial, aunque la informacion disponible sobre el modelo base es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) tipo transformer, segun nomenclatura A3B del modelo base |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun sufijo A3B) |
| Longitud de contexto | no disponible (el ejemplo de uso fija `-c 16384`) |
| Tipos de cuantizacion | GGUF cuantizado (niveles concretos no especificados en la model card) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); referencia BF16 de 105,77 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de la nomenclatura Qwen4-35B-A3B, que en la convencion de la familia Qwen indica un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token. No se especifican el numero de capas, la dimension oculta, el numero de expertos ni la estrategia de enrutamiento. Tampoco se documentan los datos de entrenamiento: numero de tokens, composicion del corpus, fases de preentrenamiento, ajuste supervisado o tecnicas de alineacion como RLHF o DPO.

La informacion tecnica disponible se centra en la evaluacion. La model card indica que las pruebas se realizaron con 75 preguntas y 4 muestras por tarea, con el modo de razonamiento activado (`reasoning_effort=high`), temperatura 1.0, top_p 0.95 y top_k 20, usando prompts, ajustes y parser identicos en todas las filas. La correccion de MATH-500 se hizo con `math_verify` mediante equivalencia LaTeX/sympy. La unica innovacion documentada de la cuantizacion es el uso de llama.cpp con atencion Flash (`-fa on`) y plantilla Jinja (`--jinja`).

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con modo de razonamiento activable y control de esfuerzo (`reasoning_effort=high`).
- Razonamiento matematico, evaluado en GSM8K y MATH-500 con verificacion simbolica.
- Razonamiento sobre codigo, evaluado en CRUXEval-O (prediccion de salida de ejecucion).
- Conocimiento general y razonamiento multidisciplinar, evaluado en MMLU-Pro.
- Inferencia local mediante llama.cpp y llama-server, con soporte de plantillas Jinja.
- Capacidades multilingues limitadas al ingles segun el campo `language` de la model card.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de nivel escolar y competicion (GSM8K, MATH-500) con el modo de razonamiento activado, util para herramientas educativas o de verificacion de calculos.
- Generacion y analisis de codigo: con buen rendimiento en CRUXEval-O, encaja en tareas de prediccion de salida de fragmentos de codigo, revision de parches o generacion de tests en pipelines de integracion continua.
- Despliegue en estaciones de trabajo con GPU de consumo: al ser un MoE de 3B activos en GGUF, permite ejecucion local con llama.cpp sin depender de servicios en la nube, adecuado para prototipado y entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de la cuantizacion frente al BF16 en tareas de matemticas y codigo, usando el mismo arnes de evaluacion publicado.
- Asistente de razonamiento en ingles para documentacion tecnica: con contexto configurable (el ejemplo usa 16k tokens) puede resumir y razonar sobre documentacion extensa en ingles.
- Investigacion sobre eficiencia de MoE: el modelo permite estudiar el equilibrio entre parametros totales y activos en cargas de trabajo reales con llama.cpp, comparando latencia y calidad.
- Filtrado y clasificacion de contenido tecnico en ingles: tareas de etiquetado o verificacion que se beneficien de razonamiento multi-paso con moderado coste computacional.

## Benchmarks y rendimiento

La model card incluye una tabla con los resultados de referencia en BF16. La fila correspondiente al archivo GGUF cuantizado aparece con valores sin rellenar (`xx.xx`), por lo que no hay datos publicados del rendimiento de la cuantizacion.

| Tarea | BF16 (referencia) |
|---|---|
| GSM8K | 95,00% |
| MATH-500 | 99,70% |
| CRUXEval-O | 95,30% |
| MMLU-Pro | 91,30% |
| Media | 95,33% |

Condiciones de evaluacion: 75 preguntas y 4 muestras por tarea, razonamiento activado, temperatura 1.0, top_p 0.95, top_k 20, parser y prompts identicos. No se han publicado resultados de benchmarks de la cuantizacion GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el BF16 de referencia ocupa 105,77 GB, por lo que la cuantizacion GGUF debe reducir sustancialmente ese tamano, pero la model card no indica el tamano del archivo ni el nivel de cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el perfil MoE de 3B activos, es plausible su ejecucion en GPU de consumo con suficiente VRAM para el peso cuantizado, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; depende del nivel de cuantizacion y del contexto configurado.
- Opciones de despliegue: llama.cpp y llama-server, segun el comando de la model card (`llama-server -m RAZ-Qwen4-35B-A3B.gguf -c 16384 -ngl 999 -fa on --jinja`). No se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| RAZ-Qwen4-35B-A3B (esta ficha) | 35B | 3B | no disponible | Apache 2.0 | GGUF | Cuantizacion de Qwen4-35B-A3B; benchmarks solo en BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors/BF16 | Modelo original del que deriva esta cuantizacion |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de factualidad publicadas.
- Cobertura linguistica limitada al ingles segun el campo `language`; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantizacion GGUF puede degradar el rendimiento respecto al BF16; la model card no publica las cifras del archivo cuantizado, solo la referencia BF16.
- El ejemplo de uso fija el contexto en 16384 tokens; no se especifica la longitud maxima real soportada por el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- No se documentan niveles de cuantizacion disponibles ni el tamano exacto del archivo, lo que dificulta planificar el despliegue.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/LABORATORI-RAZZULLIX/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

# moonbox-dev/Ornith-1.5-9B-GGUF

## Resumen

Ornith 1.5 9B es un modelo multimodal de tipo image-text-to-text desarrollado por ornith-ai, construido sobre la arquitectura de Qwen3.5 y con 9.197.093.888 parametros totales. La version aqui descrita es una compilacion GGUF realizada por moonbox-dev para su uso en dispositivo con llama.cpp, lo que permite ejecutar el modelo en CPU, CUDA, Metal y Vulkan sin necesidad de infraestructura de servidor dedicada.

El modelo incorpora una torre de vision para entrada de imagenes y video, ademas de un modo de razonamiento que genera un bloque de pensamiento antes de la respuesta final, expuesto por llama-server como `reasoning_content`. La arquitectura combina atencion lineal con compuertas (gated-DeltaNet) y atencion completa, e incluye una capa de prediccion multi-token que se conserva en la conversion a GGUF.

La relevancia de esta publicacion radica en que ofrece seis precisiones cuantizadas verificadas con un test de divergencia KL frente al BF16 original, con umbrales documentados (KL <= 0.01 nats y coincidencia del token mas probable >= 90 %), lo que permite elegir el tamano de fichero en funcion de la memoria disponible con garantias medibles de fidelidad. La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: gated-DeltaNet (atencion lineal) + atencion completa; arquitectura Qwen3.5 |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (esta ultima marcada como experimental) |
| Idiomas soportados | no disponible (los prompts de evaluacion son 8 en ingles y 4 en chino) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); fichero mmproj F16 separado para el codificador de vision |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.5, un transformer hibrido que alterna capas de atencion lineal con compuertas (gated-DeltaNet) y capas de atencion completa. Conserva una capa de prediccion multi-token (multi-token prediction) que se mantiene en la conversion a GGUF. El codificador visual se distribuye aparte, en el fichero `mmproj-ornith-1-5-9b-F16.gguf` de 918,2 MB, compartido por todas las precisiones y necesario unicamente para entrada de imagenes.

Segun la model card original, Ornith-1.5 amplia Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales) extendiendo el bucle de auto-mejora desde la optimizacion de scaffolds y rollouts hasta la optimizacion conjunta de generacion de tareas, construccion de scaffolds y rollouts de soluciones. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

En cuanto a la conversion, el conversor de llama.cpp (`conversion/qwen.py`) reescribe por formula algunos tensores de atencion lineal: `A_log` se almacena como `-exp(A_log)`, los kernels de convolucion se comprimen y las cabezas de valor se reordenan. El resto de tensores es identico byte a byte al original. La verificacion tensor a tensor confirma que 582 de 775 tensores coinciden exactamente; los 193 restantes son los reescritos por formula y quedan cubiertos por el test de tokens.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito: el modelo genera un bloque de pensamiento antes de responder, devuelto por llama-server en el campo `reasoning_content`.
- Entrada multimodal de imagen y video mediante la torre de vision del fichero mmproj.
- Prediccion multi-token como capa auxiliar conservada en los pesos.
- Capacidad multilingue: la evaluacion incluye prompts en ingles y chino, aunque no se publica la lista completa de idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: la model card menciona que el fichero mmproj puede contener codificador de audio, vision o codec, pero para este modelo se especifica torre de vision.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama-server en un portatil con GPU consumer y atender peticiones via `/v1/chat/completions`, manteniendo conversaciones multi-turno sin conexion a servicios externos.
- Analisis de imagenes en el puesto de trabajo: con el fichero mmproj cargado, permite describir, clasificar o extraer informacion de imagenes y fotogramas de video en aplicaciones de escritorio, sin enviar datos a la nube.
- Razonamiento asistido con traza visible: al exponer el pensamiento en `reasoning_content`, encaja en herramientas que necesitan auditar el proceso de razonamiento del modelo, como asistentes de analisis o sistemas de soporte a decisiones.
- Prototipado rapido en hardware modesto: la precision Q5_K_M (6,67 GB) es el fichero mas pequeno que cumple el umbral de calidad del laboratorio (KL 0.0044, coincidencia de token 97,7 %), adecuada para equipos con 8 GB de VRAM.
- Despliegue en entornos sin GPU: las compilaciones GGUF funcionan en CPU mediante llama.cpp, lo que permite integrar el modelo en servidores sin acelerador o en dispositivos edge.
- Evaluacion e investigacion de cuantizacion: el repositorio documenta divergencia KL y coincidencia de token por fichero, lo que lo convierte en material util para estudiar el impacto de la cuantizacion en modelos hibridos con atencion lineal.
- Generacion de codigo y matematicas: no disponible en la informacion proporcionada; no se documentan capacidades especificas ni benchmarks en estas areas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico conjunto de metricas publicado es el test de fidelidad de cuantizacion frente al BF16, ejecutado sobre 12 prompts cortos (8 en ingles, 4 en chino) con generacion greedy de 64 tokens y evaluacion teacher-forced en llama-server sobre CUDA (RTX 3080 Laptop).

| Precision | Tamano | Peso frente a BF16 | KL de chat | Coincidencia token top | Estado |
|---|---|---|---|---|---|
| BF16 | 18,41 GB | referencia | referencia | referencia | original |
| F16 | 18,41 GB | identico | 0.00001 | 100 % | pasa |
| Q8_0 | 9,79 GB | 0,55 % | 0.0007 | 98,4 % | pasa |
| Q6_K | 7,56 GB | 1,83 % | 0.0022 | 98,3 % | pasa (importance matrix) |
| Q5_K_M | 6,67 GB | 3,17 % | 0.0044 | 97,7 % | pasa (importance matrix) |
| Q4_K_M | 5,83 GB | 5,85 % | 0.0137 | 96,9 % | experimental (umbral KL 0.01) |

El umbral de aprobado del laboratorio es KL <= 0.01 nats y coincidencia del token mas probable >= 90 %. Q5_K_M es el fichero mas pequeno que cumple el criterio; Q4_K_M lo supera en divergencia y queda marcado como experimental. Las cuantizaciones Q6_K, Q5_K_M y Q4_K_M se generaron con importance matrix calculada sobre 200 x 512 tokens de WikiText-2 train.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el codificador visual (918,2 MB) y el coste de contexto. Q4_K_M requiere unos 5,83 GB de pesos; Q5_K_M, 6,67 GB; Q6_K, 7,56 GB; Q8_0, 9,79 GB; F16/BF16, 18,41 GB.
- GPU recomendadas: RTX 3080 Laptop se uso para la evaluacion de cuantizacion; cualquier GPU con CUDA, Metal o Vulkan compatible con llama.cpp. Para precisiones altas (Q8_0 en adelante) se recomienda 12 GB de VRAM o mas; para F16/BF16, 24 GB o mas.
- Cabe en GPU consumer: si. Q4_K_M y Q5_K_M caben en tarjetas de 8 GB; Q6_K en 10-12 GB; Q8_0 en 12-16 GB.
- Opciones de despliegue: llama.cpp (llama-server) con soporte CUDA, Metal, Vulkan y CPU. Requiere la version `b12621` o superior. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion se ejecuto en una RTX 3080 Laptop, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas de Ornith 1.5 9B ni de sus alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales verificables.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Ornith 1.5 9B (este) | 9.197.093.888 | no disponible | si (vision) | MIT | GGUF, safetensors (original) |
| Ornith 1.0 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

Ornith 1.5 se construye sobre Qwen3.5 y Gemma4 segun la model card, pero no se proporcionan especificaciones de esos modelos base ni resultados comparativos. No disponible para el resto de alternativas.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M no cumple el umbral de calidad del propio laboratorio (KL 0.0137 frente al limite de 0.01) y esta marcada como experimental; no se recomienda para produccion sin validacion propia.
- El test de fidelidad se limita a 12 prompts cortos y 64 tokens generados; no cubre contextos largos, imagenes ni tareas de razonamiento extenso.
- No se publican datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La lista de idiomas soportados no esta disponible; la evaluacion solo cubre ingles y chino.
- La longitud de contexto no se documenta en la informacion proporcionada.
- El uso de imagenes requiere cargar el fichero mmproj adicional, lo que incrementa el consumo de memoria en unos 918 MB.
- La licencia MIT permite uso comercial, pero los ficheros son un derivado del modelo original y heredan su licencia; conviene revisar la model card original por si hubiera terminos adicionales.
- La conversion reescribe 193 de 775 tensores por formula; aunque estan cubiertos por el test de tokens, cualquier uso que dependa de los pesos exactos de atencion lineal debe validarse.
- Requiere llama.cpp `b12621` o superior; versiones anteriores pueden no cargar correctamente los tensores de atencion lineal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moonbox-dev/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp

# aliqaseef/ThinkingCap-Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS.gguf

## Resumen

ThinkingCap-Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS es una cuantizacion GGUF de comunidad del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune desarrollado por BottleCap AI sobre la arquitectura Qwen4-35B-A3B de Alibaba Qwen. El artefacto lo publica el usuario aliqaseef en Hugging Face y su proposito es ofrecer una version de bajo peso (37,3 GB en total, dividida en dos ficheros) ejecutable en llama.cpp para equipos con recursos limitados, manteniendo la estructura de mezcla de expertos (MoE) del modelo original.

El modelo subyacente es un transformer MoE con 56.376.690.560 parametros totales y, segun la nomenclatura "35B-A3B", aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token. ThinkingCap anade un tensor de gran tamano denominado `per_layer_token_embd.weight` (PLE/N-gram) que en esta build se separa en un segundo fichero GGUF de 20,28 GiB en Q8_0, mientras que los 911 tensores principales se cuantizan de forma mixta con tipos que van de IQ2_XXS a BF16.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion mixta poco habitual (asignacion por tensor derivada de ISTA, con el tensor PLE aislado), y por otro advierte de una limitacion importante de precision, ya que la conversion se hizo desde un checkpoint Q8_0 y no desde los pesos BF16 originales. Es, por tanto, un artefacto para experimentacion y despliegue local, no una release oficial de Qwen ni de BottleCap AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con tensor PLE/N-gram por capa |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ3_XXS por defecto, con overrides IQ3_S, IQ2_S, IQ2_XS, IQ2_XXS, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 y BF16; tensor PLE en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF dividido en 2 ficheros (split.count = 2, 912 tensores) |

## Arquitectura y entrenamiento

La arquitectura de partida es Qwen4-35B-A3B, un transformer con capas de mezcla de expertos en el que solo se activa una fraccion reducida de parametros por token (de ahi la designacion A3B). ThinkingCap, el fine-tune de BottleCap AI, incorpora ademas un tensor de embeddings por capa de gran tamano (`per_layer_token_embd.weight`), asociado a un mecanismo PLE/N-gram, que en esta cuantizacion se extrae a un fichero aparte por su volumen (20,28 GiB en Q8_0). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune.

El proceso de cuantizacion es el elemento tecnico diferencial. Se uso un build de llama.cpp en la revision b13146 con un parche en el loader de Qwen4 para permitir la ausencia del tensor PLE durante la pasada principal, y una asignacion por tensor derivada de ISTA (los ficheros `ista-iq3_xxs-rco-allocation-main-only.txt` y `ista-iq3_xxs-rco-allocation-with-ple.txt` acompanan al repo). La matriz de importancia empleada es la del Qwen4 base (`Qwen4-35B-A3B-imatrix.gguf`), no una especifica de ThinkingCap. La model card advierte explicitamente de que la conversion se hizo desde Q8_0 y no desde BF16, por lo que no cabe esperar equivalencia numerica con una cuantizacion RCO directa desde el checkpoint original.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline de llama.cpp indican uso orientado a dialogo multi-turno.
- Razonamiento y modo "thinking": el nombre ThinkingCap sugiere capacidades de razonamiento extendido; la model card no detalla el formato ni las etiquetas think.
- Mezcla de expertos: enrutamiento disperso con aproximadamente 3B parametros activos, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total.
- Entrada multimodal: la model card menciona que el proyector multimodal (mmproj) no esta incluido y que la entrada de imagen requeriria el proyector del repo upstream de ThinkingCap, por lo que la vision no esta garantizada con este artefacto.
- Tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a la cuantizacion mixta y al split en dos ficheros, el modelo puede cargarse en llama.cpp en equipos con 24-32 GB de VRAM combinando los dos GGUF, algo inviable con el checkpoint BF16 completo.
- Experimentacion con tecnicas de cuantizacion: el repositorio incluye las recetas de asignacion ISTA por tensor, lo que lo convierte en un banco de pruebas para investigar el impacto de distintos tipos de cuantizacion sobre un MoE con tensor PLE.
- Prototipado de asistentes conversacionales: el tag `conversational` y el soporte de llama.cpp permiten montar un chatbot local multi-turno sin depender de APIs externas.
- Evaluacion de fine-tunes sobre Qwen4: util para comparar el comportamiento de ThinkingCap frente al Qwen4 base en tareas de razonamiento, usando el mismo runtime y una cuantizacion comparable.
- Investigacion sobre el tensor PLE/N-gram: al mantener el PLE en Q8_0 en un fichero separado, se puede estudiar su contribucion a la calidad de salida sustituyendo o aislando ese sidecar.
- Integracion en pipelines de CI para pruebas de regresion de modelos: un GGUF de 37 GB es manejable en runners con GPU y permite validar respuestas de forma automatizada antes de promover un modelo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 37,3 GB en disco (14,47 GiB el fichero principal y 20,28 GiB el PLE en Q8_0); con overhead de contexto y cache KV, se recomienda al menos 40-48 GB de VRAM para cargar ambos ficheros en GPU, o bien dividir entre GPU y RAM del sistema.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU (por ejemplo, dos RTX 4090 de 24 GB) para mantener todo el modelo en VRAM.
- GPU de consumo: cabe parcialmente en una RTX 4090 o RTX 3090 de 24 GB solo si se descarga parte del modelo a RAM del sistema mediante offloading en llama.cpp; el fichero PLE de 20,28 GiB en Q8_0 es el principal cuello de botella.
- Opciones de despliegue: llama.cpp (runtime de referencia, revision b13146 o posterior con soporte del layout split de Qwen4); Ollama solo si admite el formato de dos ficheros; vLLM y TGI no estan confirmados para esta arquitectura y layout.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3B parametros activos, el throughput por token deberia ser superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS (esta ficha) | 56,4B totales, ~3B activos | no disponible | Apache-2.0 | GGUF split (2 ficheros) | Cuantizacion mixta desde Q8_0, PLE en Q8_0 |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 56,4B totales, ~3B activos | no disponible | Apache-2.0 | safetensors | Modelo fine-tune original en BF16 |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF | 56,4B totales, ~3B activos | no disponible | Apache-2.0 | GGUF | Cuantizaciones de referencia del autor del fine-tune |
| bartowski/bottlecapai_ThinkingCap-Qwen4-35B-A3B-GGUF | 56,4B totales, ~3B activos | no disponible | Apache-2.0 | GGUF | Fuente Q8_0 empleada en esta build |

## Limitaciones y advertencias

- Precision degradada por doble cuantizacion: la build parte de un checkpoint Q8_0, no de BF16, por lo que la perdida de informacion previa no se recupera; los resultados no son equivalentes a una cuantizacion RCO directa desde el original.
- Matriz de importancia generica: se uso la imatrix del Qwen4 base y no una calibrada para ThinkingCap, lo que puede penalizar la calidad en dominios especificos del fine-tune.
- Layout de dos ficheros: ambos GGUF deben mantenerse juntos en el mismo directorio; sustituir el sidecar PLE por otro fichero (por ejemplo, un PLE en IQ4_NL) puede romper la compatibilidad si no coinciden nombre de tensor, dimensiones, checkpoint de origen y metadatos de split.
- Compatibilidad de runtime no garantizada: la model card advierte de que la validacion fue a nivel de fichero y que no todos los motores de inferencia soportan la arquitectura Qwen4 con PLE; es necesario probar en llama.cpp b13146 o posterior.
- Vision no incluida: falta el proyector multimodal (mmproj); la entrada de imagen requiere el proyector del repo upstream de ThinkingCap.
- Idiomas no documentados: no hay lista oficial de idiomas soportados en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero se remite a los terminos de los repositorios upstream de ThinkingCap y Qwen4 para atribucion completa.
- Artefacto no oficial: no es una release de Qwen ni de BottleCap AI; sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este fine-tune en la informacion disponible; deben asumirse los del modelo base Qwen4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aliqaseef/ThinkingCap-Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS.gguf
- Modelo fine-tune ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF upstream de ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Fuente Q8_0 de bartowski: https://huggingface.co/bartowski/bottlecapai_ThinkingCap-Qwen4-35B-A3B-GGUF
- Imatrix del Qwen4 base: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- llama.cpp (revision b13146): https://github.com/ggml-org/llama.cpp/tree/b13146

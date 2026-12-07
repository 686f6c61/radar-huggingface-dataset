# flintglass/Inkling-2-Mini-PrismCode-v2

## Resumen

Inkling-2-Mini-PrismCode-v2 es un ajuste fino (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con arquitectura de bucles (looped MoE) publicado bajo licencia Apache-2.0. Lo desarrolla Flintglass Labs y su proposito es especializar el modelo base en generacion de codigo Python verificado por ejecucion, mediante aprendizaje por refuerzo con recompensa verificable (RLVR) y el algoritmo GRPO. El modelo tiene 26.388.641.280 parametros totales y se distribuye en formato safetensors (BF16), con cuantizaciones GGUF disponibles en un repositorio aparte.

La propuesta central del autor es que el ajuste mejora de forma sustancial el rendimiento en tareas de codigo Python dificiles sin recurrir a SFT sintetico ni a destilacion de modelos propietarios. Segun la model card, el modelo pasa de 25,27% a 67,93% en el benchmark fuera de distribucion PrismCode-Hard y alcanza 89,63% en HumanEval+ (EvalPlus Strict), ademas de reducir el numero de tokens generados en torno a un 44%. Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente en la informacion disponible.

El modelo esta pensado para desarrolladores que necesitan un generador de codigo Python con buen comportamiento en problemas algoritmicos y de estructuras de datos, y que valoran la parsimonia en la generacion (menos tokens, menor latencia). Su licencia Apache-2.0 permite uso comercial, aunque el modelo base y los datos de entrenamiento deben evaluarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped MoE), segun model card del modelo base |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K (repo separado); pesos principales en BF16 |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF; incluye adaptador LoRA PEFT en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, descrito en la model card como un transformer MoE con bucles (looped MoE) bajo licencia Apache-2.0. Sobre ese base se aplica un ajuste con PEFT LoRA (rango 32) que posteriormente se fusiona en BF16, y se publica ademas el adaptador LoRA independiente en el directorio `lora/`. El pipeline multimodal declarado en los tags (image-text-to-text) sugiere que el modelo base conserva capacidades de vision, aunque la model card no detalla el uso de imagen en este fine-tune.

El entrenamiento es puramente on-policy con GRPO con recorte tipo PPO, 40 pasos, 8 rollouts por prompt y una mezcla 50/50 de tareas de Python permisivas y tareas del corpus PrismCode-Hard con oraculos diferenciales. La recompensa se basa en ejecucion real en un sandbox aislado (`python3 -I`): +1,0 si pasa los tests y -0,15 si hay error de sintaxis. No se emplea SFT sintetico ni destilacion de modelos propietarios. La evaluacion se realiza con temperatura 0,0 y `reasoning_effort=0.0`, con parada en el token `<|content_model_end_sampling|>`.

## Capacidades

- Generacion de codigo Python: funciones, algoritmos y estructuras de datos, con enfasis en problemas dificiles verificados por tests.
- Razonamiento algoritmico: el entrenamiento con oraculos diferenciales apunta a mejorar la correccion en casos limite.
- Generacion parsimoniosa: segun el autor, produce aproximadamente un 44% menos de tokens que el base, lo que reduce latencia.
- Modo de razonamiento controlable: el chat template acepta el parametro `reasoning_effort`, con valor 0,0 en la evaluacion.
- Capacidades multimodales heredadas del base: los tags incluyen image-text-to-text y el repo GGUF menciona `mmproj`, aunque la model card no detalla su uso.
- Soporte de plantilla de chat conversacional (`apply_chat_template`) con roles system/user.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Generacion de funciones Python en produccion: el modelo puede integrarse en un pipeline que reciba una firma y docstring y devuelva un bloque de codigo, apoyandose en su alto rendimiento en HumanEval+ y en la reduccion de tokens para bajar coste por peticion.
- Resolucion de problemas algoritmicos en entornos de evaluacion: adecuado para plataformas de practicas o entrevistas tecnicas donde se ejecutan tests unitarios, gracias al entrenamiento con recompensa verificada por ejecucion.
- Asistente de refactorizacion acotada: con contexto conversacional y salida restringida a un bloque de codigo, puede proponer reescrituras de funciones con tests de regresion como filtro.
- Generacion de tests unitarios: a partir de una funcion existente, el modelo puede producir casos de prueba que luego se validan en CI, aprovechando su familiaridad con suites estrictas tipo EvalPlus.
- Autocompletado y generacion en IDE: su menor numero de tokens generados reduce la latencia percibida en herramientas de asistencia en editor.
- Generacion de soluciones para corpus internos de problemas: util para crear datasets de entrenamiento o evaluacion de otros modelos, ejecutando las salidas en sandbox antes de aceptarlas.
- Prototipado rapido de scripts de analisis de datos en Python, con validacion posterior mediante ejecucion.

## Benchmarks y rendimiento

Datos de la model card del autor (Pass@1, temperatura 0,0, ejecucion real en sandbox, 910 tareas):

| Benchmark | Tareas | Base | v1 | v2 | Delta vs Base |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus Strict) | 164 | 81,10% | 87,80% | 89,63% | +8,53 pts |
| MBPP+ (EvalPlus Strict) | 378 | 79,37% | 78,84% | 79,37% | +0,00 |
| EvalPlus Strict Macro | 542 | 80,23% | 83,32% | 84,50% | +4,27 pts |
| PrismCode-Hard (OOD, 8.214 asserts) | 368 | 25,27% | no disponible | 67,93% | +42,66 pts |
| Macro de 3 benchmarks | 910 | 61,91% | no disponible | 78,98% | +17,07 pts |

El autor reporta ademas una reduccion de tokens del 44% en HumanEval+ y MBPP+ y del 32% en PrismCode-Hard. No se han publicado resultados de benchmarks independientes en la informacion disponible; todas las cifras proceden de la model card y no han sido replicadas por terceros.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 53 GB solo para pesos (26,4 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para inferencia comoda.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o multiples GPU con `device_map="auto"`.
- Cuantizacion GGUF: Q4_K_M y Q6_K disponibles en el repositorio GGUF del autor; Q4_K_M puede permitir ejecucion en GPUs consumer de 24 GB (RTX 4090) con contexto moderado, aunque el dato exacto de VRAM no esta disponible.
- Despliegue: transformers (con `trust_remote_code=True`), llama.cpp u Ollama mediante los GGUF, y potencialmente vLLM o TGI si el modelo base es compatible (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles de forma absoluta; la model card indica que genera aproximadamente un 44% menos de tokens, lo que el autor traduce en una mejora de velocidad de aproximadamente 1,8x frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismCode-v2 | 26,4 B | no disponible | 89,63% (autor) | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4 B | no disponible | 81,10% (autor) | Apache-2.0 | Hugging Face |
| Inkling-2-Mini-PrismCode (v1) | 26,4 B | no disponible | 87,80% (autor) | Apache-2.0 | Hugging Face |

No se dispone de datos verificados de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que no se incluyen alternativas externas.

## Limitaciones y advertencias

- Especializado en Python: el entrenamiento se centra en tareas Python y el modelo declara solo ingles; el rendimiento en otros lenguajes de programacion o idiomas no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes o logica incorrecta que pase tests superficiales pero falle en casos limite no cubiertos.
- Benchmarks no verificados de forma independiente: todas las cifras proceden de la model card del autor y deben tratarse con cautela hasta su replicacion.
- Sesgos: no se documentan analisis de sesgos; el corpus de entrenamiento y el base pueden arrastrar sesgos de sus datos originales.
- Dependencia del modelo base: hereda las limitaciones, la tokenizacion y el comportamiento del chat template de thinkingmachines/Inkling-2-Mini, incluido el uso de `trust_remote_code=True`, que implica ejecutar codigo del repositorio.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset PrismCode-Hard por separado.
- Contexto: la longitud de contexto no esta disponible en la informacion, lo que impide garantizar tareas de contexto largo.
- Madurez: el repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode-v2-GGUF
- Version anterior (v1): https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Coleccion Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini

# Droptops/Inkling-2-Mini-Apex-NVFP4

## Resumen

Inkling-2-Mini-Apex-NVFP4 es una cuantizacion y optimizacion del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Droptops. Sobre el modelo base se han fusionado cuatro adaptadores de aprendizaje por refuerzo, se han cuantizado los expertos de las 24 capas a NVFP4 y se ha anadido un modelo borrador (drafter) DFlash2-Apex, entrenado a partir de Inco AI's DFlash2, para decodificacion especulativa. El repositorio contiene tanto el modelo objetivo (target) como el borrador.

El paquete esta disenado para ejecutarse en una unica NVIDIA DGX Spark (GB10) mediante TensorFold, con un rendimiento medido de 107,16 tokens/s de media en cinco peticiones individuales y 154,75 tokens/s combinados con cuatro peticiones concurrentes. El shard principal ocupa 17,61 GB y el borrador 0,99 GB.

Su relevancia radica en que demuestra un flujo completo de optimizacion para inferencia local de un modelo MoE cuantizado a NVFP4 con decodificacion especulativa, aunque la validacion se limita a mediciones de velocidad y no a calidad de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 capas con expertos cuantizados a NVFP4); modelo base inkling2_loop |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion de referencia con 4 slots de 32K) |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 (KV cache en la configuracion de referencia); etiquetado como 8-bit con modelopt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard principal de 17,61 GB + drafter de 0,99 GB + mtp.safetensors por compatibilidad) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un modelo de arquitectura MoE con 24 capas. Sobre esa base, el autor fusiono cuatro adaptadores de aprendizaje por refuerzo y cuantizo los expertos de todas las capas a NVFP4 mediante modelopt. Adicionalmente entreno un borrador DFlash2-Apex (derivado de Inco AI's DFlash2) para decodificacion especulativa: el borrador propone tokens y el modelo objetivo los verifica, lo que acelera la generacion.

El repositorio incluye el archivo mtp.safetensors original por compatibilidad, pero las mediciones publicadas usan el directorio drafter/. Segun la model card, una carga limpia en TensorFold reporta 15,62 GiB para los pesos del modelo de lenguaje, 0,59 GiB para vision y 1,52 GiB fijos para DFlash2, antes de cache por stream y otras asignaciones en tiempo de ejecucion. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO mas alla de los cuatro adaptadores de RL fusionados.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento con modo thinking: la configuracion de referencia reserva 1024 tokens para razonamiento (--thinking-reserve 1024) y los benchmarks cuentan tokens de razonamiento en la tasa de generacion.
- Generacion de codigo: los prompts de benchmark cubren Python, SQL (funciones ventana de PostgreSQL) y kernels Triton (LayerNorm).
- Matematicas: el benchmark incluye conteo de enteros con restricciones de divisibilidad y desigualdades.
- Decodificacion especulativa con drafter DFlash2-Apex integrado en el repositorio.
- Capacidades de vision: la carga de TensorFold reporta 0,59 GiB para vision, lo que indica soporte multimodal en el modelo base, aunque no se detallan las tareas concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en DGX Spark: el paquete esta optimizado y medido para una unica NVIDIA DGX Spark (GB10) con TensorFold, alcanzando 107,16 tokens/s en peticiones individuales y 154,75 tokens/s con cuatro peticiones concurrentes, lo que lo hace adecuado para despliegues en un solo nodo con 32K de contexto.
- Generacion de codigo en produccion local: los benchmarks con prompts de Python, SQL y Triton muestran tasas de 84,5 a 101,3 tokens/s, por lo que puede integrarse en flujos de autocompletado o generacion de codigo en entornos sin acceso a la nube.
- Asistencia matematica y razonamiento: el modo thinking con reserva de 1024 tokens y las tasas medidas en tareas de divisibilidad y desigualdades permiten usarlo en resolucion de problemas paso a paso.
- Servicio conversacional multi-turno: la ventana de 32.768 tokens con cuatro slots de 32K en la configuracion de referencia permite mantener conversaciones largas con contexto extenso.
- Servidor compatible con API OpenAI: el ejemplo de la model card usa /v1/chat/completions, por lo que puede sustituir a un endpoint OpenAI en herramientas existentes sin cambios de cliente.
- Evaluacion de decodificacion especulativa: el repositorio incluye benchmark.py y benchmarks.json para reproducir las mediciones de velocidad con prompts concretos, util para equipos que investigan tecnicas de aceleracion de inferencia.
- Despliegue con vision: la carga reporta 0,59 GiB para vision, lo que permite escenarios multimodales en el mismo nodo, aunque no se documentan tareas especificas.

## Benchmarks y rendimiento

Los datos publicados miden velocidad de generacion (tokens/s), no calidad de respuesta. Comparan el borrador original DFlash2 con DFlash2-Apex sobre el mismo modelo objetivo Apex, en una DGX Spark (GB10) con TensorFold, temperatura 0 y streaming:

| Peticion | DFlash2 original (tok/s) | DFlash2-Apex (tok/s) | Tokens generados / tope |
|---|---:|---:|---:|
| Conteo de enteros con restricciones de divisibilidad | 135,7 | 137,1 | 481 / 600 |
| Desigualdad | 129,0 | 127,6 | 600 / 600 |
| Arbol rojo-negro en Python | 101,3 | 101,3 | 700 / 700 |
| LayerNorm en Triton | 81,6 | 85,3 | 700 / 700 |
| Funciones ventana de PostgreSQL | 84,5 | 84,5 | 600 / 600 |
| Media de cinco peticiones individuales | 106,42 | 107,16 | |
| Cuatro peticiones de codigo concurrentes, combinado | 151,02 | 154,75 | |

Datos adicionales de la model card:

- Tiempo medio hasta el primer delta (TTFT): 152,2 ms con DFlash2-Apex.
- Replay de comprobacion de release: 106,46 tok/s de media en las cinco peticiones individuales y 153,89 tok/s con cuatro peticiones concurrentes; cada peticion individual genero el mismo numero de tokens que en la ejecucion original, aunque no se compararon las secuencias de tokens.
- Resultado separado de 137,8 tok/s en matematicas procedente de una comparacion de formato anterior con el borrador original.

El propio autor advierte que la prueba mide velocidad de generacion y no puede establecer calidad de respuesta, generalizacion ni si la diferencia media de 0,74 tok/s se repetira; ademas, los prompts de entrenamiento del borrador incluyeron tareas similares, incluida la misma desigualdad.

## Requisitos de hardware

- VRAM estimada: carga limpia en TensorFold de 15,62 GiB para pesos del modelo de lenguaje, 0,59 GiB para vision y 1,52 GiB fijos para DFlash2, antes de cache por stream y otras asignaciones en tiempo de ejecucion. La configuracion de referencia declara WEIGHTS_GIB=38.
- GPU recomendadas: NVIDIA DGX Spark (GB10), unica plataforma medida y soportada por la receta de TensorFold.
- GPU de consumo: la model card indica explicitamente que esta configuracion excede la VRAM de una RTX 5070 de 12 GB y de una RTX 5060 Ti de 16 GB; ninguna de las dos fue medida. Las releases GGUF mas pequenas del modelo base usan otros pesos y runtimes.
- Opciones de despliegue: TensorFold con la receta MiaAI-Lab Inkling-2-Mini-DGX-Spark-TensorFold (commit df1a5abc8a58aaab749863baf3e8b9f501d58936), requisitos de Docker de NVIDIA y Hugging Face CLI. No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: TTFT medio de 152,2 ms; 107,16 tok/s en peticiones individuales (137,1 tok/s maximo en la peticion de matematicas mas rapida); 154,75 tok/s combinados con cuatro peticiones concurrentes; 106,46 y 153,89 tok/s en el replay de release.
- Configuracion de referencia: DRAFTS=1, DRAFTER=dflash2, KV_DTYPE=fp8, PARALLEL=1, CONTEXT=32768, MAX_TOKENS=2048, --loop-guard, --thinking-reserve 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Droptops/Inkling-2-Mini-Apex-NVFP4 | no disponible | 32.768 | 107,16 tok/s (1 peticion), 154,75 tok/s (4 concurrentes) en DGX Spark | Apache 2.0 | Hugging Face, safetensors NVFP4 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 (borrador original) | no disponible | no disponible | 106,42 tok/s (1 peticion), 151,02 tok/s (4 concurrentes) sobre Apex | no disponible | Hugging Face |
| Releases GGUF mas pequenas del modelo base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al ecosistema Inkling-2 Mini porque la informacion proporcionada no incluye modelos de otras familias con los que contrastar parametros, contexto o calidad.

## Limitaciones y advertencias

- Los benchmarks publicados miden exclusivamente velocidad de generacion; no hay datos de calidad, MMLU, HumanEval ni otros indicadores de rendimiento en tareas.
- El autor advierte que los prompts de entrenamiento del borrador incluyeron tareas similares a las del benchmark (incluida la misma desigualdad), por lo que la mejora de 0,74 tok/s de media puede no repetirse.
- No se compararon las secuencias de tokens entre la ejecucion original y el replay de release.
- La configuracion excede la VRAM de GPUs de consumo de 12 GB y 16 GB (RTX 5070, RTX 5060 Ti); no hay mediciones en esas tarjetas.
- El despliegue documentado depende de TensorFold y de requisitos Docker de NVIDIA en DGX Spark; no se documentan rutas alternativas como vLLM, llama.cpp u Ollama.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad multilingue.
- El modelo base tiene capacidades de vision (0,59 GiB reportados), pero no se documentan tareas ni evaluaciones multimodales.
- La licencia Apache 2.0 del paquete no garantiza que los pesos del modelo base o los adaptadores fusionados tengan la misma licencia; conviene verificar la licencia de thinkingmachines/Inkling-2-Mini antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-20, por lo que no hay validacion comunitaria independiente.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Droptops/Inkling-2-Mini-Apex-NVFP4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador original DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Mediciones y prompts: https://huggingface.co/Droptops/Inkling-2-Mini-Apex-NVFP4/blob/main/benchmarks.json
- Script de replay: https://huggingface.co/Droptops/Inkling-2-Mini-Apex-NVFP4/blob/main/benchmark.py
- Checksums: https://huggingface.co/Droptops/Inkling-2-Mini-Apex-NVFP4/blob/main/SHA256SUMS
- Resultados del replay: https://huggingface.co/Droptops/Inkling-2-Mini-Apex-NVFP4/blob/main/replay.json
- Directorio del drafter: https://huggingface.co/Droptops/Inkling-2-Mini-Apex-NVFP4/tree/main/drafter
- Receta TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold/tree/df1a5abc8a58aaab749863baf3e8b9f501d58936

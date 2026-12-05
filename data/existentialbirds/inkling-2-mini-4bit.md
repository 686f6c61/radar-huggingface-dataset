# existentialbirds/Inkling-2-Mini-4bit

## Resumen

Inkling-2-Mini-4bit es una cuantizacion en 4 bits del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollada por Thinking Machines Lab y convertida al formato MLX por el usuario existentialbirds. Se trata de un modelo vision-lenguaje (VLM) con arquitectura Mixture of Experts (MoE) y un mecanismo de capas recurrentes en bucle ("looped layer visits"), con 26.388 millones de parametros totales. El checkpoint esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm, lo que permite desplegar un modelo de 26B en un unico equipo con 48 GB de memoria unificada.

El modelo resuelve el problema de ejecutar un VLM de gran tamano en hardware de consumo Apple, manteniendo una fidelidad numerica alta respecto al checkpoint original en NVFP4 (coseno de logits del primer token entre 0,9986 y 0,9996, KL de softmax de 0,00000 nats). La cuantizacion es de precision mixta: los expertos MoE enrutados conservan sus formatos de origen (nvfp4 en las capas 0-19, mxfp8 en las 20-23), mientras que las capas densas de texto se convierten a 4 bits afines con group_size=64, y la torre de vision y el estado de router/loop se mantienen en BF16/FP32.

Su relevancia actual radica en que demuestra que un modelo MoE multimodal de 26B con contexto de 131K tokens puede servirse en un Apple M4 Max con 48 GB a velocidades utiles (46,5 tok/s en decodificacion individual, 93,3 tok/s agregados con 4 secuencias concurrentes) y con un pico de memoria de 23,9 GiB, gracias a optimizaciones de prefill y atencion relativa global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes en bucle (inkling2_loop) y torre de vision (inkling2_vision) |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131K tokens (validado hasta 132,8K) |
| Tipos de cuantizacion | 4-bit afin (group_size=64) en capas densas de texto; nvfp4 (group_size=16) en expertos MoE capas 0-19; mxfp8 (group_size=32) en expertos MoE capas 20-23; BF16/FP32 en torre de vision y estado router/loop |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout mlx-vlm), 17,27 GB / 16,08 GiB, 5,24 bpw |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora un mecanismo de capas recurrentes en bucle: cada token realiza 48 visitas a capas en bucle, segun indica la model card. Incluye una torre de vision independiente (inkling2_vision) que permite el procesamiento de imagenes junto con texto, con pipeline image-text-to-text. La cuantizacion preserva los formatos de origen de los expertos enrutados para que el kernel inkling2_grouped_expert_qmv opere sin recuantizar, lo que reduce la perdida de calidad respecto a una cuantizacion uniforme.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base referencia la documentacion de datos de entrenamiento de Thinking Machines Lab, pero su contenido no se detalla aqui. La innovacion tecnica destacable de esta version es la conversion a MLX con precision mixta y el soporte de decodificacion especulativa mediante un modelo drafter complementario (Inkling-2-Mini-DSpark-mlx-vlm-4bit), que alcanza 54,3 tok/s en generacion de codigo a temperatura 0,6.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 131K tokens).
- Razonamiento con niveles de esfuerzo configurables mediante reasoning_effort ("none", "low", "medium", "high"; valor por defecto 0,9).
- Comprension de imagenes (vision) a traves de image_url en el pipeline image-text-to-text.
- Tool calling / function calling con el formato inkling, validado en las pruebas del autor.
- Generacion de codigo, con soporte opcional de decodificacion especulativa para acelerar este caso de uso.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Modo de razonamiento (thinking) controlable por nivel, con etiquetas think gestionadas por la plantilla de chat.
- Procesamiento de contexto largo con recuperacion exacta de informacion (needle retrieval 3/3 a 33,2K y 132,8K tokens).

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo gestiona dialogos multi-turno con hasta 131K tokens de contexto, adecuado para usuarios que necesitan privacidad y no quieren enviar datos a la nube, con un pico de 23,9 GiB en un M4 Max de 48 GB.
- Analisis de documentos e imagenes: al ser un VLM, puede recibir imagenes via image_url y combinarlas con texto largo, util para extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo locales.
- Generacion de codigo en el editor: con el drafter DSpark y decodificacion especulativa alcanza 54,3 tok/s a temperatura 0,6, lo que lo hace viable para autocompletado y generacion de funciones en entornos de desarrollo sobre macOS.
- Agentes con tool calling: el soporte del formato inkling permite integrarlo en pipelines de agentes que invocan funciones externas, con razonamiento multi-paso controlado por reasoning_effort.
- Procesamiento por lotes en local: con 4 secuencias concurrentes alcanza 93,3 tok/s agregados, adecuado para tareas de clasificacion, resumen o extraccion sobre lotes de documentos en un unico equipo.
- Recuperacion aumentada (RAG) con contexto largo: la validacion de needle retrieval a 132,8K tokens lo hace apto para inyectar grandes volumenes de documentacion y responder preguntas sobre ellos sin truncar.
- Prototipado e investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para experimentar con modelos MoE multimodales sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Max 40c GPU, 48 GB, macOS 26.6.1, con T=0,6 y reasoning_effort="none":

| Metrica | Base NVFP4 | mlx-vlm stock + 4-bit | perf/inkling2-serving + flags |
|---|---:|---:|---:|
| Decodificacion c1 (mediana de 6) | 33,1 tok/s | 44,1 tok/s | 46,5 tok/s |
| Decodificacion agregada c4 | 16,2-34,7 tok/s (swap) | 79,4 tok/s | 93,3 tok/s |
| Prefill en frio (3,3K / 25,6K) | 333 / 307 tok/s | 551 / 524 tok/s | 591 / 547 tok/s |
| TTFT corto / arranque | 245 ms / 9,2 s | 198 ms / 7,3 s | 196 ms / 5,3 s |
| Memoria pico (<= 33K ctx) | 34,3 GiB | 29,9 GiB | 23,9 GiB |

Validacion a T=0: coseno de logits del primer token frente al base NVFP4 de 0,9986-0,9996, KL de softmax de 0,00000 nats. Needle retrieval 3/3 exacto a 33,2K (23,9 GiB) y 3/3 exacto a 132,8K (22,7 tok/s de decodificacion, 30,1 GiB). Prueba de concurrencia sostenida: 6/6 exacto en 2 flujos de 67,3K (25,2 GiB). Modos verificados: chat, razonamiento, tool calls inkling y vision.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,9 GiB de pico para contexto <= 33K; 30,1 GiB para 132,8K; 25,2 GiB en 2 flujos concurrentes de 67,3K. El checkpoint ocupa 16,08 GiB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor valida en Apple M4 Max 40c GPU con 48 GB. No hay datos de rendimiento en GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 32 GB o mas de memoria unificada (el pico medido es 23,9 GiB a contexto moderado), y con 48 GB para contexto largo.
- Opciones de despliegue: mlx-vlm (servidor mlx_vlm.server) con la rama perf/inkling2-serving del repositorio de existential-birds; decodificacion especulativa opcional con el drafter DSpark (--draft-kind dflash --draft-block-size 5). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFT de 196 ms, arranque de 5,3 s, 46,5 tok/s en decodificacion individual y 93,3 tok/s agregados con 4 secuencias. Prefill de 591 tok/s a 3,3K y 547 tok/s a 25,6K. La flag --prefill-step-size 512 limita las asignaciones de mascara de atencion relativa global a 6,1 GiB (frente a 24,3 GiB con 2048) para contexto de 131K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-4bit (este) | 26,4B | 131K | Apache 2.0 | MLX, Apple Silicon | Cuantizacion 4-bit de precision mixta, VLM, MoE con capas en bucle |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | 131K | Apache 2.0 | Pesos originales NVFP4 | Checkpoint de referencia, mayor uso de memoria (34,3 GiB pico) |
| Inkling-2-Mini-DSpark-mlx-vlm-4bit | no disponible | no disponible | Apache 2.0 | MLX | Drafter complementario para decodificacion especulativa en codigo |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El rendimiento medido corresponde exclusivamente a Apple Silicon (M4 Max); no hay datos para otras plataformas.
- Requiere una rama especifica de mlx-vlm (perf/inkling2-serving) instalada desde Git, no una version estable publicada.
- La decodificacion especulativa con el drafter DSpark solo esta recomendada para generacion de codigo; el autor indica desactivarla para prosa muestreada o lotes c4.
- El nivel de razonamiento se configura con reasoning_effort, no con enable_thinking; usar la etiqueta incorrecta puede degradar el comportamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sujeto a la Model Acceptable Use Policy de Thinking Machines Lab ademas de la licencia Apache 2.0; conviene revisar ambas para uso comercial.
- La cuantizacion, aunque validada con alta fidelidad numerica, puede introducir degradaciones no medidas en tareas fuera de las probadas (chat, razonamiento, tool calls, vision).
- El contexto maximo validado es 132,8K; superar ese limite no esta garantizado.
- No se detallan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/existentialbirds/Inkling-2-Mini-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter complementario: https://huggingface.co/existentialbirds/Inkling-2-Mini-DSpark-mlx-vlm-4bit
- Repositorio de benchmarks Peregrine: https://github.com/existential-birds/peregrine
- Rama mlx-vlm usada: https://github.com/existential-birds/mlx-vlm/tree/perf/inkling2-serving
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Documentacion de datos de entrenamiento: https://thinkingmachines.ai/training-data-documentation/

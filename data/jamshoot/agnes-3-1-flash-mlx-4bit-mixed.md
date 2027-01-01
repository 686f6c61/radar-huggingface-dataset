# Jamshoot/Agnes-3.1-Flash-MLX-4bit-Mixed

## Resumen

Agnes 3.1 Flash MLX 4bit Mixed es una cuantizacion comunitaria, publicada por el usuario Jamshoot, del modelo multimodal Agnes 3.1 Flash de Agnes-AI, adaptada para su ejecucion en Apple Silicon mediante la libreria MLX (con soporte nativo de texto e imagen en oMLX). El modelo original es un transformer de mezcla de expertos (MoE) con codificador de vision, pensado para generacion de texto, razonamiento, codigo y flujos agenticos con tool calling y contexto largo.

La conversion aplica cuantizacion afin de MLX con grupos de 64 y una asignacion mixta 4/4/8: 4 bits para los expertos enrutados (147 proyecciones) y la tabla de embeddings n-grama PLE (128 partes), 8 bits para las proyecciones densas de texto, expertos compartidos, embeddings de tokens y cabeza de salida (526 matrices), y BF16 o INT64 original para el codificador de vision, routers, normas y convoluciones (906 tensores). Los pesos ocupan 35,47 GiB en disco frente a 118,51 GiB en BF16, una reduccion del 70%.

Su relevancia radica en que permite ejecutar un modelo de 63.622.313.200 parametros originales en un Mac con memoria unificada de 48 GiB, con una concordancia del 96,96% en la eleccion del siguiente token respecto al BF16 en las primeras 32 posiciones o hasta EOS en modo de razonamiento alto, y con recuperacion correcta de informacion en entradas de 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con 48 capas de decoder, codificador de vision y cabeza MTP; loader `qwen4_exp` |
| Parametros totales | 63.622.313.200 (valores BF16 originales verificados durante la conversion) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens declarados (maximo probado: 131.072 tokens) |
| Tipos de cuantizacion | MLX affine, grupos de 64, escalas y sesgos BF16; esquema mixto 4/4/8 (4 bits en expertos enrutados y PLE, 8 bits en matrices densas, BF16/INT64 en el resto) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 archivos de pesos, libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Agnes 3.1 Flash emplea una arquitectura de mezcla de expertos con 48 capas de decoder, un codificador de vision integrado y una cabeza MTP (multi-token prediction) que se desactiva durante la evaluacion de rendimiento. La cuantizacion conserva la totalidad de la estructura original: todos los expertos enrutados (incluidos los de la cabeza MTP), la tabla de embeddings n-grama PLE, las proyecciones densas, los expertos compartidos, los embeddings de tokens, la cabeza de salida y el codificador de vision. El conversor separo las proyecciones gate/up fusionadas de los expertos, reordeno los ejes de convolucion y mapeo los nombres de tensor al loader integrado, manteniendo entradas de capa separadas para los bloques repetidos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original; la informacion proporcionada solo cubre el proceso de cuantizacion. La verificacion de la conversion compara los tensores cuantizados descomprimidos en FP32 con los 63.622.313.200 valores BF16 originales: los 906 tensores mantenidos en su precision original coinciden bit a bit tras alinear el layout, mientras que los expertos enrutados presentan un error L2 relativo del 9,582% (similitud coseno 0,995405), los embeddings n-grama del 9,095% (0,995868) y las matrices de 8 bits del 0,867% (0,999962), con un error L2 global del 9,080% y similitud coseno de 0,995881.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de razonamiento configurable (reasoning off / high reasoning).
- Generacion de codigo y tareas de programacion.
- Flujos agenticos y razonamiento multi-paso, con soporte de tool calling y function calling.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, codificador de vision incluido).
- Contexto largo: recuperacion de informacion verificada en entradas de 131.072 tokens, con ventana declarada de 1.048.576 tokens.
- Decodificacion especulativa mediante la cabeza MTP, disponible aunque desactivada en las pruebas de rendimiento del autor de la conversion.
- Carga bajo demanda de la tabla PLE desde SSD (10,73 GiB) para reducir la memoria activa, con opcion Auto en oMLX.

## Casos de uso

- Asistencia de codigo en local en un Mac: el modelo soporta generacion de codigo y tool calling, por lo que puede integrarse en editores o agentes de terminal en Apple Silicon sin enviar codigo a la nube, con 42,07 tokens/s en modo de razonamiento alto segun las mediciones del autor.
- Analisis de documentos largos: con recuperacion correcta en entradas de 131.072 tokens y una ventana declarada de 1.048.576, resulta adecuado para resumir o consultar registros extensos, contratos o bases de conocimiento procesadas en bloques de 512 tokens.
- Atencion al cliente multilingue (ingles y chino): conversaciones multi-turno con contexto largo y modo de razonamiento desactivable para respuestas rapidas (0,32 s de tiempo al primer token tras el calentamiento).
- Agentes autonomos con herramientas: el soporte de tool calling y razonamiento multi-paso permite construir pipelines que consulten APIs o ejecuten funciones, usando el modo de razonamiento alto para pasos de planificacion.
- Procesamiento de imagenes con preguntas en lenguaje natural: al incluir el codificador de vision y exponerse como pipeline image-text-to-text, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en local.
- Prototipado de investigacion en MLX: la concordancia del 96,96% con el BF16 en la eleccion del siguiente token y la baja divergencia KL (0,0136 nats/token en razonamiento alto) permiten usar esta cuantizacion para experimentos reproducibles en Mac antes de escalar a hardware de datacenter.
- Asistente de escritorio privado: el despliegue integro en oMLX con memoria activa de 24,26 GiB tras la carga facilita asistentes personales con datos sensibles que no salen del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas mediciones son las del autor de la cuantizacion en un Apple M5 Pro de 48 GiB con oMLX 0.8.9 y MLX 0.32.5:

| Medicion | Reasoning off | High reasoning |
|---|---:|---:|
| Velocidad de decodificacion | 42,49 tokens/s | 42,07 tokens/s |
| Tiempo mediano al primer token (tras calentamiento) | 0,32 s | 0,32 s |
| Memoria MLX activa tras la carga | 24,26 GiB | 24,26 GiB |
| Memoria MLX pico | 25,43 GiB | 25,43 GiB |

| Contexto largo | 65.536 tokens | 131.072 tokens |
|---|---:|---:|
| Tiempo de procesamiento de entrada | 53,21 s | 107,17 s |
| Memoria MLX pico (incluida la respuesta) | 27,72 GiB | 31,09 GiB |

| Fidelidad frente a BF16 | Mismo siguiente token | Concordancia | Divergencia KL media |
|---|---:|---:|---:|
| Reasoning off (respuestas de referencia con EOS) | 167 / 174 | 95,98% | 0,0658 |
| High reasoning (primeros 32 pasos o EOS) | 894 / 922 | 96,96% | 0,0136 |

Las pruebas de velocidad usaron 30 prompts en ingles con decodificacion greedy, cache nueva por peticion y presupuesto de salida de 1.024 tokens. La perplejidad de las respuestas de referencia fue 1,547 para BF16 y 1,538 para MLX en modo sin razonamiento.

## Requisitos de hardware

- Memoria unificada: los pesos ocupan 35,47 GiB en disco; con la tabla PLE cargada bajo demanda desde SSD (10,73 GiB), la memoria MLX activa medida tras la carga fue de 24,26 GiB y el pico de 25,43 GiB en prompts cortos, subiendo a 27,72 GiB con 65.536 tokens de entrada y 31,09 GiB con 131.072.
- Mac recomendado: el autor validó el modelo en un Apple M5 Pro con 48 GiB de memoria unificada; se requiere un Mac con Apple Silicon y memoria suficiente para pesos, cache KV y margen para el resto del sistema.
- No es apto para GPU NVIDIA ni CUDA: esta build usa el formato MLX y el loader `qwen4_exp` integrado en MLX/oMLX.
- Despliegue: oMLX 0.8.9 o superior con MLX 0.32.5 o superior, con el template de chat incluido y Trust Remote Code desactivado; no se mencionan vLLM, llama.cpp ni Ollama porque el formato de pesos es especifico de MLX.
- Configuracion recomendada en Mac de 48 GiB: una peticion simultanea, almacenamiento PLE en Auto y decodificacion especulativa MTP desactivada, reservando parte de la ventana de contexto para la respuesta y el razonamiento.
- Rendimiento: 42,49 tokens/s (sin razonamiento) y 42,07 tokens/s (razonamiento alto), con 0,32 s de tiempo mediano al primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Agnes 3.1 Flash MLX 4bit Mixed (esta ficha) | 63.622.313.200 (original BF16); cuantizado 4/4/8 | 1.048.576 declarados | 42,1 tokens/s en M5 Pro 48 GiB; 96,96% de concordancia con BF16 | Apache 2.0 | Hugging Face, libreria MLX |
| Agnes-AI/Agnes-3.1-Flash (BF16 original) | 63.622.313.200 | 1.048.576 declarados | Referencia; pesos de 118,51 GiB en BF16 | Apache 2.0 | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye otros modelos comparables de tamano o tarea equivalentes.

## Limitaciones y advertencias

- La cuantizacion introduce error en los pesos: error L2 relativo del 9,080% global, con 9,582% en expertos enrutados y 9,095% en embeddings n-grama; la concordancia del 96,96% se midio en un test local de 30 prompts y el autor advierte que no permite establecer el cambio en la capacidad de razonamiento global.
- El contexto maximo probado es de 131.072 tokens, muy por debajo de la ventana declarada de 1.048.576; no hay evidencia de rendimiento por encima de ese limite.
- Solo se declaran idiomas ingles y chino; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion no evaluado en la informacion disponible; como en cualquier LLM, conviene validar salidas en produccion.
- Sesgos conocidos no disponibles.
- Dependencia de hardware Apple Silicon y de las librerias MLX/oMLX; no es portable directamente a CUDA sin reconvertir a otro formato.
- El rendimiento medido corresponde a una configuracion concreta (M5 Pro, 48 GiB, una peticion simultanea, MTP desactivado); con concurrencia o contexto mayor la memoria y la latencia empeoraran.
- Las opciones de generacion por defecto del archivo `generation_config.json` usan sampling, mientras que las mediciones del autor usaron decodificacion greedy; los resultados pueden variar con la configuracion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Agnes-AI/Agnes-3.1-Flash antes de desplegarlo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que es una conversion comunitaria reciente sin validacion externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Jamshoot/Agnes-3.1-Flash-MLX-4bit-Mixed
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Shards del modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash/tr (enlace truncado en la model card)
- Configuracion de generacion: https://huggingface.co/Jamshoot/Agnes-3.1-Flash-MLX-4bit-Mixed/blob/main/generation_config.json
- Configuracion del modelo: https://huggingface.co/Jamshoot/Agnes-3.1-Flash-MLX-4bit-Mixed/blob/main/config.json

# jannisai/Inkling-2-Mini-BFP4-BFP8-P150A

## Resumen

Inkling-2-Mini-BFP4-BFP8-P150A es una conversion cuantizada del modelo base thinkingmachines/Inkling-2-Mini (Thinking Machines Lab), publicada por el usuario jannisai el 28 de diciembre de 2026, destinada a ejecutarse en hardware Tenstorrent Blackhole P150a. Se trata de un modelo de mezcla de expertos (MoE) con 24 capas y 128 expertos por capa, cuantizado en formatos de bloque BFP4 (capas 0-21) y BFP8 (capas 22-23), con un tamano de repositorio de 19.58 GB. Su propuesta principal es servir hasta 16 clientes concurrentes compartiendo 1.048.576 tokens de contexto en una unica tarjeta de 32 GB.

La relevancia de esta publicacion reside en que demuestra inferencia MoE de contexto millonario sobre aceleradores Tenstorrent, un ecosistema alternativo a las GPU tradicionales, con soporte de streaming y tool calling en el runtime asociado (jannisai/inkling-2-mini-p150). La conversion es independiente del modelo original y conserva todos los expertos, con decodificacion especulativa mediante DSpark (pesos draft originales mas una correccion de rango 32 ajustada).

Los datos de rendimiento publicados por el autor muestran un prefill de 8.078 tokens/s con prompts de 8K, decodificacion de 89,2 tokens/s para un cliente y 355,2 tokens/s agregados con 16 clientes en prompts cortos de 82 tokens. Para 1.020.507 tokens de entrada, la generacion del primer token tardo 390,6 s y la decodificacion posterior alcanzo 34,3 tokens/s con DSpark a temperatura 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 24 capas, 128 expertos por capa y capas en bucle (looped layers) |
| Parametros totales | No disponible (el repo pesa 19,58 GB tras cuantizacion) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens compartidos entre prompts y respuestas (hasta 16 clientes concurrentes) |
| Tipos de cuantizacion | BFP4 (expertos capas 0-21), BFP8 (expertos capas 22-23 y proyecciones de atencion Q/K/V/output en decode) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime/ con 1.068 tensores) + archivos nativos TTNN (native/ con 120 ficheros de tensor) + predictor/ con correccion del draft |
| Hardware objetivo | Tenstorrent Blackhole P150a (32 GB) |
| Decodificacion especulativa | DSpark (pesos draft originales + correccion de rango 32) |
| Modelo base | thinkingmachines/Inkling-2-Mini (revision 5703cc2) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del checkpoint original de Thinking Machines Lab. La arquitectura subyacente es una mezcla de expertos con 24 capas, cada una con 128 expertos (3.072 expertos en total). Incluye capas en bucle que reutilizan sus pesos en cada pasada, una tecnica que reduce el numero de parametros unicos manteniendo profundidad efectiva. Ademas incorpora DSpark como mecanismo de decodificacion especulativa: un draft predictor con pesos originales y una correccion entrenada de rango 32, que ordena un subconjunto de 32.768 entradas del vocabulario para proponer tokens candidatos.

La cuantizacion aplica BFP4 (bloque de 4 bits en punto flotante, formato nativo de Tenstorrent) a los expertos de las capas 0-21 y BFP8 (bloque de 8 bits) a los expertos de las capas 22-23, reservando mayor precision a las capas finales. Las proyecciones de atencion (Q, K, V y output) en decodificacion usan BFP8. En el directorio `native/` se incluyen tambien pesos alternativos Q, K y V en BFP4. El runtime construye las proyecciones BFP8 a partir de los tensores en `runtime/`. El repositorio incluye un fichero `predictor/` con la correccion del draft y una ordenacion de 32.768 entradas del vocabulario, y una verificacion de integridad mediante `model.sha256`, `predictor.sha256` y los digests de `native/pack.json`.

No consta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de ajuste (RLHF, DPO) en la informacion disponible. La cuantizacion es experimental: el propio autor advierte que puede alterar predicciones, especialmente ante documentos con pasajes similares.

## Capacidades

- Generacion de texto con contexto de hasta 1.048.576 tokens compartidos entre todos los clientes activos.
- Razonamiento con modo controlable mediante el parametro `reasoning_effort` (por ejemplo, `none` para desactivar el razonamiento y ahorrar tokens).
- Tool calling y function calling soportados en el runtime P150a.
- Streaming de respuestas en la API compatible con OpenAI (`/v1/chat/completions`).
- Atencion multi-cliente concurrente (hasta 16 clientes simultaneos en una tarjeta P150a).
- Decodificacion especulativa DSpark para acelerar la generacion token a token.
- Capacidad de vision en un perfil separado de 256K tokens (imagen como entrada), construido desde el codigo fuente con el checkpoint original, no incluido en este perfil de pesos.
- Cuantizacion de mezcla de expertos (BFP4/BFP8) sobre Tenstorrent TTNN.
- Capacidades multilingues: no disponibles (el modelo card no las especifica).

## Casos de uso

- Servicio de chat multi-cliente en un solo dispositivo: con hasta 16 clientes concurrentes y 1.048.576 tokens de contexto compartidos, un unico P150a de 32 GB puede atender un asistente conversacional con memoria larga por sesion, algo que normalmente requiere uno o varios A100/H100.
- Atencion al cliente con contexto de documentacion extensa: el modelo admite prompts de ~1M de tokens (con 390,6 s de latencia hasta el primer token para 1.020.507 tokens), lo que permite cargar manuales o bases de conocimiento completas sin RAG o con recuperacion minima.
- Asistente de codigo con tool calling: la API compatible con OpenAI y el soporte de streaming/tool calling permiten integrarlo en editores y pipelines CI/CD, invocando funciones externas (tests, linters, consultas a repositorios) con un prompt corto que produce 89 tokens/s por cliente.
- Procesamiento batch de documentos largos con el perfil de vision de 256K: para analisis de informes o imagenes escaneadas, el perfil de vision separado (construido desde codigo fuente) permite entrada multimodal en el mismo ecosistema de despliegue.
- Evaluacion de arquitecturas MoE cuantizadas en BFP4/BFP8: como artefacto de investigacion reproducible (con hashes de integridad y ficheros de configuracion), sirve para estudiar el impacto de la precision en bloque sobre calidad de prediccion y throughput.
- Prototipado de agentes multi-paso en hardware Tenstorrent: el modo `reasoning_effort` y la decodificacion especulativa permiten experimentar con razonamiento encadenado en entornos de laboratorio con escaso presupuesto de memoria (32 GB por tarjeta).
- Despliegue local en entornos sin GPU NVIDIA: las empresas o laboratorios que prefieren plataformas alternativas (Tenstorrent Blackhole) pueden servir un LLM de contexto millonario usando `tt serve` o el TT Model Manager sin depender de CUDA.

## Benchmarks y rendimiento

El autor publica cifras de rendimiento de inferencia (no de calidad de tarea como MMLU o HumanEval) en la matriz LocalMaxxing:

| Metrica | Valor | Condiciones |
|---|---|---|
| Prefill | 8.078 tokens/s | Prompt de 8K tokens |
| Decode, 1 cliente | 89,2 tokens/s | Prompt de 82 tokens, sin prefill incluido |
| Decode, 16 clientes | 355,2 tokens/s agregados | Prompt de 82 tokens, sin prefill incluido |
| Time to first token | 390,6 s | 1.020.507 tokens de entrada |
| Decode tras TTFT | 34,3 tokens/s | 30 s de generacion, DSpark, temperatura 1 |
| Memoria | 32 GB (P150a) | Hasta 16 clientes, 1.048.576 tokens compartidos |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: 32 GB de memoria de tarjeta para el perfil P150a completo; el repositorio de pesos ocupa 19,58 GB.
- Hardware recomendado: tarjeta Tenstorrent Blackhole P150a (32 GB). No es compatible con GPU NVIDIA/AMD en este formato, ya que los expertos se leen desde ficheros nativos TTNN y el shard safetensors por si solo esta incompleto.
- Cabe en GPU de consumo: no; el formato de cuantizacion BFP4/BFP8 y el runtime son especificos de Tenstorrent. Para GPU de consumo habria que usar otra conversion del modelo base.
- Opciones de despliegue: `tt serve jannisai/inkling-2-mini-p150` (runtime empaquetado) o `tt-model serve jannisai/inkling-2-mini-p150` con TT Model Manager. La API expone un endpoint compatible con OpenAI en el puerto 20000 por defecto.
- Latencia y throughput: prefill 8.078 tokens/s a 8K; 89,2 tokens/s por cliente y 355,2 tokens/s con 16 clientes en prompts cortos; 390,6 s hasta primer token con 1.020.507 tokens de entrada; posterior 34,3 tokens/s. El razonamiento cuenta dentro de `max_tokens`.
- Carga manual: los directorios `native/`, `runtime/` y `predictor/` deben mantenerse juntos; el runtime lee los expertos de los ficheros nativos TTNN.

## Comparativa con modelos similares

Comparativa de conversiones del mismo modelo base Inkling-2-Mini:

| Conversion | Formato | Hardware | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| jannisai/Inkling-2-Mini-BFP4-BFP8-P150A | BFP4/BFP8 + TTNN nativo | Tenstorrent P150a 32 GB | 1.048.576 tokens | Apache 2.0 | 19,58 GB, DSpark, 16 clientes, tool calling |
| Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150 | BFP4/BFP8 mixto | Tenstorrent P150a | No disponible | No disponible | Referencia comparativa citada por el autor |
| moconnor/inkling2-mini-qb2-regen | No disponible | QuietBox 2 | No disponible | No disponible | Documentacion del port de QuietBox 2 |
| thinkingmachines/Inkling-2-Mini | Original (probablemente BF16/FP16) | GPU de mayor capacidad | No disponible | Sujeta a Model Acceptable Use Policy | Checkpoint base en revision 5703cc2 |

No se dispone de datos de terceros sobre modelos comparables de otro proveedor, por lo que la comparativa se limita a las conversiones del mismo modelo base disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 en los expertos de las capas 0-21 puede alterar predicciones; el autor recomienda verificar respuestas importantes contra los documentos, especialmente con pasajes similares.
- La licencia Apache 2.0 cubre la conversion, pero el modelo base de Thinking Machines Lab tiene su propio Model Acceptable Use Policy; conviene revisar ambos antes de un uso comercial.
- El shard safetensors no es autosuficiente: sin los directorios `native/` y `runtime/` juntos, el modelo no funciona.
- La capacidad de vision no esta en este perfil de pesos: requiere un perfil de 256K construido desde codigo fuente con el checkpoint original.
- El razonamiento consume tokens de `max_tokens`; en prompts largos con `reasoning_effort` activo el presupuesto de respuesta se reduce.
- El contexto es compartido: 1.048.576 tokens entre todos los clientes activos y sus respuestas, no por cliente.
- La latencia hasta el primer token con prompts de ~1M de tokens es alta (390,6 s en el benchmark); el modelo es adecuado para cargas de trabajo donde el coste de prefill amortiza.
- El acceso al servidor debe restringirse a clientes de confianza (la API no incluye autenticacion por defecto en el ejemplo).
- No se know la composicion lingüistica ni de entrenamiento del modelo base; no se pueden garantizar prestaciones multilingues.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: es una publicacion muy reciente sin validacion comunitaria.
- La verificacion de integridad es responsabilidad del usuario (`model.sha256`, `predictor.sha256`, `native/pack.json`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jannisai/Inkling-2-Mini-BFP4-BFP8-P150A
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Runtime P150: https://huggingface.co/jannisai/inkling-2-mini-p150
- Repositorio del runtime y codigo fuente: https://github.com/jannisai/inkling-2-mini-p150
- Benchmark data: https://github.com/jannisai/inkling-2-mini-p150/blob/main/BENCHMARK.md
- Comprobaciones del instalador: https://github.com/jannisai/inkling-2-mini-p150/blob/main/RELEASE_CHECKS.md
- Integridad del empaquetado BFP4: https://github.com/jannisai/inkling-2-mini-p150/blob/main/BFP4_PACK.md#integrity
- Perfil de vision: https://github.com/jannisai/inkling-2-mini-p150/blob/main/SOURCE.md#vision
- Resultados LocalMaxxing: https://www.localmaxxing.com/en/inference-benchmarks/cmy4xnbta00ftpl0139q5gjjm
- Matriz de benchmark comparativa: https://www.localmaxxing.com/en/inference-benchmarks/cmwtcnvch00aenk01y7xuckh4
- LocalMaxxing: https://www.localmaxxing.com/
- TT Model Manager: https://github.com/tenstorrent/tt-model-manager
- Conversion LottoLabs: https://huggingface.co/Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150
- Conversion early port (StableFluffy): https://github.com/StableFluffy/inkling-tt
- Conversion QuietBox 2 (moconnor): https://huggingface.co/moconnor/inkling2-mini-qb2-regen
- Local Inference Lab benchmark tool: https://github.com/local-inference-lab/llm-inference-bench
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia: https://huggingface.co/jannisai/Inkling-2-Mini-BFP4-BFP8-P150A/blob/main/LICENSE
- Aviso legal: https://huggingface.co/jannisai/Inkling-2-Mini-BFP4-BFP8-P150A/blob/main/NOTICE

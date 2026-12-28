# ggufvault/Prism-4B-Flare-1213-i1-GGUF

## Resumen

Prism-4B-Flare-1213-i1-GGUF es la edición cuantizada en formato GGUF del modelo Prism-4B-Flare-1213 (saurabh4269), publicada por ggufvault con el método iMatrix (i1-GGUF) y destinada a ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo subyacente es un transformer causal decoder-only de 4.022.468.096 parámetros (~4,02 B) con arquitectura Qwen3ForCausalLM, derivado de Qwen/Qwen3-4B-Instruct-2507, y con una ventana de contexto máxima declarada de 262.144 tokens.

Su relevancia práctica radica en la combinación de tres factores: un tamaño de 4 B parámetros que permite inferencia en GPUs de consumo, una ventana de contexto muy larga (256 K) y una orientación explícita a extracción de información estructurada en JSON, además de conversación general, tool calling y razonamiento matemático. La publicación incluye plantilla de chat ChatML con soporte de herramientas y un system prompt por defecto específico para extracción JSON con esquema fijo.

Esta ficha documenta únicamente lo que consta en la model card y en los metadatos del repositorio; los detalles no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256 K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano ggufvault/Prism-4B-Flare-1213-GGUF |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con libreria declarada `transformers` y compatibilidad con llama.cpp, Ollama, LM Studio, vLLM) |
| Tamano del repositorio | 6,9 GB |
| Metodo de calibracion | iMatrix con corpus bartowski_v6 (mezcla chat, tool calling, codigo y CoT); 40 chunks de 512 tokens (~20.480 tokens) |
| Proteccion de tensores | Q8_0 para tensores de salida/embedding (perfil `sota_protect`) |
| Plantilla de chat | ChatML, embebida en `tokenizer.chat_template` (33.920 caracteres, lista para `--jinja`) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de muestreo | temperature=0.0, top_p=1.0, top_k=-1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only correspondiente a la clase Qwen3ForCausalLM, con 4,02 B parámetros totales y sin mezcla de expertos. El contexto máximo declarado es de 262.144 tokens, lo que sitúa al modelo en la gama alta de ventana de contexto dentro de los 4 B parámetros. La plantilla de chat es ChatML con bloque `<tools>` para definiciones de herramientas y formato `<tool_call>` para las llamadas, lo que permite integrarlo en flujos de function calling.

No se dispone de información sobre el número de tokens de preentrenamiento, la composición del dataset, el uso de RLHF/DPO o técnicas de post-entrenamiento del modelo original: estos datos no están publicados en la información disponible. Lo que sí se documenta es el proceso de cuantización: se utilizó iMatrix (i1-GGUF) con el corpus de calibración bartowski_v6, una mezcla estratificada que incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir conversación multi-turno, llamadas a funciones, matemáticas con cadena de razonamiento y código. Además, se protegen los tensores de embedding y de salida en Q8_0. La cuantización se realizó con llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Extracción de información estructurada y salida en JSON compacto con esquema fijo, guiada por el system prompt por defecto incluido en la plantilla (incluye normalización de fechas a YYYY-MM-DD, IDs como cadenas y valores nulos para campos opcionales ausentes).
- Tool calling / function calling mediante el bloque `<tools>` y el formato `<tool_call>` con argumentos en JSON.
- Razonamiento matemático y cadenas de razonamiento (el corpus de calibración incluye GSM8K, aunque no hay benchmarks publicados del modelo).
- Generación de código (el corpus de calibración incluye instrucciones de código Python; no hay benchmarks publicados).
- Contexto de hasta 262.144 tokens, apto para documentos largos y conversaciones extensas.
- Compatibilidad con runtimes locales e infraestructura de servidores: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM.
- Capacidades multimodales (visión, audio) no disponibles en la información proporcionada.

## Casos de uso

- Extracción de datos estructurados de facturas y documentos contables: el system prompt de la plantilla incluye macros específicas para parsear importes, tipos de GST y totales de factura, y forzar una salida JSON única con el esquema exacto. Es adecuado porque el formato de salida está restringido por diseño y el modelo cabe en una sola GPU.
- Procesamiento de documentos largos con ventana de 256 K tokens: resumen, segmentación y extracción sobre contratos o expedientes extensos sin troceado agresivo, aprovechando la ventana completa.
- Pipeline de agentes con function calling: integración en flujos multi-paso donde el modelo emite `<tool_call>` con argumentos JSON y consume los resultados de las herramientas.
- Generación de código asistida en local: autocompletado y generación de scripts Python en entornos sin conexión, con licencia Apache-2.0 que permite uso comercial.
- Atención al cliente con salida controlada: asistentes conversacionales donde las respuestas se fuerzan a un esquema JSON para consumo posterior por el backend (tickets, clasificación, campos de formulario).
- Análisis de documentos financieros o administrativos en entornos con requisitos de privacidad: despliegue en llama.cpp u Ollama en la propia máquina, sin envío de datos a terceros.
- Evaluación comparativa de cuantizaciones: el repositorio incluye tres niveles (IQ4_NL, IQ4_XS, IQ3_M) para medir el impacto de la compresión en calidad, latencia y VRAM antes de decidir el nivel de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~4,02 B parámetros, las cuantizaciones IQ4 (4 bits) ocupan del orden de 2,3-2,6 GB de pesos; IQ3_M del orden de 1,7-2,0 GB. El repo completo mide 6,9 GB porque incluye los tres archivos. Con overrides de Q8_0 en embedding y salida, el consumo real es algo mayor que el teórico puro de 4 bits.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o más puede cargar los IQ4; para ventanas de contexto muy largas (256 K) la KV cache crece de forma proporcional y conviene al menos 16-24 GB, por ejemplo RTX 4090, RTX 3090 o A5000/A6000. En servidores, A100/H100 con vLLM si se requiere concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más (RTX 3060 6 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090) para IQ4; en 4 GB solo con IQ3_M y ventanas de contexto cortas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, vLLM (el tag del repo incluye `vllm`; la compatibilidad GGUF en vLLM depende de la versión). El repositorio está listo para `--jinja` con la plantilla ChatML embebida.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Prism-4B-Flare-1213-i1-GGUF (esta ficha) | 4,02 B | 262.144 | Apache-2.0 | GGUF en HF (izq. de cuantizaciones IQ) | Derivado de Qwen3-4B-Instruct-2507; orientado a JSON y extracción |
| saurabh4269/Prism-4B-Flare-1213 (base) | 4,02 B | No disponible en los metadatos | Apache-2.0 (según el repo) | HF | Pesos originales antes de la cuantización |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | No disponible en la información proporcionada | Apache-2.0 | HF | Modelo de la línea de ascendencia declarado en la model card |
| ggufvault/Prism-4B-Flare-1213-GGUF | 4,02 B | 262.144 | Apache-2.0 | GGUF en HF | Mismo modelo con K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

Las comparaciones de benchmarks entre estas variantes están no disponibles: la model card no publica métricas propias ni de los modelos de referencia.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede afirmar el nivel de calidad de las cuantizaciones IQ4_NL, IQ4_XS o IQ3_M frente a los K-quants o al modelo original.
- La cuantización IQ3_M introduce pérdida apreciable de calidad en modelos de 4 B; conviene validar tareas concretas (especialmente extracción JSON) antes de usarla en producción.
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los sesgos del modelo base y del corpus de cuantización.
- Riesgo de alucinación: no cuantificado; con temperature=0.0 por defecto la salida es determinista, pero no hay garantía de que los campos JSON extraídos sean fieles al documento de entrada.
- Idiomas soportados: no declarados. La plantilla de chat y el system prompt de extracción están en inglés; los prompts de sistema y las descripciones de esquema en otros idiomas pueden degradar la adherencia al formato.
- Licencia Apache-2.0: permite uso comercial y modificación, pero debe conservarse el aviso de licencia y el archivo NOTICE si existe; la model card no detalla restricciones adicionales.
- El system prompt por defecto insertado por la plantilla impone tareas de extracción JSON si el primer mensaje no es de tipo system; para conversación general hay que enviar un mensaje de sistema explícito para evitar ese comportamiento.
- El contexto máximo (262.144 tokens) requiere memoria KV sustancial; en GPUs de consumo habrá que limitar la ventana para evitar OOM.
- Tokenizador y plantilla son de Qwen3/ChatML; mezclar formatos de prompt de otros modelos (Llama, Mistral) producirá salidas degradadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Modelo de la línea de ascendencia: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

# ggufvault/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen3.5-9B de Alibaba Qwen, preparada por el usuario ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ofrece conversiones estaticas K-Quant en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del checkpoint original, que combina comprension de texto e imagen con generacion conversacional.

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration` con 9.197 millones de parametros segun los metadatos del Hub (9,65B segun la model card) y esta publicado bajo licencia Apache 2.0. Incluye plantilla de chat ChatML embebida en cada fichero GGUF, lista para razonamiento con etiquetas think y para function calling mediante bloques `<tool_call>`.

Su relevancia reside en que permite desplegar un modelo multimodal de casi 10.000 millones de parametros en hardware de consumo, con cuantizaciones que reducen el peso a un rango manejable en GPU de 8-16 GB de VRAM y con compatibilidad directa con los runners locales mas extendidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 9.197.093.888 (metadatos del Hub); 9,65B indicado en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M y otras iQuants en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF para llama.cpp; ficheros mmproj para el proyector de vision |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 32,8 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres embebidos en `tokenizer.chat_template` |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 con modulo de vision acoplado, identificado en la model card como `Qwen3_5ForConditionalGeneration`. La plantilla Jinja2 embebida revela soporte explicito para contenido de tipo imagen y video mediante los tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que confirma que la entrada multimodal se procesa a traves de un proyector (mmproj en el ecosistema GGUF) que convierte las representaciones visuales en tokens del espacio del modelo de lenguaje. No se detallan en la informacion disponible el numero de capas, la dimension oculta, el mecanismo de atencion ni los datos de entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO).

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. Como corpus de calibracion se empleo `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a cubrir chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (pipeline image-text-to-text) mediante el proyector mmproj.
- Soporte de video en la plantilla de chat (tokens `<|video_pad|>`).
- Function calling y tool calling con formato `<tool_call>` basado en JSON.
- Modo de razonamiento con etiquetas think (plantilla "Thinking-Ready").
- Generacion de codigo, segun el corpus de calibracion orientado a instrucciones de Python.
- Razonamiento matematico, con ejemplos de GSM8K usados en la calibracion.
- Capacidades multilingues: no disponibles (no se especifican los idiomas soportados).
- Uso como agente con razonamiento multi-paso y llamadas a herramientas encadenadas.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada multimodal: el modelo puede gestionar conversaciones multi-turno con texto e imagenes adjuntas (capturas, fotos de producto) gracias a la plantilla ChatML embebida y al proyector mmproj, reduciendo la dependencia de APIs en la nube.
- Asistente de soporte tecnico sobre documentacion y capturas: el usuario envia una imagen de un error o de una interfaz y el modelo razona sobre ella con etiquetas think antes de responder con pasos concretos.
- Generacion y revision de codigo en pipelines de desarrollo: el soporte de `<tool_call>` permite integrar el modelo en flujos de CI/CD para lanzar herramientas (ejecutar tests, consultar repositorios) y combinar el resultado con el razonamiento del modelo.
- Agente local de escritorio con Ollama o LM Studio: al estar en GGUF K-Quant y con licencia Apache 2.0, se puede desplegar en estaciones de trabajo sin GPU de datacenter para tareas de automatizacion personal con acceso a herramientas.
- Extraccion estructurada de informacion desde imagenes: facturas, recibos o formularios fotografiados procesados en local, con la salida formateada como JSON y validada por un schema en la capa de aplicacion.
- Analisis de capturas y grabaciones de interfaz: la plantilla admite contenido de video, util para revisiones de UX, deteccion de errores visuales y generacion de resumenes de sesiones.
- Prototipado rapido de asistentes con vision: gracias al pipeline image-text-to-text y al modelo de chat embebido, se puede construir una PoC en Open WebUI o Jan con una unica descarga GGUF.
- Clasificacion y descripcion de imagenes en lotes locales: catalogacion de archivos multimedia con etiquetas y descripciones generadas sin salida de datos fuera de la maquina.

## Benchmarks y rendimiento

La model card referencia una imagen de resultados del modelo base Qwen/Qwen3.5-9B (pre-cuantizacion) alojada en los servidores de Alibaba Qwen, pero no incluye los valores numericos en la informacion proporcionada.

| Benchmark | Qwen3.5-9B base | Qwen3.5-9B GGUF (este repo) | Modelos comparables |
|---|---|---|---|
| MMLU | no disponible | no disponible | no disponible |
| HumanEval | no disponible | no disponible | no disponible |
| GSM8K | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento presentados en la model card remiten a una grafica externa del modelo base sin cifras citadas.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximacion por cuantizacion y 9,2-9,65B de parametros): Q8_0 alrededor de 10 GB de pesos mas overhead; Q6_K alrededor de 8 GB; Q5_K_M alrededor de 7 GB; Q4_K_M alrededor de 6 GB; añadir margen para KV cache segun la longitud de contexto, no disponible en la informacion.
- GPU recomendadas: tarjetas de datacenter como A100, H100 o L40S para mayor throughput y contexto largo; RTX 4090 (24 GB) o RTX 4080 (16 GB) como opciones de consumo holgadas para Q8_0 y Q6_K.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con Q4_K_M o Q5_K_M, y en tarjetas de 16 GB o mas con Q6_K y Q8_0. El modelo requiere ademas cargar el fichero mmproj para vision, lo que incrementa ligeramente la memoria necesaria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la libreria indicada en el Hub es transformers, pero el formato GGUF esta orientado a los runners anteriores.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 32,8 GB, que agrupa todos los ficheros GGUF del conjunto (Q8_0, Q6_K, Q5_K_M, Q4_K_M llama.cpp y mmproj), no una sola cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GGUF (este repo) | 9,2B (metadatos) / 9,65B (card) | no disponible | texto + imagen + video | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | texto + imagen + video | apache-2.0 | safetensors en Hugging Face |
| Qwen3.5-9B-i1-GGUF (ggufvault) | 9,2B aprox. | no disponible | texto + imagen + video | apache-2.0 | iQuants en Hugging Face |
| Modelos comparables de 9-10B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos competidores de la misma categoria, rendimiento comparado ni contexto de referencia. La unica comparacion posible es interna a la familia Qwen3.5-9B, entre el checkpoint original en safetensors y las distintas cuantizaciones GGUF.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la informacion disponible; al tratarse de un modelo derivado de una cuantizacion del base, hereda los sesgos del original, no documentados aqui.
- Riesgo de alucinacion presente en cualquier modelo generativo de este tamano; no se han publicado evaluaciones de fidelidad especificas para esta cuantizacion.
- La longitud de contexto no aparece en la informacion, por lo que no se puede garantizar el comportamiento en conversaciones largas ni el uso correcto de la KV cache.
- Los idiomas soportados no estan especificados; no se puede confirmar el rendimiento en castellano u otros idiomas distintos de los del entrenamiento original.
- Las cuantizaciones K-Quant introducen perdidas de precision frente al modelo base; la ficha no incluye metricas comparativas que cuantifiquen dicha perdida.
- La model card advierte de que el contenido de imagen no puede incluirse en mensajes de sistema (`raise_exception` en la plantilla), lo que restringe el diseno de conversaciones multimodales.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se cumplan las condiciones de atribucion de la licencia; el modelo base procede de Qwen y su licencia efectiva debe verificarse en el repositorio original.
- Aunque el pipeline del Hub figura como image-text-to-text, no se confirma en la informacion que los ficheros GGUF del repositorio incluyan el proyector mmproj completo en todos los casos; hay que verificar los ficheros disponibles antes de usar vision.
- La ficha carece de datos de contexto, latencia y benchmarks numericos, por lo que las decisiones de produccion deben apoyarse en mediciones propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base (lineage): https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Cuantizaciones iQuant: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de codigo Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Grafica de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png

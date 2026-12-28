# goodmai/gemma-4-E2B-it-PV-MACaQ-4bit-MXFP4-MLX

## Resumen

`goodmai/gemma-4-E2B-it-PV-MACaQ-4bit-MXFP4-MLX` es una cuantizacion de 4 bits en formato MXFP4 del checkpoint `google/gemma-4-E2B-it-qat-q4_0-unquantized` de Google, publicada por el usuario goodmai para su uso con Basalt, un motor de inferencia en Swift 6.4 sobre MLX para Apple Silicon. El modelo base es un Gemma 4 de la variante E2B instruida, con cuantizacion QAT Q4_0 en BF16 sin cuantizar, y esta ficha representa una conversion posterior a MXFP4 nativo de MLX.

La ficha tecnica del autor detalla una cuantizacion PV-MACaQ que combina codigos E2M1 con escalas E8M0, rotacion de Hadamard y dos rondas de ajuste PV-Tuning sobre las capas lineales y MoE. El resultado reduce el tamaño de 10,21 GB en BF16 a 3,09 GB, una compresion de 3,31x, con una mejora media de SQNR de 0,33 dB (19,15 dB frente a 18,82 dB de RTN MXFP4) y una reduccion del 6,9% en error cuadratico medio.

Es relevante para desarrolladores que quieran ejecutar un modelo Gemma 4 de 4 bits en Macs con Apple Silicon mediante una API local compatible con OpenAI, Anthropic y MCP, sin depender de CUDA ni de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone de lenguaje y torre de vision; el model card menciona modulos MoE (`SwitchLinear`), pero el recuento de modulos cuantizados MoE es 0 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MXFP4 (grupo 32, bloque Hadamard 32, codigos E2M1, escalas E8M0) en capas lineales; 8-bit affine (grupo 64) en `embed_tokens`; 4-bit affine (grupo 64) en `embed_tokens_per_layer`; BF16 nativo en torre de vision, normas y routers |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el model card; el autor indica que cada repositorio de modelo lleva su propia licencia de pesos |
| Formato de pesos | safetensors (libreria `mlx`) |
| Tamano del repositorio | 3,1 GB |
| Tarea | text-generation (conversacional) |
| Modelo base | google/gemma-4-E2B-it-qat-q4_0-unquantized |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un checkpoint Gemma 4 E2B instruido con cuantizacion QAT Q4_0 en precision BF16 sin cuantizar. Sobre ese checkpoint se aplica una cuantizacion nativa MLX denominada PV-MACaQ, que convierte 276 modulos `MACaQQuantizedLinear` 2D a 4 bits MXFP4 sin tocar modulos MoE 3D (`MACaQSwitchLinear`: 0 cuantizados). Las capas lineales usan `group_size=32` y `hadamard_block=32` con codigos E2M1 y escalas E8M0, mas un `pre_scale` sensible a activaciones, rotacion de Hadamard y dos rondas de PV-Tuning: una etapa P de minimos cuadrados para el `pre_scale` y una etapa V de refinamiento coordinado de escalas E8M0 y codigos.

El resto de componentes mantiene precision propia: `embed_tokens` en 8 bits affine con grupo 64, `embed_tokens_per_layer` en 4 bits affine con grupo 64, y la torre de vision, las capas de normalizacion y los routers en BF16 nativo. El model card reporta 10,21 GB de entrada en BF16 y 3,09 GB de salida (3,31x de compresion), con un SQNR medio de 19,15 dB frente a 18,82 dB para RTN MXFP4 y una reduccion del 6,9% del MSE. No se documentan datos de entrenamiento adicionales, ni procesamiento RLHF/DPO, ni longitud de contexto en la informacion disponible. Se desconoce si el modelo base es un Mixture-of-Experts denso o disperso; la ficha tecnica solo indica que no hay modulos MoE cuantizados.

## Capacidades

- Generacion de texto conversacional: el modelo base lleva el sufijo `-it`, orientado a instrucciones y dialogo.
- Procesamiento de vision: existe una torre de vision en el checkpoint heredado del base Gemma 4 E2B, aunque el model card no detalla tareas concretas.
- Cuantizacion de 4 bits compatible con Apple Silicon y MLX, ejecutable en memoria unificada.
- Exposicion via API local en el servidor Basalt con endpoints compatibles con OpenAI (`/v1/*`) y Anthropic (`/v1/messages`).
- Soporte de MCP (Model Context Protocol) mediante `basalt serve --mcp`, orientado a integracion con agentes.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido, tool calling o pensamiento multiturno: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se sirve con `basalt serve --model goodmai/gemma-4-E2B-it-PV-MACaQ-4bit-MXFP4-MLX` y responde por HTTP. Al pesar 3,09 GB, se puede mantener cargado en Macs Apple Silicon de 16 GB o superiores.
- Integracion en pipelines existentes que hablan API OpenAI: el servidor Basalt expone `/v1/*`, de modo que basta cambiar el endpoint base de un cliente OpenAI para dirigirlo al modelo local.
- Integracion con clientes que usan la API de Anthropic: Basalt expone `/v1/messages`, lo que permite reutilizar SDKs de Anthropic contra el modelo local sin reescribir codigo.
- Agentes con herramientas via MCP: con `basalt serve --mcp` el modelo puede actuar como backend de agentes que consumen herramientas expuestas por un servidor MCP, aprovechando su condicion de modelo instruido.
- Experimentacion e investigacion en cuantizacion: la ficha tecnica publica SQNR y MSE frente a RTN, lo que permite reproducir y comparar el efecto de la cuantizacion PV-MACaQ con una implementacion de referencia.
- Prototipado offline en entornos Apple Silicon sin GPU NVIDIA: al ejecutarse sobre MLX y Apple Silicon, el modelo sirve para desarrollar aplicaciones de texto que no puedan depender de CUDA.
- Extraccion de texto a partir de imagenes en local: aunque la model card no detalla la tarea, el checkpoint conserva la torre de vision en BF16, por lo que puede activarse en escenarios de vision si el formato MLX lo expone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de cuantizacion:

| Metrica | Valor |
|---|---|
| Modulos `MACaQQuantizedLinear` cuantizados | 276 |
| Modulos `MACaQSwitchLinear` MoE cuantizados | 0 |
| Tamano de entrada (BF16) | 10,21 GB |
| Tamano de salida (PV-MACaQ MXFP4) | 3,09 GB (3,31x) |
| SQNR medio RTN MXFP4 | 18,82 dB |
| SQNR medio PV-MACaQ MXFP4 | 19,15 dB (+0,33 dB) |
| Reduccion media de MSE frente a RTN | 6,9% |

## Requisitos de hardware

- VRAM/unified memory: el repositorio ocupa 3,1 GB y la cuantizacion reporta 3,09 GB de salida; en Mac con memoria unificada se necesita al menos esa cantidad mas overhead de runtime y del contexto, lo que en la practica exige 8-16 GB de RAM.
- GPU recomendadas: Apple Silicon con MLX (la libreria `mlx` y Basalt en Swift 6.4 son el entorno objetivo). No se documentan GPU CUDA compatibles con este formato nativo.
- Cabe en GPU de consumo: no se ha confirmado compatibilidad con RTX 4090 ni otras GPU NVIDIA; el fichero esta cuantizado especificamente para MLX sobre Apple Silicon.
- Opciones de despliegue: Basalt (`basalt serve --model ...`), con flags `--rest` y `--mcp`; otros servidores MLX no se mencionan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/gemma-4-E2B-it-PV-MACaQ-4bit-MXFP4-MLX | no disponible | no disponible | 4-bit MXFP4 + 8-bit affine en embeddings | no disponible | Hugging Face (50 descargas) |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | no disponible | no disponible | QAT Q4_0 en BF16 sin cuantizar (10,21 GB) | no disponible | Hugging Face (modelo base) |

No se dispone de informacion sobre otros modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: el model card no indica la licencia del modelo; remite a que cada repositorio de modelo lleva su propia licencia de pesos. Usar el modelo en produccion exige verificar la licencia del checkpoint base de Google y la de este derivado.
- Formato especifico de MLX: el repositorio esta cuantizado con capas `MACaQQuantizedLinear` y `MACaQSwitchLinear`, por lo que no es cargable en vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Dependencia de Basalt/MLX: la unica ruta de ejecucion documentada es `basalt serve`, con Swift 6.4 y MLX; no hay scripts de uso alternativos.
- Idiomas y contexto no declarados: no se documentan idiomas soportados ni longitud de contexto efectiva tras la cuantizacion, por lo que no se pueden dar garantias para contextos largos o idiomas fuera del base Gemma 4 E2B.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo o fiabilidad para este derivado; al ser una cuantizacion de 4 bits, el comportamiento se aproxima al modelo base pero con la degradacion medida en SQNR y MSE.
- Comunidad muy reducida: 50 descargas y 0 likes en el momento de la consulta; el mantenimiento y las pruebas de la conversion dependen de un unico autor.
- Ausencia de benchmarks: no se han publicado resultados en tareas como MMLU, HumanEval o GSM8K para este checkpoint, por lo que la calidad sustantiva no esta verificada.
- Caveat de produccion: la ficha tecnica no documenta el impacto de la cuantizacion en tareas de razonamiento, codigo o vision, ni el comportamiento de la torre de vision en 4 bits (solo se indica que permanece en BF16).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/gemma-4-E2B-it-PV-MACaQ-4bit-MXFP4-MLX
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Repositorio Basalt: https://github.com/goodmai/basalt
- Release Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Indice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/

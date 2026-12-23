# goodmai/gemma-4-31B-it-PV-MACaQ-4bit-MXFP4-MLX

## Resumen

`goodmai/gemma-4-31B-it-PV-MACaQ-4bit-MXFP4-MLX` es una cuantizacion de 4 bits en formato MXFP4 del checkpoint `google/gemma-4-31B-it-qat-q4_0-unquantized`, publicada por el usuario goodmai y orientada a ejecucion nativa en Apple Silicon mediante la libreria MLX y el runtime Basalt. El modelo deriva de la familia Gemma 4 de Google en su variante instruct (it) y parte de un checkpoint ya entrenado con cuantizacion consciente (QAT) a 4 bits, sobre el que se aplica un esquema propio de cuantizacion denominado PV-MACaQ.

El objetivo de la publicacion es reducir el peso del checkpoint de 62,55 GB en BF16 a 18,22 GB (una reduccion de 3,43x) manteniendo la calidad numerica por encima de la cuantizacion RTN MXFP4 de referencia, con una mejora medida de +0,12 dB de SQNR medio y una reduccion del 2,8% en el error cuadratico medio. La ficha esta pensada para desarrolladores que quieran desplegar un modelo de 31B en equipos con memoria unificada de Apple y necesiten conocer las caracteristicas reales del artefacto antes de descargarlo.

La informacion disponible procede exclusivamente de la model card y de los metadatos de Hugging Face. No se detallan la arquitectura interna completa, los datos de entrenamiento ni los resultados de benchmarks del modelo base, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (la model card menciona modulos lineales y MoE `SwitchLinear`, aunque no se especifica la configuracion completa) |
| Parametros totales | No disponible (el identificador indica 31B, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MXFP4 (`group_size=32`, `hadamard_block=32`, codigos E2M1 y escalas E8M0) en el backbone; embeddings en 8-bit affine (`group_size=64`); torre de vision, normas y routers en BF16 nativo |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos) |
| Formato de pesos | safetensors en formato MLX |
| Libreria | mlx |
| Tamano del repositorio | 18,2 GB |
| Modelo base | google/gemma-4-31B-it-qat-q4_0-unquantized |
| Pipeline | text-generation |
| Descargas | 69 |
| Likes | 0 |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-4-31B-it-qat-q4_0-unquantized`, una version sin cuantizar en BF16 de un modelo Gemma 4 instruct que ya habia pasado por un proceso de entrenamiento consciente de cuantizacion (QAT) a 4 bits. Sobre esa base, el autor aplica un esquema de cuantizacion propio llamado PV-MACaQ, que combina cuantizacion MXFP4 con rotacion de Hadamard, un `pre_scale` sensible a las activaciones y dos rondas de ajuste PV-Tuning: una fase P de minimos cuadrados sobre el `pre_scale` y una fase V de refinamiento de coordenadas sobre escalas E8M0 y codigos.

La cuantizacion se aplica a 410 modulos lineales 2D `MACaQQuantizedLinear`; no se cuantizaron modulos MoE `MACaQSwitchLinear` (0 modulos), aunque la model card menciona que el backbone incluye ese tipo de capa. Los embeddings `embed_tokens` se mantienen en 8-bit affine con `group_size=64`, y la torre de vision, las capas de normalizacion y los routers se conservan en BF16 nativo. El resultado medido es un checkpoint de 18,22 GB frente a los 62,55 GB del original en BF16, con un SQNR medio de 19,02 dB frente a 18,90 dB de la cuantizacion RTN MXFP4 de referencia y una reduccion del 2,8% en el MSE.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional en modo instruct, segun el pipeline declarado (`text-generation`).
- Capacidades multimodales parciales: la model card menciona una torre de vision conservada en BF16, lo que sugiere soporte de entrada de imagenes, aunque no se detallan las tareas de vision soportadas.
- Razonamiento y matematicas: no disponible en la informacion proporcionada.
- Generacion de codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el runtime Basalt expone endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`), lo que facilita la integracion en flujos de agentes, aunque no se detallan las capacidades del modelo en si.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el modelo puede servirse con `basalt serve --model goodmai/gemma-4-31B-it-PV-MACaQ-4bit-MXFP4-MLX` y consumirse desde clientes compatibles con la API de OpenAI, lo que permite mantener conversaciones privadas sin salida a la nube.
- Integracion en pipelines de agentes mediante MCP: al exponer `basalt serve --mcp`, el modelo puede conectarse a servidores MCP y actuar como cerebro de un agente local que invoca herramientas del sistema.
- Prototipado de aplicaciones con API compatible con Anthropic: el endpoint `/v1/messages` permite reutilizar codigo escrito para la API de Anthropic sin cambios, util para equipos que ya tienen integraciones con ese formato.
- Evaluacion de tecnicas de cuantizacion: el checkpoint incluye metricas comparativas frente a RTN MXFP4 (SQNR y MSE), por lo que es util como referencia para investigar el impacto de PV-Tuning y la rotacion de Hadamard en modelos de 31B.
- Despliegue en entornos con memoria unificada limitada: con 18,2 GB de pesos, el modelo cabe en equipos Apple con 32 GB o mas de memoria unificada, algo inviable con el checkpoint BF16 de 62,55 GB.
- Experimentacion con modelos multimodales en local: la torre de vision en BF16 sugiere que el modelo puede procesar imagenes, lo que permite prototipar aplicaciones de vision-lenguaje sin GPU dedicada.
- Servicio de generacion de texto para desarrollo: el servidor local de Basalt permite levantar un endpoint HTTP para pruebas de integracion en aplicaciones de escritorio o moviles dentro de la misma red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Modulos lineales 2D cuantizados (`MACaQQuantizedLinear`) | 410 |
| Modulos MoE 3D cuantizados (`MACaQSwitchLinear`) | 0 |
| Tamano de entrada (BF16) | 62,55 GB |
| Tamano de salida (PV-MACaQ MXFP4) | 18,22 GB (3,43x) |
| SQNR medio RTN MXFP4 | 18,90 dB |
| SQNR medio PV-MACaQ MXFP4 | 19,02 dB (+0,12 dB) |
| Reduccion media de MSE frente a RTN | 2,8% |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio ocupa 18,2 GB en disco; se recomienda al menos 24 GB de memoria unificada para cargar los pesos con margen para el contexto y las activaciones, y 32 GB o mas para un uso comodo.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3 y M4 en sus variantes Pro, Max y Ultra) con memoria unificada suficiente. No se menciona soporte para GPU NVIDIA, AMD u otras plataformas.
- Cabe en GPU de consumo: si, en equipos Apple con 24 GB o mas de memoria unificada. No aplica a GPU de consumo NVIDIA porque el formato es MLX.
- Opciones de despliegue: Basalt (`basalt serve`), con endpoints REST compatibles con OpenAI y Anthropic y soporte MCP. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con el formato MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/gemma-4-31B-it-PV-MACaQ-4bit-MXFP4-MLX | No disponible (31B segun el identificador) | No disponible | MLX safetensors 4-bit MXFP4 | No disponible | Hugging Face, 69 descargas |
| google/gemma-4-31B-it-qat-q4_0-unquantized | No disponible (31B segun el identificador) | No disponible | BF16 sin cuantizar | No disponible | Hugging Face (modelo base) |
| Cuantizacion RTN MXFP4 de referencia | No disponible | No disponible | MXFP4 | No disponible | No disponible como artefacto publicado |

La comparativa se limita al modelo base y a la referencia RTN citada en la model card, ya que no se han proporcionado datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; la model card advierte explicitamente de que cada repositorio de modelo lleva su propia licencia de pesos, por lo que debe verificarse antes de cualquier uso comercial.
- El modelo esta restringido a Apple Silicon y a la libreria MLX; no es desplegable en GPU NVIDIA, AMD ni en entornos Linux con CUDA sin reconversion.
- La cuantizacion a 4 bits introduce perdida de calidad respecto al checkpoint BF16 original, aunque la model card reporta una mejora de +0,12 dB de SQNR frente a RTN.
- Los embeddings se mantienen en 8-bit affine y la torre de vision, normas y routers en BF16, por lo que el ahorro de memoria no es uniforme en todas las capas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para produccion sin pruebas adicionales.
- El numero de descargas (69) y de likes (0) es bajo, lo que sugiere poca validacion comunitaria del artefacto.
- El recuento de parametros no esta verificado en la informacion proporcionada; el tamano de 31B procede unicamente del identificador del modelo.
- El autor no detalla el proceso de evaluacion de calidad mas alla de las metricas de cuantizacion, por lo que no hay evidencia publicada de rendimiento en tareas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/gemma-4-31B-it-PV-MACaQ-4bit-MXFP4-MLX
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Repositorio Basalt en GitHub: https://github.com/goodmai/basalt
- Release Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Indice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/

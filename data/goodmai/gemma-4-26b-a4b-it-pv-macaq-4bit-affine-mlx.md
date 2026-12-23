# goodmai/gemma-4-26B-A4B-it-PV-MACaQ-4bit-Affine-MLX

## Resumen

`goodmai/gemma-4-26B-A4B-it-PV-MACaQ-4bit-Affine-MLX` es una cuantizacion de 4 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, publicada por el usuario goodmai para su uso con el runtime Basalt sobre Apple Silicon. El modelo base es un Gemma 4 de arquitectura Mixture-of-Experts (MoE) con 26B parametros totales y 4B parametros activos, en su variante instruct y con cuantizacion QAT de referencia.

La ficha destaca por una receta de cuantizacion hibrida: mantiene en 8 bits affine el backbone denso compartido, los routers MoE y los embeddings (121 modulos), mientras que aplica 4 bits affine con PV-MACaQ a la atencion (115 modulos) y a los expertos MoE (90 modulos). El autor reporta una mejora de SQNR de +1,49 dB y una reduccion de MSE del 28,5% frente a RTN de 4 bits con grupo 64, reduciendo el tamano de 51,61 GB a 17,53 GB (2,94x).

El interes practico es permitir ejecutar un MoE de 26B en equipos Apple Silicon con memoria unificada moderada, con un formato compatible con la API local de Basalt (OpenAI, Anthropic y MCP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision (segun tags y receta de cuantizacion) |
| Parametros totales | 26B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 4B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine PV-MACaQ (group_size=32, hadamard_block=32, scale_dtype=bfloat16) para atencion y expertos MoE; 8-bit affine (group_size=64) para embeddings, MLP compartido y routers; BF16 nativo para torre de vision y normas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), repo de 17,6 GB |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 MoE: capas con MLP denso compartido mas routers y expertos `switch_glu`, junto con una torre de vision. El checkpoint de referencia es `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, es decir, la variante instruct de Google entrenada con Quantization-Aware Training para una rejilla `q4_0` uniforme.

La cuantizacion aplicada por goodmai sigue una receta "QAT-Grid-Matched" en dos niveles de precision: 8 bits para modulos siempre activos (embedding, MLP compartido y routers) y 4 bits para modulos de mayor volumen (atencion y expertos). Sobre los modulos de 4 bits se aplica PV-MACaQ con barrido de clipping optimo en MSE, PV-Tuning en dos rondas en forma cerrada (paso P con `pre_scale` y paso V con pulido de bias y codigos) y transformada de Hadamard de bloque 32. El objetivo es alinear la rejilla de cuantizacion con la rejilla QAT de Google y reducir el error frente a RTN.

Metricas medidas por el autor: SQNR medio de 21,20 dB para RTN 4-bit affine (g64) frente a 22,70 dB para PV-MACaQ 4-bit affine (g32, H32), con reduccion media de MSE del 28,5%. Tiempo de construccion: 409,3 s.

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 (no se detallan capacidades especificas en la informacion disponible).
- Capacidad multimodal de vision, ya que la torre de vision se conserva en BF16 nativo.
- Soporte de tool calling y function calling a traves del servidor Basalt, que expone la API local de OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Ejecucion local en Apple Silicon mediante el runtime Basalt (Swift 6.4 / MLX).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: ejecutar un MoE de 26B en memoria unificada mediante Basalt y MLX, sin GPU dedicada ni conexion a la nube, para tareas de texto conversacional.
- Integracion en agentes con MCP: exponer el modelo como servidor MCP (`basalt serve --mcp`) para que otros agentes lo invoquen como herramienta en flujos multi-paso.
- Sustitucion de la API de OpenAI o Anthropic en desarrollo: el servidor Basalt habla ambos protocolos, por lo que el modelo puede colocarse detras de clientes existentes sin cambios de codigo.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite tareas de lectura de capturas, diagramas o formularios en local, aunque no se especifican benchmarks.
- Experimentacion con cuantizacion de MoE: el repo sirve como referencia reproducible de la receta PV-MACaQ + QAT-Grid-Matched para investigadores que comparen tecnicas de cuantizacion en modelos MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre hardware Apple, los datos no salen del equipo, adecuado para prototipos internos con informacion sensible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas son de cuantizacion:

| Metrica | Valor |
|---|---|
| Modulos 8-bit affine (embedding + MLP compartido + routers) | 121 |
| Modulos 4-bit PV-MACaQ 2D (atencion) | 115 |
| Modulos 4-bit PV-MACaQ 3D MoE (`MACaQSwitchLinear`) | 90 |
| Tamano de entrada (BF16) | 51,61 GB |
| Tamano de salida | 17,53 GB (2,94x) |
| SQNR medio RTN 4-bit affine (g64) | 21,20 dB |
| SQNR medio PV-MACaQ 4-bit affine (g32, H32) | 22,70 dB (+1,49 dB) |
| Reduccion media de MSE vs RTN g64 | 28,5% |
| Tiempo de construccion | 409,3 s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 17,6 GB, por lo que se necesita al menos esa cantidad de memoria libre para cargar los pesos; con overhead de runtime y contexto, se recomienda un equipo con 24 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon (tags `mlx`, `apple-silicon`). No se indica compatibilidad con GPU NVIDIA.
- Cabe en equipos consumer Apple con memoria unificada de 24 GB o superior (MacBook Pro M-series, Mac Studio). No se especifican modelos concretos de chip.
- Opciones de despliegue: Basalt (`basalt serve --model goodmai/gemma-4-26B-A4B-it-PV-MACaQ-4bit-Affine-MLX --rest`), con API OpenAI, Anthropic y MCP. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| goodmai/gemma-4-26B-A4B-it-PV-MACaQ-4bit-Affine-MLX | 26B totales / 4B activos | no disponible | MLX safetensors 4/8-bit hibrido | no disponible | Cuantizacion PV-MACaQ para Basalt en Apple Silicon |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 26B totales / 4B activos | no disponible | safetensors (referencia QAT) | no disponible | Modelo base de Google; checkpoint de referencia QAT |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de alternativas comparables |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision frente al modelo base; el autor reporta SQNR de 22,70 dB, pero no hay evaluacion de degradacion en tareas reales.
- La licencia del modelo no esta indicada en la ficha; el autor advierte de que "cada repositorio de modelo lleva su propia licencia de pesos". Verificar la licencia del modelo base Gemma 4 antes de uso comercial.
- El recuento de parametros (26B/4B) procede del nombre del modelo y no esta verificado.
- El modelo esta empaquetado exclusivamente para MLX/Basalt en Apple Silicon; no es directamente utilizable en vLLM, llama.cpp u otros runtimes sin reconversion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son heredados del modelo base Gemma 4.
- Idiomas soportados y longitud de contexto no documentados; no asumir capacidades multilingues sin verificacion.
- El modelo tiene 80 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/gemma-4-26B-A4B-it-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Repositorio Basalt: https://github.com/goodmai/basalt
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/

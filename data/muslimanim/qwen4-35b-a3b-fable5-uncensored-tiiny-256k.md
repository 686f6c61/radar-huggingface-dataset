# muslimanim/Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K

## Resumen

Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K es un paquete de pesos precompilado para el dispositivo Tiiny Pocket (NPU XH2 de 48 GB), publicado por el usuario muslimanim. Se construye sobre el modelo base Qwen/Qwen4-35B-A3B, que da el esqueleto MoE. El autor añade un LoRA de codigo Fable-5 fusionado en BF16, un proceso de abliteration con ortogonalizacion proyectada en las capas 6 a 35 y, por ultimo, un LoRA SimPO para eliminar bucles en el modo de razonamiento.

La relevancia del modelo esta en su enfoque: no es una publicacion de investigacion, sino un artefacto de despliegue autonomo (Tiiny Craft) que permite ejecutar un MoE multimodal de 35B parametros con 256K de contexto en un hardware de bajo consumo, con runtime ARM64 incluido y API compatible con OpenAI.

Las etiquetas del repositorio indican soporte image-text-to-text, modo de razonamiento, tool calling y codigo. No se dispone de informacion sobre los idiomas soportados ni de resultados de benchmarks oficiales de Qwen4 salvo los registrados por el autor en su propio dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision) con thinking mode |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (256K, cache KV HMFP8) |
| Tipos de cuantizacion | 4-bit SSFP (MoE LLM), 8-bit dinamico (ViT), Q4_0 mmap (tabla PLE de 11,52 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos compilados HMM (Tiiny Craft) + runtime image.tar.zst ARM64 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, de tipo multimodal (procesa imagen y texto) y con opcion de razonamiento extendido mediante etiquetas think. Sobre el modelo base Qwen/Qwen4-35B-A3B el autor aplica tres intervenciones: (1) fusion de un LoRA de codigo Fable-5 en BF16 con rank=32 y alpha=32, (2) abliteration con ortogonalizacion proyectada BF16 con reconocimiento de hiperconexiones en las capas 6 a 35, y (3) fusion de un LoRA SimPO entrenado para evitar comportamientos en bucle (etiquetado como step_18, con 4/4 de exito en evaluacion a reasoning_effort="high" y 0 bucles).

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La informacion disponible solo describe el post-entrenamiento: LoRA de codigo, abliteration y SimPO anti-bucle. El paquete compilado incluye el runtime Tiiny Craft v6 para ARM64 con soporte de chat, vision, razonamiento y tool calling en XML de Qwen4.

## Capacidades

- Generacion de texto y razonamiento en modo think, con control de esfuerzo (`reasoning_effort` en niveles como "high").
- Codigo: genera Python valido; el autor reporta verificacion mediante `ast.parse` en sus pruebas.
- Tool calling con streaming: llamadas a herramientas en formato XML de Qwen4, con argumentos JSON validos y soporte multi-turno.
- Uso como agente: ejecucion de tareas en varios pasos (escribir ficheros, ejecutar comandos) dentro de Tiiny Task Mode.
- Vision: descripcion de imagenes con un ViT cuantizado en 8 bits (formas, colores, posiciones).
- Capacidades multilingues: no disponible.
- API compatible con OpenAI (chat, vision, razonamiento y tool calling).

## Casos de uso

- Asistente personal offline en Tiiny Pocket: ejecucion local del modelo con API OpenAI-compatible permite integrar chatbots privados sin salida de datos a la nube; el hardware dedicado de 48 GB gestiona el MoE de 35B con 256K de contexto.
- Automatizacion de generacion de scripts de conversion, por ejemplo csv2json.py: el modelo produce codigo Python valido con razonamiento conciso y cero bucles segun las pruebas del autor.
- Agentes de escritura de ficheros y ejecucion de comandos en entornos locales: la combinacion de tool calling y modo agente permite flujos multi-paso (crear ficheros, ejecutar comandos, resumir resultados) con un tiempo de Turn 1 de 21,66 s y Turn 2 de 5,99 s en la NPU de referencia.
- Analisis de imagenes a baja latencia: descripcion de formas, colores y posiciones con un TTFT de 1,57 s y 2,53 s totales en la NPU.
- Razonamiento largo con contexto extendido: la ventana de 262.144 tokens permite procesar documentos extensos, aunque el throughput registrado es de 15,50 tok/s.
- Integracion en pipelines CI/CD para tareas de generacion de codigo o revision: requiere el paquete Tiiny Craft o extraer los pesos intermedios si se quiere usar otro runtime; la licencia Apache 2.0 no restringe uso comercial.
- Desarrollo de agentes de razonamiento con modo thinking activable, util para tareas que exigen planificacion multi-paso con control de esfuerzo.

## Benchmarks y rendimiento

Unicamente hay mediciones del propio autor en Tiiny Pocket 48G XH2 NPU (TiinyOS 0.1.62, tiiny-craft-runtime:v6):

| Prueba | Configuracion | Latencia / velocidad | Resultado |
|---|---|---|---|
| Carga en frio | 48 % NPU (23.040 MB), 11,5 GB Q4_0 mmap PLE | 18,4 s | Listo en /v1/models |
| Codigo + razonamiento alto (csv2json.py) | enable_thinking=True, reasoning_effort="high" | 15,50 tok/s (1,58 s TTFT, 787 tokens) | Razonamiento en vinetas (1.041 caracteres), 0 bucles, Python valido |
| Tool call de agente en streaming (write_file + turno 2) | OpenAI tools + enable_thinking=True | 21,66 s turno 1 / 5,99 s turno 2 | finish_reason="tool_calls", argumentos JSON y Python validos |
| Tiiny Task Mode | Multi-paso Write File + Run Command (7 tools) | 5,3 s de pensamiento | Creacion y ejecucion de ficheros completada |
| Vision (ViT 8 bits) | PNG de formas sinteticas, thinking desactivado | 2,53 s (1,57 s TTFT) | Descripcion correcta de forma, color y posicion |

No se han publicado resultados de benchmarks de referencia estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria necesaria: el paquete compilado ocupa 33,3 GB en disco (repo) y consume aproximadamente 23.040 MB de NPU al cargar (48 % de la NPU de 48 GB), incluyendo una tabla PLE Q4_0 mapeada de 11,52 GB.
- GPU recomendadas: no disponible; el paquete esta orientado exclusivamente a Tiiny Pocket 48G XH2 NPU (runtime ARM64).
- Cabe en GPU de consumo: no disponible en el formato publicado; para inferencia en GPUs convencionales habria que exportar el modelo a formatos estandar (GGUF, safetensors) no incluidos en este repositorio.
- Opciones de despliegue: importacion local en TiinyOS via API (`/api/v1/models/import/local`); runtime image.tar.zst incluido (413 MiB, ARM64). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput observados en la NPU: 15,50 tok/s en generacion con razonamiento alto; 2,53 s para inferencia de vision; 18,4 s de carga en frio.

## Comparativa con modelos similares

| Modelo | Parametros (totales / activos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K | 35B / 3B | 262.144 | Solo metricas del autor en Tiiny Pocket (15,50 tok/s, Python valido, 0 bucles) | Apache 2.0 | Hugging Face, 36 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face, oficial |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de mas datos para construir una comparativa solida con modelos fuera del entorno Qwen4/Tiiny; cualquier comparacion adicional requeriria informacion no presente en el repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explicitamente, aunque el proceso de abliteration puede introducir degradaciones en la coherencia o en la adherencia a criterios de seguridad; su efecto real no esta cuantificado en la informacion.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones de calidad factual publicadas.
- El modo de razonamiento y el SimPO anti-bucle se validaron con metricas del autor (4/4 de exito en una evaluacion propia), sin verificacion independiente.
- La ventana anunciada de 262.144 tokens tiene un throughput bajo (15,50 tok/s); el rendimiento real en contextos cercanos al limite no se ha publicado.
- El paquete esta compilado para Tiiny Pocket (48G XH2 NPU) y runtime ARM64; no es directamente utilizable en GPUs o servidores estandar sin conversion.
- Licencia Apache 2.0 en el repositorio, pero el peso original de Qwen4-35B-A3B tambien es Apache 2.0 segun las etiquetas; revisar terminos de terceros no incluidos.
- El proceso de abliteration puede afectar capacidades no medidas (razonamiento matematico, alineacion etica), por lo que su uso en produccion con fines sensibles requiere evaluacion propia.
- El modelo base usa etiquetas think en las salidas; algunas integraciones pueden interpretarlas o mostrarlas incorrectamente.
- No hay informacion sobre idiomas soportados, por lo que no se puede garantizar calidad en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-Uncensored-Tiiny-256K
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA SimPO referenciado: https://huggingface.co/muslimanim/Qwen4-35B-A3B-Fable5-EfficientThink-SimPO-LoRA
- Sitio de Tiiny Pocket: https://tiiny.ai
- Documentacion para desarrolladores: https://dev.tiiny.ai

# ch33ky/CYBER-FROST-3.8-122726-oQ4e-mtp

## Resumen

CYBER-FROST-3.8-122726-oQ4e-mtp es una cuantizacion en formato MLX `oQ4e-mtp` a 4,65 bits por peso (bpw) del modelo Blackfrost-AI/CYBER-FROST-3.8-122726, un modelo post-entrenado sobre Qwen/Qwen3.8-Flash-Next orientado a ciberseguridad, ingenieria inversa e investigacion de vulnerabilidades. La publica el usuario ch33ky en Hugging Face y esta pensada para ejecutarse en Macs Apple Silicon de 128 GB de memoria unificada mediante oMLX y mlx-vlm.

La cuantizacion conserva intactos el cabezal especulativo MTP (Multi-Token Prediction) de 8 bits nativo y la torre de vision multimodal, ademas de aplicar calibracion de activaciones `oQe` ponderada hacia codigo, seguridad e ingenieria inversa. El modelo base es un transformer MoE con ventana de contexto nativa de 262.144 tokens y hasta 65.536 tokens de salida, lo que le permite abordar tareas de analisis de binarios y trazas largas en una sola pasada.

Su relevancia radica en que demuestra que un modelo MoE de gran tamano con vision y decodificacion especulativa puede mantenerse residente en memoria en hardware de consumo profesional (M3/M4/M5 Max y Ultra) con un rendimiento medido de entre 88,9 y 103,2 tok/s en decodificacion especulativa, sin renunciar al cabezal MTP ni a las capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4ExpForConditionalGeneration) con torre de vision y cabezal MTP nativo |
| Parametros totales | no disponible (la model card indica 512 expertos en el backbone MoE, sin numero total) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; 65.536 tokens maximos de salida |
| Tipos de cuantizacion | MLX oQ4e-mtp a 4,65 bpw (group_size=64; 745 tensores elevados a 8 bits sensibilidad-seleccionados) |
| Idiomas soportados | no disponible (la calibracion imatrix incluye trazas multilingues de codigo) |
| Licencia | Qwen Community License Agreement 1.0 (etiquetada como `other`) |
| Formato de pesos | MLX safetensors (21 shards, 100,28 GiB en disco, 107,7 GB de repo) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.8-Flash-Next, sobre el que Blackfrost-AI aplico una Stage-2 con RL de 4 pilares y destilacion para especializarlo en seguridad, ingenieria inversa y desarrollo de software. El backbone es un MoE con 512 expertos y tablas de Per-Layer Embeddings (PLE) disenadas para mmap en CPU, lo que permite descargar esas tablas a SSD y mantener los expertos enrutados en GPU. El checkpoint incluye una torre de vision multimodal (333 tensores intactos) y un cabezal EAGLE MTP de 8 bits (31 tensores intactos) para decodificacion especulativa.

La cuantizacion a 4,65 bpw se realizo con calibracion imatrix `oQe` en streaming sobre 48 capas y 1.024 x 512 tokens, con mezcla del 65% de `oqe_code_multilingual` y 35% de trazas de seguridad, ingenieria inversa y uso de herramientas. Posteriormente se aplico refinamiento de codigos mediante minimos cuadrados ponderados (WLS Hessian) sobre 866 tensores cuantizados, reduciendo el error de reconstruccion Hessiana en un 11,0%. El resultado es un checkpoint de 21 shards que activa la decodificacion especulativa MTP nativa sin degradar la torre multimodal.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento extendido (`enable_thinking`).
- Capacidades multimodales image-text-to-text con torre de vision completa.
- Ingenieria inversa y analisis de binarios: `88,0%` en RE-200 con flags `-O2/-O3`.
- Razonamiento matematico avanzado: `100%` en MATH-500 y `96,7%` en AIME-2024.
- Generacion y analisis de codigo: `98,2%` en HumanEval.
- Seguridad y evaluacion defensiva/ofensiva: `92,0%` en SecEval.
- Tool calling y function calling orientados a trazas de uso de herramientas.
- Soporte de agentes y razonamiento multi-paso con bajo sobrecoste de tokens de razonamiento (`-40,6%`).
- Decodificacion especulativa MTP nativa de 8 bits.
- Compatibilidad con KV cache cuantizado TurboQuant de 8 bits (configuracion oMLX).
- Lectura de contexto muy largo (262K tokens) para analisis de repositorios y documentos extensos.

## Casos de uso

- Analisis de binarios compilados: el modelo puede recibir un ejecutable desensamblado o un volcado de funciones y producir explicaciones del flujo de control y de las cadenas de ataque potenciales, gracias a su entrenamiento especifico con `88,0%` en RE-200 `-O2/-O3` y su ventana de 262K tokens.
- Revision de vulnerabilidades en pipelines de CI: integrado via tool calling puede consumir resultados de SAST/DAST y generar informes de exposicion priorizados en el mismo job, beneficiandose de `92,0%` en SecEval y del bajo sobrecoste de razonamiento.
- Asistente de desarrollo y auditoria de codigo: con `98,2%` en HumanEval puede revisar parches, explicar cambios y proponer correcciones seguras en repositorios ofensivos/defensivos con contexto largo para recorrer archivos completos.
- Analisis forense en local: al ejecutarse en Macs de 128 GB con `qwen4_ple_ssd_offload`, permite investigar muestras sensibles sin enviar datos a terceros, usando la torre de vision para inspeccionar capturas o diagramas de red.
- Investigacion matematica y criptoanalitica: con `100%` en MATH-500 y `96,7%` en AIME-2024 puede asistir en la formalizacion de ataques criptograficos, analisis de protocolos y verificacion de esquemas matematicos.
- Gestion documental multimodal: la combinacion de vision y contexto largo permite extraer requisitos e indentificadores de manuales tecnicos, RFCs y diagramas de arquitectura en una sola pasada.
- Inferencia privada en portatil o estacion: por su cuantizacion a 4,65 bpw y la decodificacion especulativa MTP (`88,9-103,2 tok/s` medidos), es viable para uso interactivo de agentes de seguridad en estaciones Apple Silicon de 128 GB.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los del modelo base Blackfrost-AI/CYBER-FROST-3.8-122726, no medidas exclusivas del checkpoint cuantizado.

| Benchmark | Resultado | Modelo |
|---|---|---|
| RE-200 `-O2/-O3` (ingenieria inversa de binarios) | 88,0% | Base |
| MATH-500 | 100% | Base |
| AIME-2024 | 96,7% | Base |
| HumanEval | 98,2% | Base |
| SecEval | 92,0% | Base |
| Sobrecoste de tokens de razonamiento | -40,6% | Base |

Rendimiento medido del checkpoint oQ4e-mtp en Apple M5 Max (128 GB) con oMLX, `qwen4_ple_ssd_offload: true`, `mtp_enabled: true` y KV cache TurboQuant de 8 bits:

| Metrica | Valor |
|---|---|
| Prefill con prompt de 13,4K tokens | 2.848,8 tok/s |
| Decodificacion especulativa MTP | 88,9 - 103,2 tok/s |
| Decodificacion multimodal con MTP | 75,8 tok/s |
| Memoria GPU cableada | ~75,1 GiB |
| RAM recuperable restante | ~38,9 GiB |
| Tiempo de carga en frio | ~10,4 s |

## Requisitos de hardware

- VRAM/unified memory: la model card reporta ~75,1 GiB de memoria GPU cableada en M5 Max de 128 GB con PLE offload activo; sin offload el requisito es mayor y no se publica cifra exacta.
- GPU recomendadas: Apple Silicon M3, M4 y M5 en variantes Max y Ultra con 128 GB de memoria unificada.
- Compatibilidad con consumer GPU: no se documenta soporte para GPU Nvidia/AMD consumer; el formato MLX es especifico de Apple Silicon.
- Opciones de despliegue: oMLX (recomendado por el autor) y `mlx-vlm`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Configuracion recomendada en oMLX: `qwen4_ple_ssd_offload: true`, `mtp_enabled: true`, `turboquant_kv_enabled: true`, `turboquant_kv_bits: 8.0`, `turboquant_skip_last: true`, `temperature: 1.0`, `top_p: 0.95`, `top_k: 20`, `trust_remote_code: true`.
- Latencia y throughput: 2.848,8 tok/s en prefill de 13,4K tokens, 88,9-103,2 tok/s en decodificacion especulativa, 75,8 tok/s en decodificacion multimodal con MTP y ~10,4 s de carga en frio en M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| ch33ky/CYBER-FROST-3.8-122726-oQ4e-mtp | no disponible (MoE 512 expertos) | 262.144 | Si | Qwen Community License 1.0 | MLX safetensors |
| Blackfrost-AI/CYBER-FROST-3.8-122726 | no disponible | no disponible | no disponible | Qwen Community License 1.0 | safetensors full precision |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community License 1.0 | safetensors |

No se dispone de datos de benchmarks ni de parametros para los dos modelos de la comparativa fuera de lo indicado en la model card; no se han encontrado referencias en la informacion proporcionada a otros modelos comparables del mismo autor o categoria.

## Limitaciones y advertencias

- El autor indica explicitamente que el recuento de parametros no esta verificado; no debe inferirse el tamano real de pesos ni la VRAM a partir del tamano del repo (107,7 GB).
- La cuantizacion a 4,65 bpw implica perdida de precision frente al checkpoint base; conviene validar tareas sensibles en el modelo sin cuantizar antes de produccion.
- El uso de `trust_remote_code: true` obliga a auditar el codigo de la arquitectura Qwen4ExpForConditionalGeneration antes de ejecutarlo en entornos productivos.
- No hay informacion sobre idiomas soportados fuera de la calibracion multilingue en trazas de codigo; el rendimiento fuera de ingles y castellano no esta medido.
- La licencia Qwen Community License 1.0 es `other`, no open source estandar; hay que revisar las condiciones del archivo LICENSE para uso comercial y para redistribucion.
- El modelo esta especializado en ciberseguridad ofensiva/defensiva; su uso debe limitarse a investigacion autorizada y validacion de seguridad, segun la propia model card.
- Requiere hardware Apple Silicon con 128 GB de memoria unificada; no es desplegable directamente en GPU x86 en el formato proporcionado.
- El modelo no ha sido evaluado en benchmarks propios publicados; los datos de RE-200, MATH-500, AIME-2024, HumanEval y SecEval corresponden al modelo base sin cuantizar.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion independiente de terceros sobre la cuantizacion.
- Riesgo de alucinacion en tareas de ingenieria inversa y vulnerabilidades: no hay metricas de falsos positivos publicadas, por lo que conviene verificar manualmente cualquier hallazgo critico.

## Enlaces

- Hugging Face: https://huggingface.co/ch33ky/CYBER-FROST-3.8-122726-oQ4e-mtp
- Modelo base post-entrenado: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-122726
- Fundacion: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- oMLX: https://omlx.ai
- Licencia: LICENSE incluido en el repositorio de Hugging Face

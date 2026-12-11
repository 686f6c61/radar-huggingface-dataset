# jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4

## Resumen

Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 es una cuantización derivada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jnjn. Parte del checkpoint no censurado `dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4` y aplica una batería de recuantizaciones (NVFP4, MXFP8) orientadas a servir el modelo de forma nativa en hardware NVIDIA DGX Spark (GB10, arquitectura SM121a) mediante vLLM. El resultado es un checkpoint de aproximadamente 42 GB que cabe en los 128 GB de memoria unificada del dispositivo.

Se trata de un modelo MoE con arquitectura híbrida: capas de atención dispersa QSA (Qwen Sparse Attention) y capas de atención lineal GDN, más una torre de visión, cabezas MTP para decodificación especulativa y una ventana de contexto declarada de 1M tokens. El repositorio pesa 59,7 GB e incluye pesos en safetensors con cuantización de 8 bits y 4 bits según el tensor.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantización agresiva para hardware Blackwell de consumo/prosumer; por otro, advierte de que el modelo está etiquetado como "uncensored" y su licencia es una capa compuesta (`layered-dealignai-v0.3-apache-2.0-jnjn-additions`) que conviene revisar antes de cualquier uso comercial. El autor reporta precisión GSM8K del 95,68 % y BoolQ del 93,09 % en la versión v0.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: atención dispersa QSA + atención lineal GDN, con torre de visión y cabezas MTP |
| Parametros totales | 56.823.261.843 (≈56,8 B, dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3 B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 1M tokens (según tag `1m-context`; no se detalla configuración exacta) |
| Tipos de cuantizacion | NVFP4 (W4A16, FP4 E2M1, group_size 16), MXFP8 (E4M3, group_size 32), BF16 en tensores seleccionados, KV cache en NVFP4 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (licencia compuesta, ver enlace) |
| Formato de pesos | safetensors (librería declarada: sglang; validado en vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con dos mecanismos de atención combinados: 10 capas de atención dispersa QSA (índices 3, 7, 11, …, 39) y 30 capas de atención lineal GDN. Esta combinación busca reducir el coste computacional en contextos largos manteniendo capacidad de recuperación de información. El checkpoint incluye además una torre de visión para entrada image-text-to-text y vídeo, y cabezas MTP (multi-token prediction) para decodificación especulativa nativa.

Sobre el entrenamiento original no se aporta información en los materiales disponibles: no se detallan número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta el autor de esta derivada es el proceso de cuantización por capas: la atención QSA y las proyecciones de entrada GDN (`in_proj_qkv`, `in_proj_z`) pasaron a MXFP8; `out_proj` de GDN y el `lm_head` a NVFP4; los 256 expertos enrutados de la capa MTP se cuantizaron a NVFP4 (de 1610,6 MB a 453,0 MB, factor 3,55×); la torre de visión usa MXFP8 en atención y NVFP4 en MLP. La versión v0.4 recuantiza el `lm_head` a NVFP4 con cabecera empaquetada en uint8 `[248320, 1024]`, reduciendo su huella de 500,2 MiB a 272,8 MiB. Se habilita además KV cache en NVFP4 y decodificación especulativa con el draft DFlash2 o con MTP=2.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante parser `qwen4`.
- Generación de código y matemáticas (validado con GSM8K en el propio checkpoint).
- Visión y vídeo: pipeline image-text-to-text, con torre de visión cuantizada incluida.
- Tool calling y function calling nativo (`--tool-call-parser qwen4`, `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento encadenado con etiquetas think.
- Capacidades multilingües en siete idiomas: inglés, chino, japonés, coreano, alemán, francés y español.
- Contexto largo de hasta 1M tokens (según tag del repositorio).
- Decodificación especulativa mediante MTP nativo o draft DFlash2.
- Variante "uncensored": el modelo base derivado ha sido modificado por DealignAI para reducir rechazos; esto no es una capacidad técnica sino una característica de alineamiento.

## Casos de uso

- Asistente de código en producción: el soporte de tool calling y el parser de razonamiento permiten integrarlo en pipelines de CI/CD y entornos IDE con llamadas a funciones externas, aprovechando la ventana de 1M tokens para incluir repositorios completos en el contexto.
- Análisis de documentos largos y multimodal: la combinación de contexto de 1M tokens con torre de visión permite procesar informes con gráficos, capturas o vídeos junto al texto en una sola pasada.
- Atención al cliente multi-turno: el modelo mantiene conversaciones largas con historial extenso sin truncamiento, y el tool calling permite consultar sistemas de ticketing o bases de datos en tiempo real.
- Despliegue en edge/prosumer con DGX Spark: el checkpoint está específicamente cuantizado para caber en 128 GB de memoria unificada de GB10, lo que permite servir un MoE de ~57 B en un dispositivo de escritorio.
- Investigación sobre cuantización extrema: sirve como caso de estudio reproducible de cómo afectan NVFP4 y MXFP8 por capa a la precisión (GSM8K, BoolQ) y a la latencia en hardware Blackwell SM121a.
- Generación aumentada por recuperación (RAG) con contexto masivo: la ventana de 1M tokens permite inyectar corpus extensos sin fragmentación agresiva, reduciendo pérdida de contexto en dominios técnicos o legales.
- Transcripción y descripción de vídeo: el pipeline image-text-to-text acepta entradas de vídeo, útil para resumen automático o indexación de contenido audiovisual.

## Benchmarks y rendimiento

Resultados reportados por el autor para la versión v0.4 del checkpoint, con temperatura 0 y paralelismo 16:

| Benchmark | Resultado | Muestras |
|---|---|---|
| GSM8K | 95,68 % | 1319 |
| BoolQ | 93,09 % | 3270 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni comparativas directas con otros modelos. Tampoco se aportan cifras de latencia o throughput medidas.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~42 GB; el autor recomienda `--gpu_memory_utilization 0.52` sobre 128 GB de memoria unificada para la variante DFlash2 (incluye draft de ~0,66 GB) y ~0,49 para MTP.
- GPU validadas: NVIDIA DGX Spark (GB10, SM121a) con vLLM `0.35.0rc1.dev438` compilado de forma nativa. No se documenta funcionamiento en otras GPU.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras; el checkpoint está pensado para arquitectura Blackwell SM121a y el formato NVFP4 requiere soporte de hardware específico.
- Opciones de despliegue: vLLM (recomendado por el autor, con recetas concretas), con soporte declarado de sglang en los tags. No se menciona llama.cpp, Ollama ni TGI.
- Aceleración: decodificación especulativa con DFlash2 (3 tokens) o MTP=2; KV cache en NVFP4; offload del PLE/Engram a SSD mediante mmap.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4 | ~56,8 B totales | 1M | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face, 164 descargas |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 (upstream) | ~56,8 B totales | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 B totales | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos tres checkpoints en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento fiable.

## Limitaciones y advertencias

- El modelo está etiquetado como "uncensored": se ha reducido el alineamiento de seguridad, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado sin rechazo.
- Licencia compuesta (`layered-dealignai-v0.3-apache-2.0-jnjn-additions`): es necesario revisar el archivo LICENSE y LICENSE.derivative.md antes de cualquier uso comercial; no es una licencia estándar y las condiciones pueden no ser compatibles con producción.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual ni de tasa de alucinación.
- La cuantización NVFP4/MXFP8 puede degradar la precisión en tareas sensibles; los únicos datos de validación son GSM8K y BoolQ, insuficientes para garantizar calidad en otros dominios.
- Compatibilidad de hardware muy restringida: validado únicamente en DGX Spark (GB10, SM121a) con una versión concreta de vLLM; el soporte NVFP4 depende de la GPU.
- El contexto de 1M tokens no está validado con benchmarks de recuperación en la información disponible; el rendimiento real en contextos extremos puede degradarse.
- Dependencia de plugins externos para la decodificación especulativa DFlash2 (`qwen4-dflash-plugin`); sin él, vLLM falla con "arch not found".
- Idiomas: siete idiomas declarados, pero no se aportan evaluaciones por idioma; el rendimiento en español no está verificado.
- Repositorio con pocas descargas (164) y likes (2): comunidad reducida, menor probabilidad de soporte o corrección de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-UC-Spark-NVFP4-GDN-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream no censurado: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Repositorio GitHub con scripts y recetas: https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim

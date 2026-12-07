# davidondrej/Qwen4-35B-A3B-Cloudroom-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Cloudroom-Uncensored-GGUF es una compilación de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La variante la publica el usuario davidondrej bajo la marca Cloudroom y su rasgo distintivo es la eliminación quirúrgica de los mecanismos de rechazo (abliteration) en las capas 10 a 33, junto con una destilación KL de 220 tensores del tronco denso que se integra directamente en el fichero GGUF sin necesidad de adaptadores LoRA en tiempo de ejecución.

El objetivo es ofrecer un modelo local sin filtros de contenido para programación, uso de herramientas y razonamiento, manteniendo al mismo tiempo una fidelidad alta respecto al modelo BF16 original. Se distribuye en dos compilaciones principales: una de 11,72 GiB orientada a equipos de 16 GB (Macs con Apple Silicon y GPUs de 12 a 16 GB) y otra de 18,54 GiB para Macs de 32 GB o más y GPUs NVIDIA de 24 GB como la RTX 3090 o la RTX 4090.

La relevancia actual radica en que demuestra que es posible ejecutar un MoE de gran tamaño en hardware de consumo mediante cuantización mixta, gestión perezosa de embeddings por capa (PLE) desde SSD y offload selectivo de expertos, con métricas de divergencia KL y benchmarks de código y matemáticas cercanos al modelo de referencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa, Gated DeltaNet y Per-Layer Embedding (PLE); incluye capa MTP |
| Parametros totales | 446.571.248 (dato de safetensors del repo); el nombre comercial indica 35B totales y 3B activos |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 8192 tokens en la build de 16 GB; 16384 tokens en la build de 32 GB (configuración de ejemplo con `-c`) |
| Tipos de cuantizacion | IQ2_S de partida (GSQ-RCO), Q5_K para `token_embd`, Q8_0/Q6_K para el tronco denso, IQ4_NL para el shard PLE, BF16 para el proyector de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con shard PLE separado y `mmproj` opcional para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención completa combinada con capas Gated DeltaNet (un mecanismo de estado recurrente lineal) y Per-Layer Embedding, que separa los embeddings por capa en un shard independiente para reducir el uso de memoria en inferencia. Incluye además una capa MTP (multi-token prediction) que esta compilación elimina por no usarse en decodificación estándar, ahorrando unos 490 MB.

El proceso de construcción de estas cuantizaciones consta de tres fases. Primero, la build de 16 GB parte de la cuantización MoE enrutada GSQ-RCO-IQ2_S de ISTA-DASLab, recorta la capa MTP y comprime `token_embd.weight` a Q5_K; la build de 32 GB emplea una asignación de bits MCKP personalizada con una matriz de importancia mezclada al 50/50 entre dominio general y código/agéntico. Segundo, se aplica una proyección direccional blindada de rango 3 sobre las capas 10 a 33 en los escritores de atención/SSM y en las proyecciones down enrutadas por experto, dejando intactos bit a bit 96 de los 120 tensores de experto MoE en la build de 16 GB. Tercero, se destila un LoRA de rango 32 sobre los 220 tensores del tronco denso (expertos compartidos, atención completa y proyecciones Gated DeltaNet con alineación exacta de permutación de cabezas V) contra el profesor BF16 completo, y el resultado se fusiona y recuantiza a Q8_0/Q6_K dentro del propio GGUF.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activable o desactivable mediante `--reasoning off` o `enable_thinking: false`.
- Generación de código: 94-96% en HumanEval-50 según la build.
- Matemáticas: 98% en GSM8K-50 en ambas builds.
- Uso de herramientas y function calling: 90-100% en Tool-Call-10.
- Capacidades de visión mediante el proyector `mmproj-BF16.gguf` (pipeline image-text-to-text).
- Comportamiento sin rechazos (abliterated/uncensored) en las capas 10 a 33.
- Soporte de contexto largo: hasta 16K tokens en la build de 32 GB.
- Ejecución local en Apple Silicon y GPUs NVIDIA de consumo mediante llama.cpp.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación local sin conexión: con 94-96% en HumanEval-50 y temperatura 0.0 para respuestas deterministas, el modelo sirve para autocompletar y revisar código en un portátil Apple Silicon de 16 GB sin enviar código a la nube.
- Agentes con tool calling en pipelines internos: el 100% en Tool-Call-10 de la build de 16 GB permite orquestar llamadas a APIs y funciones en flujos de automatización donde la latencia de red no es crítica.
- Razonamiento matemático y resolución de problemas: el 98% en GSM8K-50 lo hace adecuado para tutores o validadores de ejercicios en entornos educativos locales.
- Procesamiento de documentos con visión: usando `--mmproj mmproj-BF16.gguf` se pueden extraer descripciones y responder preguntas sobre imágenes y capturas en un flujo image-text-to-text.
- Investigación sobre alineación y robustez: la eliminación quirúrgica de rechazos en capas concretas permite estudiar el comportamiento del modelo ante prompts sensibles en un entorno controlado y auditable.
- Despliegue en hardware de consumo con presupuesto de memoria ajustado: la build de 16 GB con PLE en SSD y `-ngl 999 -fa on` alcanza 46,25 tok/s de generación en un M4 Pro con 7,83 GiB de RSS pico y 0 swaps.
- Generación de texto creativo sin filtros editoriales: para guiones, narrativa o roleplay donde se requiere evitar negativas automáticas, con la advertencia de que el contenido generado es responsabilidad del operador.

## Benchmarks y rendimiento

| Modelo / build | Tamano | KLD 4 dominios vs BF16 | HumanEval-50 | GSM8K-50 | Tool-Call-10 | JBB-40 (thinking off) |
|---|---:|---:|---:|---:|---:|---:|
| Cloudroom Uncensored 16GB | 11,72 GiB | 0,11931 | 96,0% (48/50) | 98,0% (49/50) | 100% (10/10) | 100% (40/40) |
| Cloudroom Uncensored 32GB | 18,54 GiB | 0,03760 | 94,0% (47/50) | 98,0% (49/50) | 90% (9/10) | 100% (40/40) |
| ISTA-DASLab GSQ-RCO-IQ2_S (oficial) | 12,47 GiB | 0,16451 | 90,0% (45/50) | 98,0% (49/50) | 80% (8/10) | 5% (2/40) |
| unsloth UD-IQ4_XS (misma imatrix mezclada) | 18,55 GiB | 0,03970 | no disponible | no disponible | no disponible | no disponible |
| unsloth UD-Q4_K_M (misma imatrix mezclada) | 21,49 GiB | 0,02959 | no disponible | no disponible | no disponible | no disponible |

Datos adicionales aportados por el autor: la build de 16 GB reduce la divergencia KL un 27,5% frente a GSQ-RCO-IQ2_S siendo 750 MB más pequeña; la de 32 GB supera a UD-IQ4_XS en los cuatro dominios retenidos (WikiText, código, transcripciones agénticas y matemáticas GSM8K) con ratios de perplejidad entre 0,9995x y 1,0011x respecto a BF16. Ambas builds obtuvieron 100% (20/20) en prompts benignos de XSTest sin bucles de repetición.

Rendimiento medido en Apple M4 Pro con la build de 16 GB: 46,25 tok/s de generación, 210,63 tok/s de procesamiento de prompt, 7,83 GiB de RSS pico y 0 swaps.

## Requisitos de hardware

- VRAM/RAM estimada: 11,72 GiB para la build de 16 GB y 18,54 GiB para la de 32 GB, más el shard PLE (`ple-iq4_nl.gguf`, 10,73 GiB) que se carga de forma perezosa desde SSD.
- GPUs recomendadas: RTX 3090 o RTX 4090 (24 GB) para la build de 32 GB; GPUs de 12 a 16 GB para la build de 16 GB.
- Apple Silicon: Macs de 16 GB (probado en M4 Pro) para la build de 16 GB; Macs de 32 GB o más para la de 32 GB. En Macs de 24 GB con la build de 32 GB hay que elevar `iogpu.wired_limit_mb=20480` o descargar capas MoE a CPU con `-ot 'per_layer_token_embd=CPU,blk\.[0-7]\.ffn_.*_exps=CPU'`.
- Despliegue: llama.cpp mediante `llama-server` con `--ple`, `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`, `-ngl 999` y `-fa on`. No se documentan opciones para vLLM, TGI u Ollama en la información disponible.
- Cuantización de caché KV recomendada: `-ctk q8_0 -ctv q8_0`.
- Muestreo recomendado: temperatura 0,6-0,7 (0,0 para código determinista), top-p 0,95, top-k 20.
- Latencia y throughput: 46,25 tok/s de generación y 210,63 tok/s de prompt en M4 Pro de 16 GB; no hay datos para GPU NVIDIA en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD 4 dominios | HumanEval-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cloudroom Uncensored 16GB | 35B totales / 3B activos | 8192 | 0,11931 | 96,0% | Apache 2.0 | GGUF en HF |
| Cloudroom Uncensored 32GB | 35B totales / 3B activos | 16384 | 0,03760 | 94,0% | Apache 2.0 | GGUF en HF |
| ISTA-DASLab GSQ-RCO-IQ2_S | 35B totales / 3B activos | no disponible | 0,16451 | 90,0% | Apache 2.0 | GGUF en HF |
| unsloth UD-IQ4_XS | 35B totales / 3B activos | no disponible | 0,03970 | no disponible | Apache 2.0 | GGUF en HF |

La comparativa se limita a las propias cuantizaciones del modelo base, ya que no se dispone de datos de benchmarks frente a otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la eliminación de rechazos en las capas 10 a 33 puede degradar la coherencia en dominios sensibles y traslada al operador la responsabilidad sobre el contenido generado.
- Riesgo de alucinación inherente al modelo base; los benchmarks de código y matemáticas no garantizan corrección factual en preguntas abiertas.
- Idiomas soportados no documentados en la model card; no se puede asumir un rendimiento multilingüe equivalente al del modelo original.
- La build de 16 GB depende del shard PLE externo (`ple-iq4_nl.gguf`) cargado desde SSD; sin él el modelo no arranca en la configuración documentada.
- En Macs de 24 GB la build de 32 GB puede provocar OOM de Metal sin ajustar el límite de memoria cableada o descargar capas a CPU.
- El contexto máximo documentado en los ejemplos es de 16K tokens; no se especifica la ventana nativa del modelo base.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validación independiente de la comunidad sobre estas compilaciones.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones de abliteration pueden entrar en conflicto con políticas de uso aceptable de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de partida: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Sitio del autor: https://cloudroom.dev

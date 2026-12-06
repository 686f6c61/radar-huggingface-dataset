# jakeatx/Qwen4-35B-A3B-ATX-8GB-2.9bpw-GGUF

## Resumen

Qwen4-35B-A3B-ATX-8GB-2.9bpw-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B (Qwen, arquitectura MoE con 35.896.231.808 parámetros totales y 3B activos) publicada por el usuario jakeatx. El objetivo concreto es hacer que un modelo MoE de ~36B quepa y funcione en tarjetas gráficas consumer de 8 GB de VRAM de la generación Ampere (RTX 3070, 3070 Ti, 3060 Ti de 8 GB), manteniendo una ventana de contexto de 212.992 tokens (~208K). Para ello emplea un esquema de cuantización mixta a 2,9 bits por peso y requiere un runtime bifurcado de llama.cpp llamado llamAmpere.

La relevancia de esta ficha es doble. Por un lado, demuestra hasta dónde llega la compresión agresiva de un MoE: los expertos enrutados (120 tensores) se almacenan a 2,5 bits y residen en RAM del sistema, mientras que atención, expertos compartidos y cabeza de salida se mantienen a 5 y 6,5 bits, y las normas y gates en BF16. Por otro, introduce dependencias no estándar (runtime llamAmpere, tabla de embeddings N-gram externa de hasta 21,76 GB) que condicionan por completo su despliegue.

El modelo es multimodal (pipeline image-text-to-text), con licencia Apache 2.0 y soporte de modo thinking. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado datos de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos enrutados y compartidos, cabeza MTP integrada y tabla de embeddings N-gram por capa |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | 212.992 tokens (~208K) en configuración de 8 GB; hasta 1M en tarjetas de 24 GB según la model card |
| Tipos de cuantizacion | Mixta a 2,9 bpw: `AmpInt+` 5-bit y `AI6.5NL` 6,5-bit (atención, expertos compartidos, cabeza de salida), `AmpInt+` 2,5-bit con ponderación Hessiana (120 tensores de expertos enrutados), `Q8_0` (embeddings de tokens e hyper-connections), `BF16` (normas y gates). KV cache en 4-bit SJ-KVaRN |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único fichero de 12.926.726.496 bytes); tabla N-gram externa en GGUF aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos: 35,9B parámetros totales de los que aproximadamente 3B se activan por token, lo que explica la denominación A3B. El modelo base incorpora una cabeza MTP (multi-token prediction) integrada en el fichero cuantizado y una tabla de embeddings N-gram por capa de unos 20B parámetros que Qwen4 separa del tronco principal; esta tabla se distribuye como companion GGUF externo y se comparte entre todos los niveles de cuantización de la familia ATX.

La cuantización de jakeatx aplica un esquema por tipo de tensor: los 120 tensores de expertos enrutados se comprimen a 2,5 bits con ponderación Hessiana, mientras que las partes sensibles (atención, expertos compartidos, output head) se mantienen a 5 y 6,5 bits y las normas y gates en BF16. El autor reporta una divergencia KL media de 0,059 frente a la referencia BF16 con un 92,1% de coincidencia en el top-1 token, medida sobre 48.600 tokens puntuados en 9 ejecuciones (16.200 de código, 16.200 de agentes y 16.200 de RAG). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de ~208K tokens en la configuración de 8 GB.
- Razonamiento en modo thinking (la model card recomienda temperature=1.0, top_p=0.95, top_k=20 para este modo).
- Procesamiento de imagen y vídeo mediante el proyector multimodal opcional `mmproj-Qwen4-35B-A3B-BF16.gguf` (pipeline image-text-to-text).
- Capacidad de código y tareas agénticas, evaluada por el autor mediante divergencia KL en conjuntos de coding y agentic.
- Recuperación aumentada (RAG) sobre contextos largos, con la KLD más baja de las tres categorías medidas (0,030).
- Servidor compatible con la API de OpenAI a través de `llama-server` (endpoint en `http://127.0.0.1:8080`).
- Soporte de decodificación con cabeza MTP integrada en el propio fichero GGUF.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de código en estación de trabajo con RTX 3070: el modelo cabe en 8 GB de VRAM con expertos en RAM del sistema, lo que permite mantener un asistente local de ~36B con contexto de 208K para indexar repositorios medianos sin enviar código a la nube.
- Análisis de documentos largos y RAG: la KLD medida en la categoría RAG (0,030) es la más baja de las tres evaluadas, lo que sugiere que la cuantización degrada menos este tipo de tareas; adecuado para resumir contratos, informes o expedientes de decenas de miles de tokens.
- Procesamiento de imágenes y vídeo en local: con el proyector mmproj descargado aparte, el modelo puede describir imágenes o extraer información de fotogramas sin depender de servicios externos, útil en entornos con requisitos de privacidad.
- Automatización agéntica de tareas multi-paso: el autor evalúa un conjunto agentic específico (KLD 0,066), y el contexto de 208K permite mantener el historial completo de una sesión de agente con muchas llamadas a herramientas.
- Prototipado e investigación en cuantización extrema: sirve como banco de pruebas para estudiar el impacto de 2,5 bits en expertos enrutados frente a esquemas como Unsloth `UD-IQ2_S`, con métricas de KLD y coincidencia top-1 publicadas.
- Despliegue en hardware de gama media con presupuesto de VRAM ajustado: en tarjetas headless (sin pantalla conectada) se liberan ~500 MB adicionales para la caché de expertos, lo que permite contextos algo mayores o más caché en caliente.
- Servicio local compatible con OpenAI: al exponer una API compatible, puede integrarse como backend en aplicaciones existentes que ya consumen la API de OpenAI, sin cambiar el código cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Modelo | Tamano tronco | Tabla N-gram | KLD media | Top-1 igual | KLD coding | KLD agentic | KLD RAG |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B ATX 8 GB 2.9 bpw (este repo) | 12,93 GB (12,04 GiB) | 8-bit (`qwen4_ple_q8_0`) | 0,059 | 92,1% | 0,080 | 0,066 | 0,030 |
| Qwen4-35B-A3B ATX 8 GB 2.9 bpw | 12,93 GB (12,04 GiB) | 4-bit (`qwen4_ple_iq4_nl`) | 0,059 | 91,9% | 0,080 | 0,067 | 0,030 |
| Unsloth `UD-IQ2_S` | 14,02 GB (13,06 GiB) | 4-bit (`IQ4_NL`) | 0,057 | 92,1% | 0,079 | 0,064 | 0,029 |

Las mediciones se realizaron sobre 9 ejecuciones y 48.600 tokens puntuados (16.200 de coding, 16.200 de agentic y 16.200 de RAG), usando la KV cache 4-bit SJ-KVaRN tanto en la versión cuantizada como en la referencia.

## Requisitos de hardware

- VRAM: la configuración objetivo es de 7.168 MiB en una tarjeta de 8 GB con pantalla conectada (~1 GB reservado para el escritorio), dejando ~3,1 GB para la caché de expertos en caliente junto a la KV cache de 208K a 4 bits.
- RAM del sistema: al menos el tamaño del fichero (12,93 GB) libres por encima del sistema operativo, ya que los expertos enrutados residen en RAM.
- Almacenamiento: NVMe SSD recomendado; la tabla N-gram se transmite bajo demanda desde disco por defecto, sin ocupar VRAM ni fijarse en RAM.
- GPU objetivo: RTX 3070, 3070 Ti y 3060 Ti de 8 GB (Ampere). En tarjetas de 24 GB se puede ejecutar con todos los expertos en GPU y contexto de hasta 1M.
- Runtime obligatorio: llamAmpere v0.8.1 o superior (Linux y Windows). Los ficheros no cargan en llama.cpp estándar.
- Opciones de despliegue: `llama-server` de llamAmpere con `--cpu-moe --moe-cache auto -fa on -ctk sjkvarn4 -ctv sjkvarn4`; API compatible con OpenAI. No se indica compatibilidad con vLLM, Ollama o TGI.
- Ajuste automático: `--fit on` (por defecto) reduce el contexto si otros programas ocupan VRAM; también se puede fijar manualmente, por ejemplo `-c 131072`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | KLD media / Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B ATX 8 GB 2.9 bpw (este repo) | 35,9B totales / ~3B activos | 212.992 (~208K) en 8 GB; hasta 1M en 24 GB | 12,93 GB + tabla N-gram (11,52-21,76 GB) | 0,059 / 92,1% | Apache 2.0 | Requiere llamAmpere v0.8.1+ |
| Unsloth `UD-IQ2_S` (Qwen4-35B-A3B) | 35,9B totales / ~3B activos | no disponible | 14,02 GB | 0,057 / 92,1% | Apache 2.0 (modelo base) | llama.cpp estándar |
| Qwen4-35B-A3B en BF16 (referencia) | 35,9B totales / ~3B activos | no disponible | no disponible | referencia (KLD 0) | Apache 2.0 | Requiere hardware de gama alta |

La comparativa se limita a las alternativas citadas en la model card; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime no estándar: los ficheros no cargan en llama.cpp oficial; es obligatorio usar llamAmpere v0.8.1 o superior, lo que limita la portabilidad y el soporte de la comunidad.
- Requiere descargar una tabla N-gram externa obligatoria de entre 11,52 GB (4-bit) y 21,76 GB (8-bit); sin ella el modelo no funciona correctamente.
- La cuantización a 2,5 bits de los expertos enrutados introduce degradación medible: KLD media de 0,059 y un 8% de tokens en los que el top-1 difiere de la referencia BF16.
- El rendimiento depende de la RAM del sistema y de la velocidad del NVMe, ya que los expertos y la tabla N-gram se transmiten desde disco o RAM; en equipos con poca RAM o SSD SATA la latencia puede degradarse notablemente.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validación independiente de las métricas publicadas por el autor.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación multilingüe del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B por si añade restricciones adicionales.
- El soporte multimodal exige descargar y configurar aparte el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- El contexto de 208K solo es alcanzable en condiciones de VRAM muy controladas; con programas de escritorio abiertos, `--fit on` puede reducirlo automáticamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-8GB-2.9bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de companions (tabla N-gram y proyector multimodal): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

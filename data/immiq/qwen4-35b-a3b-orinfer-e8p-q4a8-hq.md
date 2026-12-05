# immiq/Qwen4-35B-A3B-Orinfer-E8P-Q4A8-HQ

## Resumen

Qwen4-35B-A3B-Orinfer-E8P-Q4A8-HQ es una cuantización calibrada de alta calidad del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario immiq bajo licencia Apache 2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de imagen-a-texto, desarrollado por el equipo Qwen. Esta versión concreta emplea el esquema propietario E8P Q4A8 HQ (`e8p-q4-hq-v1`) de Orinfer, diseñado específicamente para ejecución INT4/INT8 sobre Tensor Cores en Jetson AGX Orin de 64 GB y GPUs CUDA SM80/SM87 o superiores.

El objetivo de esta ficha es ofrecer una alternativa comprimida que mantenga una paridad funcional casi total con el modelo original en BF16: incluye el codificador visual completo en BF16, la capa MTP (multi-token prediction) cuantizada, las conexiones hiper (Hyper-Connections) en BF16 y las 160 millones de filas de embeddings PLE (N-gram) en E8P-Q4. El peso comprimido total asciende a 29,15 GiB repartidos en 21 shards semánticos, lo que deja más de 34 GiB libres en un dispositivo Orin de 64 GB para caché KV y servicio de contexto largo.

La relevancia actual radica en que permite desplegar un MoE multimodal de gran tamaño en hardware de borde (edge) con un coste de precisión medido y documentado: en la evaluación end-to-end de 40 capas frente a BF16, la coincidencia Top-1 ponderada es del 90,68 % y la KL-Top32 de 0,05637 sobre 1974 posiciones retenidas. No obstante, conviene señalar que el número real de parámetros reportado en safetensors (18.046.218.387) no coincide con la nomenclatura "35B-A3B" del nombre, lo que sugiere que el identificador hace referencia al modelo base y no al recuento efectivo de esta versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE) con MTP y PLE |
| Parametros totales | 18.046.218.387 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible (la evaluación incluye pruebas de contexto largo QSA a 2560 tokens) |
| Tipos de cuantizacion | E8P Q4A8 HQ para expertos enrutados y PLE; W8A8 Hessian-GPTQ para proyecciones densas y lm_head; W8 para embed_tokens; BF16 para visión, HC, normas y routers |
| Idiomas soportados | no disponible (la calibración cubre inglés, chino, matemáticas y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (21 shards semánticos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados por capa y un codificador visual de 27 bloques con merger. Incorpora mecanismos GDN (gated delta network), QSA (atención de contexto largo), expertos compartidos, conexiones hiper (Hyper-Connections), proyecciones PLE y una capa MTP nativa para predicción multi-token. Esta versión cuantizada conserva la topología exacta del original y solo modifica la precisión numérica de los pesos.

El proceso de cuantización `e8p-q4-hq-v1` se basa en una calibración secuencial multidominio de 65.536 tokens (128 secuencias de 512), estrictamente equilibrada entre prosa en inglés (WikiText-2), Wikipedia en chino, razonamiento matemático con etiquetas think (GSM8K) y trayectorias de agente con código y XML de tool call. Para los expertos enrutados se aplica una rotación Hadamard con búsqueda determinista de 64 intentos sobre vectores de signo por bloque de 128, optimizando el error de cuantización INT8 de activaciones en línea. Los expertos usan LDLQ Mahalanobis por bloques de 8 con Hessians ponderados por enrutamiento y encogidos hacia Hessians compartidos por capa, seguido de una pasada de búsqueda de haz (beam search) Top-8 y un pulido de escalas FP16 de 3 ULP en forma cerrada. Según el autor, esto reduce el NMSE de salida del MoE entre un 12,6 % y un 56,0 % frente a la cuantización solo de pesos con Beam-8 en las capas L1, L11, L24 y L35. Las proyecciones densas y `lm_head` emplean Hessian-GPTQ W8A8 en orden de activación, y las 160 millones de filas PLE usan búsqueda de signos Walsh-128 con ALS de 3 arranques (NMSE = 0,007686).

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) y genera respuestas textuales.
- Razonamiento matemático: calibrado específicamente con datos GSM8K y modo de pensamiento (etiquetas think).
- Generación de código y trayectorias de agente: calibrado con código y XML de tool call.
- Soporte de tool calling / function calling: el corpus de calibración incluye XML de tool call, lo que sugiere compatibilidad con llamadas a herramientas.
- Predicción multi-token (MTP): incluye la capa MTP nativa cuantizada, útil para decodificación especulativa.
- Contexto largo: incorpora QSA (atención de contexto largo) y fue evaluado con secuencias de 2560 tokens superiores al presupuesto de 2048.
- Capacidades multilingües: calibrado en inglés y chino; no hay lista oficial de idiomas soportados.
- Modo de pensamiento: la model card menciona datos con etiquetas think para razonamiento matemático.

## Casos de uso

- Despliegue en dispositivos Jetson AGX Orin 64 GB: el modelo está diseñado para ejecución residente única con INT4/INT8 Tensor Cores, dejando más de 34 GiB para caché KV, lo que permite servir un MoE multimodal en hardware de borde sin GPU de centro de datos.
- Asistente multimodal en el borde: al conservar el codificador visual en BF16 y el pipeline image-text-to-text, puede procesar imágenes y texto en entornos con conectividad limitada, como inspección visual en campo o asistencia técnica remota.
- Razonamiento matemático asistido: el calibrado específico con GSM8K y el modo de pensamiento lo hacen adecuado para tutores automáticos o verificación de cálculos en flujos educativos.
- Agentes con tool calling: la calibración con trayectorias XML de tool call permite integrarlo en pipelines de agentes que invocan APIs, ejecutan comandos o consultan bases de datos en entornos de producción con recursos limitados.
- Generación de código en pipelines CI/CD: puede integrarse en revisión automática de parches o generación de pruebas, aprovechando su calibración en código y su bajo coste de memoria en formato cuantizado.
- Servicio de contexto largo en local: la atención QSA y la evaluación a 2560 tokens permiten resumir documentos extensos o mantener conversaciones multi-turno en un único dispositivo Orin.
- Decodificación especulativa con MTP: la capa MTP cuantizada (KL-Top32 = 0,00935 frente a BF16) permite acelerar la generación en producción mediante predicción multi-token.

## Benchmarks y rendimiento

Evaluación end-to-end de 40 capas frente a BF16 oficial (semilla 20261002), con cuantización A8 en línea exacta:

| Suite retenida | Posiciones | NLL BF16 | NLL Q4A8-HQ | ΔNLL | KL-Top32 | Top-1 | In-Top3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Inglés (WikiText-2 test) | 672 | 2,0966 | 2,1057 | +0,00912 | 0,06068 | 89,29 % | 98,36 % |
| Chino (Wikipedia-ZH) | 672 | 2,1880 | 2,1696 | -0,01849 | 0,04808 | 88,99 % | 98,81 % |
| Matemáticas con etiquetas think (GSM8K) | 375 | 1,3295 | 1,2654 | -0,06406 | 0,07059 | 94,40 % | 99,20 % |
| Código y agente XML tool call | 191 | 1,1476 | 1,1063 | -0,04126 | 0,04466 | 94,76 % | 99,48 % |
| Contexto largo QSA (2560 tok) | 64 | 2,0946 | 2,0640 | -0,03062 | 0,04992 | 89,06 % | 100,00 % |
| Todas las posiciones (ponderado) | 1974 | 1,8901 | 1,8697 | -0,02034 | 0,05637 | 90,68 % | 98,83 % |

Resultados adicionales reportados por el autor:

| Componente | Métrica | Valor |
|---|---|---|
| PLE E8P-Q4 HQ (40L end-to-end) | KL-Top32 / Top-1 | 0,02567 / 93,82 % |
| PLE E8P-Q2 HQ (comparación) | KL-Top32 / Top-1 | 0,06210 / 92,40 % |
| MTP capa 0 (1953 posiciones) | KL-Top32 / Top-1 / In-Top3 | 0,00935 / 94,62 % / 99,74 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K accuracy) en la información disponible; los datos anteriores son métricas de fidelidad de cuantización, no de capacidad absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: 29,15 GiB de pesos comprimidos totales, de los cuales aproximadamente 19,3 GiB residen en GPU y 9,83 GiB (PLE E8P-Q4) más 0,47 GiB (embed_tokens W8) en CPU.
- GPU recomendadas: Jetson AGX Orin 64 GB (objetivo principal); GPUs CUDA con SM80/SM87 o superiores (A100, H100, RTX 3090/4090, entre otras).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) si se mantiene el reparto GPU/CPU previsto; en Orin 64 GB deja más de 34 GiB libres para caché KV.
- Opciones de despliegue: Orinfer (runtime específico del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Orinfer-E8P-Q4A8-HQ | 18,05B (safetensors) | no disponible | E8P Q4A8 HQ + W8A8 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (según nombre) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| PLE E8P-Q2 HQ (variante del mismo autor) | 18,05B | no disponible | E8P-Q2 HQ | Apache 2.0 | Referenciada en la model card |

No se dispone de datos de benchmarks estándar para comparar capacidades absolutas con alternativas de la misma categoría; la comparación disponible se limita a métricas de fidelidad de cuantización frente al BF16 original.

## Limitaciones y advertencias

- El recuento real de parámetros en safetensors (18,05B) difiere del indicado en el nombre (35B-A3B); conviene verificar la correspondencia exacta con el modelo base antes de asumir capacidades.
- Los benchmarks publicados miden fidelidad de cuantización (NLL, KL, Top-1), no rendimiento absoluto en tareas como MMLU o HumanEval; no hay datos de capacidad estándar.
- Riesgo de alucinación inherente al modelo base; la cuantización no lo elimina y puede amplificarlo ligeramente en dominios fuera de la calibración (inglés, chino, matemáticas y código).
- Idiomas soportados no documentados oficialmente; la calibración cubre principalmente inglés y chino, por lo que el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen/Qwen4-35B-A3B y del runtime Orinfer.
- Dependencia del runtime Orinfer: el formato E8P Q4A8 HQ está diseñado para ese motor; no se garantiza compatibilidad con vLLM, llama.cpp u otros.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente de los resultados reportados.
- La evaluación se realizó con semilla fija y conjuntos retenidos limitados (1974 posiciones en total), lo que reduce la significación estadística de las diferencias observadas.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/Qwen4-35B-A3B-Orinfer-E8P-Q4A8-HQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/immiq/Qwen4-35B-A3B-Orinfer-E8P-Q4A8-HQ/blob/main/README_zh.md
- JSON de evaluación 40 capas: https://huggingface.co/immiq/Qwen4-35B-A3B-Orinfer-E8P-Q4A8-HQ/blob/main/docs/eval_40l_e8p_q4a8_hq.json

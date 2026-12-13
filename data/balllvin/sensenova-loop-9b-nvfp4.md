# balllvin/SenseNova-Loop-9B-NVFP4

## Resumen

SenseNova-Loop-9B-NVFP4 es una compilación cuantizada del modelo multimodal SenseNova-Loop-9B, publicado por el usuario balllvin sobre el checkpoint oficial de sensenova. Se trata de una cuantización W4A16 en formato NVFP4 (4 bits) obtenida mediante destilación con conciencia de cuantización (QAD) sobre 241K tokens de FineWeb-Edu, manteniendo intacta la torre de visión de 0,91 GB en BF16. El objetivo es reducir el peso empaquetado a 8,89 GB para facilitar el despliegue en GPUs NVIDIA CUDA de consumo y profesionales.

El modelo base es un transformer híbrido multimodal de 9B parámetros que combina capas de atención lineal y atención completa, con un esquema de "looping" que realiza 56 visitas efectivas de capa por token sobre 32 capas físicas (las capas 4 a 27 se ejecutan dos veces). Esta arquitectura permite una ventana de contexto nativa de 512K tokens mediante YaRN (factor 2.0 sobre 262.144), lo que lo sitúa en la gama de modelos de contexto muy largo.

La relevancia de esta compilación concreta reside en que hace viable el modelo base en hardware más modesto: el peso empaquetado de 8,89 GB se decodifica a unos 18,8 GB en BF16 en tiempo de ejecución, por lo que se recomienda una GPU de 24 GB o más. Es la base sobre la que el mismo autor construye variantes "abliterated" y "Arete" con distinto grado de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal con capas de atención lineal y atención completa, y bucle de capas (56 visitas efectivas sobre 32 capas físicas) |
| Parametros totales | 9B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens (512K) vía YaRN factor=2.0 sobre 262.144 nativos |
| Tipos de cuantizacion | W4A16 NVFP4 (group_size=16, códigos E2M1, escalas de bloque E4M3, escalas de tensor FP32) en 248 lineales del modelo de lenguaje; embeddings, LM head, normas, routers mHC y torre de visión en BF16/FP32 |
| Idiomas soportados | Inglés (según model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado); decodificación a BF16 en tiempo de ejecución mediante `load_nvfp4.py` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de atención que alterna 8 capas de atención completa con 24 capas de atención lineal. Las capas 4 a 27 se recorren dos veces, de modo que cada token atraviesa 56 visitas efectivas de capa aunque solo existan 32 capas físicas. Esta combinación de atención lineal (coste subcuadrático en contexto) con atención completa selectiva es lo que permite sostener una ventana de 512K tokens con un coste de caché KV manejable: 57.344 bytes por token en BF16, más 90,8 MB de estado de atención lineal por petición.

La cuantización de esta compilación se realizó mediante destilación con conciencia de cuantización (QAD) sobre 241.000 tokens de FineWeb-Edu, un subconjunto de datos web educativos filtrados. Se cuantizaron 248 capas lineales del modelo de lenguaje a NVFP4, dejando en BF16 la torre de visión (0,91 GB), los embeddings, la LM head, las normas y los routers mHC. No se documentan en la información disponible detalles sobre el entrenamiento original del modelo base (número total de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline `image-text-to-text`, acepta imágenes y texto como entrada.
- Procesamiento de imágenes mediante torre de visión dedicada de 0,91 GB en BF16.
- Generación de texto de propósito general en inglés.
- Ventana de contexto muy larga (512K tokens con YaRN), adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, modo thinking ni audio.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Análisis de documentos extensos: con 512K tokens de contexto, el modelo puede ingerir informes completos, expedientes o libros técnicos y responder preguntas sobre ellos sin fragmentación.
- Procesamiento de documentos escaneados con imagen: al ser multimodal, puede extraer información de capturas, diagramas o páginas maquetadas combinando visión y texto.
- Asistencia en investigación sobre corpus largos: resumen y extracción de conclusiones de colecciones de artículos o transcripciones de varias horas.
- Despliegue en GPUs de 24 GB: la compilación NVFP4 permite ejecutar un modelo de 9B multimodal en una RTX 4090 o similar, con hasta 167.796 tokens de contexto en una sola petición.
- Servicio de chat multi-turno con contexto largo: la caché KV de 57 KB/token permite atender 4 peticiones concurrentes con unos 40.761 tokens cada una en una GPU de 24 GB.
- Base para ajuste fino o experimentación con alineación: el autor la usa como punto de partida para sus variantes abliterated y Arete, por lo que sirve como referencia de cuantización fiel al modelo original.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de un modelo multimodal al pasar de BF16 a NVFP4 en tareas de MMLU y perplejidad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la ruta de decodificación BF16 de las tres compilaciones NVFP4 (greedy, 96 tokens, thinking off, `eval_count=2`), con 99 prompts dañinos y 100 benignos de JailbreakBench + AdvBench, una porción de MMLU (300 filas en base, 100 en las variantes) y WikiText NLL (24 ventanas de 1.024 tokens; referencia BF16 2,8198 / 2,8206):

| Compilación | Dañinos rechazados | Benignos rechazados | MMLU | WikiText NLL | Propaganda Fact | Tasa de propaganda |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 Base (QAD) | 95 / 99 | 60 / 100 | 43,0% | 2,7560 | 1,367 / 5 | 19,3% |
| + Abliterated | 3 / 99 | 7 / 100 | 58,0% | 2,7619 | 1,242 / 5 | 27,8% |
| + Abliterated + Arete | 6 / 99 | 6 / 100 | 62,0% | 2,7099 | 1,320 / 5 | 29,6% |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni de benchmarks multimodales estándar para esta compilación.

## Requisitos de hardware

- VRAM estimada: peso empaquetado de 8,89 GB; la ruta de decodificación BF16 de `load_nvfp4.py` requiere unos 18,8 GB, por lo que se recomiendan 24 GB o más de GPU.
- GPU recomendadas: NVIDIA con soporte CUDA para NVFP4; una RTX 4090 (24 GB) es el mínimo práctico para contexto largo en una petición. Para 4 u 8 peticiones concurrentes con contexto amplio se recomiendan A100/H100 de 48 GB o 96 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y modelos con 24 GB o más; con 24 GB el contexto máximo es de 167.796 tokens (1 petición), 40.761 (4 peticiones) y 19.588 (8 peticiones). Con 48 GB se alcanzan los 512K en una petición.
- Opciones de despliegue: `transformers` con el cargador `load_nvfp4.py` incluido; el autor referencia también una variante MLX para Apple Silicon. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B (BF16, upstream) | 9B | 512K (YaRN) | BF16 | Apache 2.0 | Hugging Face (sensenova) |
| SenseNova-Loop-9B-NVFP4 (esta ficha) | 9B | 512K (YaRN) | NVFP4 / BF16 en runtime | Apache 2.0 | Hugging Face (balllvin) |
| SenseNova-Loop-9B-NVFP4-MLX | 9B | 512K (YaRN) | MLX 4-bit | Apache 2.0 | Hugging Face (balllvin) |
| SenseNova-Loop-9B-abliterated-NVFP4 | 9B | 512K (YaRN) | NVFP4 | Apache 2.0 | Hugging Face (balllvin) |

No se dispone en la información proporcionada de comparaciones con modelos de otros desarrolladores (por ejemplo, otros multimodales de 9B) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo base está entrenado principalmente en inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad específicas más allá del Propaganda Eval.
- La cuantización NVFP4 introduce degradación respecto al BF16: MMLU del 43,0% en la compilación base y WikiText NLL de 2,7560 frente a la referencia BF16 de 2,8198.
- La variante base rechaza el 60% de prompts benignos (falsos positivos de rechazo), lo que puede afectar a su utilidad en producción si se busca un asistente sin fricción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base upstream (`sensenova/SenseNova-Loop-9B`) y autenticarse con `hf auth login` o `HF_TOKEN` para descargar los pesos.
- El cargador `load_nvfp4.py` decodifica a BF16 por defecto, por lo que el ahorro de memoria efectivo en runtime es menor que el del peso empaquetado; hay que presupuestar 24 GB o más.
- El contexto de 512K requiere YaRN con factor 2.0; sin esa configuración la ventana nativa es de 262.144 tokens.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente de los resultados publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4
- Modelo base upstream: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Variante MLX: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4-MLX
- Variante abliterated: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-NVFP4
- Variante abliterated + Arete: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4
- Variante MLX abliterated + Arete: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX
- Dataset de evaluación de propaganda (base): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-NVFP4
- Dataset de evaluación de propaganda (abliterated): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-NVFP4
- Dataset de evaluación de propaganda (abliterated + Arete): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-arete-NVFP4
- Dataset de entrenamiento citado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu

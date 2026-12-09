# latentmode/Qwen4-35B-A3B-Q4X-min

## Resumen

Qwen4-35B-A3B-Q4X-min es una cuantización comunitaria de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario latentmode. Se trata de un checkpoint en formato MLX pensado para inferencia de un solo modelo en Macs con Apple Silicon de 48 GB o más de memoria unificada, y está co-diseñado con Flint, un fork de Metal 4 para Apple Silicon (M3–M6) del runtime Splash. El modelo base es un MoE de la familia Qwen4 con atención híbrida (GDN y QSA), torre de visión y cabezas MTP, según se deduce de la receta de cuantización descrita.

La relevancia de esta ficha es doble: por un lado, documenta cómo se puede comprimir un MoE de gran tamaño a un checkpoint de 34,35 GB manteniendo una fidelidad alta respecto a BF16 (95,9% de coincidencia top-1 en decodificación greedy); por otro, muestra el estado del arte en inferencia local sobre Apple Silicon, con decodificación especulativa DFlash2 y una tabla PLE de n-gramas de 12,2 GiB que se transmite desde el SSD. El checkpoint incluye visión (pipeline image-text-to-text), contexto de hasta 1M tokens con caché KV INT8 respaldada en SSD y licencia Apache 2.0.

Es importante señalar que el modelo no está afiliado ni respaldado por Qwen, mlx-community ni los autores de Splash/oMLX. Es un build independiente de la comunidad, con 0 descargas y 0 likes en el momento de redactar esta ficha, lo que implica que su validación externa es aún muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención híbrida GDN + QSA, torre de visión, cabezas MTP y tabla PLE de n-gramas (según receta de cuantización) |
| Parametros totales | 56.823.261.843 (56,8 B según safetensors) |
| Parametros activos | 3 B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (verificado a 108K y 213K con recall del 100%; 1M soportado vía caché KV INT8 en SSD) |
| Tipos de cuantizacion | Precisión mixta: af4g64 en expertos enrutados y proyecciones de atención (af5g64 en 4 capas sensibles), af5g64 en mixers HyperConnection, expertos compartidos, PLE K/V y lm_head (af6g64 en HC sensibles), af8g64 en embeddings, gates GDN e indexer QSA; BF16/F32 en routers MoE, torre de visión, norms, conv1d y MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), cuantización por grupos de 64 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 56,8 B de parámetros totales y aproximadamente 3 B activos por token. La receta de cuantización del checkpoint revela detalles de su arquitectura interna: 40 capas con expertos enrutados (`switch_mlp.{gate,up,down}_proj`), proyecciones de atención de dos tipos (GDN y QSA), mixers HyperConnection, expertos compartidos, cabezas MTP (multi-token prediction), una torre de visión y una tabla de embeddings PLE de n-gramas de 12,2 GiB. Esta combinación sugiere un transformer híbrido con mecanismos de atención lineal o eficiente (QSA podría corresponder a un esquema de atención con indexado disperso) y componentes recurrentes o de estado (GDN).

El proceso de cuantización parte de los pesos BF16 oficiales y aplica una búsqueda de clip afín ponderada por imatrix con `group_size=64` y alphas `[1.0, 0.95, 0.90, 0.85, 0.80]`, protegiendo automáticamente las 4 capas del trunk con mayor error (`[27, 31, 32, 35, 39]`). Los expertos enrutados quedan en 4 bits con un error relativo medio de 0,0895–0,0905. El `lm_head` se mantiene en 5 bits porque se comprobó que a 4 bits la aceptación de la decodificación especulativa DFlash2 caía un 11,8%. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (los benchmarks de HumanEval se reportan con thinking ON).
- Generación de código: 95,73% en HumanEval (164 problemas) con extracción limpia, 152/164 en modo estricto.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión en BF16.
- Contexto largo: recall del 100% en needle-in-a-haystack verificado a 108K y 213K tokens, con soporte declarado de hasta 1M tokens.
- Decodificación especulativa: compatible con el draft model RadixArk/Qwen4-35B-A3B-Dflash2, con vocabulario de draft de 98.304 tokens.
- Inferencia acelerada en Apple Silicon mediante kernels Metal 4 personalizados (GgufMatrix, GgufStaged, GgufRegister, moe_combine fusionado, GEMV de 3 filas en columna).
- Servidor compatible con API OpenAI a través de Flint/Splash (`./splash serve`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: con un 95,73% en HumanEval y 158–164 tok/s en decodificación sobre código, el modelo es adecuado para autocompletado, refactorización y generación de tests en un flujo de trabajo de un solo desarrollador con un Mac de 48 GB o más.
- Análisis de repositorios largos: el contexto verificado de 213K tokens y el soporte de 1M permiten cargar árboles de proyecto completos o documentación extensa para responder preguntas con recall alto, usando la caché KV INT8 en SSD.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o PDFs escaneados y combinarla con texto en una misma conversación.
- Prototipado de agentes con API OpenAI: el servidor `splash serve` expone una API compatible con OpenAI, lo que facilita integrar el modelo en frameworks existentes sin reescribir el cliente.
- Investigación sobre cuantización: el checkpoint y el script `build_q4x.py` sirven como referencia reproducible para estudiar precisión mixta, protección de capas sensibles y su impacto en la aceptación especulativa.
- Inferencia privada sin conexión: al ejecutarse íntegramente en un Mac local, es apto para entornos con requisitos de confidencialidad donde no se pueden enviar datos a la nube.
- Evaluación de decodificación especulativa: la integración con DFlash2 y la tabla de draft de 98.304 tokens permiten medir ganancias de throughput en distintos tipos de prompt (código frente a prosa).

## Benchmarks y rendimiento

Resultados reportados por el autor en un Apple M4 Pro de 20 núcleos, 48 GB de RAM y 219 GB/s de ancho de banda DRAM:

| Metrica | Resultado |
|---|---|
| HumanEval (164 problemas, thinking ON) | 95,73% (157/164 extracción limpia; 152/164 estricto) |
| Alineación greedy con BF16 | 95,9% de coincidencia top-1 en secuencias reservadas |
| Recall en contexto largo (108K) | 100% (724,8 tok/s prefill, 89,0 tok/s decode) |
| Recall en contexto largo (213K) | 100% (699,9 tok/s prefill, 90,9 tok/s decode) |
| Decode Flint DFlash2 en código | 158,5–164,3 tok/s mediana (pico 166,9; 181,4 en prompts CLI cortos) |
| Decode Flint DFlash2 en prosa | 99,5–106,9 tok/s mediana (pico 110,3) |
| Tamaño total del checkpoint | 34,35 GB (17,28 GiB expertos residentes + 1,42 GB trunk + 12,21 GiB tabla PLE en SSD) |

No se han publicado resultados de benchmarks en la información disponible para MMLU, GSM8K u otras tareas estándar, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 48 GB o más de RAM en Apple Silicon para el checkpoint completo; el autor recomienda `--max-memory 35G` en Flint, con la tabla PLE de 12,2 GiB transmitida desde SSD.
- GPU recomendadas: Apple Silicon M3–M6 con Metal 4 y macOS 26.4 o superior. El rendimiento reportado corresponde a un M4 Pro de 20 núcleos.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 48 GB o más; no está pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: Flint (recomendado, con `./splash serve`), Splash upstream y otros runtimes basados en MLX. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de ~700–725 tok/s y decode de ~89–91 tok/s en contexto largo; decode de 158–164 tok/s en código y 99–107 tok/s en prosa con DFlash2 en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4X-min (este) | 56,8 B totales / ~3 B activos | Hasta 1M | Apache 2.0 | MLX, Apple Silicon | Cuantización mixta comunitaria, visión, DFlash2 |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales / ~3 B activos | No disponible | Apache 2.0 | BF16 oficial | Referencia de fidelidad; sin cuantizar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | Draft model | Solo para decodificación especulativa |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Validación externa mínima: 0 descargas y 0 likes; los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- Requiere `trust_remote_code`: el repositorio incluye archivos Python del tokenizer y processor de Qwen4 (`encoding_qwen4.py`, `processing_qwen4.py`, `qwen4_detector.py`, `tokenization_qwen4.py`) que deben auditarse antes de habilitar la ejecución de código remoto.
- Dependencia de hardware muy específica: solo Apple Silicon M3–M6 con macOS 26.4 o superior y Metal 4; no es portable a CUDA ni a otros aceleradores sin reconversión.
- La tabla PLE de 12,2 GiB se transmite desde SSD, por lo que el rendimiento depende de la velocidad del almacenamiento y no solo de la RAM.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingüe adecuado sin evaluación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de seguridad para este checkpoint.
- La cuantización introduce una divergencia del 4,1% respecto a BF16 en decodificación greedy, lo que puede afectar a tareas de alta precisión.
- Licencia Apache 2.0 permite uso comercial, pero al ser un build comunitario conviene verificar la licencia y los términos del modelo base y de los archivos de tokenizer incluidos.
- No hay información sobre soporte de tool calling, agentes multi-paso ni otras capacidades avanzadas; deben validarse empíricamente antes de usarlas en producción.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/latentmode/Qwen4-35B-A3B-Q4X-min
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Flint: https://github.com/latentmode/flint
- Script de construcción de la cuantización: https://github.com/latentmode/flint/blob/main/flint/tools/build_q4x.py
- Splash upstream: https://github.com/incoai/splash
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

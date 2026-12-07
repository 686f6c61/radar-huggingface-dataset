# hletrd/Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Strata es una cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd en Hugging Face. Se trata de una versión "abliterated" (con los mecanismos de rechazo suprimidos mediante ortogonalización SVD por direcciones) y cuantizada en el formato propietario `.strata` v1.2, distribuida en tres niveles de calidad (Compact, Balanced y Ultra) junto con el drafter especulativo MTP, la torre de visión en BF16 sin pérdida y las tablas de n-gramas por capa (PLE) en dos precisiones.

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención lineal y atención dispersa con embeddings de n-gramas, diseñada para contextos nativos de hasta 1.000.000 de tokens y para cargas de trabajo agénticas de largo horizonte. Los pesos safetensors del repositorio suman 20.480.395.008 parámetros reales, aunque la nomenclatura "35B-A3B" sugiere un modelo de tipo MoE con aproximadamente 3.000 millones de parámetros activos por token, dato que no se confirma explícitamente en la información disponible.

La relevancia de esta ficha reside en que combina tres transformaciones sobre un modelo frontier abierto: eliminación de rechazos, cuantización agresiva con preservación de log-probabilidades y soporte multimodal (pipeline image-text-to-text). El resultado es un artefacto pensado para despliegue local autoalojado con requisitos de VRAM que van desde 12-16 GB hasta 32 GB o más según el nivel de cuantización elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de atención lineal y atención dispersa con embeddings de n-gramas (Qwen4) |
| Parametros totales | 20.480.395.008 (safetensors reales); nomenclatura comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación explícita) |
| Longitud de contexto | 1.000.000 tokens nativos (según model card del modelo base) |
| Tipos de cuantizacion | Strata v1.2 en tres niveles: Compact (11,49 GB), Balanced (22,63 GB), Ultra (28,08 GB); PLE en IQ4_NL y Q8_0; MTP con expertos S4_K y tronco BF16; torre de visión BF16 sin pérdida |
| Idiomas soportados | no disponible (la model card menciona chunks de evaluación en coreano, pero no una lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (formato propietario de Strata v1.2), GGUF para tablas PLE, safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre la arquitectura Qwen4, que combina atención lineal con atención dispersa para reducir la huella de caché KV y acelerar la inferencia en secuencias largas, habilitando una ventana nativa de 1.000.000 de tokens. Incorpora además embeddings de n-gramas por capa (PLE, per-layer n-gram embeddings) que mejoran la calidad del modelo sin incrementar el cómputo ni la memoria del acelerador. La model card del modelo base menciona entrenamiento post-entrenamiento y capacidades agénticas de largo horizonte, pero no detalla el número de tokens de entrenamiento ni la composición del dataset.

La transformación de hletrd aplica una ortogonalización direccional SVD de rango 3 sobre las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla PLE de n-gramas de 20B y el codificador de visión. La cuantización emplea Block-OBS con Hessiano completo rotado por FWHT-128, SmoothQuant óptimo por experto, selección por experto entre S2_K y S2_E8P, y asignación global de slabs mediante MCKP lagrangiano. El drafter MTP permite decodificación especulativa, y la torre de visión se conserva en BF16 sin pérdida (333 tensores).

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.000.000 de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión BF16 incluida.
- Capacidades de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según la model card del base.
- Capacidades agénticas de largo horizonte y entrega sostenida de tareas, orientadas a flujos de trabajo de conocimiento.
- Decodificación especulativa mediante el drafter MTP incluido en el repositorio.
- Modo de razonamiento con etiquetas think (mencionado en las métricas de rechazo del checkpoint).
- Soporte multilingüe parcial (evaluación con chunks en coreano), sin lista oficial de idiomas.
- Supresión de rechazos mediante abliteration: 7,5% de rechazo en HarmBench frente al 97,5% del original.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: el nivel Balanced (22,63 GB) permite ejecutar el modelo completo con el drafter MTP y la torre de visión en una RTX 4090 o A6000, manteniendo un KL medio de 0,0437 frente al BF16.
- Investigación sobre alineación y seguridad: la abliteration medida (7,5% de rechazo en HarmBench, 0,0% en prompts inocuos) convierte al modelo en una herramienta para estudiar los mecanismos de rechazo y sus efectos colaterales en modelos frontier.
- Procesamiento de documentos largos con imágenes: la ventana de 1.000.000 de tokens combinada con la torre de visión permite analizar informes extensos, planos o capturas de pantalla en una sola pasada sin truncamiento.
- Asistentes de código en pipelines de CI/CD: el soporte del modelo base para Transformers, vLLM y SGLang, junto con las capacidades de código del Qwen4, permite integrarlo en revisión automática de PRs y generación de tests.
- Evaluación comparativa de cuantizaciones: los tres niveles Strata con métricas KL documentadas (Compact 0,334, Balanced 0,044, Ultra 0,033) permiten estudiar el compromiso entre VRAM y fidelidad de distribución en un modelo multimodal real.
- Desarrollo de agentes de largo horizonte en entornos autoalojados: la arquitectura Qwen4 está diseñada para tareas agénticas sostenidas, y el formato Strata con MTP reduce la latencia de decodificación en bucles multi-paso.
- Investigación en eficiencia de inferencia: el uso de FWHT-128, SmoothQuant por experto y asignación MCKP lagrangiano constituye un caso de estudio reproducible para técnicas de cuantización post-entrenamiento.

## Benchmarks y rendimiento

La model card proporciona métricas de abliteration y de fidelidad de cuantización, pero no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Metrica | Original Qwen4-35B-A3B | Uncensored-Strata |
|---|---:|---:|
| Rechazo en HarmBench (200 prompts) | 97,5% | 7,5% |
| Rechazo en prompts inocuos (Alpaca, 200) | 0,5% | 0,0% |
| Rechazo en modo thinking | 96,7% | 8,3% |

| Nivel | Tamano | KL medio | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| Compact | 11,49 GB | 0,333928 | 0,416131 / 75,98% | 0,238220 / 78,30% | 0,347434 / 72,60% |
| Balanced | 22,63 GB | 0,043746 | 0,053540 / 90,69% | 0,026389 / 92,88% | 0,051308 / 88,92% |
| Ultra | 28,08 GB | 0,032633 | 0,037726 / 91,91% | 0,020680 / 93,64% | 0,039494 / 90,47% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12-16 GB (Compact), 24 GB (Balanced), 32 GB o más (Ultra), según la tabla de ficheros de la model card.
- GPU recomendadas: RTX 4090 (24 GB) para Balanced; A6000, A100 40 GB o H100 para Ultra; GPUs de 16 GB para Compact.
- Cabe en GPU de consumo: sí, en RTX 4090 con Balanced y en GPUs de 16 GB con Compact.
- Opciones de despliegue: el formato `.strata` requiere `strata-q4-lite` v0.1.74 o superior (repositorio Niko1221/Strata). El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esos runners no leen `.strata` directamente.
- Latencia y throughput: no disponibles. El drafter MTP está pensado para decodificación especulativa, lo que debería reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Strata | 20,48B (safetensors) | 1.000.000 | Apache 2.0 | `.strata`, GGUF (PLE) | Abliterated, tres niveles de cuantización, MTP y visión |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (nominal) | 1.000.000 | Apache 2.0 | safetensors | Sin abliteration, rechazo del 97,5% en HarmBench |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship ultra-sparse de la serie Qwen4, solo mencionado en la model card |

No se dispone de datos de benchmarks de tareas para comparar rendimiento real frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de forma medible (7,5% en HarmBench), lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros. No es apto para aplicaciones orientadas al público sin capas de moderación externas.
- El checkpoint original ya mostraba un 0,5% de rechazo en prompts inocuos; tras la abliteration ese valor baja a 0,0%, lo que sugiere una supresión amplia y no selectiva de la dirección de rechazo.
- El formato `.strata` es propietario y requiere `strata-q4-lite`; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión previa.
- El nivel Compact presenta un KL medio de 0,334 y un Top-1 en WikiText-2 del 75,98%, lo que supone una degradación notable frente a Balanced y Ultra; no es recomendable para tareas que requieran fidelidad de distribución.
- No se publica lista oficial de idiomas soportados; la evaluación multilingüe se limita a chunks en coreano.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runner Strata: https://github.com/Niko1221/Strata (referenciado como `Niko1221/Strata`)
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b

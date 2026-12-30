# adpretko/celerity-271m-8k-103b-ad0p0

## Resumen

Celerity 271M 8K es un modelo de lenguaje de 271 millones de parámetros desarrollado por el usuario adpretko, publicado como experimento bajo el identificador `cp_271_msl8k_103b/ad_0.0_cbcore2.6.0`. Según la model card, se trata de un checkpoint final (`checkpoint_13773.mdl`) entrenado sobre un conjunto de datos de unos 103.000 millones (103B) de tokens, con una longitud máxima de secuencia de 8K, y convertido a bfloat16 para inferencia con la revisión de conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`.

El modelo emplea una arquitectura propietaria etiquetada como "celerity" (probablemente inspirada en habla inglesa "celerity", celeridad) y requiere cargarse con `trust_remote_code=True`, lo que implica que el código de definición del modelo no está incluido en el repositorio de un framework estándar, sino que se distribuye junto con los pesos. La nomenclatura sugiere un trasfondo experimental: el sufijo `ad0p0` remite a un valor de adversarial dropout (AD) de 0.0 y `cbcore2.6.0` puede referirse a la versión del núcleo de entrenamiento.

Su relevancia actual es limitada pero informativa: el repositorio no tiene descargas ni likes, no presenta pipeline definido, ni licencia o idiomas declarados, y ocupa aproximadamente 0,5 GB (coherente con 271M en bfloat16 más ficheros auxiliares). Es, por tanto, un artefacto de investigación de un autor individual cuyo interés es documental: muestra un caso concreto de entrenamiento a gran escala de un modelo pequeño (103B tokens sobre 271M de parámetros, aproximadamente 380 tokens por parámetro), lo que lo sitúa en la línea de modelos "over-trained" de contexto largo tipo SmolLM2 o Qwen2.5-0.5B, aunque sin publicación de resultados comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | celerity (transformer de autor, requiere `trust_remote_code`); detalles internos no disponibles |
| Parametros totales | 271M (según identificador `271m`) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 8K tokens (`msl8k`) |
| Tipos de cuantizacion | bfloat16 (único formato indicado); no se publican GGUF ni cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`checkpoint_13773.mdl` convertido a bfloat16); no se indica safetensors |

## Arquitectura y entrenamiento

La información disponible es muy escasa en cuanto a detalles internos. El modelo se etiqueta con la arquitectura `celerity` y requiere código personalizado (`trust_remote_code=True`), por lo que el código de la red se distribuye en el propio repositorio de Hugging Face. Se indica que el checkpoint final es `checkpoint_13773.mdl`, lo que sugiere al menos 13.773 pasos de entrenamiento (sin poder deducir el tamaño de batch). El entrenamiento se realizó con `AD 0.0` y las siglas `ILD` con "valores de dropout máximo", lo que apunta a un esquema regularizador con dropout incremental o probabilidades máximas de dropout por capa.

El identificador del experimento (`cp_271_msl8k_103b`) indica una longitud máxima de secuencia de 8K y un presupuesto de datos de aproximadamente 103.000 millones de tokens. No consta en la model card información sobre composición del dataset, uso de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal. Existe un fichero `training_provenance.json` citado en la model card donde se detallarían los pormenores del entrenamiento, pero su contenido no está disponible en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva: capacidad básica esperada en un modelo de lenguaje causal de 271M, si bien no se documenta explícitamente.
- Razonamiento y matemáticas: no disponible; sin evaluación publicada.
- Generación de código: no disponible; sin evaluación publicada.
- Tool calling / function calling: no disponible; no se menciona en la model card.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se listan idiomas obligatorios.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles; no se indica ninguna.
- Longitud de contexto de hasta 8K tokens (según `msl8k`), lo que permite conversaciones o documentos de longitud media.
- Uso con `model.eval()` obligatorio para inferencia (indicado por el autor).

## Casos de uso

- Prototipado de investigación en arquitecturas compactas: el modelo sirve como banco de pruebas para evaluar la familia `celerity` y el efecto de esquemas de regularización AD/ILD sobre modelos de 271M entrenados con 103B tokens. Es adecuado por su tamaño reducido y por disponer de un checkpoint final identificado.
- Experimentación con modelos de contexto extendido en recursos limitados: sus 8K tokens de ventana permiten probar técnicas de atención, caché KV o truncación sobre un modelo que cabe en tarjetas consumer.
- Destilación y transferencia: un modelo de 271M entrenado con 103B tokens puede actuar como profesor o alumno en pipelines de destilación hacia modelos menores (50-100M) o como alumno de modelos mayores, dado el coste computacional bajo.
- Evaluación comparativa de tokenizadores y codebooks: al no declarar idiomas ni tokenizador en la card, puede usarse en análisis internos de fertibilidad y cobertura lingüística.
- Generación de texto en entornos con restricciones severas de memoria (edge, Raspberry Pi con llama.cpp si el código fuese portable, si bien no se publican GGUF).
- Reproducción de pipelines de entrenamiento: los parámetros del experimento (`cp_271_msl8k_103b`, `ad_0.0`, `cbcore2.6.0`, revisión de conversor) permiten documentar un caso reproducible de entrenamiento a 103B tokens con 271M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No consta en la model card ni en los metadatos de Hugging Face ninguna evaluación de MMLU, HumanEval, GSM8K, HellaSwag ni de tareas de contexto largo, ni comparaciones formales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,54 GB solo de pesos (271M × 2 bytes), más caché KV y memoria del runtime. Con 8K de contexto y caché KV típica en bfloat16, el total puede situarse en el orden de 0,8-1,2 GB, aunque no se publican dimensiones de capas ni cabezas para calcularlo con precisión.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3050, RTX 4090, A100, H100). El modelo es lo bastante pequeño para correr en GPUs integradas con soporte CUDA o ROCm.
- Cabe en GPU consumer: sí; cabe incluso en CPU con un rendimiento razonable dada la baja cuenta de parámetros.
- Opciones de despliegue: PyTorch con `trust_remote_code=True` y `model.eval()` es la única ruta documentada. vLLM, llama.cpp, Ollama, TGI u otros motores estándar no están garantizados al no publicarse GGUF ni definiciones compatibles con HF Transformers estándar.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8K | No disponible | No disponible | Repositorio HF de 0,5 GB, 0 descargas |
| SmolLM2-360M (Hugging Face) | 360M | 8K | Benchmarks públicos (MMLU, HellaSwag, etc.) | Apache 2.0 | Amplia, GGUF y cuantizaciones |
| Qwen2.5-0.5B | ~494M | 32K | Benchmarks públicos | Apache 2.0 | Amplia, GGUF, Ollama, vLLM |
| Pythia-410M | 410M | 2K | Benchmarks públicos | Apache 2.0 | Amplia |
| TinyLlama-1.1B | 1.1B | 2K | Benchmarks públicos | Apache 2.0 | Amplia |

La comparativa muestra que Celerity 271M se sitúa en la categoría de modelos pequeños de contexto moderado (8K), pero carece de la documentación, evaluación, licencia y ecosistema de cuantización de alternativas abiertas como SmolLM2 o Qwen2.5-0.5B. No se dispone de datos de rendimiento que permitan posicionarlo frente a ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se han analizado sesgos del modelo.
- Riesgo de alucinación: no evaluado; un modelo de 271M entrenado sin datos de alineación documentados (no consta RLHF ni DPO) tiende a alucinar con frecuencia.
- Limitaciones de contexto o idioma: contexto máximo de 8K; idiomas no especificados, por lo que el multilingüismo no está garantizado.
- Restricciones de licencia: la licencia no está declarada en la información disponible; no puede asumirse uso comercial ni redistribución.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del autor del repositorio en la carga del modelo: riesgo de seguridad y de reproducibilidad si el código no es auditado.
- Modelo experimental de un autor individual, con 0 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento, corrección de errores ni soporte.
- No se publican ficheros GGUF ni cuantizaciones, por lo que el despliegue en motores estándar como llama.cpp u Ollama no está soportado de forma documentada.
- No se documenta el tamaño de vocabulario ni la composición del dataset de 103B tokens, lo que impide evaluar sesgos de dominio o contaminación de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ad0p0

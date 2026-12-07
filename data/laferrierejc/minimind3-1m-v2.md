# LaferriereJC/minimind3-1m-v2

## Resumen

MiniMind-3 1M v2 es un modelo de lenguaje causal extremadamente compacto, con 1.083.988 parámetros totales, desarrollado por el usuario LaferriereJC y publicado en Hugging Face. Se enmarca en la familia experimental MiniMind-3, cuyo objetivo es explorar hasta qué punto es posible construir un modelo conversacional funcional con un presupuesto de parámetros inferior a dos millones. El modelo emplea una arquitectura transformer con atención agrupada (GQA), normalización RMSNorm previa, puerta sigmoide en la salida de atención, mezcla de atención local con ventana deslizante y atención global sin codificación posicional (NoPE), además de una FFN ReLU^2 de 1,5x y embeddings y puertas por paso de bucle.

La relevancia de este modelo es fundamentalmente metodológica: documenta un pipeline de entrenamiento por currículum con arranque Net2Net (de 512K a 1M parámetros), mezcla de conjuntos de datos por densidad KDE en tres clases y una fase de annealing, así como una etapa de ajuste supervisado (SFT) con 2.500 filas de bajo esfuerzo. No está pensado para uso productivo, sino como banco de pruebas para investigar dinámicas de entrenamiento a muy baja escala.

El contexto disponible en la model card es limitado: no se especifican la longitud de contexto operativa, los idiomas soportados ni la licencia. El vocabulario es de solo 1.000 tokens, lo que restringe severamente la calidad de generación. Las muestras publicadas por el autor muestran texto incoherente tanto en continuación de texto como en tareas de matemáticas, lo que confirma que se trata de un modelo de investigación, no de un asistente utilizable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con Pre-RMSNorm, GQA, Q/K RMSNorm, puerta sigmoide de salida de atención, atención local SWA (w=128) 3:1 con atención global NoPE, FFN ReLU^2 1,5x, loop_step_emb y loop_gate sigmoide, MTP t+2 (w=0,3) |
| Parámetros totales | 1.083.988 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 3 capas con d_model=152, 2 bucles internos (loops=2) y un vocabulario de 1.000 tokens. Incorpora varias innovaciones de diseño: normalización RMSNorm previa a cada bloque, atención con consultas agrupadas (GQA), normalización RMSNorm sobre Q y K, una puerta sigmoide sobre la salida de atención, una combinación 3:1 de atención local con ventana deslizante de 128 tokens y atención global sin codificación posicional, una FFN con activación ReLU^2 escalada a 1,5x, embeddings por paso de bucle con puerta sigmoide y multi-token prediction (MTP) a t+2 con peso 0,3. El modelo requiere código personalizado (`custom_code`) para cargarse con transformers.

El entrenamiento sigue un pipeline de arranque Net2Net: parte de un modelo de 512K parámetros (d=128, L=2, 50 tokens por parámetro, inicialización PPMI-SVD) y se expande a 1M parámetros (d=152, L=3, 150 tokens por parámetro) con un scheduler WSD y una fase de annealing. El currículum usa una mezcla KDE solapada en tres clases: fase temprana (mu=0,15) con TinyStories, Cosmopedia-simple, english_quotes y Brown; fases media y tardía (mu=0,50 y mu=0,88) con ivypanda-essays, wikitext-103, definiciones de WordNet, minipile y una muestra de fineweb-edu; y annealing (fase 1.5) con cosmopedia-100k, SNLI, icl-symbol-tuning-instruct y definiciones bidireccionales. La etapa de SFT emplea 2.500 filas de bajo esfuerzo en matemáticas, código, comprensión lectora e instrucciones, con un peso de frontera de 3,0. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés, limitada por un vocabulario de 1.000 tokens y una coherencia muy baja según las muestras del autor.
- Continuación de texto a nivel de frase corta (mid-sentence completion), con resultados incoherentes en las pruebas publicadas.
- Formato conversacional con etiquetas de turno (`<answer>`, `<|im_end|>`), aprendido en la fase de SFT.
- Capacidad matemática elemental muy limitada: las muestras de SFT muestran respuestas incorrectas en operaciones simples como 15 * 12.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles; el entrenamiento usa exclusivamente datasets en inglés.
- No se documenta modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación sobre entrenamiento a muy baja escala: el modelo sirve como banco de pruebas reproducible para estudiar curriculums KDE, arranque Net2Net y schedulers WSD en presupuestos de cómputo mínimos.
- Estudio de arquitecturas eficientes: permite evaluar empíricamente el efecto de GQA, atención local/global mixta, puertas sigmoides y MTP en modelos de menos de 2M de parámetros.
- Docencia y divulgación: útil para explicar el pipeline completo de entrenamiento de un LLM (tokenización, CPT, SFT, annealing) con un coste de cómputo accesible en una sola GPU.
- Pruebas de infraestructura de despliegue: al ser tan pequeño, sirve para validar pipelines de transformers con código personalizado, serialización safetensors y carga de modelos con `custom_code`.
- Experimentos de destilación o inicialización: puede actuar como modelo semilla para técnicas de crecimiento de red (Net2Net) en investigaciones posteriores.
- Reproducción de métricas de referencia: los valores publicados (CPT al_ntp=2,2788, SFT target_nll=3,8501, strict_order=3/8, EOS=7/8) permiten comparar variantes arquitectónicas bajo el mismo protocolo.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ninguna aplicación orientada a usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta únicamente métricas internas de entrenamiento:

| Métrica | Valor | Contexto |
|---|---|---|
| CPT al_ntp | 2,2788 | 100% del corpus, 51,5 min en RTX 5000 |
| SFT target_nll | 3,8501 | 2.500 filas, boundary-weight 3,0 |
| SFT `<answer>` top1 | 1,0 | Precisión de etiqueta de respuesta |
| SFT EOS top1 | 1,0 | Precisión de token de fin |
| SFT free-run strict_order | 3/8 (37,5%) | Generación libre |
| SFT free-run EOS | 7/8 (87,5%) | Generación libre |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,08M parámetros ocupan aproximadamente 4,3 MB en pesos; el resto es overhead de activaciones y del runtime de transformers). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta entrenamiento en una RTX 5000. Funciona en CPU sin problemas.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la arquitectura personalizada probablemente no sea compatible con estos runtimes sin adaptación.
- Latencia y throughput: no disponibles. Dado el tamaño, la latencia sería de milisegundos en GPU y de decenas de milisegundos por token en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMind-3 1M v2 | 1,08M | no disponible | no disponible | Hugging Face | Arquitectura custom, vocabulario 1.000 tokens |
| TinyStories-1M (variantes) | ~1M | 512-1024 | variable (MIT/Apache) | Hugging Face | Entrenado solo en TinyStories, sin SFT conversacional |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face | Modelo pequeño utilizable, muy superior en calidad |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face | Modelo pequeño de producción con tool calling |

La comparación directa es difícil porque MiniMind-3 1M v2 es dos órdenes de magnitud menor que los modelos pequeños utilizables en producción. Frente a variantes de TinyStories de tamaño similar, la diferencia principal es el pipeline de entrenamiento multi-fase y el formato conversacional, aunque la calidad de generación publicada no supera a los modelos TinyStories en coherencia.

## Limitaciones y advertencias

- Calidad de generación muy baja: las muestras publicadas por el autor muestran texto incoherente y respuestas matemáticas incorrectas.
- Vocabulario de solo 1.000 tokens: limita severamente la expresividad y provoca tokenizaciones anómalas en palabras poco frecuentes.
- Riesgo elevado de alucinación y de continuaciones sin sentido; no apto para producción.
- Sesgos conocidos: no documentados, pero los datasets de entrenamiento (TinyStories, Cosmopedia, wikitext, fineweb-edu) pueden introducir sesgos de género, culturales y de dominio.
- Idiomas: entrenado exclusivamente con datos en inglés; no se garantiza ningún otro idioma.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código del autor.
- Longitud de contexto no documentada; la atención local usa ventana de 128 tokens, lo que sugiere un contexto efectivo corto.
- No hay garantía de mantenimiento ni soporte; el repositorio tiene 0 likes y 515 descargas en el momento de la consulta.
- Fecha de creación registrada como 2026-12-04, lo que puede indicar un error de metadatos o una fecha futura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaferriereJC/minimind3-1m-v2
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset Cosmopedia-100k: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-100k
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset minipile: https://huggingface.co/datasets/JeanKaddour/minipile
- Dataset wikitext: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Dataset icl-symbol-tuning-instruct: https://huggingface.co/datasets/tasksource/icl-symbol-tuning-instruct
- Dataset english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
- Dataset ivypanda-essays: https://huggingface.co/datasets/qwedsacf/ivypanda-essays
- Dataset wordnet-definitions-en-2021: https://huggingface.co/datasets/marksverdhei/wordnet-definitions-en-2021

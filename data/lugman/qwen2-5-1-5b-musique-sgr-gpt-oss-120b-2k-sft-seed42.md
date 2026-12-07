# lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42

## Resumen

Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42 es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo parte de la arquitectura Qwen2 (transformer decoder-only denso) con 1.543.714.304 parámetros y está especializado en razonamiento multi-salto (multi-hop reasoning) mediante el entrenamiento sobre 2.000 preguntas del conjunto MuSiQue, con cadenas de razonamiento generadas por gpt-oss-120b y reescritas con una técnica denominada Surprisal-Guided Rewriting (SGR).

La relevancia de este modelo es metodológica más que de rendimiento bruto: explora cómo destilar el razonamiento de un modelo profesor grande (gpt-oss-120b) en un estudiante pequeño (1.5B), reescribiendo las soluciones del profesor para acercarlas al estilo que el propio estudiante generaría. El resultado es un modelo compacto, con licencia Apache 2.0 y ejecutable en hardware de consumo, que muestra capacidades notables de razonamiento multi-salto para su tamaño (F1 de 47,7 en MuSiQue).

No obstante, conviene subrayar que se trata de un artefacto de investigación: el autor no documenta detalles de entrenamiento más allá de la semilla (42) y el número de épocas, y las puntuaciones publicadas son medias de tres ejecuciones de evaluación sin protocolo detallado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero el autor no lo confirma) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; admite cuantizacion a 8 y 4 bits con herramientas estandar tipo llama.cpp o bitsandbytes, aunque no se documenta) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención por cabezas agrupadas (GQA), normalización RMSNorm y embeddings rotatorios (RoPE). El ajuste fino se realizó mediante SFT sobre 2.000 preguntas de MuSiQue (razonamiento multi-salto de 2 y 3 saltos). Las soluciones del profesor gpt-oss-120b fueron reescritas bajo una instrucción afinada por Claude Opus 5.5 con Surprisal-Guided Rewriting (SGR), una técnica que orienta la reescritura hacia las distribuciones que el propio estudiante generaría, reduciendo la brecha de estilo entre profesor y alumno.

El entrenamiento se ejecutó durante tres épocas con semilla 42; el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos intermedios. No se documentan el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se detalla la configuración de hiperparámetros (tasa de aprendizaje, tamaño de lote, precisión mixta).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento multi-salto: el entrenamiento específico en MuSiQue (2 y 3 saltos) busca mejorar la capacidad de encadenar evidencia dispersa en varios documentos.
- Razonamiento matemático: puntuación de 37,7 % de precisión en MATH, lo que indica cierta competencia en problemas matemáticos de nivel escolar y competición básica.
- Generación de código: 41,9 % de pass rate en MBPP, suficiente para tareas de programación sencillas pero limitado para producción.
- Seguimiento de instrucciones: 33,7 % de precisión en IFEval, una cifra modesta que refleja las limitaciones de un modelo de 1,5 B.
- Conocimiento general y razonamiento científico: 67,5 % en ARC-Challenge.
- Soporte de tool calling / function calling: no documentado por el autor; el modelo base lo soporta parcialmente, pero el ajuste fino no lo menciona.
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el entrenamiento en multi-hop, sin evidencia de soporte de agentes con herramientas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en destilación de razonamiento: el modelo sirve como banco de pruebas para estudiar cómo el Surprisal-Guided Rewriting afecta a la transferencia de capacidades de un profesor de 120 B a un estudiante de 1,5 B. Es adecuado por su tamaño reducido y su licencia permisiva.
- Preguntas y respuestas sobre documentación corporativa con evidencia dispersa: el ajuste en MuSiQue entrena el encadenamiento de varios fragmentos; puede usarse en pipelines RAG donde la respuesta requiera combinar dos o tres pasajes.
- Asistente educativo para ejercicios de razonamiento: útil en entornos con recursos limitados donde se necesita un modelo que explique pasos intermedios en inglés, aunque con verificación humana.
- Generación de código en entornos de prototipado: con un pass rate del 41,9 % en MBPP, puede asistir en tareas de scripting sencillas dentro de un IDE o pipeline de CI, siempre con tests automáticos.
- Evaluación comparativa de técnicas de ajuste fino: al publicar ramas por época (`epoch-1`, `epoch-2`), permite analizar la evolución del aprendizaje y el sobreajuste en un corpus pequeño (2.000 ejemplos).
- Despliegue en dispositivos edge o entornos sin GPU dedicada: con 1,54 B de parámetros, cabe en cuantización de 4 bits en GPUs de consumo y en CPUs modernas, lo que lo hace viable para demos y prototipos offline.
- Filtrado y clasificación de preguntas multi-hop en conjuntos de datos: puede usarse como modelo auxiliar para etiquetar o generar preguntas de razonamiento compuesto en inglés.

## Benchmarks y rendimiento

Datos publicados por el autor (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Metrica | Puntuacion |
|---|---|---|
| MuSiQue | F1 | 47,7 |
| MuSiQue | Exact match | 38,3 |
| MATH | Accuracy | 37,7 |
| IFEval | Accuracy | 33,7 |
| ARC-Challenge | Accuracy | 67,5 |
| MBPP | Pass rate | 41,9 |

No se proporcionan resultados comparativos con el modelo base ni con otras variantes del mismo ajuste, por lo que no es posible aislar la contribución del SGR frente al SFT convencional con los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos; en 4 bits, en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); para cuantización de 4 bits basta con 2-4 GB (GTX 1650, RTX 3050, iGPU recientes).
- Cabe en GPU de consumo: sí, en todas las RTX modernas e incluso en algunas GTX con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama mediante conversión a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42 | 1,54 B | No disponible | Apache 2.0 | Ajuste específico en MuSiQue con SGR; solo inglés |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,54 B | 32.768 tokens | Apache 2.0 | Modelo generalista; sin ajuste multi-hop específico |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | Mayor capacidad general, el doble de parámetros |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Contexto mucho mayor; licencia con restricciones |

La comparación de rendimiento con estas alternativas no está disponible en la información proporcionada; el autor no publica resultados del modelo base ni de terceros bajo el mismo protocolo de evaluación.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al derivar de Qwen2.5, hereda los sesgos del corpus de entrenamiento original, no auditados en esta ficha.
- Riesgo de alucinación: elevado en un modelo de 1,5 B, especialmente en tareas de razonamiento multi-salto donde el modelo puede inventar evidencia o saltos lógicos no soportados por los documentos.
- Limitación de idioma: solo se declara inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Contexto: el autor no especifica la longitud de contexto efectiva tras el ajuste; aunque el base soporta 32.768 tokens, el entrenamiento en MuSiQue con 2-3 saltos no garantiza un uso fiable de ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece documentación de evaluación reproducible.
- Corpus de entrenamiento muy pequeño (2.000 ejemplos), lo que aumenta el riesgo de sobreajuste; las ramas por época permiten inspeccionarlo, pero no se publican curvas de validación.
- IFEval de 33,7 % indica un seguimiento de instrucciones limitado; no es adecuado para producción en tareas que exijan formato estricto.
- El nombre del modelo en la model card ("Qwen2.5-1.5B-MuSiQue-SGR-Opus-GPT-OSS-Seed42") no coincide exactamente con el ID del repositorio, lo que puede generar confusión en la trazabilidad.
- No se documentan métodos de alineación adicionales (RLHF/DPO) ni filtros de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

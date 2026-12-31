# Agnes-AI/Agnes-flash-3.1

## Resumen

Agnes-flash-3.1 es un modelo vision-lenguaje de mezcla de expertos dispersa (sparse MoE) publicado por Agnes AI bajo licencia Apache 2.0. El modelo combina un decodificador de lenguaje de aproximadamente 42.000 millones de parámetros con unos 4.400 millones activados por token, una tabla de embeddings de n-gramas de 20.000 millones de parámetros que reside en memoria host durante la inferencia, un módulo de predicción de múltiples tokens (MTP) de 0,9.000 millones y un codificador visual de 0,45.000 millones, sumando 63.622.313.235 parámetros según los metadatos del Hub.

Resuelve tres necesidades que suelen exigirse por separado: razonamiento y codificación agéntica de frontera, comprensión visual (imágenes y fotogramas de vídeo) y contexto ultra largo de hasta 1.048.576 tokens. Su relevancia radica en que alcanza 73,45 en DeepSWE 1.1, 85,86 en GPQA-Diamond y 23,80 en HLE-Diamond según la instantánea de evaluación del autor (2026-12-31), con un coste computacional por token reducido gracias al enrutado top-8 sobre 256 expertos y a la atención híbrida.

Se distribuye en 37 fragmentos de safetensors con índice, en precisión BF16, con código propio de Transformers (`trust_remote_code=True`) y un plugin de vLLM incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal con atención híbrida (Gated DeltaNet + atención dispersa) y MoE dispersa |
| Parametros totales | 63.622.313.235 (modelo de lenguaje ~42B + tabla de embeddings de n-gramas 20B + módulo MTP 0,9B + codificador visual 0,45B) |
| Parametros activos | ~4.400 millones por token en el modelo de lenguaje |
| Longitud de contexto | 1.048.576 tokens (límite de configuración) |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16) |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Apache License 2.0 |
| Formato de pesos | Safetensors (37 fragmentos con índice), 127,2 GB (~118,5 GiB) de carga de tensores |

Datos adicionales de arquitectura: 48 capas en el decodificador de texto; 256 expertos enrutados por bloque MoE con enrutado top-8 y un experto compartido siempre activo (tamaño intermedio 512); acepta texto, imágenes y fotogramas de vídeo como entrada y devuelve texto (razonamiento con esfuerzo seleccionable y llamadas a herramientas nativas).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con dos innovaciones estructurales. En primer lugar, una atención híbrida que agrupa las capas en bloques de cuatro: `3 × (Gated DeltaNet → MoE) → 1 × (Sparse Attention → MoE)`. Las capas de atención lineal (Gated DeltaNet) mantienen un estado recurrente de tamaño constante, mientras que las capas de atención dispersa emplean un indexador con MQA (4 cabezas de consulta, 1 cabeza de clave compartida) que selecciona un presupuesto de 2.048 tokens por consulta, lo que mantiene reducidos la caché KV y el coste de atención incluso en contextos de 1M de tokens. En segundo lugar, un bloque feed-forward MoE disperso en el que cada token se enruta a 8 de 256 expertos más un experto compartido activo.

El paquete añade tres módulos auxiliares: una tabla de embeddings de n-gramas de 20B residente en memoria host, que reduce el coste de almacenar parámetros cuantizados en GPU; un módulo MTP de 0,9B (predicción de múltiples tokens) utilizado para decodificación especulativa; y un codificador visual de 0,45B con procesadores de imagen y vídeo suministrados. No se dispone en la información proporcionada de datos sobre el volumen de tokens de entrenamiento, la composición del corpus ni del uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de frontera, con modo "thinking" de esfuerzo seleccionable.
- Codificación y tareas de ingeniería de software, con resultados destacados en evaluaciones de agentes de programación.
- Comprensión visual: procesamiento de imágenes y fotogramas de vídeo mediante los procesadores incluidos.
- Razonamiento matemático y científico (evaluado en GPQA-Diamond y Terminal-Bench-Science).
- Llamada nativa a herramientas (*tool calling* / *function calling*).
- Uso en agentes y razonamiento multi-paso, incluido el ajuste para entornos de terminal.
- Multilingüe, con foco declarado en inglés y chino.
- Contexto ultra largo de hasta 1.048.576 tokens, pensado para bases de código extensas y documentos largos.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historial prolongado gracias a los 1.048.576 tokens de contexto, con llamada a herramientas para consultar pedidos o sistemas internos.
- Generación de código en producción: el soporte de tool calling y su resultado en DeepSWE 1.1 permiten integrarlo en pipelines de CI/CD para revisión, corrección y generación de pruebas.
- Agentes de terminal y automatización de operaciones: el rendimiento en Terminal-Bench 4.1 y Terminal-Bench-Science indica capacidad para ejecutar tareas de línea de comandos supervisadas.
- Análisis de documentos largos con elementos visuales: informes financieros, patentes o normativa con gráficos, aprovechando la combinación de contexto de 1M tokens y entrada de imágenes.
- Procesamiento de vídeo para indexación y resumen: extracción de fotogramas y respuesta a preguntas sobre el contenido mediante el codificador visual y los procesadores de vídeo.
- Copiloto de I+D y soporte científico: por su resultado en GPQA-Diamond (85,86) y en Terminal-Bench-Science v0.1.0 (14,90), adecuado para asistentes que combinan lectura de documentación y ejecución de comandos experimentales.
- Revisión de código a escala de repositorio: la atención híbrida mantiene el coste de atención acotado, lo que permite analizar repositorios completos en una sola ventana de contexto.

## Benchmarks y rendimiento

Puntuaciones tomadas de la instantánea de evaluación del autor (2026-12-31). Agnes-flash-3.1 se ejecutó con su propio arnés (temperatura 1,0, top_p 0,95, top_k 20, esfuerzo de razonamiento xhigh, thinking activado); los comparadores provienen de Artificial Analysis en el nivel Max (Qwen4-35B-A3B en Xhigh) y el resultado de τ³-Banking de GPT-6 Luna proviene de Mercor. Las diferencias de arnés hacen que la comparación sea indicativa.

| Benchmark | Agnes-flash-3.1 | GPT-6 Luna | Claude Opus 4.8 | Qwen4-35B-A3B | GLM-5.3 Flash | Posición |
|:--|--:|--:|--:|--:|--:|:-:|
| DeepSWE 1.1 | 73,45 | 66,6 | 59,0 | 61,8 | 63,4 | 1 / 5 |
| AA-Omniscience v1.1 · tasa de no alucinación | 28,02 | 19,02 | — | 80,00 | 61,79 | 3 / 4 |
| AA-Omniscience v1.1 · precisión | 39,33 | 38,67 | — | 18,33 | 29,33 | 1 / 4 |
| AA-Omniscience v1.1 · puntuación neta | −4,33 | −11,00 | — | 2,00 | 2,33 | 3 / 4 |
| Terminal-Bench 4.1 | 27,87 | 12,6 | 21,7 | 21,7 | 32,8 | 2 / 5 |
| τ³-Banking | 28,90 | 40,2 | 34,2 | — | 47,2 | 4 / 4 |
| HLE-Diamond | 23,80 | 22,2 | — | 11,1 | 18,2 | 1 / 4 |
| GPQA-Diamond | 85,86 | — | 92,0 | 86,9 | 91,2 | 4 / 4 |
| OfficeQA Pro v2 | 34,40 | — | 32,2 (Claude Code) / 34,4 (Genie) | — | — | 1 / 2 |
| MMMU-Pro (Standard) | 74,05 | 80 | 78,9 | 76 | — | 4 / 4 |
| Terminal-Bench-Science v0.1.0 | 14,90 | 8,6 | — | 5,2 | 4,8 | 1 / 4 |

## Requisitos de hardware

- Con los pesos en BF16 (127,2 GB de carga de tensores) la inferencia en una sola GPU exige, como referencia, memoria suficiente para los pesos más la caché KV: por encima de 127,2 GB solo con pesos, lo que apunta a configuraciones multi-GPU o a GPU de gran memoria.
- La tabla de embeddings de n-gramas de 20B está diseñada para residir en memoria host, lo que reduce la VRAM necesaria frente a mantener todos los parámetros en GPU.
- Para cuantización no hay datos publicados: no se ofrecen pesos GGUF ni versiones cuantizadas en la información disponible.
- GPU recomendadas: no disponibles de forma explícita; por volumen de pesos, encajan configuraciones con varias A100/H100 o GPUs de memoria muy alta. No cabe en GPUs de consumo (RTX 4090, 24 GB) con el tamaño declarado de los pesos.
- Despliegue: código propio de Transformers con `trust_remote_code=True` y plugin de vLLM suministrado en `vllm_plugin/`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El módulo MTP de 0,9B está pensado para decodificación especulativa, pero no se publican cifras de aceleración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | DeepSWE 1.1 | GPQA-Diamond | HLE-Diamond | MMMU-Pro (Standard) |
|:--|:--|:--|:--|--:|--:|--:|--:|
| Agnes-flash-3.1 | ~42B totales / ~4,4B activos (+20B n-gramas, 0,9B MTP, 0,45B visión) | 1.048.576 | Apache 2.0 | 73,45 | 85,86 | 23,80 | 74,05 |
| GPT-6 Luna | No disponible | No disponible | No disponible | 66,6 | — | 22,2 | 80 |
| Claude Opus 4.8 | No disponible | No disponible | No disponible | 59,0 | 92,0 | — | 78,9 |
| Qwen4-35B-A3B | No disponible | No disponible | No disponible | 61,8 | 86,9 | 11,1 | 76 |
| GLM-5.3 Flash | No disponible | No disponible | No disponible | 63,4 | 91,2 | 18,2 | — |

La única alternativa de la comparativa de la que se conoce la licencia y el empaquetado abierto es Agnes-flash-3.1 (Apache 2.0, safetensors BF16). Los datos de parámetros, contexto, licencia y disponibilidad de los comparadores no figuran en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: la tasa de no alucinación en AA-Omniscience v1.1 es 28,02, y la puntuación neta (precisión − tasa de alucinación) es negativa (−4,33), la peor entre los modelos con resultado en esa prueba salvo GPT-6 Luna.
- Idiomas: solo se declaran inglés y chino; no hay garantías para castellano ni otras lenguas.
- Contexto: 1.048.576 tokens es un límite de configuración, no una afirmación de que todas las longitudes o combinaciones de modalidades estén evaluadas; la longitud efectiva depende de la memoria del entorno y de la carga.
- Comparaciones de benchmarks realizadas con arnés propio y parámetros distintos de los comparadores públicos, por lo que las cifras no son directamente equivalentes.
- Uso comercial permitido por Apache 2.0, con las obligaciones habituales de atribución y aviso de licencia.
- Empaquetado: requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; conviene revisarlo y fijar una revisión concreta antes de producción.
- El repositorio es de tamaño elevado (127,3 GB) y no se publican pesos cuantizados ni datos de latencia, lo que dificulta el despliegue en entornos con memoria limitada.
- El modelo no genera imagen ni vídeo: la salida es únicamente texto.
- Señal de adopción muy baja (0 descargas y 0 likes en el Hub en el momento de la consulta) en un repositorio creado el 2026-12-31, por lo que la estabilidad del formato y del soporte comunitario no está contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agnes-AI/Agnes-flash-3.1
- Model card en chino: README_zh.md dentro del repositorio de Hugging Face (enlace no disponible como URL verificada)
- Plataforma del autor: https://www.agnes-ai.com/
- Leaderboard de referencia de los comparadores: https://artificialanalysis.ai/
- Resultados de benchmarks exportados: assets/benchmarks.json y assets/benchmarks.csv en el repositorio del modelo (enlaces no disponibles como URL verificada)
- Plugin de vLLM: carpeta `vllm_plugin/` del repositorio del modelo
- No se han encontrado papers, blogs técnicos ni demos adicionales en la búsqueda web; los demás resultados de la búsqueda corresponden a la marca de ropa agnès b., al nombre propio Agnès y al huracán Agnes, sin relación con el modelo.

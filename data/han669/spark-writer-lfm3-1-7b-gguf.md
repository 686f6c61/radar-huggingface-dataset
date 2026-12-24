# han669/Spark-Writer-LFM3-1.7B-GGUF

## Resumen

Spark-Writer-LFM3-1.7B-GGUF es un ajuste fino del modelo LiquidAI/LFM3-1.7B de 1,73 mil millones de parámetros, especializado en la generación de publicaciones cortas para X/Twitter a partir de notas en bruto o de reacciones a citas (quote tweets). Lo publica el usuario han669 y se distribuye en formato GGUF cuantizado para su ejecución local con llama.cpp, con un fichero Q4_K_M de 1,10 GB.

El modelo resuelve un problema acotado: convertir apuntes informales en inglés en un único post conciso, funcionando de forma privada y sin conexión después de la descarga. Su relevancia está en el perfil de recursos: en las pruebas del autor, el fichero Q4_K_M ocupa 1,10 GB, alcanza un pico de memoria de 1,81 GiB y genera un post en 0,64 segundos en CPU, frente a los 2,57 GB, 4,11 GiB y 3,48 segundos de su alternativa de mayor calidad, Tweet Writer v2.1 Nanbeige 4.3 3B.

Se entrenó como ajuste fino (LoRA) sobre el dataset poseljacob/tweet-human-vs-ai-v5 y solo declara soporte de inglés. El autor lo recomienda para borradores rápidos de observaciones personales, opiniones y contratiempos, y lo desaconseja para posts técnicos o reacciones importantes sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de LiquidAI/LFM3-1.7B (base del ajuste); detalles internos de la arquitectura no disponibles en la información proporcionada |
| Parametros totales | 1,73 mil millones (1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,10 GB); otras variantes no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | lfm-open-license-v1.0 (LFM Open License v1.0, con umbral de uso comercial a verificar) |
| Formato de pesos | GGUF (llama.cpp) y safetensors/transformers en el repo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base LiquidAI/LFM3-1.7B mediante LoRA, orientado a una tarea única: la generación de un post o de un quote tweet en inglés desde notas en bruto. Los datos de entrenamiento declarados son el dataset poseljacob/tweet-human-vs-ai-v5. La model card no detalla el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO.

El autor referencia dos artículos (arXiv:2308.08998 y arXiv:2308.06259) en los metadatos del repositorio. La model card no documenta innovaciones técnicas específicas de decodificación especulativa ni de atención lineal, más allá de la propia arquitectura del modelo base.

## Capacidades

- Generación de texto corto en inglés: convierte notas informales en un único post para X/Twitter.
- Generación de quote tweets: reacciona a un texto citado mediante un formato específico documentado en la model card.
- Redacción de observaciones personales, opiniones y contratiempos (categorías donde el autor reporta sus mejores resultados).
- Ejecución local y privada, sin conexión a internet tras la descarga.
- Compatible con llama.cpp y con endpoints (tag `endpoints_compatible`).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües: solo inglés declarado; no disponible para otros idiomas.

## Casos de uso

- Borradores rápidos de posts personales: en máquinas con poca memoria, el modelo genera un post en 0,64 s con 1,81 GiB de pico, ideal para iterar sobre notas personales sin salir del portátil.
- Generación de quote tweets en un flujo de revisión: el modelo produce una reacción a un texto citado mediante el formato del README, pensada para ser revisada antes de publicar.
- Automatización de publicación con privacidad: al ejecutarse en local con llama.cpp, permite procesar notas internas sin enviar datos a servicios en la nube.
- Prototipado de aplicaciones de escritura asistida: su tamaño (1,10 GB en Q4_K_M) facilita integrarlo en demos y pruebas de concepto de herramientas de redacción.
- Procesamiento por lotes en CPU: el bajo uso de memoria y la latencia de 0,64 s por post permiten generar muchos borradores en un servidor sin GPU.
- Filtrado o reescritura de notas para equipos de social media: convierte apuntes en bruto en texto publicable como primer paso de un pipeline editorial con revisión humana.
- Evaluación comparativa de modelos pequeños: sirve como referencia rápida para comparar calidad y velocidad frente a alternativas de 3B o 4B en tareas de escritura social.

## Benchmarks y rendimiento

Los resultados publicados por el autor son evaluaciones de tarea específica (calidad de tweets frente a otros modelos de la misma familia), no benchmarks estándar como MMLU, HumanEval o GSM8K.

| Prueba | Resultado LFM3 | Errores de significado (LFM3 / rival) | Posts rotos (LFM3 / rival) | Lectura |
|---|---:|---:|---:|---|
| 200 notas ficticias nuevas vs. Qwen 3.5 4B Tweet Writer | 69,0 % (IC 63,0 %–74,8 %) | 22 / 55 | 1 / 9 | Victoria clara |
| 71 prompts públicos v5 vs. Qwen 3.5 4B Tweet Writer | 28,2 % (IC 19,0 %–38,0 %) | 31 / 19 | 7 / 9 | Derrota clara |
| 71 prompts públicos v5 vs. Inkling-2-Mini-tweet-v5 | 26,1 % (IC 17,6 %–35,2 %) | 31 / 21 | 7 / 8 | Derrota clara |
| Velocidad en CPU vs. Tweet Writer v2.1 Nanbeige 4.3 3B | 0,64 s / post vs. 3,48 s | — | — | Ventaja práctica |
| Memoria pico vs. Tweet Writer v2.1 Nanbeige 4.3 3B | 1,81 GiB vs. 4,11 GiB | — | — | Ventaja práctica |

Por categoría, el autor reporta 87,5 % en prompts de opinión y 85,0 % en prompts de contratiempos frente a Qwen. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa 1,10 GB y el autor reporta un pico de 1,81 GiB de memoria en CPU; cabe en equipos con 4 GB de RAM.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, con margen amplio en cualquier GPU con al menos 2 GB de VRAM; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF Q4_K_M), endpoints compatibles; también se distribuyen pesos en safetensors para transformers.
- Latencia y throughput: 0,64 segundos por post en la prueba de CPU del autor, sin throughput agregado documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato/tamaño | Calidad en tarea (prompts públicos v5) | Velocidad (CPU) | Memoria pico | Licencia |
|---|---|---|---|---|---|---|
| Spark-Writer-LFM3-1.7B-GGUF | 1,73 B | GGUF Q4_K_M, 1,10 GB | 28,2 % vs Qwen; 26,1 % vs Inkling | 0,64 s/post | 1,81 GiB | lfm-open-license-v1.0 |
| Tweet Writer v2.1 Nanbeige 4.3 3B | ~3 B | GGUF, 2,57 GB | Mejor en prompts públicos v5 que LFM3; LFM3 pierde a Inkling con 26,1 % | 3,48 s/post | 4,11 GiB | no disponible en la información |
| distil-qwen3.5-4b-tweet-writer-GGUF | ~4 B | GGUF | Gana a LFM3 en 71 prompts públicos (LFM3 28,2 %); pierde en 200 ficticios (LFM3 69,0 %) | no disponible | no disponible | no disponible |
| Inkling-2-Mini-tweet-v5 | no disponible | no disponible | Gana a LFM3 en 71 prompts públicos (LFM3 26,1 %) | no disponible | no disponible | no disponible |

En resumen: LFM3 es la opción más pequeña y rápida de la familia, pero no la de mayor calidad; frente a Qwen gana de forma clara solo en notas ficticias y pierde en prompts públicos reales.

## Limitaciones y advertencias

- Calidad limitada en escritura pública y técnica: el autor recomienda no confiar en él para posts técnicos, escritura de estilo público ni reacciones a citas importantes sin revisión.
- Resultados inconsistentes: pierde de forma clara frente a Qwen 3.5 4B Tweet Writer en 71 prompts públicos (28,2 %) y frente a Inkling-2-Mini-tweet-v5 (26,1 %); la victoria de 69,0 % se limita a notas ficticias.
- Riesgo de errores de significado y posts rotos: 31 errores de significado y 7 posts rotos en los prompts públicos, cifras superiores a las de sus rivales en esa prueba.
- Solo inglés declarado; no se documenta soporte de otros idiomas.
- El modelo base LFM3-1.7B no documenta la longitud de contexto; no hay garantía de manejo de entradas largas.
- Licencia LFM Open License v1.0: el autor advierte de que hay que comprobar el umbral de uso comercial antes de emplearlo en producción.
- Sesgos: no disponible; la model card no documenta sesgos conocidos, aunque el entrenamiento en tweets en inglés puede arrastrar sesgos del dominio.
- Alucinación: no se documenta una evaluación específica; los errores de significado reportados indican riesgo real en contenido factual.
- Uso recomendado en borradores: el autor lo posiciona como modelo de borradores rápidos y privados, no como generador final de publicaciones sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/han669/Spark-Writer-LFM3-1.7B-GGUF
- Descarga directa del GGUF Q4_K_M: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-GGUF/resolve/main/Tweet-Writer-LFM3-1.7B.Q4_K_M.gguf?download=true
- Guía de integración con llama.cpp: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-GGUF/blob/main/INTEGRATION.md
- Evidencias de evaluación: https://huggingface.co/han669/Tweet-Writer-LFM3-1.7B-GGUF/tree/main/study
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/f72dfe953f534820b0cbbbff63b003fd2d43ced5/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Alternativa de mayor calidad: https://huggingface.co/han669/Tweet-Writer-v2.1-Nanbeige4.3-3B-GGUF
- Alternativa Qwen: https://huggingface.co/mradermacher/distil-qwen3.5-4b-tweet-writer-GGUF
- Alternativa Inkling: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Artículo referenciado: https://arxiv.org/abs/2308.08998
- Artículo referenciado: https://arxiv.org/abs/2308.06259

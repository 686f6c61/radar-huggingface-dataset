# abooka8/ATOM-5B-RLVR-v2

## Resumen

ATOM-5B-RLVR-v2 es un modelo de lenguaje bilingüe (inglés y ruso) derivado de Qwen/Qwen3.5-4B mediante un proceso de post-entrenamiento con refuerzo por verificación de recompensa (RLVR) y GRPO. Lo publica el usuario abooka8 en Hugging Face bajo licencia Apache 2.0 y cuenta con 4.539.265.536 parámetros únicos, dentro de la clase de 5B o menos. El modelo está orientado a razonamiento sin solucionadores programáticos (solver-free) y sin enrutado de herramientas en tiempo de inferencia, con especial énfasis en tareas de matemáticas, código, lógica y documentos.

Su relevancia radica en que, según la model card, supera a su modelo base Qwen3.5-4B en un conjunto de 740 tareas (608/740, 82,16 % frente a 585/740, 79,1 %), con una mejora estadísticamente significativa (McNemar exacto de dos colas, p = 5,152e-03) y una eficiencia de generación ligeramente superior (585,5 tokens de media frente a 622,3). Además, el modelo se distribuye en formatos transformers/safetensors y GGUF, lo que facilita su despliegue en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen3.5-4B (transformers); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (clase <=5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (otros tipos no disponibles) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se post-entrena mediante RLVR (refuerzo por verificación de recompensa) con GRPO, según las etiquetas y la model card. El autor indica que todas las puntuaciones de benchmark se midieron sin solucionadores programáticos, sin enrutado de herramientas en tiempo de inferencia y sobre conjuntos de datos congelados de validación. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

La model card menciona una verificación de integridad del repositorio (pesos finitos en `merge_manifest.json`), lo que sugiere un proceso de fusión de checkpoints. También se reportan evaluaciones en modo "Off" (sin modo de razonamiento extendido) y en modo "Think512" (etiquetas think con límite de 512 tokens), donde el modo Off obtiene mejores resultados en las tareas evaluadas.

## Capacidades

- Generación de texto y razonamiento en inglés y ruso.
- Resolución de problemas matemáticos, lógica y tareas de documentos.
- Generación y evaluación de código Python y SQL.
- Uso de herramientas (tool calling) evaluado en la categoría `tools` (35/40 en V1-Dev-240).
- Razonamiento multi-paso con etiquetas think (modo Think512 evaluado).
- Capacidad de procesamiento de entrada imagen-texto según las etiquetas del repositorio (`image-text-to-text`), aunque no se detallan las capacidades de visión en la model card.
- Evaluación en modo solver-free, sin solucionadores programáticos externos.

## Casos de uso

- Resolución de problemas matemáticos en producción: el modelo obtiene 96/100 en GSM8K y 75/100 en MATH-500 en modo solver-free, por lo que puede integrarse en pipelines de corrección automática o tutoría sin depender de calculadoras externas.
- Generación de código Python y SQL: con 40/40 en las categorías `python` y `sql` de V1-Dev-240, es adecuado para asistentes de programación y generación de consultas SQL en entornos controlados.
- Atención al cliente bilingüe inglés-ruso: su soporte nativo para ambos idiomas permite desplegar chatbots multi-turno en mercados de habla inglesa y rusa.
- Análisis de documentos: obtiene 40/40 en la categoría `documents` de V1-Dev-240, lo que lo hace apto para extracción de información y preguntas sobre documentos.
- Agentes con uso de herramientas: la categoría `tools` alcanza 35/40, lo que permite integrarlo en flujos de agentes que invocan funciones o APIs en pasos controlados.
- Evaluación de razonamiento en entornos con recursos limitados: al ser un modelo de clase <=5B con versiones GGUF, puede ejecutarse en estaciones de trabajo o GPUs de consumo para pruebas de razonamiento y lógica.
- Investigación en post-entrenamiento: sirve como referencia reproducible de RLVR/GRPO sobre Qwen3.5-4B, con tests de significación estadística publicados.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo solver-free, conjunto de 740 tareas):

| Modelo (<=5B) | Total (740) | Public-500 | V1-Dev (240) | EXT-200 (GSM8K/MBPP) | HARD-EXT (300) | MATH/MMLU-Pro/RU-HARD | Tokens medios / límites |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B Base (Off) | 585/740 (79,1 %) | 378/500 (75,6 %) | 207/240 (86,2 %) | 153/200 (96/57) | 225/300 (75,0 %) | 73 / 68 / 84 | 622,3 / 38 |
| ATOM-5B-SFT-v2 (Off) | 589/740 (79,6 %) | 366/500 (73,2 %) | 223/240 (92,9 %) | 150/200 (94/56) | 216/300 (72,0 %) | 68 / 67 / 81 | 604,5 / 44 |
| ATOM-5B-SFT-v3 (Off) | 601/740 (81,2 %) | 377/500 (75,4 %) | 224/240 (93,3 %) | 150/200 (97/53) | 227/300 (75,7 %) | 75 / 71 / 81 | 571,9 / 33 |
| **ATOM-5B-RLVR-v2 (Off)** | **608/740 (82,2 %)** | **378/500 (75,6 %)** | **230/240 (95,8 %)** | **152/200 (96/56)** | **226/300 (75,3 %)** | **75 / 69 / 82** | **585,5 / 39** |
| ATOM-5B-SFT-v4 (Off) | 614/740 (83,0 %) | 381/500 (76,2 %) | 233/240 (97,1 %) | 152/200 (97/55) | 229/300 (76,3 %) | 76 / 69 / 84 | 571,2 / 39 |
| Nanbeige4.3-3B-BF16 (B1536) | — | — | — | — | 192/300 (64,0 %) | 44 / 73 / 75 | 1239,7 / 23 |
| Competidor: nanbeige43_3b_bf16 | 519/740 (70,1 %) | 334/500 (66,8 %) | 185/240 (77,1 %) | 142/200 (84/58) | 192/300 (64,0 %) | 44 / 73 / 75 | 1239,7 / 23 |

Desglose por tarea de ATOM-5B-RLVR-v2 en V1-Dev-240:

| Tarea | Aciertos | Precisión |
|---|---:|---:|
| documents | 40/40 | 100,0 % |
| python | 40/40 | 100,0 % |
| sql | 40/40 | 100,0 % |
| logic | 38/40 | 95,0 % |
| math | 37/40 | 92,5 % |
| tools | 35/40 | 87,5 % |

Tests de McNemar exactos de dos colas destacados:

| Comparación | Split | Delta | p exacto |
|---|---|---:|---:|
| ATOM-5B-RLVR-v2 vs Qwen3.5-4B Base | 740 (All) | +23 | 5,152e-03 |
| ATOM-5B-RLVR-v2 vs Qwen3.5-4B Base | Public-500 | +0 | 1,000e+00 |
| ATOM-5B-RLVR-v2 vs Qwen3.5-4B Base | V1-Dev-240 | +23 | 1,550e-06 |
| ATOM-5B-RLVR-v2 vs Nanbeige4.3-3B-BF16 (B1536) | HARD-EXT-300 | +34 | 4,379e-04 |
| ATOM-5B-RLVR-v2 vs Nanbeige4.3-3B-BF16 (B512) | HARD-EXT-300 | +48 | 8,954e-08 |
| ATOM-5B-RLVR-v2 vs Competidor nanbeige43_3b_bf16 | 740 (All) | +89 | 3,155e-11 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,3 GB en total (incluye safetensors y GGUF); en BF16 un modelo de ~4,5B parámetros requiere aproximadamente 9-10 GB de VRAM, y en cuantizaciones GGUF de 4-8 bits puede reducirse a unos 3-6 GB. Estas cifras son estimaciones y no aparecen en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti en cuantizaciones reducidas, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en cuantizaciones GGUF (no confirmado por el autor).
- Opciones de despliegue: transformers (librería declarada), GGUF para llama.cpp/Ollama (formato incluido en el repo), y potencialmente vLLM o TGI por compatibilidad con transformers (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (740 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATOM-5B-RLVR-v2 | 4,54B | no disponible | 608/740 (82,2 %) | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.5-4B Base | ~4B | no disponible | 585/740 (79,1 %) | no disponible | Hugging Face |
| ATOM-5B-SFT-v4 | no disponible | no disponible | 614/740 (83,0 %) | no disponible | Hugging Face (mismo autor) |
| Nanbeige4.3-3B-BF16 | ~3B | no disponible | 519/740 (70,1 %) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; el modelo se evalúa en tareas con respuesta verificable, no en generación abierta.
- Limitaciones de contexto e idioma: solo se declaran inglés y ruso; no hay datos sobre la longitud de contexto máxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- El modo Think512 rinde peor que el modo Off en las tareas evaluadas (por ejemplo, 212/300 frente a 226/300 en HARD-EXT-300), por lo que el razonamiento extendido no siempre mejora los resultados.
- El recuento de parámetros figura como no verificado en la información de Hugging Face.
- El modelo tiene muy pocas descargas (5) y ningún like, lo que indica una validación comunitaria muy limitada.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- La etiqueta `image-text-to-text` sugiere capacidades de visión, pero la model card no las documenta; conviene verificar su funcionamiento real antes de usarlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/ATOM-5B-RLVR-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

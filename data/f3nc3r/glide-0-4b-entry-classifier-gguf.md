# f3nc3r/GLiDE-0.4B-entry-classifier-GGUF

## Resumen

GLiDE-0.4B-entry-classifier-GGUF es la distribucion cuantizada en formato GGUF del clasificador `f3nc3r/GLiDE-0.4B-entry-classifier`, un modelo de decision de tipo "System One" derivado de `fastino/GLiDE-0.4B`. No es un modelo generativo: es un clasificador multi-tarea disenado para analizar entradas de datasets de entrenamiento y asignarles etiquetas estructuradas. Concretamente, resuelve cuatro tareas simultaneas: clasificacion de dominio en 15 clases, clasificacion de formato en 22 clases, una puntuacion calibrada de calidad de respuesta en el rango 0-99 y deteccion de rechazo (refusal detection).

El modelo emplea una arquitectura `modern-bert` con 171 tensores, incluyendo una cabeza `readout` congelada de 255 vias, y cuenta con 395.042.816 parametros totales (aproximadamente 0,4B). Su proposito es actuar como etapa de filtrado rapida y barata en pipelines de curación de datos y en cascadas de dos niveles, donde precede a un modelo mayor (`f3nc3r/GLiDE-9B-entry-classifier-GGUF`) que solo se invoca para los casos ambiguos.

La relevancia de esta publicacion reside en la calidad del proceso de cuantizacion: se ha calibrado con una matriz de importancia de activaciones (`imatrix.gguf`, 113 tensores) generada mediante hooks de PyTorch sobre 128 prompts de validacion. Esto permite ofrecer variantes desde IQ2_XXS (147,94 MiB) hasta BF16 (755,30 MiB) con metricas de acuerdo documentadas frente al modelo de referencia en BF16, algo poco habitual en cuantizaciones de clasificadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modern-bert (171 tensores, cabeza `readout` congelada de 255 vias) |
| Parametros totales | 395.042.816 (aproximadamente 0,4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XS, IQ3_S, IQ4_XS, Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (licencia `other`) |
| Formato de pesos | GGUF (BF16 y cuantizados) |
| Tamano del repo | 2,9 GB |
| Pipeline | text-classification |
| Calibracion | imatrix con 113 tensores sobre 128 prompts de `val_dev` |
| Herramienta de conversion | `fencerJP/llama.cpp-glide` |

## Arquitectura y entrenamiento

La arquitectura es `modern-bert`, una variante de BERT con mejoras propias de los transformers modernos (normalizacion y activaciones actualizadas). El modelo incorpora una cabeza `readout` congelada de 255 vias que se emplea para producir las salidas multi-tarea: las 15 clases de dominio, las 22 clases de formato, la puntuacion de calidad calibrada 0-99 y la deteccion de rechazo. La cuantizacion se realizo convirtiendo primero a GGUF en BF16 y aplicando despues cuantizacion con `llama.cpp-glide`, usando una matriz de importancia de activaciones calculada por hooks de PyTorch.

El entrenamiento se realizo sobre 209.303 registros deduplicados y auditados contra fuga de datos, mas trayectorias SFT de codigo de tipo cyber. Las fuentes incluyen `WebOrganizer/Corpus-200B`, `nvidia/Nemotron-Post-Training-Dataset-v2`, `glaiveai/glaive-function-calling-v2`, `nvidia/HelpSteer2`, `nvidia/HelpSteer3`, `ToxicityPrompts/wildguard-train`, `Human-CentricAI/chatbot-arena-llm-refusal`, `LibrAI/do-not-answer` y `bench-llm/or-bench`. El conjunto `jailbreakbench/JBB-Behaviors` se mantuvo estrictamente fuera como `test_hidden`. La model card menciona prompts "evolucionados por RRSI", aunque no detalla el procedimiento de RLHF o DPO.

## Capacidades

- Clasificacion de dominio en 15 clases sobre entradas de datasets de entrenamiento.
- Clasificacion de formato en 22 clases.
- Puntuacion calibrada de calidad de respuesta en escala 0-99.
- Deteccion de rechazo (refusal detection), entrenada con datos de `wildguard-train`, `do-not-answer` y `chatbot-arena-llm-refusal`.
- Analisis multi-tarea en una sola pasada, con salidas estructuradas por tarea.
- Servicio mediante el endpoint `/v1/systemone` de `llama.cpp-glide`.
- Integracion como etapa Tier 1 en cascadas de dos niveles junto al modelo de 9B.
- No es un modelo generativo: no produce texto libre ni razonamiento en multiples pasos.
- No dispone de tool calling ni capacidades de agente.

## Casos de uso

- Curacion de datasets de entrenamiento: el modelo etiqueta cada registro con dominio y formato, permitiendo filtrar y balancear corpus antes del entrenamiento de modelos generativos. Su tamano inferior a 0,5B permite procesar millones de entradas con coste minimo.
- Filtrado de calidad en pipelines de datos: la puntuacion calibrada 0-99 permite descartar respuestas de baja calidad sin intervencion humana, usando la variante Q4_K_M (MAE de 0,977 frente a BF16) para mantener precision con 259,74 MiB.
- Deteccion de rechazos y contenido sensible: identifica respuestas de refusal y entradas problematicas, util para auditar conjuntos de datos o moderar salidas de otros modelos en produccion.
- Etapa Tier 1 en cascada de clasificacion: procesa la mayoria de entradas rapidamente y solo deriva al modelo de 9B los casos ambiguos, reduciendo el coste computacional del pipeline completo.
- Clasificacion de dominios web: derivado de `WebOrganizer/Corpus-200B`, permite etiquetar paginas y documentos por dominio tematico para tareas de organizacion y enrutamiento.
- Despliegue en entornos con recursos limitados: las variantes IQ2 e IQ3 (desde 147,94 MiB) caben en cualquier maquina y permiten clasificacion en CPU o en GPUs de gama baja, util para prototipado y pruebas locales.
- Analisis de trazas de function calling: entrenado con `glaive-function-calling-v2`, puede clasificar el formato de interacciones con herramientas en registros de agentes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Si documenta el acuerdo de cada cuantizacion frente al modelo BF16 sobre 300 prompts estratificados de `test_public` (100 de dominio, 100 de formato, 50 de calidad, 50 de rechazo):

| Cuantizacion | Tamano (MiB) | Top-1 vs BF16 | Top-2 vs BF16 | Top-3 vs BF16 | KL media | MAE calidad vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_XXS | 147,94 | 82,00% | 95,33% | 98,33% | 0,11961 | 6,590 |
| IQ2_XS | 153,31 | 84,67% | 97,00% | 98,67% | 0,08624 | 4,796 |
| IQ2_S | 165,78 | 90,00% | 98,67% | 100,00% | 0,02781 | 3,838 |
| IQ3_XS | 187,48 | 95,33% | 99,33% | 99,67% | 0,01316 | 1,799 |
| IQ3_S | 192,53 | 95,33% | 99,00% | 99,67% | 0,01357 | 1,992 |
| IQ4_XS | 218,50 | 97,67% | 99,67% | 99,67% | 0,00463 | 1,577 |
| Q4_K_M | 259,74 | 97,67% | 100,00% | 100,00% | 0,00198 | 0,977 |
| Q6_K | 328,30 | 98,33% | 100,00% | 100,00% | 0,00034 | 0,273 |
| Q8_0 | 402,15 | 99,33% | 100,00% | 100,00% | 0,00012 | 0,201 |
| BF16 | 755,30 | 100,00% | 100,00% | 100,00% | 0,00000 | 0,000 |

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 150 MiB (IQ2_XXS) y 800 MiB (BF16), incluyendo margen de contexto y buffers.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 y superiores; tambien es viable en CPU.
- GPU recomendadas para alto throughput: RTX 4090, L40S o A100 si se procesan lotes grandes en paralelo; para uso individual basta cualquier GPU con 1 GB de VRAM.
- Despliegue mediante `llama.cpp-glide` con el endpoint `/v1/systemone`; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para la cascada de dos niveles, el modelo de 9B requiere hardware considerablemente mayor; esta ficha cubre solo la etapa de 0,4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| GLiDE-0.4B-entry-classifier-GGUF | 395M | no disponible | Clasificacion multi-tarea (dominio, formato, calidad, refusal) | fastino-community | GGUF |
| GLiDE-0.4B-entry-classifier (base) | 395M | no disponible | Clasificacion multi-tarea | fastino-community | safetensors |
| GLiDE-9B-entry-classifier-GGUF | no disponible | no disponible | Clasificacion multi-tarea (etapa Tier 2) | fastino-community | GGUF |
| Clasificadores BERT genericos (p. ej. bert-base) | 110M | 512 tokens | Clasificacion de texto de una sola tarea | Apache 2.0 / MIT | safetensors, GGUF |

La comparativa con clasificadores BERT genericos es aproximada: GLiDE anade multiples cabezas de tarea y calibracion de calidad, mientras que un BERT base requiere fine-tuning especifico por tarea. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para producir texto, codigo ni razonamiento; su unica salida son etiquetas y puntuaciones.
- Las cuantizaciones agresivas (IQ2_XXS, IQ2_XS) degradan notablemente el acuerdo: Top-1 del 82,00% y 84,67% y MAE de calidad de 6,590 y 4,796. Para produccion se recomienda Q4_K_M o superior.
- La longitud de contexto no esta documentada; no se debe asumir una ventana amplia para entradas largas.
- Los idiomas soportados no estan declarados; los datasets de entrenamiento son predominantemente en ingles, por lo que el rendimiento en castellano es incierto.
- Riesgo de sesgo heredado de los corpus de entrenamiento (HelpSteer, WildGuard, do-not-answer), que pueden sobrerrepresentar ciertos dominios y formatos.
- Riesgo de alucinacion de etiquetas en entradas fuera de distribucion: al ser un clasificador, puede asignar clases con alta confianza a textos atipicos.
- La licencia `fastino-community` es de tipo `other`; es imprescindible revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El modelo depende de `llama.cpp-glide`, un fork especifico de llama.cpp; la integracion con otras herramientas (vLLM, TGI, Ollama) no esta documentada.
- La fecha de creacion del repositorio (2026-12-05) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia de los artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/f3nc3r/GLiDE-0.4B-entry-classifier-GGUF
- Modelo base (clasificador sin cuantizar): https://huggingface.co/f3nc3r/GLiDE-0.4B-entry-classifier
- Modelo original de Fastino: https://huggingface.co/fastino/GLiDE-0.4B
- Licencia: https://huggingface.co/fastino/GLiDE-0.4B/blob/main/LICENSE
- Herramienta de conversion y servido: https://github.com/fencerJP/llama.cpp-glide
- Modelo Tier 2 de la cascada: https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier-GGUF
- Dataset WebOrganizer/Corpus-200B: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- Dataset nvidia/Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset nvidia/HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Dataset ToxicityPrompts/wildguard-train: https://huggingface.co/datasets/ToxicityPrompts/wildguard-train
- Dataset Human-CentricAI/chatbot-arena-llm-refusal: https://huggingface.co/datasets/Human-CentricAI/chatbot-arena-llm-refusal
- Dataset LibrAI/do-not-answer: https://huggingface.co/datasets/LibrAI/do-not-answer
- Dataset bench-llm/or-bench: https://huggingface.co/datasets/bench-llm/or-bench
- Dataset jailbreakbench/JBB-Behaviors: https://huggingface.co/datasets/jailbreakbench/JBB-Behaviors

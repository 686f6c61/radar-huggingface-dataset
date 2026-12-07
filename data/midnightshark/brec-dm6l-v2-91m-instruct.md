# Midnightshark/BReC-DM6L-v2-91M-Instruct

## Resumen

BReC-DM6L-v2-91M-Instruct es un modelo de lenguaje compacto de aproximadamente 90,7 millones de parámetros, desarrollado por el autor independiente Midnightshark. Se trata del checkpoint post-entrenado (SFT v7.1) del modelo base BReC-DM6L-v2-91M, especializado en recuperación de información en contextos largos y en question answering sobre documentos. Su propósito no es competir en capacidades generales, sino demostrar que un modelo de escala muy reducida puede alcanzar precisión perfecta en tareas de retrieval sintético con ventanas de hasta 32 KB.

El modelo emplea una arquitectura propia denominada BReC-DM6L v2, con atención híbrida (capas globales y locales) y un mecanismo que el autor llama "engram". Está entrenado exclusivamente en inglés y se distribuye bajo licencia Apache 2.0 en formato safetensors bfloat16. Su relevancia actual radica en que documenta de forma abierta tanto sus aciertos (100% en DocQA y Needle a 32 KB) como sus fallos (sesgo de clase en BoolQ, dilución de softmax con múltiples distractores), lo que lo convierte en un caso de estudio útil para investigación en contextos largos a bajo coste computacional.

El checkpoint se publicó en diciembre de 2026 y cuenta con cero descargas y cero likes en el momento de redactar esta ficha, por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BReC-DM6L v2 (transformer híbrido con capas de atención global y local, mecanismo "engram") |
| Parámetros totales | 90.733.905 (90,7 M); el autor reporta 90.471.761 parámetros de inferencia |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32 KB evaluados; `global_cap` de 13.312 tokens en el ejemplo de uso |
| Tipos de cuantización | no disponible (pesos distribuidos en bfloat16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), con `config.json`, `tokenizer.json` y módulo `brec_dm6l_v2_torch.py` incluidos en el repo |

## Arquitectura y entrenamiento

La arquitectura BReC-DM6L v2 es un transformer híbrido que combina capas de atención global (identificadas como `global_2` y `global_4`) con capas de atención local, más un componente denominado "engram" con una dimensión de embedding de cabeza de 96 (`engram_d_emb_head = 96`). El modelo base fue preentrenado con aproximadamente 0,52 mil millones de tokens, según se desprende de la limitación documentada sobre síntesis de código Python.

El post-entrenamiento SFT v7.1 se realizó con enmascaramiento estricto de pérdida solo en el turno del asistente (0,0 de pérdida en el boilerplate del prompt y en el relleno sintético de documentos), sobre 8 formatos de registro naturales diversos (prosa, JSON, YAML, tablas con pipes, logs, memos con viñetas, especificaciones con dos puntos y `[CONFIG]`). Se aplicó un currículum orgánico de 3,4 a 5,6 KB con longitud 2048 (16,7% de los pasos) y un 70% de replay de preentrenamiento durante 1400 pasos. El autor verifica paridad FP32 de 4,77e-5 y paridad exacta de 16/16 tokens en decodificación greedy BF16 frente a MLX.

## Capacidades

- Recuperación de información en contexto largo: question answering sobre documentos de hasta 32 KB con precisión del 100% en los conjuntos de evaluación del autor.
- Needle-in-a-haystack con distractores: localización de un dato concreto entre claves competidoras a 4K, 8K, 16K y 32K.
- Comprensión de múltiples formatos de registro: prosa, JSON, YAML, tablas, logs, memos, especificaciones y bloques `[CONFIG]`.
- Extracción de valores numéricos y de cadenas a partir de documentos estructurados.
- Generación de texto limitada al formato de prompt `### User` / `### Assistant` / `### End`.
- Seguimiento de referencias de un solo salto (1-hop); el seguimiento de 2 saltos es limitado (28,1% a 16K).
- Capacidades multilingües: no disponibles; solo inglés.
- Tool calling, function calling, agentes y modo de razonamiento extendido: no disponibles.

## Casos de uso

- Extracción de campos en documentos estructurados: dado un registro en JSON, YAML o tabla, el modelo devuelve el valor de una clave concreta. Es adecuado por su entrenamiento específico en 8 formatos de registro y su enmascaramiento de pérdida centrado en la respuesta.
- Question answering sobre contratos o informes largos: con ventanas de hasta 32 KB, puede responder preguntas sobre un documento completo sin necesidad de trocearlo, siempre que la respuesta sea un dato literal y no requiera razonamiento multi-salto.
- Localización de datos en pilas de logs: el modelo está entrenado para encontrar un valor entre múltiples distractores, lo que encaja en la búsqueda de un identificador o código de error en un volcado de logs de hasta 32 KB.
- Validación de pipelines de retrieval: por su tamaño reducido y su latencia declarada de 819,1 tok/s, sirve como banco de pruebas rápido para evaluar estrategias de chunking y de construcción de prompts antes de escalar a modelos mayores.
- Investigación en atención eficiente: al ser un modelo abierto con arquitectura híbrida y registro público de auditorías, permite reproducir experimentos sobre atención global frente a local y sobre dilución de softmax con múltiples distractores.
- Demostraciones educativas en Colab: el autor publica un notebook interactivo de 32 KB que se ejecuta en Google Colab, útil para ilustrar conceptos de contexto largo sin infraestructura dedicada.
- Filtrado de documentos en pipelines de ingestión: puede clasificar o extraer un campo de un documento antes de enviarlo a un modelo mayor, reduciendo coste en etapas previas.

## Benchmarks y rendimiento

Resultados de retrieval en contexto largo (DocQA con n=64, Needle con n=32):

| Longitud de contexto | DocQA 61M SFT v5 | DocQA 91M SFT v7.1 (IC 95%) | Distractor Needle 91M | RULER MK-NIAH (n=32) | RULER VT-2Hop (n=32) |
|---|---|---|---|---|---|
| 4K | 100,0% | 100,0% | 100,0% | 53,1% | 9,4% |
| 8K | 100,0% | 100,0% | 100,0% | 28,1% | 3,1% |
| 16K | 96,9% [89,3–99,1] | 100,0% [94,3–100,0] | 100,0% | 37,5% | 28,1% |
| 32K | 75,0% [63,2–84,0] | 100,0% [94,3–100,0] | 100,0% | 40,6% | no disponible |

Benchmarks públicos externos y retención:

| Métrica | 61M SFT v5 | 91M Base (M69) | 91M SFT v7.1 |
|---|---|---|---|
| ARC-Easy (Acc / ByteNorm) | 37,4% / 37,4% | 38,3% / 37,5% | 39,2% / 38,1% |
| SciQ (Acc) | 68,7% | 69,1% | 70,6% |
| WinoGrande-XL | 48,8% | 51,0% | 49,5% |
| HellaSwag-1k ByteNorm | 33,6% | 35,0% | 35,0% |
| PIQA-1k | 59,0% | 59,0% | 58,6% |
| Media 5 tareas QA ByteNorm | 49,50% | 50,31% | 50,36% |
| LAMBADA-1k EM | 11,5% | 13,0% | 12,1% |
| ARC-Challenge ByteNorm (sin objetivo) | 22,1% | 21,9% | 22,6% |
| Zero-Leak 1500M Algo ID | 99,0% | 99,5% | 99,5% |
| Code 16K BPB / WikiText-103 BPB | 0,4180 / 1,4674 | 0,3994 / 1,4189 | 0,4182 / 1,4619 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bfloat16 (90,7 M de parámetros), sin contar la caché KV.
- Caché KV: el autor reporta 2.242,02 KB para una ventana de 8K, lo que mantiene el consumo total muy por debajo de 1 GB incluso a 32K.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; también funciona en CPU para pruebas puntuales.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, Apple Silicon vía MLX, según la paridad reportada por el autor).
- Opciones de despliegue: el modelo requiere un módulo Python propio (`brec_dm6l_v2_torch.py`) incluido en el repo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 819,1 tok/s en la configuración reportada por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BReC-DM6L-v2-91M-Instruct | 90,7 M | 32 KB evaluados | Retrieval y DocQA sintético | Apache 2.0 | Hugging Face |
| BReC-DM6L-v2-91M (base) | 90,7 M | 32 KB evaluados | Preentrenamiento base | Apache 2.0 | Hugging Face |
| BReC-DM6L 61M SFT v5 | 61 M | 32 KB evaluados | Versión anterior del mismo autor | no disponible | Referenciado en la model card |
| Modelos de retrieval de escala similar (p. ej. embeddings compactos) | 30–100 M | variable | Recuperación por representación, no generativa | variable | Hugging Face |

No se dispone de comparaciones con modelos de propósito general de tamaño comparable en la información proporcionada; los únicos puntos de referencia son las versiones anteriores del mismo autor.

## Limitaciones y advertencias

- Sesgo de clase en BoolQ: el SFT de extracción numérica desplazó los log-odds de " yes"/" no" en -1,00 nats; `pred_yes` cayó del 53,8% al 17,5% sobre un conjunto con 64% de respuestas afirmativas.
- Dilución de softmax con múltiples distractores: en RULER MK-NIAH la precisión se sitúa entre el 38% y el 53%; 6 de 7 fallos a 16K fueron colisiones con claves señuelo.
- Seguimiento de punteros de 2 saltos limitado: 28,1% a 16K con solo dos capas de atención global.
- Generación de código Python abierta limitada, con solo ~0,52 mil millones de tokens de preentrenamiento.
- Riesgo de alucinación en preguntas abiertas: el modelo está optimizado para extracción literal, no para razonamiento general.
- Solo inglés; no se documenta soporte multilingüe.
- Formato de prompt rígido (`### User`, `### Assistant`, `### End`); fuera de ese formato el comportamiento no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido auditado para producción y cuenta con cero descargas.
- No se documenta soporte en runtimes estándar (vLLM, llama.cpp, Ollama, TGI); requiere el módulo Python propio del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Midnightshark/BReC-DM6L-v2-91M-Instruct
- Checkpoint base: https://huggingface.co/Midnightshark/BReC-DM6L-v2-91M
- Demo interactivo en Google Colab: https://colab.research.google.com/github/Mid-NIGHTSHARK/BReC-DM6L/blob/main/export/BReC_DM6L_v2_91M_Demo.ipynb
- Repositorio GitHub con registro de investigación y auditorías: https://github.com/Mid-NIGHTSHARK/BReC-DM6L

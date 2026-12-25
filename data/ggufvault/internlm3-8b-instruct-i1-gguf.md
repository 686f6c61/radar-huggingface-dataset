# ggufvault/internlm3-8b-instruct-i1-GGUF

## Resumen

`internlm3-8b-instruct-i1-GGUF` es una reedición cuantizada en formato GGUF del modelo `internlm/internlm3-8b-instruct` (8,80 mil millones de parámetros, arquitectura `InternLM3ForCausalLM`), publicada por el usuario ggufvault el 22 de diciembre de 2026. El modelo original lo desarrolla el laboratorio InternLM (Shanghai AI Laboratory) y está orientado a generación de texto conversacional, razonamiento y código, con una ventana de contexto máxima de 32 768 tokens.

La relevancia de esta ficha concreta reside en la cuantización: el repositorio emplea el perfil "i1" basado en iMatrix, con cuantizaciones no lineales compactas (`IQ4_NL`, `IQ4_XS`) calibradas sobre el corpus híbrido `bartowski_v6` (chat multiturno, tool calling, código y razonamiento matemático). Esto permite ejecutar el modelo en GPU de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI sin salir del ecosistema Apache 2.0.

Se trata, sin embargo, de un repo derivado con escasa tracción pública (836 descargas y 0 likes en la fecha de consulta) y sin validación de rendimiento post-cuantización publicada: los resultados que muestra son los del modelo base, copiados de su model card, no mediciones sobre los ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo decoder-only, clase `InternLM3ForCausalLM` (no MoE) |
| Parametros totales | 8 804 241 408 (8,80 B) según metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (máximo anunciado en la model card) |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS` (perfil i1-iMatrix) con protección de tensores `Q8_0` en embeddings y capa de salida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ejecutable con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

Datos adicionales del repo: tamaño total 10,8 GB, plantilla de chat ChatML compatible con `--jinja`, tokens de parada `<|im_end|>` y `<|im_start|>`, etiquetas `custom_code` y `eval-results`, y pipeline declarado `text-generation`.

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 8,80 B parámetros. No hay información disponible en la documentación facilitada sobre el número exacto de tokens de entrenamiento, la composición del dataset del modelo original, ni sobre si se aplicaron fases de RLHF, DPO o supervisión con preferencias.

Lo específico de este repositorio es el proceso de cuantización: se aplica el método iMatrix de llama.cpp con pesos de importancia calculados sobre un corpus de calibración híbrido (`bartowski_v6`), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los ficheros resultantes (`IQ4_NL`, `IQ4_XS`) son cuantizaciones no lineales compactas con tensores de embedding y de salida fijados a `Q8_0` para reducir la degradación. Existe un repositorio hermano (`ggufvault/internlm3-8b-instruct-GGUF`) con K-quants estáticos `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` para quien prefiera el esquema clásico.

## Capacidades

- Generación de texto conversacional multiturno con formato ChatML.
- Razonamiento general y de sentido común (MMLU, MMLU-Pro, HellaSwag según los resultados del base).
- Razonamiento matemático y resolución de problemas (MATH-500, AIME 2024 en la tabla del base).
- Generación y comprensión de código (HumanEval, LiveCodeBench en la tabla del base).
- Seguimiento de instrucciones (IFEval) y calidad conversacional evaluada con AlpacaEval 2.0, WildBench y MT-Bench-101.
- Contexto largo: la model card del base reporta evaluación en RULER agregada de 4 a 128 K, aunque el contexto máximo anunciado en esta ficha es de 32 768 tokens.
- Tool calling / function calling: mencionado implícitamente por la inclusión de datos de herramientas en el corpus de calibración, pero no hay confirmación explícita de soporte estructurado en la documentación disponible.
- Soporte de agentes y razonamiento multi-paso (chain-of-thought): también inferido del corpus de calibración, no verificado de forma independiente.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente local de propósito general en estación de trabajo: con `IQ4_XS` o `IQ4_NL` se puede desplegar en Ollama o LM Studio y ejecutar conversaciones de 32 K tokens de contexto sin conexión a la red, usando una sola GPU de consumo.
- Análisis de documentos medianos: 32 768 tokens permiten ingerir informes técnicos, contratos o ficheros de código extensos y hacer preguntas sobre ellos en una sola pasada, manteniendo el contexto conversacional entre preguntas.
- Generación y revisión de código en IDE: el modelo base obtiene 82,3 en HumanEval Pass@1 y 17,8 en LiveCodeBench; la variante cuantizada sirve para autocompletar, refactorizar y explicar fragmentos dentro de un flujo tipo Continue o plugins de llama.cpp.
- Tutoría matemática paso a paso: el base alcanza 83,0 en MATH-500 y 20,0 en AIME 2024, lo que lo hace útil para explicar derivaciones en castellano dentro de un chat con historial persistente.
- Clasificación y etiquetado por lotes con contexto largo: procesar tickets de soporte, reseñas o correos agrupando lotes de hasta 32 K tokens, aprovechando la inferencia offline y la licencia Apache 2.0 para uso comercial.
- Prototipado de agentes y pipelines RAG: al integrarse en llama.cpp u Ollama, se puede exponer un endpoint compatible con OpenAI y engancharlo a herramientas externas mediante plantillas ChatML y el modo `--jinja`.
- Evaluación de investigación: útil como referencia cuantizada de un modelo de 8 B con buenos resultados en CMMLU (83,1) y AlpacaEval 2.0 (51,1) para comparar el impacto de la cuantización `IQ4` frente a K-quants estáticos.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al modelo base antes de cuantizar, copiados de la model card de `internlm/internlm3-8b-instruct`. No se han medido ni publicado resultados sobre los ficheros GGUF de este repositorio.

| Categoría | Benchmark | InternLM3-8B-Instruct | Qwen2.5-7B-Instruct | Llama3.1-8B-Instruct | GPT-4o-mini (propietario) |
|---|---|---|---|---|---|
| General | CMMLU (0-shot) | 83,1 | 75,8 | 53,9 | 66,0 |
| General | MMLU (0-shot) | 76,6 | 76,8 | 71,8 | 82,7 |
| General | MMLU-Pro (0-shot) | 57,6 | 56,2 | 48,1 | 64,1 |
| Razonamiento | GPQA-Diamond (0-shot) | 37,4 | 33,3 | 24,2 | 42,9 |
| Razonamiento | DROP (0-shot) | 83,1 | 80,4 | 81,6 | 85,2 |
| Razonamiento | HellaSwag (10-shot) | 91,2 | 85,3 | 76,7 | 89,5 |
| Razonamiento | KOR-Bench (0-shot) | 56,4 | 44,6 | 47,7 | 58,2 |
| Matemáticas | MATH-500 (0-shot) | 83,0* | 72,4 | 48,4 | 74,0 |
| Matemáticas | AIME2024 (0-shot) | 20,0* | 16,7 | 6,7 | 13,3 |
| Código | LiveCodeBench (2407-2409 Pass@1) | 17,8 | 16,8 | 12,9 | 21,8 |
| Código | HumanEval (Pass@1) | 82,3 | 85,4 | 72,0 | 86,6 |
| Instrucciones | IFEval (Prompt-Strict) | 79,3 | 71,7 | 75,2 | 79,7 |
| Contexto largo | RULER (media 4-128 K) | 87,9 | 81,4 | 88,5 | 90,7 |
| Chat | AlpacaEval 2.0 (LC WinRate) | 51,1 | 30,3 | 25,0 | 50,7 |
| Chat | WildBench (Raw Score) | 33,1 | 23,3 | 1,5 | 40,3 |
| Chat | MT-Bench-101 (1-10) | 8,59 | 8,49 | 8,37 | 8,87 |

El asterisco en MATH-500 y AIME2024 aparece tal cual en la model card original y no se explica en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: con `IQ4_NL` o `IQ4_XS` (cabezales y embeddings a `Q8_0`), el peso de los ficheros ronda los 5 a 6 GB; la VRAM total necesaria con overhead de contexto y buffer KV se sitúa aproximadamente entre 6 y 8 GB. Es una estimación, no un dato verificado en la documentación disponible.
- GPU de gama alta: H100, A100 40/80 GB y L40S ejecutan el modelo con contexto completo de 32 K sin esfuerzo; útiles para servir en vLLM o llama.cpp server con batching.
- GPU de consumo: cabe holgadamente en RTX 4090, RTX 3090 (24 GB), RTX 4080 (16 GB) y, con margen más ajustado, en RTX 4070 Ti Super, RTX 4060 Ti 16 GB y Radeon RX 7900 XTX. Para 32 K de contexto conviene reservar más de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos soportados según la model card). TGI y vLLM no están mencionados explícitamente y requerirían conversión adicional, no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| internlm3-8b-instruct-i1-GGUF (esta ficha) | 8,80 B | 32 768 | Apache 2.0 | Cuantizaciones `IQ4_NL` / `IQ4_XS` con calibración iMatrix `bartowski_v6`; perfil orientado a reparto local. |
| ggufvault/internlm3-8b-instruct-GGUF | 8,80 B | 32 768 | Apache 2.0 | Mismo modelo base, K-quants estáticos `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`. Esquema más predecible y ampliamente probado. |
| Qwen2.5-7B-Instruct | ~7 B | No disponible en la comparativa (el base típicamente 32 K) | Apache 2.0 | Ligeramente mejor en MMLU (76,8 frente a 76,6) y HumanEval (85,4 frente a 82,3); peor en CMMLU, DROP, HellaSwag y chat. |
| Llama3.1-8B-Instruct | 8,03 B | No disponible en la comparativa | Licencia propia de Llama 3, con restricciones de uso comercial | Supera al InternLM3 en RULER (88,5 frente a 87,9), pero queda muy por detrás en CMMLU, HellaSwag, matemáticas y calidad conversacional. |

## Limitaciones y advertencias

- El repositorio es una cuantización de terceros: no hay evaluación independiente del impacto de `IQ4_NL` o `IQ4_XS` sobre el rendimiento del base, y los "eval-results" que menciona la etiqueta no acompañan de mediciones explícitas en la información disponible.
- La tabla de benchmarks de esta ficha es la del modelo original en precisión completa; los resultados reales con cuantización de 4 bits pueden ser algo inferiores, especialmente en tareas sensibles como matemáticas y código.
- Riesgo de alucinación propio de modelos densos de 8 B sin herramientas de verificación; conviene añadir capas de validación en aplicaciones de producción.
- Sesgos desconocidos: la model card no publica análisis de sesgo demográfico ni lista de idiomas soportados oficialmente; el fuerte resultado en CMMLU sugiere buen dominio del chino, pero el comportamiento en castellano no está medido.
- El límite de 32 768 tokens es inferior al rango de 128 K que aparece en la evaluación RULER del base; no se debe asumir que el conjunto de ficheros GGUF soporte ventanas equivalentes a las del checkpoint original.
- Licencia Apache 2.0 del modelo base: permite uso comercial, aunque conviene revisar la licencia aplicable a los ficheros derivados y, en particular, las condiciones del tokenizador o de los datos de calibración usados.
- Repo muy reciente y con escasa tracción pública (836 descargas, 0 likes): no hay señales de comunidad que respalden la estabilidad o la reproducibilidad de la cuantización.
- El etiquetado `custom_code` implica que cargar el modelo con `transformers` puede requerir `trust_remote_code=True`; los ficheros GGUF en cambio solo necesitan un runtime llama.cpp actualizado.
- Los tokens de parada `<|im_end|>` y `<|im_start|>` deben configurarse de forma explícita; omitirlos degrada la calidad conversacional.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/internlm3-8b-instruct-i1-GGUF
- Repositorio del autor (ggufvault): https://huggingface.co/ggufvault
- Variante con K-quants estáticos: https://huggingface.co/ggufvault/internlm3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/internlm/internlm3-8b-instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png

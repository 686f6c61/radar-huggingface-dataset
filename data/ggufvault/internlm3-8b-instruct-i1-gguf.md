# ggufvault/internlm3-8b-instruct-i1-GGUF

## Resumen

`ggufvault/internlm3-8b-instruct-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `internlm/internlm3-8b-instruct`, un transformer causal de 8,80 mil millones de parámetros desarrollado por Shanghai AI Laboratory (InternLM). ggufvault publica aquí la edición i1-GGUF (iMatrix), orientada a despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con especial atención a las cuantizaciones no lineales `IQ4_NL` e `IQ4_XS` y a la protección de los tensores de salida y embeddings en `Q8_0`.

El modelo base emplea la arquitectura `InternLM3ForCausalLM`, una ventana de contexto de 32.768 tokens y plantilla de chat ChatML, y está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia actual radica en la combinación de un tamaño de 8B (desplegable en GPU de consumo) con resultados competitivos frente a Qwen2.5-7B-Instruct y Llama3.1-8B-Instruct en tareas de instrucción, matemáticas y contexto largo.

Esta ficha describe la ficha de cuantización: las cifras de rendimiento corresponden al modelo base antes de cuantizar, no a una evaluación independiente de los ficheros GGUF publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternLM3ForCausalLM (transformer causal denso) |
| Parametros totales | 8.804.241.408 (8,80B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (perfil iMatrix con protección de tensores en Q8_0) |
| Idiomas soportados | no disponible en los metadatos del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp) |

Datos adicionales del repositorio: tamaño total del repo 10,8 GB; pipeline `text-generation`; librería declarada `transformers`; plantilla de chat ChatML (211 caracteres, compatible con `--jinja`); tokens de parada `<|im_end|>` y `<|im_start|>`; etiquetas de razonamiento tipo think no presentes en la información disponible.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 8,80B parámetros con ventana de contexto nativa de 32.768 tokens y arquitectura identificada en el código como `InternLM3ForCausalLM` (requiere `custom_code` en transformers). No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF, DPO o similar para el modelo base; tampoco se documentan innovaciones de atención como attention linear o decodificación especulativa.

El proceso de cuantización sí está documentado: ggufvault generó los ficheros con llama.cpp aplicando cuantizaciones no lineales `IQ*` con iMatrix para el cálculo de importancia de tensores, manteniendo los tensores de salida y embeddings en `Q8_0`. El corpus de calibración es `bartowski_v6`, descrito como un híbrido de chat multi-turno, tool calling, matemáticas con chain-of-thought y código; se compone de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil aplicado es `sota_protect` con la referencia `bartowski_v6`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento general y de sentido común (MMLU, HellaSwag, DROP en la evaluación del base).
- Matemáticas y razonamiento matemático, incluyendo problemas de competición (MATH-500, AIME2024).
- Generación de código y tareas de programación (HumanEval, LiveCodeBench).
- Seguimiento de instrucciones estricto (IFEval) y calidad conversacional (AlpacaEval 2.0, MT-Bench-101).
- Contexto largo hasta 32.768 tokens, útil para documentos extensos y conversaciones con historial amplio.
- Soporte multilingüe: no disponible en los metadatos; el desempeño en CMMLU (chino) del base es notablemente alto, pero no se declara la lista de idiomas.
- Tool calling / function calling: no confirmado explícitamente en la información disponible, aunque el corpus de calibración incluye datos de tool calling.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local: con `IQ4_XS` o `IQ4_NL` se puede ejecutar en una GPU de consumo como RTX 4060 Ti o RTX 4090 mediante llama.cpp u Ollama, ofreciendo autocompletado y explicación de código en entornos con requisitos de privacidad estrictos.
- Atención al cliente multi-turno: la ventana de 32K permite mantener historial extenso de conversaciones y documentación de producto en un mismo prompt, algo relevante para soporte técnico con sesiones largas.
- Resolución de problemas matemáticos paso a paso: el modelo base obtiene 83,0 en MATH-500 (0-shot), por lo que es adecuado para tutores automáticos o generación de soluciones razonadas en entornos educativos.
- Análisis de documentos largos en local: con 32K de contexto se pueden procesar informes, contratos o artículos técnicos en una sola pasada, resumiendo o extrayendo información estructurada sin enviar datos a la nube.
- Integración en pipelines de datos con LM Studio u Open WebUI: los ficheros GGUF listos para `--jinja` permiten desplegar un endpoint compatible con la API de OpenAI en infraestructura propia, útil para prototipado rápido y pruebas de evaluación.
- Destilación de datos sintéticos: al ser Apache 2.0, se puede usar comercialmente para generar datos de entrenamiento o evaluaciones automáticas sin coste de licencia, con una huella de memoria reducida al cuantizar a 4 bits.
- Evaluación comparativa de cuantizaciones: la edición i1-GGUF complementa a los K-quants estándar publicados por el mismo autor, permitiendo comparar calidad de `IQ4_NL` e `IQ4_XS` frente a `Q4_K_M` en las mismas cargas de trabajo.

## Benchmarks y rendimiento

Los resultados disponibles son los del modelo base antes de la cuantización, copiados de la ficha de `internlm/internlm3-8b-instruct`. No hay benchmarks publicados específicos de los ficheros GGUF cuantizados.

| Categoría | Benchmark | InternLM3-8B-Instruct | Qwen2.5-7B-Instruct | Llama3.1-8B-Instruct | GPT-4o-mini (cerrado) |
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
| Contexto largo | RULER (4-128K media) | 87,9 | 81,4 | 88,5 | 90,7 |
| Chat | AlpacaEval 2.0 (LC WinRate) | 51,1 | 30,3 | 25,0 | 50,7 |
| Chat | WildBench (Raw Score) | 33,1 | 23,3 | 1,5 | 40,3 |
| Chat | MT-Bench-101 (1-10) | 8,59 | 8,49 | 8,37 | 8,87 |

\* El asterisco figura en la tabla original del modelo base; no se detalla su significado en la información proporcionada.

## Requisitos de hardware

El tamaño de los pesos cuantizados no aparece desglosado por fichero en la información disponible, pero puede estimarse a partir de los 8,80B parámetros: `IQ4_NL`/`IQ4_XS` rondan 4,5-5 bits efectivos por peso, lo que sitúa la VRAM necesaria en el entorno de 3,5-5 GB para los pesos, más overhead de KV cache (proporcional al contexto usado).

- VRAM estimada para inferencia: ~4-5 GB con `IQ4_XS`/`IQ4_NL` a contexto moderado; crece con el contexto hasta 32K.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. En tarjetas de 8 GB es viable con cuantizaciones 4-bit y contexto recortado.
- GPU de datacenter: A100, H100 y L40S permiten servir muchas peticiones concurrentes o contexto completo de 32K.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos mencionados en la ficha); vLLM y TGI no están confirmados para GGUF en esta información.
- Latencia y throughput: no disponibles; no Obstante, el repo indica compatibilidad con `endpoints_compatible`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Resultados destacados (base) | Disponibilidad GGUF |
|---|---|---|---|---|---|
| InternLM3-8B-Instruct | 8,80B | 32K | Apache 2.0 | MATH-500 83,0; AlpacaEval 51,1 | Sí (esta ficha, i1-GGUF) |
| Qwen2.5-7B-Instruct | ~7,6B (no confirmado en la información) | no disponible | no disponible | MMLU 76,8; HumanEval 85,4 | no disponible en la búsqueda |
| Llama3.1-8B-Instruct | ~8B (no confirmado en la información) | no disponible | no disponible | RULER 88,5; IFEval 75,2 | no disponible en la búsqueda |

La comparativa se limita a las cifras de la tabla del modelo base; los detalles de licencia, contexto y disponibilidad de GGUF de los modelos rivales no estaban en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks corresponden al modelo base sin cuantizar; las cuantizaciones 4-bit (`IQ4_NL`, `IQ4_XS`) pueden degradar ligeramente la calidad, especialmente en tareas matemáticas y de código.
- Riesgo de alucinación no cuantificado: no hay publicados datos específicos de tasas de alucinación del base ni de los GGUF.
- Sesgos: no disponibles; el modelo parece tener un sesgo hacia contenidos en chino e inglés (evidenciado por el rendimiento en CMMLU), pero no se documenta la lista de idiomas.
- Contexto efectivo: aunque el máximo es 32K, el benchmark RULER del base llega hasta 128K y promedia 87,9; no se garantiza el mismo rendimiento a 32K tras cuantizar.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero conviene conservar la atribución correspondiente.
- La carga del modelo requiere `custom_code` en transformers; en llama.cpp/Ollama el formato GGUF ya contiene las definiciones necesarias, pero hay que verificar la versión del runtime para soporte de `IQ4_NL`/`IQ4_XS`.
- La plantilla ChatML con tokens de parada `<|im_end|>` y `<|im_start|>` debe respetarse; configurar mal los stop tokens puede causar salidas truncadas.
- No hay likes ni información de descargas más allá de 1.865 descargas; el repositorio es reciente (actualizado 2026-12-29), por lo que puede carecer de validación comunitaria extensa.
- Precisión de la cuantización iMatrix: el corpus de calibración incluye datos de distintos dominios, pero no hay evaluación independiente publicada de los GGUF concretos.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/ggufvault/internlm3-8b-instruct-i1-GGUF
- Cuantizaciones K-quant estándar del mismo autor: https://huggingface.co/ggufvault/internlm3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/internlm/internlm3-8b-instruct
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Organización InternLM en GitHub: https://github.com/InternLM/InternLM

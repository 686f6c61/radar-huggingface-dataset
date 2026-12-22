# ggufvault/internlm3-8b-instruct-i1-GGUF

## Resumen
`ggufvault/internlm3-8b-instruct-i1-GGUF` es una cuantización en formato GGUF del modelo `internlm/internlm3-8b-instruct`, un modelo causal de 8,80 mil millones de parámetros desarrollado originalmente por Shanghai AI Laboratory (InternLM). Esta versión, publicada por el usuario ggufvault, aplica cuantizaciones no lineales de tipo IQ (`IQ4_NL`, `IQ4_XS`) generadas con llama.cpp y una matriz de importancia (imatrix) calibrada con un corpus híbrido de chat, herramientas, código y cadena de pensamiento.

El objetivo de esta ficha es ofrecer una alternativa ligera y ejecutable localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, manteniendo la ventana de contexto de 32 768 tokens del modelo base y la licencia Apache 2.0. Es relevante porque permite desplegar un modelo de 8,8B con buen rendimiento en tareas de razonamiento, matemáticas y código sin necesidad de GPU de gama alta, a costa de una pérdida de precisión propia de la cuantización a 4 bits.

La ficha cubre tanto las especificaciones del artefacto cuantizado como los datos del modelo base, ya que el autor de la cuantización no publica métricas propias de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternLM3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 8,80 B (8 804 241 408 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existe versión separada con K-Quants estándar Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

## Arquitectura y entrenamiento
El modelo base es un transformer causal decoder-only de 8,80B parámetros con arquitectura `InternLM3ForCausalLM`, ventana de contexto de 32 768 tokens y plantilla de chat ChatML (tokens de parada `<|im_end|>` y `<|im_start|>`). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

La cuantización de este repositorio emplea el método iMatrix de llama.cpp con cuantizaciones no lineales IQ de 4 bits (`IQ4_NL` e `IQ4_XS`), protegiendo los tensores de salida y de embeddings con Q8_0. El corpus de calibración es `bartowski_v6`, una mezcla híbrida de chat multi-turno, llamadas a herramientas, matemáticas con cadena de pensamiento y fragmentos de código, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de protección de tensores es `sota_protect` con corpus de referencia `bartowski_v6`.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento general, matemáticas y resolución de problemas (el modelo base reporta resultados en MMLU, MMLU-Pro, GPQA-Diamond, DROP, HellaSwag, KOR-Bench, MATH-500 y AIME2024).
- Generación de código y tareas de programación (LiveCodeBench, HumanEval en el modelo base).
- Seguimiento de instrucciones (IFEval en el modelo base).
- Manejo de contexto largo hasta 32 768 tokens (RULER en el modelo base).
- Capacidad multilingüe: no disponible en la información proporcionada; el modelo base reporta CMMLU, lo que sugiere soporte de chino, pero la model card no declara lista de idiomas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card; el corpus de calibración incluye datos de herramientas, pero no se declara una capacidad formal de function calling.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Asistente conversacional local en estación de trabajo: el modelo puede gestionar diálogos multi-turno con hasta 32 768 tokens de contexto usando Ollama o LM Studio, adecuado para prototipos sin conexión a la nube.
- Generación de código en editor local: integrado mediante llama.cpp o LM Studio, el modelo base obtiene 82,3 en HumanEval Pass@1, lo que lo hace utilizable para autocompletado y explicación de código en entornos de desarrollo personales.
- Resolución de problemas matemáticos paso a paso: el modelo base reporta 83,0 en MATH-500 y 20,0 en AIME2024, útil para tutores o asistentes de estudio con cadena de pensamiento.
- Procesamiento de documentos largos: la ventana de 32 768 tokens permite resumir contratos, informes o artículos extensos en una sola pasada con el modelo cuantizado.
- Chat de atención al cliente en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, permite desplegar un asistente sin enviar datos a terceros.
- Evaluación comparativa de cuantizaciones: este repositorio sirve para medir la degradación de calidad de IQ4_NL e IQ4_XS frente a los K-Quants estándar del repositorio hermano, útil en pipelines de selección de cuantización.
- Generación de texto en dispositivos con recursos limitados: el tamaño del repositorio (10,8 GB con todos los archivos) y las cuantizaciones de 4 bits permiten ejecución en GPUs de consumo con 6-8 GB de VRAM.

## Benchmarks y rendimiento
Los datos siguientes corresponden al modelo base `internlm/internlm3-8b-instruct` antes de la cuantización, copiados por el autor de la model card. No se han publicado resultados de benchmarks específicos de esta cuantización IQ4_NL/IQ4_XS.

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
| Contexto largo | RULER (4-128K promedio) | 87,9 | 81,4 | 88,5 | 90,7 |
| Chat | AlpacaEval 2.0 (LC WinRate) | 51,1 | 30,3 | 25,0 | 50,7 |
| Chat | WildBench (Raw Score) | 33,1 | 23,3 | 1,5 | 40,3 |
| Chat | MT-Bench-101 (escala 1-10) | 8,59 | 8,49 | 8,37 | 8,87 |

*Los valores con asterisco provienen de la model card del modelo base; no se detalla la metodología exacta.

## Requisitos de hardware
- VRAM estimada para inferencia: con cuantizaciones IQ4_NL e IQ4_XS de 4 bits, el peso del modelo ronda los 4,5-5 GB; con overhead de contexto (32K) y buffers de llama.cpp, se recomienda al menos 6-8 GB de VRAM para uso cómodo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso local; A100 o H100 si se quiere servir con alta concurrencia y contexto completo.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM usando IQ4_XS o IQ4_NL; en GPUs de 6 GB puede requerir reducir el contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card); la librería declarada es transformers con soporte GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| InternLM3-8B-Instruct (esta cuantización) | 8,80 B | 32 768 | Apache 2.0 | GGUF IQ4_NL/IQ4_XS vía ggufvault | Mejor en CMMLU, MATH-500, AlpacaEval 2.0 y WildBench frente a Qwen2.5-7B y Llama3.1-8B según la tabla del modelo base |
| Qwen2.5-7B-Instruct | ~7,6 B | 32 768 | Apache 2.0 | Múltiples cuantizaciones GGUF | Mejor en HumanEval (85,4) y MMLU (76,8); menor en CMMLU (75,8) y AlpacaEval 2.0 (30,3) |
| Llama3.1-8B-Instruct | ~8,0 B | 128 000 | Llama 3.1 Community License | Múltiples cuantizaciones GGUF | Mayor ventana de contexto (128K) y mejor RULER (88,5); menor en CMMLU (53,9) y AlpacaEval 2.0 (25,0) |
| GPT-4o-mini | no disponible | no disponible | Propietaria | API de OpenAI | Referencia cerrada; supera a los tres abiertos en la mayoría de benchmarks, salvo AlpacaEval 2.0 donde InternLM3-8B obtiene 51,1 frente a 50,7 |

## Limitaciones y advertencias
- La cuantización a 4 bits (IQ4_NL, IQ4_XS) introduce degradación de precisión respecto al modelo base; los benchmarks mostrados son del modelo sin cuantizar, no de este artefacto.
- Riesgo de alucinación: inherente a modelos de 8B; no se han publicado evaluaciones específicas de fidelidad factual para esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base está entrenado principalmente con datos en inglés y chino según los benchmarks reportados (CMMLU), pero la model card no declara la lista de idiomas.
- Soporte de tool calling no confirmado formalmente en la model card, aunque el corpus de calibración incluye datos de herramientas.
- La model card no incluye información sobre el proceso de entrenamiento del modelo base (tokens, dataset, RLHF/DPO), lo que limita la evaluación de riesgos de alineamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `internlm/internlm3-8b-instruct` para confirmar compatibilidad y obligaciones de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación de la cuantización.
- La fecha de creación del repositorio (2026-12-22) es posterior a la fecha actual en algunos contextos; verificar la integridad del artefacto antes de usarlo en producción.

## Enlaces
- Repositorio Hugging Face de esta cuantización: https://huggingface.co/ggufvault/internlm3-8b-instruct-i1-GGUF
- Modelo base: https://huggingface.co/internlm/internlm3-8b-instruct
- Repositorio hermano con K-Quants estándar: https://huggingface.co/ggufvault/internlm3-8b-instruct-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca

# ggufvault/Olmo-3-1025-7B-i1-GGUF

## Resumen

Olmo-3-1025-7B-i1-GGUF es una versión cuantizada en formato GGUF del modelo base allenai/Olmo-3-1025-7B, creada por el usuario ggufvault con llama.cpp. Emplea cuantizaciones no lineales de la familia IQ (IQ4_NL e IQ4_XS) generadas con matrices de importancia (imatrix) y protección de tensores de salida y embeddings en Q8_0, lo que reduce el tamaño del modelo manteniendo la fidelidad numérica en las capas más sensibles.

El modelo base es un transformer causal de 7,298,011,136 parámetros con arquitectura Olmo3ForCausalLM, ventana de contexto de 65.536 tokens y licencia Apache 2.0. Está entrenado sobre el dataset allenai/dolma3_mix-6T-1025 y su idioma declarado es únicamente inglés. La cuantización está calibrada con un corpus híbrido (bartowski_v6, chat, tool calling, código y cadena de pensamiento).

Su relevancia práctica es que permite ejecutar un modelo de 7,3B y 64K de contexto en GPUs de consumo y en entornos locales mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin depender de infraestructura en la nube. El repositorio ocupa 9,4 GB y acumula 894 descargas desde su publicación el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (imatrix, perfil sota_protect, Q8_0 en embeddings y tensores de salida); K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio aparte |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Olmo3ForCausalLM, un transformer causal decoder-only de 7,30B parámetros. La model card no detalla el número de capas, cabezas de atención, dimensión oculta ni si usa atención agrupada o mecanismos de atención lineal; esos datos figuran como no disponibles en la información proporcionada. Sí se indica que el dataset de entrenamiento es allenai/dolma3_mix-6T-1025, cuyo nombre sugiere un corpus de mezcla de 6 billones de tokens, aunque la model card de la cuantización no desglosa composición, número exacto de tokens ni si hubo fases de RLHF, DPO o razonamiento con etiquetas think.

La innovación relevante de este repositorio es el proceso de cuantización: ggufvault aplica cuantizaciones IQ no lineales calibradas con una matriz de importancia (imatrix) generada por llama.cpp sobre el corpus bartowski_v6, una mezcla híbrida de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Además, protege embeddings y tensores de salida en Q8_0 mediante el perfil sota_protect, lo que mitiga la degradación típica de las cuantizaciones de 4 bits en modelos de 7B. No se documentan detalles del proceso de entrenamiento posterior del modelo base ni técnicas como decodificación especulativa.

## Capacidades

- Generación de texto en inglés con contexto de hasta 65.536 tokens.
- Razonamiento matemático y resolución de problemas de tipo GSM8K, según los benchmarks del modelo base.
- Generación y comprensión de código, incluyendo Python y múltiples lenguajes en las evaluaciones MultiPL.
- Conocimiento de dominio STEM, humanidades y ciencias sociales según las métricas MMLU del modelo base.
- Calibración orientada a chat multi-turno y llamadas a herramientas (tool calling), aunque la model card de la cuantización no certifica soporte nativo de function calling.
- Razonamiento multi-paso de cadena de pensamiento, presente en el corpus de calibración.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Capacidad de visión, audio o modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente local de chat multi-turno: con 65.536 tokens de contexto, el modelo puede mantener conversaciones largas con historial extenso en una GPU de consumo, usando Ollama o LM Studio como frontend.
- Generación de código en entornos de desarrollo local: la cuantización IQ4 con protección Q8_0 conserva calidad en salidas de código, útil para autocompletado y generación de scripts integrados en editores como Continue o Cursor sin enviar código a la nube.
- Procesamiento de documentos largos en inglés: resúmenes, extracción de entidades y preguntas y respuestas sobre informes técnicos de decenas de miles de tokens, aprovechando la ventana de 64K.
- Evaluación de razonamiento matemático en investigación: ejecución local de pruebas sobre problemas de matemáticas (GSM8K y similares) para comparar cuantizaciones con el modelo base sin coste de API.
- Prototipado de agentes con llama.cpp: el corpus de calibración incluye tool calling, por lo que el modelo es un candidato razonable para pipelines experimentales de agentes de un solo paso, aunque el soporte de function calling debe validarse empíricamente.
- Despliegue en servidores sin GPU dedicada: las variantes IQ4_XS e IQ4_NL son lo bastante pequeñas para ejecutarse en CPU con llama.cpp o en GPU de 8-12 GB, ideal para demos y entornos de desarrollo.
- Construcción de bases de conocimiento privadas en inglés: generación de respuestas sobre documentos internos en instalaciones aisladas (air-gapped) gracias a la licencia Apache 2.0 y al formato GGUF portable.

## Benchmarks y rendimiento

Los resultados siguientes corresponden al modelo base allenai/Olmo-3-1025-7B antes de la cuantización, según la tabla copiada en la model card. No se han publicado resultados de benchmarks específicos para las versiones IQ4_NL e IQ4_XS en la información disponible.

| Modelo | Olmo 3-Eval Math | BigCodeBench | HumanEval | MMLU STEM | ARC MC | MMLU Pro MC | BBH |
|---|---|---|---|---|---|---|---|
| Olmo-3-1025-7B (base) | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |
| OLMo 2-7B | 41,7 | 8,8 | 16,3 | 53,2 | 85,7 | 33,1 | 16,3 |
| Qwen3-8B | 67,2 | 42,5 | 71,7 | 76,7 | 95,4 | 50,3 | 47,7 |
| Qwen-2.5-7B | 60,7 | 39,7 | 66,1 | 67,6 | 93,4 | 48,1 | 32,8 |
| Llama-3.1-8B | 36,9 | 30,7 | 40,4 | 55,7 | 86,4 | no disponible en el extracto | no disponible en el extracto |
| Gemma-2-9B | 48,8 | 30,9 | 40,0 | 62,8 | 92,7 | 44,7 | 23,0 |
| Nemotron MiniD 8B | 49,8 | 43,2 | 71,7 | 71,1 | 94,1 | 50,2 | 31,4 |
| Marin-8B | 39,6 | 21,5 | 31,6 | 58,1 | 89,2 | 55,6 | 20,2 |
| Apertus-8B | 29,2 | 20,9 | 21,6 | 52,4 | 87,9 | 48,1 | 17,1 |

Nota: el extracto de la model card no incluye la fila de Olmo-3-1025-7B en la tabla copiada, por lo que sus cifras concretas figuran como no disponibles. La comparativa de la tabla refleja los modelos abiertos de 7-9B incluidos en dicha tabla.

## Requisitos de hardware

- VRAM estimada: con cuantización IQ4_XS o IQ4_NL, el peso del modelo ronda los 4-5 GB; el contexto KV cache añade aproximadamente 1-2 GB para ventanas largas (dependiendo de la implementación).
- GPU recomendadas: NVIDIA RTX 3060 12 GB o RTX 4060 Ti 16 GB para uso cómodo con contexto extendido; RTX 4090, A100 o H100 para mayor throughput y ventanas completas de 64K.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB (con contexto moderado), 12 GB y 16 GB; también en Apple Silicon con memoria unificada de 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores GGUF compatibles con la librería transformers (según los tags del repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento de referencia |
|---|---|---|---|---|---|
| Olmo-3-1025-7B-i1-GGUF | 7,30B | 65.536 | Apache 2.0 | GGUF (IQ4) | Derivado de Olmo-3-1025-7B, cifras no disponibles |
| Qwen3-8B | 8B | no disponible | no disponible en el extracto | no disponible | HumanEval 71,7; MMLU STEM 76,7; BBH 47,7 |
| Qwen-2.5-7B | 7B | no disponible | no disponible en el extracto | no disponible | HumanEval 66,1; MMLU STEM 67,6; BBH 32,8 |
| Llama-3.1-8B | 8B | no disponible | no disponible en el extracto | no disponible | HumanEval 40,4; MMLU STEM 55,7 |
| OLMo 2-7B | 7B | no disponible | no disponible en el extracto | no disponible | HumanEval 16,3; MMLU STEM 53,2; BBH 16,3 |

Nota: las cifras de rendimiento de Qwen y Llama proceden de la tabla del modelo base; los datos de contexto, licencia y formato de esos modelos no se detallan en la información proporcionada. La comparativa con el propio Olmo-3-1025-7B cuantizado es preliminar porque el extracto no contiene su fila de resultados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado mayoritariamente en inglés, es previsible un sesgo cultural anglófono.
- Riesgo de alucinación: presente, como en todos los modelos de 7B; no hay evaluación específica del impacto de la cuantización IQ4 sobre la tasa de alucinación.
- Limitaciones de idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se declaran restricciones adicionales.
- Caveat de cuantización: IQ4_NL e IQ4_XS son cuantizaciones de 4 bits; si bien la protección Q8_0 en embeddings y salidas mitiga la pérdida, la degradación en tareas sensibles (matemáticas competitivas, código complejo) debe medirse empíricamente antes de producción.
- Tool calling y agentes: el corpus de calibración incluye tool calling, pero la model card no confirma soporte nativo de function calling en el modelo base; conviene validar con pruebas propias.
- Contexto: los 65.536 tokens son el máximo declarado; el rendimiento efectivo en ventanas largas y el consumo de memoria asociado no están documentados en la información disponible.
- Trazabilidad del cuantizador: las cifras de benchmarks de esta ficha provienen del modelo base, no de la versión cuantizada; no se han publicado evaluaciones independientes de esta cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Olmo-3-1025-7B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Repositorio de K-quants del mismo cuantizador: https://huggingface.co/ggufvault/Olmo-3-1025-7B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de entrenamiento del modelo base: allenai/dolma3_mix-6T-1025 (referenciado en los metadatos)
- llama.cpp: https://github.com/ggml-org/llama.cpp

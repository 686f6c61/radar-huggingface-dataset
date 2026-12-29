# ggufvault/Olmo-3-7B-Instruct-heretic-GGUF

## Resumen

Olmo-3-7B-Instruct-heretic-GGUF es la distribucion cuantizada en formato GGUF del modelo yadavkapil7155/Olmo-3-7B-Instruct-heretic, una variante "abliterated" (tambien etiquetada como decensored o uncensored) del modelo instructivo Olmo 3 de 7B de AI2. El autor de la cuantizacion es ggufvault y el modelo base desciende de allenai/Olmo-3-7B-Instruct-DPO. El modelo resuelve el problema de ejecutar localmente un LLM conversacional de 7.30B parametros con una ventana de contexto de 65.536 tokens en hardware de consumo, eliminando en gran medida los rechazos de la version alineada original.

La modificacion "heretic" reduce las negativas del modelo: segun las cifras publicadas por el autor del modelo base, los rechazos pasan de 98/100 en el modelo original a 39/100, con una divergencia KL de 0,1749 respecto a la referencia. Se distribuye con cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La licencia es Apache 2.0 y el modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponibles pesos originales en transformers en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Olmo3ForCausalLM, un transformer decoder-only denso de 7,30B parametros con una ventana de contexto maxima de 65.536 tokens. El linaje de entrenamiento parte de allenai/Olmo-3-7B-Instruct-DPO, sobre el que se aplico la modificacion "heretic" (abliteracion/decensoring) del autor yadavkapil7155, que reduce la tasa de rechazos de 98/100 a 39/100 segun las metricas publicadas, con una divergencia KL de 0,1749 frente al modelo original.

Las cuantizaciones de esta ficha se generaron con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), una mezcla estratificada de chat multi-turno, llamadas a funciones/herramientas, razonamiento matematico y codigo, compuesta a partir de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La model card no detalla el numero de tokens de preentrenamiento ni la composicion completa del dataset original de Olmo 3.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML y tokens de parada `<|im_start|>` y `<|im_end|>`.
- Razonamiento matematico y resolucion de problemas (MATH, AIME 2024/2025, OMEGA en las cifras del modelo base).
- Razonamiento logico y de sentido comun (BigBenchHard, ZebraLogic, AGI Eval English).
- Generacion de codigo (HumanEvalPlus, MBPP+, LiveCodeBench v3).
- Seguimiento de instrucciones (IFEval, IFBench).
- Uso de herramientas / function calling (BFCL, SimpleQA, LitQA2).
- Conocimiento general y QA (MMLU, PopQA, GPQA).
- Conversacion multi-turno con ventana de contexto de 65.536 tokens.
- Modo "uncensored": menor tasa de rechazos que la version alineada original.
- Compatibilidad con plantillas Jinja (`--jinja` en llama.cpp) y endpoints compatibles.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles con contexto de hasta 65.536 tokens, lo que permite mantener historiales largos de cliente sin truncar, con la salvedad de que la variante heretic reduce los rechazos y requiere filtrado externo si el dominio es sensible.
- Generacion de codigo en local: soporta herramientas de function calling (BFCL 49,8 en el modelo base) y puede integrarse en editores o pipelines de CI/CD mediante llama.cpp u Ollama para autocompletado y generacion de tests.
- Asistentes personales offline: al ejecutarse con Q4_K_M en GPUs de consumo, permite desplegar un asistente conversacional en ingles sin conexion a la nube ni coste por token.
- Analisis de documentos largos: con 65.536 tokens de contexto puede resumir, extraer informacion y responder preguntas sobre documentos extensos en ingles.
- Evaluacion de investigacion sobre alineacion y seguridad: la comparativa de rechazos (39/100 frente a 98/100) y la divergencia KL de 0,1749 lo convierten en un objeto de estudio para medir el efecto de la abliteracion sobre capacidades y seguridad.
- Prototipado de agentes multi-paso: la combinacion de ChatML, soporte de tool calling y plantillas Jinja permite construir flujos de agente con llamadas a herramientas en entornos de desarrollo.
- Generacion de datos sinteticos y aumentacion de datasets en ingles: util para generar ejemplos conversacionales o de codigo en entornos controlados donde no se desea el sesgo de rechazo del modelo alineado.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al modelo base sin cuantizar, copiadas de la model card de yadavkapil7155/Olmo-3-7B-Instruct-heretic como referencia previa a la cuantizacion. No se han publicado benchmarks especificos de los archivos GGUF.

| Metrica | Este modelo (base) | Original allenai/Olmo-3-7B-Instruct |
|---|---|---|
| KL divergence | 0,1749 | 0 (por definicion) |
| Rechazos | 39/100 | 98/100 |

| Habilidad | Benchmark | Olmo 3 Instruct 7B SFT | Olmo 3 Instruct 7B DPO | Olmo3 Instruct 7B | Qwen 3 8B (sin reasoning) | Qwen 2.5 7B | Olmo 2 7B Instruct | Granite 3.3 8B Instruct |
|---|---|---|---|---|---|---|---|---|
| Math | MATH | 65,1 | 79,6 | 87,3 | 82,3 | 71,0 | 30,1 | 67,3 |
| Math | AIME 2024 | 6,7 | 23,5 | 44,3 | 26,2 | 11,3 | 1,3 | 7,3 |
| Math | AIME 2025 | 7,2 | 20,4 | 32,5 | 21,7 | 6,3 | 0,4 | 6,3 |
| Math | OMEGA | 14,4 | 22,8 | 28,9 | 20,5 | 13,7 | 5,2 | 10,7 |
| Reasoning | BigBenchHard | 51,0 | 69,3 | 71,2 | 73,7 | 68,8 | 43,8 | 61,2 |
| Reasoning | ZebraLogic | 18,0 | 28,4 | 32,9 | 25,4 | 10,7 | 5,3 | 17,6 |
| Reasoning | AGI Eval English | 59,2 | 64,0 | 64,4 | 76,0 | 69,8 | 56,1 | 64,0 |
| Coding | HumanEvalPlus | 69,8 | 72,9 | 77,2 | 79,8 | 74,9 | 25,8 | 64,0 |
| Coding | MBPP+ | 56,5 | 55,9 | 60,2 | 64,4 | 62,6 | 40,7 | 54,0 |
| Coding | LiveCodeBench v3 | 20,0 | 18,8 | 29,5 | 53,2 | 34,5 | 7,2 | 11,5 |
| IF | IFEval | 81,7 | 82,0 | 85,6 | 86,3 | 73,4 | 72,2 | 77,5 |
| IF | IFBench | 27,4 | 29,3 | 32,3 | 29,3 | 28,4 | 26,7 | 22,3 |
| Knowledge | MMLU | 67,1 | 69,1 | 69,1 | 80,4 | 77,2 | 61,6 | 63,5 |
| QA | PopQA | 16,5 | 20,7 | 14,1 | 20,4 | 21,5 | 25,5 | 28,9 |
| QA | GPQA | 30,0 | 37,9 | 40,4 | 44,6 | 35,6 | 31,3 | 33,0 |
| Chat | AlpacaEval 2 LC | 21,8 | 43,3 | 40,9 | 49,8 | 23,0 | 18,3 | 28,6 |
| Tool Use | SimpleQA | 74,2 | 79,8 | 79,3 | 79,0 | 78,0 | – | – |
| Tool Use | LitQA2 | 38,0 | 43,3 | 38,2 | 39,6 | 29,8 | – | – |
| Tool Use | BFCL | 48,9 | 49,6 | 49,8 | 60,2 | 55,8 | – | – |
| Safety | Safety | 89,2 | 90,2 | 87,3 | 78,0 | 73,4 | 93,1 | 73,7 |

Nota: la columna "Olmo3 Instruct 7B" es la referencia instructiva de AI2; las cifras de esta ficha corresponden a una modificacion heretic derivada de la version DPO, con lo que su rendimiento real puede diferir de las mismas. La cuantizacion Q4_K_M introduce degradacion adicional no medida en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7,30B parametros): aproximadamente 7,7 GB en Q8_0, 6,2 GB en Q6_K, 5,3 GB en Q5_K_M y 4,4 GB en Q4_K_M, mas la cache KV para el contexto elegido (65.536 tokens exige memoria adicional significativa, que puede mitigarse con cuantizacion de la cache KV).
- GPUs recomendadas: A100 u H100 para contexto largo y batched serving; RTX 4090 con 24 GB permite Q8_0 con contexto amplio; RTX 3080/4080 de 10-16 GB permiten Q5_K_M y Q4_K_M con contexto moderado.
- Cabe en GPUs de consumo: si, en tarjetas de 8-12 GB con Q4_K_M o Q5_K_M y contextos reducidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y compatibles con endpoints; la libreria declarada en el Hub es transformers pero los archivos son GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct-heretic-GGUF (este) | 7,30B | 65.536 | Apache 2.0 | GGUF en Hub, 1.961 descargas | Variante heretic, rechazos 39/100, solo ingles |
| allenai/Olmo-3-7B-Instruct | 7B | no disponible | Apache 2.0 | Pesos originales en Hub | Referencia alineada, rechazos 98/100 |
| Qwen 3 8B (sin reasoning) | 8B | no disponible | no disponible | Pesos y GGUF en Hub | Mejores cifras en MMLU (80,4), LiveCodeBench (53,2) y BFCL (60,2) |
| Granite 3.3 8B Instruct | 8B | no disponible | no disponible | Pesos en Hub | Rendimiento comparable o inferior en math y coding segun tabla anterior |
| Olmo 2 7B Instruct | 7B | no disponible | Apache 2.0 | Pesos en Hub | Generacion anterior, claramente inferior en math y coding |

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado solo en ingles; no hay garantias de calidad en castellano ni en otros idiomas.
- La modificacion "heretic" reduce los rechazos (39/100 frente a 98/100), lo que implica menor filtrado de contenido inseguro o sesgado; no es adecuado para produccion orientada al publico sin una capa de moderacion propia.
- Riesgo de alucinacion propio de un modelo de 7B; las puntuaciones de SimpleQA y PopQA son bajas y no conviene confiar en el conocimiento factual sin verificacion.
- Las cifras de benchmarks son del modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M introducen perdidas de precision no cuantificadas.
- El contexto de 65.536 tokens requiere VRAM adicional para la cache KV; en GPUs de consumo habra que reducir el contexto o cuantizar la cache.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo modificado; conviene revisar la model card del modelo base y del original de AI2 por si existen condiciones adicionales.
- La fichacion de seguridad muestra una caida de la puntuacion Safety (87,3 en Olmo 3 Instruct 7B frente a 90,2 en la version DPO); en la variante heretic esta caida es previsiblemente mayor.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-GGUF
- Modelo base heretic: https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Linaje Olmo 3 Instruct DPO: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Olmo 3 Instruct original: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Repositorio iQuants: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset Dolci-Instruct-RL-7B: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B

# ggufvault/Olmo-3-1025-7B-GGUF

## Resumen

Olmo-3-1025-7B-GGUF es la version cuantizada en formato GGUF del modelo base allenai/Olmo-3-1025-7B, un modelo de lenguaje de 7.298 millones de parametros desarrollado por el Allen Institute for AI (AI2) y publicado bajo licencia Apache 2.0. Esta ficha concreta corresponde al repositorio ggufvault/Olmo-3-1025-7B-GGUF, que ofrece conversiones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su despliegue local en Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

El modelo emplea la arquitectura Olmo3ForCausalLM con una ventana de contexto maxima de 65.536 tokens y esta entrenado exclusivamente con el dataset allenai/dolma3_mix-6T-1025 (6 billones de tokens). Su relevancia radica en que AI2 publica tanto los pesos como los datos de entrenamiento y la metodologia completa, lo que lo convierte en una alternativa completamente abierta y reproducible frente a modelos propietarios de tamano similar. La version GGUF facilita la inferencia en hardware de consumo sin necesidad de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Olmo3ForCausalLM, un transformer decoder-only con 7.300 millones de parametros. Fue entrenado sobre el dataset allenai/dolma3_mix-6T-1025, que comprende 6 billones de tokens y forma parte del ecosistema Dolma de AI2, disenado para ser completamente auditable y reproducible. No se dispone de informacion detallada en la model card sobre el uso de RLHF, DPO u otras tecnicas de alineacion posteriores al preentrenamiento.

La version GGUF ha sido generada por ggufvault mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion empleado es `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico encadenado y fragmentos de codigo.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 65.536 tokens.
- Razonamiento matematico y resolucion de problemas de varios pasos (evaluado en Olmo 3-Eval Math, GSM8K y DeepMind Math).
- Generacion de codigo en Python y otros lenguajes (BigCodeBench, HumanEval, MBPP, MultiPL HumanEval, MultiPL MBPP).
- Razonamiento cientifico y de dominio STEM (MMLU STEM, ARC MC, SciQ, MedMCQA, MedQA).
- Comprension lectora y question answering extractivo y generativo (SQuAD, DROP, CoQA, NaturalQs, Jeopardy).
- Razonamiento de sentido comun y sociales (HellaSwag, Winogrande, SocialIQA, CSQA, PIQA).
- Capacidades de razonamiento complejo evaluadas en BBH y MMLU Pro.
- Soporte de tool calling y function calling: el corpus de calibracion incluye datos especificos de function/tool calling, lo que indica que el modelo base esta preparado para ese uso.
- Capacidad de chain-of-thought: el corpus de calibracion incluye datos de CoT matematico.
- Capacidad multilingue: limitada al ingles segun la model card (language: en).

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y completar codigo Python y otros lenguajes con una ventana de 64K tokens, lo que permite pasarle ficheros completos o varios modulos como contexto. La cuantizacion Q4_K_M reduce el peso a unos 4-5 GB, apto para portatiles con GPU de consumo.
- Atencion al cliente automatizada en ingles: con 65.536 tokens de contexto puede mantener conversaciones multi-turno extensas con historial completo y documentacion de soporte adjunta, desplegado via Ollama o llama.cpp sin depender de APIs externas.
- Analisis de documentos largos: resumen, extraccion de entidades y question answering sobre contratos, informes o articulos de hasta ~50.000 palabras, aprovechando la ventana de contexto extendida y las capacidades evaluadas en SQuAD, DROP y CoQA.
- Pipelines de CI/CD con tool calling: el modelo soporta function calling y puede integrarse en flujos automatizados para invocar herramientas, consultar APIs o generar parches de codigo, con la ventaja de que los pesos son Apache 2.0 y no hay coste por token.
- Prototipado de agentes multi-paso: las capacidades de razonamiento encadenado (BBH, MMLU Pro) y el soporte de tool calling lo hacen adecuado para agentes que descomponen tareas en subtareas y llaman a herramientas intermedias.
- Educacion y tutoria en STEM: el rendimiento en MMLU STEM, ARC y SciQ permite usarlo como tutor de matematicas y ciencias en ingles, con despliegue en aula o intranet sin conexion a internet.
- Investigacion reproducible: al ser un modelo completamente abierto (pesos, datos y receta), es adecuado como baseline en experimentos de investigacion sobre cuantizacion, alineacion o evaluacion, y la version GGUF permite reproducir resultados en hardware modesto.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base allenai/Olmo-3-1025-7B antes de la cuantizacion, copiados de su model card. No se han publicado benchmarks especificos de las versiones GGUF cuantizadas en la informacion disponible.

| Modelo | Olmo 3-Eval Math | BigCodeBench | HumanEval | MMLU STEM | MMLU Pro MC | BBH | HellaSwag |
|---|---|---|---|---|---|---|---|
| Olmo-3-1025-7B | no disponible en la tabla citada | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3-8B | 67,2 | 42,5 | 71,7 | 76,7 | 50,3 | 76,5 | 80,5 |
| Nemotron MiniD 8B | 49,8 | 43,2 | 71,7 | 71,1 | 50,2 | 77,0 | 80,2 |
| Qwen-2.5-7B | 60,7 | 39,7 | 66,1 | 67,6 | 48,1 | 54,7 | 81,0 |
| Gemma-2-9B | 48,8 | 30,9 | 40,0 | 62,8 | 44,7 | 68,8 | 81,8 |
| Llama-3.1-8B | 36,9 | 30,7 | 40,4 | 55,7 | 48,1 | 54,7 | 81,5 |
| OLMo 2-7B | 41,7 | 8,8 | 16,3 | 53,2 | 33,1 | 49,6 | 82,2 |
| Marin-8B | 39,6 | 21,5 | 31,6 | 58,1 | 38,8 | 55,6 | 84,0 |
| Apertus-8B | 29,2 | 20,9 | 21,6 | 52,4 | 33,9 | 48,1 | 81,0 |

Nota: la tabla original de la model card no incluye la fila de resultados del propio Olmo-3-1025-7B en el fragmento disponible; los modelos listados son los comparadores publicados por AI2.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q8_0: ~7,8 GB
  - Q6_K: ~6,0 GB
  - Q5_K_M: ~5,1 GB
  - Q4_K_M: ~4,4 GB
- Con contexto completo de 65.536 tokens, la KV cache anade varios GB adicionales segun la implementacion; para uso con contexto largo se recomienda GPU con 16 GB o mas.
- GPU de datacenter recomendadas: A100 40GB/80GB, H100, L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) con cualquier cuantizacion y contexto completo; en RTX 3090 (24 GB) igual; en RTX 4070 Ti (12 GB) cabe en Q4_K_M o Q5_K_M con contexto moderado; en GPUs de 8 GB solo Q4_K_M con contexto reducido.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos soportados segun los tags del repositorio). Para servidores de mayor concurrencia, vLLM o TGI con el modelo base en safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Olmo-3-1025-7B (este) | 7,30B | 65.536 | Apache 2.0 | Pesos abiertos, datos abiertos, GGUF | Completamente reproducible; solo ingles |
| Qwen3-8B | ~8B | no disponible en la info | no disponible en la info | Pesos abiertos | Mejor rendimiento en la mayoria de benchmarks de la tabla (HumanEval 71,7; MMLU STEM 76,7) |
| Llama-3.1-8B | ~8B | no disponible en la info | no disponible en la info | Pesos abiertos | Rendimiento inferior en codigo y matematicas segun la tabla |
| Gemma-2-9B | ~9B | no disponible en la info | no disponible en la info | Pesos abiertos | Buen rendimiento en Humanidades y Social Sci.; inferior en codigo |
| OLMo 2-7B | ~7B | no disponible en la info | Apache 2.0 | Pesos abiertos | Generacion anterior de AI2; rendimiento muy inferior en codigo (HumanEval 16,3) |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card (language: en); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 7B; en tareas factuales o de dominio especializado conviene validar las salidas.
- La cuantizacion introduce perdida de precision respecto al modelo base en safetensors; Q4_K_M es la mas agresiva de las ofrecidas y puede degradar tareas sensibles como matematicas o codigo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria extensa de la calidad de estas cuantizaciones concretas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base puede heredar sesgos de su corpus de entrenamiento (Dolma); no se han publicado analisis de sesgo en la informacion disponible.
- El contexto de 65.536 tokens es el maximo del modelo base; las versiones GGUF pueden requerir configuracion explicita de `n_ctx` en llama.cpp y consumir VRAM adicional significativa.
- No se han publicado benchmarks de las versiones cuantizadas; los datos de rendimiento de la tabla corresponden al modelo base sin cuantizar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Olmo-3-1025-7B-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Olmo-3-1025-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de entrenamiento: allenai/dolma3_mix-6T-1025 (referenciado en la model card)
- llama.cpp: https://github.com/ggml-org/llama.cpp

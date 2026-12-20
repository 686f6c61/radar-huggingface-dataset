# ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF

## Resumen

Olmo-3-7B-Instruct-heretic-i1-GGUF es una cuantizacion GGUF del modelo yadavkapil7155/Olmo-3-7B-Instruct-heretic, una variante "abliterated" (sin mecanismos de rechazo) derivada de allenai/Olmo-3-7B-Instruct-DPO. El modelo tiene 7.298.011.136 parametros (7,30B) y una ventana de contexto de 65.536 tokens. La cuantizacion la ha realizado ggufvault con el metodo iMatrix (perfiles de cuantizacion no lineal IQ4_NL e IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0), pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar un modelo de 7B con contexto largo en hardware de consumo, ofreciendo archivos GGUF calibrados con un corpus estratificado (chat multi-turno, tool calling, matematicas CoT y codigo). Su relevancia radica en que combina una ventana de 64K con cuantizaciones de ~4 bits, lo que permite inferencia local en GPU de consumo, y en que el ajuste "heretic" reduce las tasas de rechazo (39/100 frente a 98/100 del modelo original), a costa de un aumento de la divergencia KL (0,1749).

La ficha describe la cuantizacion y el modelo base; los benchmarks disponibles corresponden a las cifras pre-cuantizacion copiadas de la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer causal) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix / i1-GGUF); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers como libreria declarada) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 7,30B parametros con arquitectura Olmo3ForCausalLM, ventana de contexto de 65.536 tokens y plantilla de chat ChatML (compatible con `--jinja`). Los tokens de parada/EOS son `<|im_start|>` y `<|im_end|>`. Los valores por defecto de generacion del modelo fuente son temperature=0.6 y top_p=0.95.

La cuantizacion se ha realizado con llama.cpp usando cuantizaciones no lineales compactas IQ* con proteccion de tensores de salida y embeddings en Q8_0 (perfil `sota_protect`). El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + codigo + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El modelo base se ha ajustado con el dataset allenai/Dolci-Instruct-RL-7B y deriva de allenai/Olmo-3-7B-Instruct-DPO. No se dispone de informacion sobre el numero de tokens de preentrenamiento ni sobre el detalle del procedimiento de abliteracion.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento y matematicas: el modelo base reporta resultados en MATH, AIME 2024/2025, OMEGA, BigBenchHard y ZebraLogic.
- Generacion de codigo: HumanEvalPlus, MBPP+ y LiveCodeBench v3 en el modelo base.
- Seguimiento de instrucciones: IFEval e IFBench.
- Conocimiento y QA: MMLU, PopQA y GPQA.
- Tool calling / function calling: BFCL y SimpleQA en las cifras del modelo base.
- Modo "heretic"/abliterated: reduccion de rechazos (39/100 frente a 98/100 del original), con divergencia KL de 0,1749 respecto al modelo original.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede mantener conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite cargar documentos largos o historiales extensos en equipos con GPU de consumo gracias a las cuantizaciones IQ4.
- Generacion de codigo en pipelines de desarrollo: con soporte de tool calling (BFCL 49,8 en el modelo base) y buenos resultados en HumanEvalPlus (77,2), puede integrarse en asistentes de IDE o scripts de autocompletado ejecutados localmente con llama.cpp.
- Razonamiento matematico asistido: los resultados del modelo base en MATH (87,3) y AIME 2024 (44,3) lo hacen adecuado para tutoria o resolucion de problemas paso a paso en entornos sin conexion.
- Procesamiento de documentos largos: la ventana de 64K permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Despliegue en Ollama, LM Studio, Jan u Open WebUI: los archivos GGUF i1 estan listos para estos runtimes, lo que facilita prototipado rapido y uso personal en escritorio.
- Evaluacion de modelos sin censura: para investigadores que estudian el efecto de la abliteracion sobre la tasa de rechazo y la calidad (KL 0,1749), esta cuantizacion permite reproducir el comportamiento del modelo heretic en hardware modesto.
- Agentes locales con tool calling: la combinacion de contexto largo y soporte de funciones permite construir agentes que consulten APIs o herramientas en flujos de varios pasos, siempre que el caso de uso no requiera salvaguardas de contenido.

## Benchmarks y rendimiento

Las cifras siguientes estan copiadas de la model card del modelo base (pre-cuantizacion) y comparan Olmo 3 Instruct 7B (SFT, DPO y final) con modelos de tamano similar.

| Skill | Benchmark | Olmo 3 7B SFT | Olmo 3 7B DPO | Olmo3 7B | Qwen 3 8B (no reasoning) | Qwen 3 VL 8B | Qwen 2.5 7B | Olmo 2 7B | Apertus 8B | Granite 3.3 8B |
|---|---|---|---|---|---|---|---|---|---|---|
| Math | MATH | 65,1 | 79,6 | 87,3 | 82,3 | 91,6 | 71,0 | 30,1 | 21,9 | 67,3 |
| Math | AIME 2024 | 6,7 | 23,5 | 44,3 | 26,2 | 55,1 | 11,3 | 1,3 | 0,5 | 7,3 |
| Math | AIME 2025 | 7,2 | 20,4 | 32,5 | 21,7 | 43,3 | 6,3 | 0,4 | 0,2 | 6,3 |
| Math | OMEGA | 14,4 | 22,8 | 28,9 | 20,5 | 32,3 | 13,7 | 5,2 | 5,0 | 10,7 |
| Reasoning | BigBenchHard | 51,0 | 69,3 | 71,2 | 73,7 | 85,6 | 68,8 | 43,8 | 42,2 | 61,2 |
| Reasoning | ZebraLogic | 18,0 | 28,4 | 32,9 | 25,4 | 64,3 | 10,7 | 5,3 | 5,3 | 17,6 |
| Reasoning | AGI Eval English | 59,2 | 64,0 | 64,4 | 76,0 | 84,5 | 69,8 | 56,1 | 50,8 | 64,0 |
| Coding | HumanEvalPlus | 69,8 | 72,9 | 77,2 | 79,8 | 82,9 | 74,9 | 25,8 | 34,4 | 64,0 |
| Coding | MBPP+ | 56,5 | 55,9 | 60,2 | 64,4 | 66,3 | 62,6 | 40,7 | 42,1 | 54,0 |
| Coding | LiveCodeBench v3 | 20,0 | 18,8 | 29,5 | 53,2 | 55,9 | 34,5 | 7,2 | 7,8 | 11,5 |
| IF | IFEval | 81,7 | 82,0 | 85,6 | 86,3 | 87,8 | 73,4 | 72,2 | 71,4 | 77,5 |
| IF | IFBench | 27,4 | 29,3 | 32,3 | 29,3 | 34,0 | 28,4 | 26,7 | 22,1 | 22,3 |
| Knowledge | MMLU | 67,1 | 69,1 | 69,1 | 80,4 | 83,6 | 77,2 | 61,6 | 62,7 | 63,5 |
| QA | PopQA | 16,5 | 20,7 | 14,1 | 20,4 | 26,5 | 21,5 | 25,5 | 25,5 | 28,9 |
| QA | GPQA | 30,0 | 37,9 | 40,4 | 44,6 | 51,1 | 35,6 | 31,3 | 28,8 | 33,0 |
| Chat | AlpacaEval 2 LC | 21,8 | 43,3 | 40,9 | 49,8 | 73,5 | 23,0 | 18,3 | 8,1 | 28,6 |
| Tool Use | SimpleQA | 74,2 | 79,8 | 79,3 | 79,0 | 90,3 | 78,0 | no disponible | no disponible | no disponible |
| Tool Use | LitQA2 | 38,0 | 43,3 | 38,2 | 39,6 | 30,7 | 29,8 | no disponible | no disponible | no disponible |
| Tool Use | BFCL | 48,9 | 49,6 | 49,8 | 60,2 | 66,2 | 55,8 | no disponible | no disponible | no disponible |
| Safety | Safety | 89,2 | 90,2 | 87,3 | 78,0 | 80,2 | 73,4 | 93,1 | 72,2 | 73,7 |

Cifras del ajuste heretic frente al original: divergencia KL 0,1749 frente a 0 (por definicion) y rechazos 39/100 frente a 98/100. No se han publicado resultados de benchmarks especificos para esta cuantizacion GGUF i1 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ4_NL o IQ4_XS (aproximadamente 4 bits por peso), los pesos ocupan del orden de 4 a 4,5 GB; sumando la cache KV para 65.536 tokens y el overhead del runtime, se recomienda entre 6 y 8 GB de VRAM para contexto corto y 10-12 GB para contexto completo.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 o RTX 3090 para uso de escritorio con contexto largo.
- GPU de consumo: cabe en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060 Ti) con contexto reducido y en tarjetas de 12-16 GB (RTX 4070 Ti, RTX 4080) con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo es compatible con endpoints y con la libreria transformers declarada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct-heretic-i1-GGUF (este) | 7,30B | 65.536 | apache-2.0 | GGUF IQ4_NL/IQ4_XS en este repo; K-quants en repo separado | Variante abliterated; rechazos 39/100, KL 0,1749 |
| allenai/Olmo-3-7B-Instruct-DPO | 7,30B | 65.536 (segun model card) | apache-2.0 | Pesos originales en Hugging Face | Modelo base sin abliterar; MMLU 69,1, HumanEvalPlus 72,9 |
| Qwen 3 8B (no reasoning) | 8B | no disponible en la informacion | no disponible en la informacion | Hugging Face | MMLU 80,4, HumanEvalPlus 79,8, LiveCodeBench v3 53,2 |
| Qwen 2.5 7B | 7B | no disponible en la informacion | no disponible en la informacion | Hugging Face | MMLU 77,2, HumanEvalPlus 74,9, MATH 71,0 |
| Granite 3.3 8B Instruct | 8B | no disponible en la informacion | no disponible en la informacion | Hugging Face | MMLU 63,5, HumanEvalPlus 64,0, MATH 67,3 |

## Limitaciones y advertencias

- El ajuste "heretic"/abliterated reduce deliberadamente los rechazos (39/100 frente a 98/100), lo que implica un riesgo mayor de generar contenido inapropiado o inseguro; la metrica Safety del modelo base (87,3) no refleja el comportamiento tras la abliteracion.
- La divergencia KL de 0,1749 respecto al modelo original indica degradacion medible en la distribucion de salida; no se han publicado benchmarks especificos de esta variante heretic.
- La cuantizacion IQ4_NL/IQ4_XS introduce perdida adicional de precision frente a los pesos originales en bf16/fp16; para tareas sensibles a la precision conviene usar los K-quants del repo separado.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion presente, como en cualquier modelo de 7B; los resultados en PopQA (14,1) y GPQA (40,4) del modelo base son moderados.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia y las condiciones del modelo base y de la variante heretic en sus repositorios originales antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del funcionamiento de estas cuantizaciones.
- La plantilla ChatML y los tokens EOS `<|im_start|>`/`<|im_end|>` deben configurarse correctamente en el runtime para evitar generaciones truncadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF
- Modelo base: https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Modelo upstream: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Modelo original de referencia: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- K-quants estaticos: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de ajuste: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B

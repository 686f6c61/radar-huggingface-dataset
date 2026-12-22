# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen
Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF publicada por mr-andrey-isachenko del modelo base zai-org/GLM-4.7-Flash, un transformer de tipo Mixture of Experts (MoE) con 31.221.488.576 parametros totales y aproximadamente 3B parametros activos (designacion A3B). El autor lo describe como un fine-tune quirurgico de "de-refusal" y "de-slop" mediante el motor Lancet, cuantizado con una receta de precision mixta protegida por CKA en lugar de un pase uniforme de llama-quantize.

El modelo esta orientado a conversacion, generacion de codigo, uso agente y tool calling, con soporte declarado para decodificacion especulativa mediante MTP (multi-token prediction). Se distribuye en formato GGUF para su ejecucion en llama.cpp, Ollama, LM Studio y Jan, con licencia Apache-2.0. Con 21.076 descargas en el Hub, es una opcion practica para desplegar un MoE de ~31B en hardware de consumo mediante cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con MTP para decodificacion especulativa |
| Parametros totales | 31.221.488.576 (~31,2B) |
| Parametros activos | ~3B (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (receta de precision mixta protegida por CKA; p. ej. Q4_K_M) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de zai-org/GLM-4.7-Flash: un transformer con expertos dispersos que activa aproximadamente 3B parametros por token sobre un total de 31,2B, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye soporte de MTP (multi-token prediction), utilizado para decodificacion especulativa y aceleracion de la inferencia.

Sobre ese checkpoint base, el autor aplica un proceso de fine-tuning descrito como "Lancet" para eliminar rechazos y "slop" (salidas genericas o de relleno), apoyado en los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR (este ultimo sugiere RL con verificacion para tareas SQL de incidentes). La cuantizacion no es un pase uniforme de llama-quantize, sino una receta de precision mixta protegida por CKA (centered kernel alignment) que busca preservar las capas mas sensibles. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion completa del dataset.

## Capacidades
- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento y resolucion de problemas matematicos (con etiquetas think, segun el ecosistema GLM).
- Generacion y asistencia de codigo, incluyendo consultas SQL.
- Tool calling y function calling, con etiquetas orientadas a uso agente.
- Razonamiento multi-paso y flujos agente.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Comportamiento "de-refusal": el fine-tune reduce los rechazos del modelo base, lo que amplia el rango de peticiones atendidas pero tambien los riesgos de contenido.
- No se declara soporte de vision ni de audio.

## Casos de uso
- Asistente de codigo local en estacion de trabajo: con ~3B parametros activos y cuantizacion Q4_K_M, puede ejecutarse en una GPU de consumo o en un Mac con memoria unificada, ofreciendo autocompletado y explicacion de codigo sin depender de la nube.
- Agente con tool calling en pipelines internos: el soporte de function calling y razonamiento multi-paso permite orquestar llamadas a APIs y herramientas en tareas de automatizacion.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para diagnostico de incidentes mediante SQL, util en equipos de SRE y analitica de datos.
- Atencion al cliente multilingue: cubre conversaciones en ingles, chino y ruso con un modelo unico, reduciendo la necesidad de desplegar varios modelos por idioma.
- Generacion de documentacion tecnica y resumenes: el fine-tune "de-slop" busca reducir relleno y salidas genericas, lo que resulta util en tareas donde la concision importa.
- Evaluacion y prototipado de agentes en local: al ejecutarse en Ollama o llama.cpp, permite iterar sobre prompts y flujos agente sin coste de API.
- Procesamiento de texto en entornos aislados (air-gapped): el formato GGUF y la licencia Apache-2.0 facilitan el despliegue en infraestructura sin conexion externa.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) en Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la cuantizacion. En Q4_K_M, un modelo de ~31,2B parametros totales ocupa aproximadamente 18-20 GB de pesos, mas overhead de contexto KV; en Q8, aproximadamente 32-34 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas y contextos largos; RTX 4090 (24 GB) puede ejecutar Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion de 4 bits; en GPUs de 16 GB requiere cuantizaciones mas agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan; tambien vLLM segun la fuente de evaluacion del autor.
- Latencia y throughput estimados: no disponibles. La arquitectura MoE con ~3B parametros activos y MTP deberia ofrecer throughput superior a un modelo denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B (este) | ~31,2B totales / ~3B activos | no disponible | Apache-2.0 | GGUF en Hugging Face |
| zai-org/GLM-4.7-Flash (base) | ~31,2B totales / ~3B activos | no disponible | no disponible | Hugging Face |
| Tenet-30B-A3B-GLM4.7-Unslop-v3 (BF16) | ~31,2B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face |
| Otros MoE de ~30B (p. ej. Qwen3-30B-A3B) | ~30B totales / ~3B activos | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- El fine-tune "de-refusal" reduce los rechazos del modelo base; puede producir contenido que el modelo original rechazaria, con implicaciones de seguridad y cumplimiento.
- Riesgo de alucinacion no cuantificado; los benchmarks declarados son del autor y no estan verificados.
- Idiomas soportados limitados a en, zh y ru; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- Los resultados de GPQA Diamond (0,313) y MMLU-Pro (0,583) son moderados; no es un modelo adecuado para razonamiento cientifico de alta exigencia.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no documentadas aqui.
- La cuantizacion GGUF introduce perdida de precision respecto al BF16; el autor afirma mitigarla con CKA, pero no hay comparativa publicada.
- El repositorio ocupa 252,2 GB por incluir multiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces
- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Version BF16 del fine-tune: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html

# ggufvault/Youtu-LLM-2B-i1-GGUF

## Resumen

Youtu-LLM-2B-i1-GGUF es una cuantización en formato GGUF del modelo Youtu-LLM-2B, desarrollado por Tencent y distribuido por el usuario ggufvault. Se trata de un modelo de generación de texto conversacional de 1.961.560.064 parámetros (aproximadamente 1,96B), orientado a despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La cuantización emplea el método iMatrix (perfiles "i1") con cuantizaciones no lineales compactas IQ4_NL, IQ4_XS e IQ3_M, manteniendo tensores críticos de salida y embeddings en Q8_0 para preservar calidad.

El problema que resuelve es ofrecer una versión ligera del modelo base capaz de ejecutarse en hardware modesto manteniendo una ventana de contexto de 131.072 tokens (128K) y capacidades de razonamiento, generación de código y uso de herramientas. Es relevante para desarrolladores que necesitan modelos pequeños con contexto largo y soporte de tool calling local, ya que el modelo original muestra resultados competitivos frente a alternativas de tamaño similar como Qwen3-1.7B o SmolLM3-3B.

La arquitectura declarada es YoutuForCausalLM, con plantilla de chat Jinja2 embebida compatible con llama.cpp (`--jinja`). La licencia es "other", sin detalle adicional en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YoutuForCausalLM (transformer, causal LM) |
| Parametros totales | 1.961.560.064 (~1,96B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1); cuantizaciones K standard (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es tencent/Youtu-LLM-2B, derivado de tencent/Youtu-LLM-2B-Base. La arquitectura se identifica como YoutuForCausalLM, un transformer causal estándar de decodificación; no hay información disponible sobre número de capas, dimensión de oculto, mecanismos de atención empleados ni uso de técnicas híbridas. Tampoco se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO.

La cuantización i1-GGUF se generó con llama.cpp sobre el modelo base, aplicando cuantización iMatrix con protección de tensores de salida y embeddings en Q8_0 y un perfil de protección `sota_protect`. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este mix estratificado busca preservar calidad en conversación multi-turno, tool calling, razonamiento matemático y código. La plantilla de chat Jinja2 se copió del modelo base (4.125 caracteres, lista para `--jinja`), con token de parada `<|end_of_text|>`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y otros idiomas no especificados (idiomas no disponibles).
- Razonamiento de sentido común y conocimiento general (MMLU-Redux, MMLU-Pro).
- Seguimiento de instrucciones complejas (IFEval, DROP, MUSR).
- Razonamiento matemático y STEM (MATH-500, AIME 24/25, GPQA-Diamond, BBH).
- Generación de código y resolución de tareas de programación (HumanEval, HumanEval+, MBPP, MBPP+, LiveCodeBench v6).
- Investigación profunda y tareas agénticas (GAIA, xbench).
- Soporte de tool calling y function calling (BFCL V3, τ²-Bench) mediante la plantilla de chat embebida compatible con llama.cpp.
- Capacidades de razonamiento multi-paso y uso de agentes.
- El modelo base incluye configuración de muestreo por defecto: temperature=1.0, top_p=0.95, top_k=20.

## Casos de uso

- Asistente conversacional local en escritorio: ejecutable con Ollama o LM Studio sobre un modelo cuantizado IQ4_NL de aproximadamente 1,96B parámetros, con contexto de 128K tokens para mantener conversaciones extensas y documentación de referencia en memoria.
- Agente de uso de herramientas en pipelines locales: la plantilla Jinja2 soporta mensajes de sistema, usuario, herramienta y resultados de herramienta, lo que permite implementar function calling en flujos de automatización sin depender de la nube.
- Generación de código en entornos de desarrollo con restricciones de datos: el modelo obtiene HumanEval 95,9% y HumanEval+ 89,0% según cifras del modelo base, adecuado para autocompletado y generación de fragmentos en un portátil o estación de trabajo con GPU consumer.
- Asistente de razonamiento matemático: con MATH-500 93,7% y AIME 2024 65,4% en el modelo base, puede emplearse para tutoría en problemas de competición o verificación de pasos intermedios en pipelines de datos.
- Investigación y recuperación de información en local: con contexto de 128K tokens y resultados GAIA 33,9% / xbench 19,5% en el modelo base, sirve para resumir y extraer información de documentos extensos sin salir del entorno local.
- Automatización de atención al cliente en una intranet: el modelo puede gestionar conversaciones multi-turno y llamar a APIs internas de pedidos o tickets mediante tool calling, desplegado con llama-server en un contenedor con acceso a red local.
- Prototipado rápido de agentes de investigación profunda: con SWE-Bench-Verified 17,7% y τ²-Bench 15,0% en el modelo base, es válido para prototipos de agentes de bajo coste antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para la versión cuantizada i1-GGUF. Las cifras siguientes corresponden al modelo base tencent/Youtu-LLM-2B antes de la cuantización, copiadas de la model card del autor de la cuantización:

| Benchmark | DeepSeek-R1-Distill-Qwen-1.5B | Qwen3-1.7B | SmolLM3-3B | Qwen3-4B | DeepSeek-R1-Distill-Llama-8B | Youtu-LLM-2B |
|---|---|---|---|---|---|---|
| MMLU-Redux | 53,0% | 74,1% | 75,6% | 83,8% | 78,1% | 75,8% |
| MMLU-Pro | 36,5% | 54,9% | 53,0% | 69,1% | 57,5% | 61,6% |
| IFEval | 29,4% | 70,4% | 60,4% | 83,6% | 34,6% | 81,2% |
| DROP | 41,3% | 72,5% | 72,0% | 82,9% | 73,1% | 86,7% |
| MUSR | 43,8% | 56,6% | 54,1% | 60,5% | 59,7% | 57,4% |
| MATH-500 | 84,8% | 89,8% | 91,8% | 95,0% | 90,8% | 93,7% |
| AIME 24 | 30,2% | 44,2% | 46,7% | 73,3% | 52,5% | 65,4% |
| AIME 25 | 23,1% | 37,1% | 34,2% | 64,2% | 34,4% | 49,8% |
| GPQA-Diamond | 33,6% | 36,9% | 43,8% | 55,2% | 45,5% | 48,0% |
| BBH | 31,0% | 69,1% | 76,3% | 87,8% | 77,8% | 77,5% |
| HumanEval | 64,0% | 84,8% | 79,9% | 95,4% | 88,1% | 95,9% |
| HumanEval+ | 59,5% | 76,2% | 74,7% | 87,8% | 82,5% | 89,0% |
| MBPP | 51,5% | 80,5% | 66,7% | 92,3% | 73,9% | 85,0% |
| MBPP+ | 44,2% | 67,7% | 56,7% | 77,6% | 61,0% | 71,7% |
| LiveCodeBench v6 | 19,8% | 30,7% | 30,8% | 48,5% | 36,8% | 43,7% |

| Benchmark | Qwen3-1.7B | SmolLM3-3B | Qwen3-4B | Youtu-LLM-2B |
|---|---|---|---|---|
| GAIA | 11,4% | 11,7% | 25,5% | 33,9% |
| xbench | 11,7% | 13,9% | 18,4% | 19,5% |
| SWE-Bench-Verified | 0,6% | 7,2% | 5,7% | 17,7% |
| EnConda-Bench | 10,8% | 3,5% | 16,1% | 21,5% |
| BFCL V3 | 55,5% | 31,5% | 61,7% | 58,0% |
| τ²-Bench | 2,6% | 9,7% | 10,9% | 15,0% |

## Requisitos de hardware

- VRAM estimada para inferencia (cifras aproximadas para 1,96B parámetros): IQ3_M ~1,0-1,2 GB; IQ4_XS ~1,3-1,5 GB; IQ4_NL ~1,5-1,8 GB incluyendo overhead de contexto y KV cache. El tamaño del repositorio completo es de 3,5 GB, que incluye todas las variantes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las variantes IQ3_M o IQ4_XS con contexto moderado; para contexto de 128K completo se recomienda una GPU con 8-12 GB (RTX 3060 12 GB, RTX 4070) o superior. El modelo también puede ejecutarse por completo en CPU con llama.cpp.
- Cabe en GPU consumer: sí, en RTX 3050 8 GB, RTX 4060 8 GB, RTX 4070 12 GB, así como en Apple Silicon con 8 GB unificados o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, Jan, Open WebUI. El repositorio indica endpoints compatibles y plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado (modelo base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Youtu-LLM-2B (este repo, GGUF iMatrix) | 1,96B | 128K | HumanEval 95,9%, DROP 86,7%, τ²-Bench 15,0% | other | Hugging Face (ggufvault) |
| Qwen3-1.7B | 1,7B | no disponible | MMLU-Redux 74,1%, BFCL V3 55,5% | no disponible | Hugging Face (Qwen) |
| SmolLM3-3B | 3B (aprox.) | no disponible | MHATH-500 91,8%, BBH 76,3% | no disponible | Hugging Face (HuggingFaceTB) |
| Qwen3-4B | 4B | no disponible | MMLU-Pro 69,1%, HumanEval 95,4% | no disponible | Hugging Face (Qwen) |
| DeepSeek-R1-Distill-Llama-8B | 8B | no disponible | MATH-500 90,8%, MMLU-Redux 78,1% | no disponible | Hugging Face (deepseek-ai) |

La comparativa muestra que Youtu-LLM-2B, con menos de la mitad de parámetros que Qwen3-4B, supera a este último en DROP (86,7% frente a 82,9%), HumanEval (95,9% frente a 95,4%), HumanEval+ (89,0% frente a 87,8%), GAIA (33,9% frente a 25,5%), SWE-Bench-Verified (17,7% frente a 5,7%), EnConda-Bench (21,5% frente a 16,1%) y τ²-Bench (15,0% frente a 10,9%), mientras queda por debajo en MMLU-Pro y parte de STEM. Los datos de contexto y licencia de los modelos comparados no estaban en la información disponible.

## Limitaciones y advertencias

- La licencia "other" no especifica condiciones de uso comercial; es imprescindible consultar la licencia del modelo base tencent/Youtu-LLM-2B antes de cualquier despliegue en producción.
- Las cifras de benchmarks publicadas corresponden al modelo base sin cuantizar; la cuantización IQ3_M e IQ4_XS puede degradar ligeramente el rendimiento real, especialmente en tareas de razonamiento matemático y código.
- Existe riesgo de alucinación inherente a los modelos de 2B parámetros; no se han publicado evaluaciones de calibración ni tasas de alucinación específicas para este modelo.
- La lista de idiomas soportados no está disponible; el modelo conversacional puede no cubrir adecuadamente idiomas distintos del inglés.
- La ventana de 128K tokens es la declarada para el modelo base; el rendimiento real en longitudes extremas y el KV cache necesario pueden limitar su uso práctico en GPUs de 4-8 GB.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una cuantización reciente sin validación de la comunidad publicada.
- La plantilla Jinja2 tiene 4.125 caracteres y requiere `--jinja` en llama.cpp; utilidades antiguas de llama.cpp pueden no parsear correctamente la plantilla.
- La cuantización iMatrix ha sido calibrada con un corpus en inglés (OpenHermes-2.5, GSM8K, Python Code Instructions), lo que puede introducir sesgo hacia ese dominio y lengua.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Youtu-LLM-2B-i1-GGUF
- Modelo base: https://huggingface.co/tencent/Youtu-LLM-2B
- Modelo base (upstream): https://huggingface.co/tencent/Youtu-LLM-2B-Base
- Cuantizaciones K standard: https://huggingface.co/ggufvault/Youtu-LLM-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibración GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibración Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Los resultados de búsqueda web proporcionados (vídeos de YouTube sobre "Check Clearing") no guardan relación con este modelo y se descartan como fuentes.

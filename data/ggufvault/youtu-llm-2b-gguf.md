# ggufvault/Youtu-LLM-2B-GGUF

## Resumen
Youtu-LLM-2B-GGUF es la conversion a formato GGUF del modelo Youtu-LLM-2B de Tencent, realizada por ggufvault mediante llama.cpp. Se distribuye en cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y esta pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base es un modelo conversacional de 1,96 mil millones de parametros con arquitectura `YoutuForCausalLM` y una ventana de contexto de 131.072 tokens.

El problema que resuelve es doble: ofrece un modelo compacto (2B) con capacidades de razonamiento, codigo, matemticas y uso de herramientas tipicas de modelos mucho mas grandes, y lo empaqueta en GGUF para que pueda ejecutarse en hardware de consumo. Es relevante porque combina un contexto de 128K con un tamano que cabe en tarjetas graficas modestas, algo poco habitual en la categoria de modelos de 2B.

El repositorio pesa 6,6 GB e incluye los pesos cuantizados junto con la plantilla de chat Jinja2 del modelo base, lista para usarse con `--jinja`. La licencia es "other", heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YoutuForCausalLM (transformer de causal language model) |
| Parametros totales | 1.961.560.064 (1,96B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de tencent/Youtu-LLM-2B) |
| Formato de pesos | GGUF |

Otros datos del repositorio:

| Parametro | Valor |
|---|---|
| Modelo base | tencent/Youtu-LLM-2B (lineage: tencent/Youtu-LLM-2B-Base) |
| Cuantizado por | ggufvault |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 6,6 GB |
| Plantilla de chat | Jinja2 copiada del tokenizer del base (4.125 caracteres, compatible con --jinja) |
| Sampling por defecto | temperature=1.0, top_p=0.95, top_k=20 |
| Token EOS | `<\|end_of_text\|>` |
| Corpus de calibracion | bartowski_v6 (chat + tool + code + CoT) |

## Arquitectura y entrenamiento
El modelo base usa la arquitectura `YoutuForCausalLM`, un transformer decoder-only de causal language modeling con 1,96B de parametros y ventana de contexto de 131.072 tokens. Esta ficha corresponde a una version cuantizada: no se ha entrenado de nuevo, se han convertido los pesos del modelo base a GGUF mediante llama.cpp.

La cuantizacion emplea K-Quants estaticos con calibracion sobre el corpus bartowski_v6 (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidiominio de chat multirroundo, function/tool calling, razonamiento matematico con cadena de pensamiento y codigo. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento del modelo base ni sobre proceso de RLHF/DPO.

## Capacidades
- Generacion de texto conversacional en formato chat, con plantilla Jinja2 embebida y modo `--jinja` en llama.cpp.
- Razonamiento de sentido comun y conocimiento general (evaluado en MMLU-Redux, MMLU-Pro, BBH).
- Razonamiento matematico de alto nivel: MATH-500, AIME 24 y AIME 25, con indicios de modo de pensamiento escalonado segun los benchmarks del modelo base.
- Generacion y resolucion de codigo: HumanEval y HumanEval+ superiores al 89%, MBPP, LiveCodeBench v6.
- Soporte de function/tool calling, evaluado con BFCL V3 y τ²-Bench.
- Capacidades de agente y razonamiento multietapa, evaluadas en GAIA, xbench, SWE-Bench-Verified y EnConda-Bench.
- Ventana de contexto larga de 128K tokens para conversaciones multiturno y documentos extensos.
- Descarga en varios niveles de cuantizacion para adaptar calidad y tamanio de memoria.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idiomas soportados: no disponible en la informacion proporcionada (no se indican idiomas oficiales).

## Casos de uso
- Asistente local en portatil o sobremesa: con cuantizacion Q4_K_M el modelo ocupa alrededor de 1,2-1,5 GB, lo que permite ejecutarlo en Ollama o LM Studio en equipos con 8-16 GB de RAM y sin GPU dedicada, gestionando conversaciones multiturno.
- Generacion de codigo integrada en IDE: la plantilla de chat y las capacidades de codigo (HumanEval 95,9%) lo hacen apto para autocompletado, explicacion de fragmentos y generacion de tests en pipelines locales con llama.cpp sin exponer codigo a la nube.
- Agentes con tool calling: los resultados en BFCL V3 (58,0%) y τ²-Bench (15,0%) permiten usarlo como cerebro de agentes que llaman a APIs o funciones, siempre con validacion y limites en produccion.
- Analisis de documentos largos: gracias a la ventana de 131.072 tokens, puede cargar contratos, informes o expedientes completos en una sola pasada para preguntas y resumenes, combinado con llama-server.
- Investigacion automatica y web (deep research): los resultados en GAIA (33,9%) y xbench (19,5%) lo hacen util como modulo de razonamiento en pipelines de busqueda y sintesis multietapa.
- Educacion y tutoria de matematicas: con MATH-500 de 93,7% y resultados notables en AIME, sirve para resolver problemas paso a paso y explicar procedimientos en un entorno privado.
- Prototipado de chatbots de atencion al cliente: la plantilla de chat compatible con Ollama permite montar un asistente multichannel local para pruebas antes de escalar a un modelo mayor.

## Benchmarks y rendimiento
Los siguientes datos corresponden al modelo base `tencent/Youtu-LLM-2B` copiados tal cual de la model card del repositorio cuantizado (cifras de referencia pre-cuantizacion). No hay benchmarks especificos del modelo cuantizado.

| Benchmark | DeepSeek-R1-Distill-Qwen-1.5B | Qwen3-1.7B | SmolLM3-3B | Qwen3-4B | DeepSeek-R1-Distill-Llama-8B | Youtu-LLM-2B |
|---|---:|---:|---:|---:|---:|---:|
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
| GAIA | no disponible | 11,4% | 11,7% | 25,5% | no disponible | 33,9% |
| xbench | no disponible | 11,7% | 13,9% | 18,4% | no disponible | 19,5% |
| SWE-Bench-Verified | no disponible | 0,6% | 7,2% | 5,7% | no disponible | 17,7% |
| EnConda-Bench | no disponible | 10,8% | 3,5% | 16,1% | no disponible | 21,5% |
| BFCL V3 | no disponible | 55,5% | 31,5% | 61,7% | no disponible | 58,0% |
| τ²-Bench | no disponible | 2,6% | 9,7% | 10,9% | no disponible | 15,0% |

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q8_0: aproximadamente 2,1-2,3 GB.
  - Q6_K: aproximadamente 1,7-1,9 GB.
  - Q5_K_M: aproximadamente 1,5-1,7 GB.
  - Q4_K_M: aproximadamente 1,2-1,5 GB.
- Overhead adicional de KV cache para contexto de 128K: crece de forma proporcional al contexto; para ventanas muy largas el consumo de memoria puede superar ampliamente el de los pesos, por lo que en consumer GPU conviene limitar el contexto a 8K-32K.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia; en entornos sin GPU se ejecuta en CPU.
- Cabe en GPU de consumo: si, en Q4_K_M con contexto moderado cabe en GPUs de 4-6 GB de VRAM; en Q8_0 necesita al menos 4 GB libres.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, tal como indica la model card. Tambien es accesible desde transformers cargando el GGUF via llama.cpp bindings.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Youtu-LLM-2B (base) | 1,96B | 128K | other | Hugging Face | HumanEval 95,9%, MMLU-Pro 61,6%, GAIA 33,9% |
| Youtu-LLM-2B-GGUF | 1,96B | 128K | other | GGUF (son los pesos cuantizados del base) | Depende de la cuantizacion (Q8_0 practicamente sin perdida; Q4_K_M ligera degradacion) |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | MMLU-Redux 74,1%, BFCL V3 55,5%, HumanEval 84,8% |
| Qwen3-4B | 4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | MMLU-Redux 83,8%, MATH-500 95,0%, BFCL V3 61,7% |
| SmolLM3-3B | 3B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | MMLU-Redux 75,6%, BBH 76,3% |
| DeepSeek-R1-Distill-Llama-8B | 8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | MATH-500 90,8%, MMLU-Redux 78,1% |

Youtu-LLM-2B destaca en la categoria de 2B por sus resultados en codigo (HumanEval 95,9% frente a 84,8% de Qwen3-1.7B), razonamiento profundo de agentes (GAIA 33,9% frente a 11,4-25,5% de modelos mas grandes) y SWE-Bench-Verified (17,7%), con un contexto de 128K. No se han publicado en esta ficha los datos de contexto ni licencia de los modelos comparados.

## Limitaciones y advertencias
- Licencia `other`: no es una licencia estandar como Apache 2.0 o MIT; antes de uso comercial hay que revisar los terminos de la licencia de `tencent/Youtu-LLM-2B` y `tencent/Youtu-LLM-2B-Base`, que no se detallan en la informacion disponible.
- Idiomas soportados no disponibles: no se indica que idiomas estan cubiertos oficialmente, lo que supone un riesgo para aplicaciones multilingues.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado sobre datos web cabe esperar sesgos similares a la categoria.
- Riesgo de alucinacion: como modelo generativo de texto, puede producir afirmaciones falsas, especialmente en tareas sin contexto verificable; los resultados de GAIA (33,9%) indican que aun falla un porcentaje alto de tareas de investigacion profunda.
- Degradacion por cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M suponen una perdida de calidad frente al modelo base no cuantizado; los benchmarks publicados son del base pre-cuantizacion, no del GGUF.
- Contexto de 128K en la practica: para ventanas muy largas el KV cache consume mucha memoria y puede reducir la velocidad; en hardware de consumo convoyiene limitar el contexto.
- Modelo base en desarrollo: la ficha tiene solo 0 descargas y 0 likes; el repositorio es muy reciente, por lo que conviene verificar la integridad y la reproducibilidad de las cuantizaciones.
- Plantilla de chat compleja: la plantilla Jinja2 del tokenizer es extensa (más de 4.000 caracteres); hay que usar `--jinja` en llama.cpp para evitar errores de formateo en tool calling.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Youtu-LLM-2B-GGUF
- Modelo base: https://huggingface.co/tencent/Youtu-LLM-2B
- Modelo base (Checkpoint base): https://huggingface.co/tencent/Youtu-LLM-2B-Base
- Repositorio iQuants alternativo: https://huggingface.co/ggufvault/Youtu-LLM-2B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Datasets de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5 , https://huggingface.co/datasets/openai/gsm8k , https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca

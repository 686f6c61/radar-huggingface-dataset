# ggufvault/SmolLM3-3B-i1-GGUF

## Resumen

SmolLM3-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo SmolLM3-3B de Hugging Face (HuggingFaceTB), preparada por el usuario ggufvault mediante llama.cpp con cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) calibradas con un corpus de tipo iMatrix. El modelo base es un transformer causal de 3.075 millones de parametros (3,08B) con una ventana de contexto maxima de 65.536 tokens, disenado para generacion de texto conversacional y razonamiento en un formato compacto apto para equipos de consumo.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 3B con contexto de 64K en hardware modesto (portatiles, GPUs de gama media o incluso CPU) usando Ollama, llama.cpp, LM Studio, Jan o Open WebUI. La cuantizacion IQ reduce el peso del modelo manteniendo tensores criticos (embeddings y salida) en Q8_0, lo que mitiga la perdida de calidad tipica de las cuantizaciones agresivas. El modelo soporta ocho idiomas (ingles, frances, espanol, italiano, portugues, chino, arabe y ruso) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion Q8_0 en embeddings y capa de salida) |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B emplea la arquitectura SmolLM3ForCausalLM, un transformer causal denso de 3,08B parametros. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base; esos datos corresponden a la publicacion original de HuggingFaceTB, no incluida en la informacion disponible. La plantilla de chat es ChatML (compatible con Qwen y con modo thinking), copiada del modelo base, con 5.472 caracteres y soporte para `--jinja` en llama.cpp.

La cuantizacion se ha realizado con llama.cpp usando un perfil de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), que combina el corpus `calibration_datav5.txt` de Bartowski con `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo es una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico (chain-of-thought) y codigo, lo que busca preservar el rendimiento en esas tareas tras la cuantizacion. Los tensores de embedding y de salida se mantienen en Q8_0 (`sota_protect`) para reducir el impacto de la cuantizacion no lineal IQ.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y conocimiento general (evaluado en HellaSwag, ARC, MMLU, CommonsenseQA, PIQA, BoolQ).
- Matematicas y codigo (evaluado en GSM8K, MATH, HumanEval+, MBPP+).
- Contexto largo de hasta 65.536 tokens (evaluado en Ruler 32k, 64k y 128k).
- Soporte multilingue en ocho idiomas: ingles, frances, espanol, italiano, portugues, chino, arabe y ruso.
- Compatibilidad con tool calling / function calling segun la plantilla ChatML del modelo base y el corpus de calibracion empleado.
- Modo thinking (etiquetas think) heredado del modelo base, con plantilla preparada para razonamiento.
- Compatible con los motores llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local en portatil: con cuantizacion IQ4_XS o IQ3_M el modelo cabe en 4-6 GB de VRAM o en RAM, permitiendo un chatbot privado sin conexion mediante Ollama o LM Studio.
- Atencion al cliente automatizada: la ventana de 65.536 tokens permite gestionar conversaciones multi-turno largas con historial extenso y documentacion de soporte incrustada.
- Generacion de codigo asistida en IDE: el modelo mantiene un MBPP+ de 52,91 y HumanEval+ de 30,48 en el base, suficiente para autocompletado y generacion de scripts en pipelines de desarrollo locales.
- Razonamiento matematico paso a paso: el modo thinking y el GSM8K de 67,63 (5-shot) lo hacen util para tutoria o resolucion de problemas con traza de razonamiento.
- Procesamiento de documentos largos: la ventana de 64K permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en local.
- Despliegue en entornos con recursos limitados: al ser Apache 2.0 y GGUF, puede integrarse en aplicaciones de escritorio, Raspberry Pi o servidores CPU-only mediante llama.cpp.
- Soporte multilingue para usuarios hispanohablantes: el modelo obtiene 65,85 en MLMM Hellaswag y 38,51 en Global MMLU para espanol, lo que lo hace viable para tareas en castellano.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base SmolLM3-3B antes de la cuantizacion, copiados de la model card original. No hay benchmarks publicados especificos de las versiones IQ4_NL, IQ4_XS o IQ3_M.

| Categoria | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| Razonamiento | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| Razonamiento | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| Razonamiento | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| Conocimiento | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| Conocimiento | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| Conocimiento | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| Conocimiento | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| Conocimiento | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Codigo y matematicas | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| Codigo y matematicas | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| Codigo y matematicas | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| Codigo y matematicas | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| Contexto largo | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| Contexto largo | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Rendimiento multilingue del modelo base (seleccion):

| Idioma | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Frances | MLMM Hellaswag | 63,94 | 57,47 | 57,66 | 51,26 | 61,00 |
| Frances | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | 41,80 |
| Espanol | MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| Espanol | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| Aleman | MLMM Hellaswag | 59,56 | 49,99 | 53,19 | 46,10 | 56,43 |
| Italiano | MLMM Hellaswag | 62,49 | 53,21 | 54,96 | 48,72 | 58,76 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con IQ3_M, 3-4 GB con IQ4_XS y 4-5 GB con IQ4_NL, dependiendo de la longitud de contexto activa (la ventana de 64K consume memoria adicional en el buffer KV).
- GPUs recomendadas: RTX 3060 6GB, RTX 4060 8GB, RTX 4090 24GB (holgada), A100 y H100 (sobredimensionadas para este tamano).
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM; con IQ3_M puede ejecutarse tambien en equipos integrados con 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B (base) | 3,08B | 65.536 | MMLU-CF 44,13; GSM8K 67,63; Ruler 64k 67,85 | Apache 2.0 | Hugging Face |
| SmolLM3-3B-i1-GGUF (este) | 3,08B | 65.536 | Igual que el base antes de cuantizar; sin benchmarks post-cuantizacion | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-3B | ~3B | 32.768 (tipico) | MMLU-CF 42,93; GSM8K 70,13; Ruler 64k 64,90 | Apache 2.0 | Hugging Face |
| Llama 3.2-3B | ~3B | 128.000 (base) | MMLU-CF 41,32; GSM8K 25,92; Ruler 64k 72,93 | Llama 3.2 Community License | Hugging Face |
| Qwen3-4B-Base | ~4B | 32.768+ | MMLU-CF 47,65; GSM8K 74,14; Ruler 64k 60,29 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo entrenado con datos web, hereda sesgos genericos del corpus base de HuggingFaceTB.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; el conocimiento factual (MMLU-CF 44,13) es limitado en comparacion con modelos de mayor tamano.
- Limitacion de contexto: aunque la ventana nominal es de 65.536 tokens, el rendimiento en Ruler 64k cae a 67,85 y en Ruler 128k a 61,03, por lo que tareas que exijan recuperacion precisa en contextos muy largos pueden degradarse.
- Cuantizacion: las versiones IQ3_M e IQ4_XS introducen perdida adicional de calidad frente al modelo base; no se han publicado benchmarks especificos de estas cuantizaciones, por lo que el impacto real no esta cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, siempre que se mantenga el aviso de licencia y atribucion.
- Caveat para produccion: los datos de descargas y likes son cero en el momento de la consulta, lo que indica que la cuantizacion es reciente y no ha sido validada por la comunidad; se recomienda evaluar en el caso de uso concreto antes de desplegar.
- La model card no especifica el numero de tokens de entrenamiento ni la composicion del dataset del modelo base, lo que limita la evaluacion de riesgos de contaminacion o sesgo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolLM3-3B-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base preentrenado: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Version K-Quants alternativa: https://huggingface.co/ggufvault/SmolLM3-3B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de codigo Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca

# ggufvault/SmolLM3-3B-Base-i1-GGUF

## Resumen

SmolLM3-3B-Base-i1-GGUF es la version cuantizada en formato GGUF del modelo base SmolLM3-3B-Base de HuggingFaceTB, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 3.075.098.624 parametros (3,08B) con arquitectura SmolLM3ForCausalLM, ventana de contexto de 65.536 tokens y licencia Apache 2.0. Esta edicion concreta emplea cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y calibradas con un corpus mixto denominado bartowski_v6 (chat multi-turno, tool calling, chain-of-thought matematico y codigo).

El modelo resuelve el problema de desplegar un LLM de ~3B en hardware de consumo o en entornos con VRAM limitada, manteniendo un contexto largo de 64K y soporte multilingue en ocho idiomas (ingles, frances, espanol, italiano, portugues, chino, arabe y ruso). Es relevante porque los modelos de 3B con contexto extendido y cuantizacion agresiva permiten ejecucion local en portatiles y GPUs de gama media, con integracion directa en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Al ser un modelo base (no instruct), no incorpora plantilla de chat ni alineamiento RLHF; esta pensado como punto de partida para fine-tuning o para tareas de continuacion de texto y evaluacion de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix); versiones K-quants estandar en repo separado |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien etiquetado con transformers.js y ONNX en tags) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso (SmolLM3ForCausalLM) de 3,08B de parametros, sin mezcla de expertos. La model card de esta ficha no detalla el numero de capas, dimensiones de atencion ni el volumen total de tokens de entrenamiento del modelo base; esos datos corresponden a la model card de HuggingFaceTB/SmolLM3-3B-Base y no se reproducen aqui.

El proceso de cuantizacion si esta documentado: se generaron ficheros GGUF con llama.cpp usando cuantizaciones no lineales IQ y proteccion de tensores de salida/embedding en Q8_0. El perfil de calibracion es "sota_protect" con corpus de referencia bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es una mezcla estratificada multidominio que cubra chat multi-turno, function/tool calling, razonamiento matematico y fragmentos de codigo, de modo que las cuantizaciones IQ preserven mejor el comportamiento en esas areas.

## Capacidades

- Generacion de texto autoregresiva en modo base (continuacion, no instrucciones).
- Contexto largo de hasta 65.536 tokens, con buen rendimiento relativo en pruebas Ruler 32k/64k/128k segun las cifras del modelo base.
- Razonamiento y sentido comun (HellaSwag, ARC, Winogrande, CommonsenseQA en el modelo base).
- Matematicas (MATH 4-shot, GSM8k 5-shot) y codigo (HumanEval+, MBPP+) a nivel de modelo base de 3B.
- Soporte multilingue en ocho idiomas: ingles, frances, espanol, italiano, portugues, chino, arabe y ruso.
- Capacidad de ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con transformers.js y ONNX segun las etiquetas del repositorio.
- Tool calling y agentes: no disponible de forma nativa al ser un modelo base sin plantilla de chat; requiere fine-tuning o formato de prompt adecuado.

## Casos de uso

- Inferencia local en portatil: con cuantizacion IQ4_XS o IQ4_NL el modelo ocupa del orden de 2 GB, por lo que puede ejecutarse en equipos con 8 GB de RAM/VRAM y CPU, usando llama.cpp u Ollama para prototipado.
- Generacion de texto y completado de documentos: al ser un modelo base, es adecuado para continuacion de texto, resumen de documentos largos (hasta 64K tokens) y generacion de borradores en entornos sin GPU dedicada.
- Fine-tuning como base: sirve como punto de partida para adaptar a dominios concretos (legal, medico, atencion al cliente) con LoRA o SFT, dado que la licencia Apache 2.0 permite uso comercial.
- Procesamiento de documentos largos en espanol: la ventana de 64K y el soporte multilingue permiten analizar contratos, informes o articulos extensos en castellano sin truncar el contexto.
- Integracion en pipelines de desarrollo con transformers.js/ONNX: para tareas de generacion en navegador o en entornos edge donde no se dispone de GPU.
- Evaluacion comparativa y experimentacion: util como referencia cuantizada para medir el impacto de IQ4 frente a Q4_K_M o Q5_K_M en tareas de codigo y matematicas.
- Chat y asistencia basica tras fine-tuning: si se alinea con una plantilla de chat, puede emplearse en atencion al cliente automatizada o asistentes internos con contexto largo.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo base SmolLM3-3B-Base antes de cuantizar; no se han publicado resultados especificos de las cuantizaciones IQ en el repositorio.

| Categoria | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| Razonamiento | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| Razonamiento | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| Razonamiento | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| Conocimiento | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| Conocimiento | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| Conocimiento | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Codigo | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| Codigo | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| Matematicas | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| Matematicas | GSM8k (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| Contexto largo | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| Contexto largo | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

En multilingue, el modelo base obtiene en espanol MLMM Hellaswag 65,85 (frente a 58,25 de Qwen2.5-3B y 59,39 de Llama3.2-3B), Belebele 47,00, Global MMLU (CF) 38,51 y Flores-200 5-shot 48,25. En frances, MLMM Hellaswag 63,94 y Flores-200 62,85. No hay cifras de benchmarks tras la cuantizacion IQ.

## Requisitos de hardware

- VRAM estimada: IQ3_M en torno a 1,5-1,8 GB; IQ4_XS en torno a 1,8-2,1 GB; IQ4_NL en torno a 2,0-2,3 GB, mas overhead de contexto KV cache que crece con los 64K tokens.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para cuantizaciones IQ4 (RTX 3050, RTX 4060, RTX 3060, Apple Silicon M1/M2/M3). Para contexto completo de 64K se recomienda 8-12 GB (RTX 4070, RTX 3080) o mas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas, y en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, transformers.js y ONNX segun los tags.
- Latencia y throughput: no disponible en la informacion proporcionada; depende del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B-Base (esta ficha, GGUF i1) | 3,08B | 65.536 | Apache 2.0 | GGUF en HF, Ollama, llama.cpp | Cuantizaciones IQ con iMatrix; buen rendimiento multilingue en espanol y frances |
| Qwen2.5-3B | ~3B | 32.768 (tipico) | Apache 2.0 | HF, GGUF, Ollama | Mejor en codigo (HumanEval+ 34,14) y GSM8k (70,13); menor en HellaSwag y ARC |
| Llama 3.2 3B | ~3B | 128K | Llama 3.2 Community License | HF, GGUF, Ollama | Mejor en Ruler 128k (71,30) y CommonsenseQA; peor en matematicas (MATH 7,44) |
| Qwen3-4B-Base | ~4B | 32.768+ | Apache 2.0 | HF, GGUF | Mejor en la mayoria de benchmarks (MMLU, codigo, matematicas), pero mayor tamano |

## Limitaciones y advertencias

- Es un modelo base: no tiene plantilla de chat ni alineamiento instruccional; usarlo como asistente requiere fine-tuning o formateo manual del prompt.
- La cuantizacion IQ3_M y IQ4_XS introduce perdida de precision frente al modelo original; el impacto exacto en benchmarks no esta documentado en el repositorio.
- Riesgo de alucinacion propio de un modelo de 3B sin RLHF, especialmente en conocimiento factual (MMLU-CF 44,13) y matematicas complejas.
- El contexto nominal es de 65.536 tokens, pero el rendimiento en Ruler 64k cae a 67,85 y en 128k a 61,03, por lo que el uso intensivo de contexto largo degrada la calidad.
- Idiomas soportados limitados a ocho; no hay garantia de calidad fuera de ellos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente debe verificarse en HuggingFaceTB/SmolLM3-3B-Base por si hubiera condiciones adicionales.
- El repositorio tiene 0 likes y 3.229 descargas en el momento de la consulta; es una cuantizacion de terceros, no oficial de HuggingFaceTB.
- No se proporcionan resultados de benchmarks tras la cuantizacion, ni latencias o throughput medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolLM3-3B-Base-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repositorio de cuantizaciones K-quants estandar: https://huggingface.co/ggufvault/SmolLM3-3B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

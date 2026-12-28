# ggufvault/SmolLM3-3B-GGUF

## Resumen

SmolLM3-3B-GGUF es la version cuantizada en formato GGUF del modelo SmolLM3-3B de Hugging Face (HuggingFaceTB), preparada por el usuario ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base es un transformer causal de 3.075.098.624 parametros (3,08B) con una ventana de contexto maxima de 65.536 tokens, disenado para generacion de texto y conversacion multilingue.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) que reducen el peso del modelo para poder ejecutarlo en hardware de consumo, manteniendo la licencia Apache 2.0 del modelo original y el soporte de ocho idiomas (ingles, frances, espanol, italiano, portugues, chino, arabe y ruso). El repositorio tiene un tamano de 10,2 GB e incluye la plantilla de chat ChatML heredada del modelo base.

Al tratarse de una cuantizacion comunitaria y no de un modelo entrenado desde cero, su valor esta en la facilidad de despliegue en entornos sin GPU de datacenter y en la compatibilidad con el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); repo con libreria declarada transformers |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 3,08B de parametros identificado como SmolLM3ForCausalLM, con ventana de contexto de 65.536 tokens y plantilla de chat ChatML compatible con modo thinking (etiquetas think) heredada de HuggingFaceTB/SmolLM3-3B. La configuracion de generacion por defecto del modelo fuente indica temperature=0.6 y top_p=0.95.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: los pesos originales de HuggingFaceTB/SmolLM3-3B (linaje HuggingFaceTB/SmolLM3-3B-Base) se convirtieron a GGUF mediante llama.cpp con cuantizacion K-Quant estatica. El corpus de calibracion empleado es "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multiturno, tool calling, razonamiento matematico y codigo. No se dispone de informacion sobre el numero de tokens de preentrenamiento, la composicion del dataset original ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multiturno con plantilla ChatML.
- Razonamiento y cadena de pensamiento (modo thinking mediante etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye codigo Python y GSM8K).
- Soporte multilingue en ocho idiomas: ingles, frances, espanol, italiano, portugues, chino, arabe y ruso.
- Compatibilidad declarada con tool calling / function calling mediante la plantilla de chat (el autor indica "Thinking-Ready" y "--jinja ready").
- Ejecucion local en multiples runtimes: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Probable soporte de agentes y razonamiento multi-paso gracias al modo thinking y al contexto de 64K, aunque no se documenta explicitamente en la informacion disponible.

## Casos de uso

- Asistente conversacional local: desplegable en Ollama o LM Studio en un portatil con GPU de consumo, usando las cuantizaciones Q4_K_M o Q5_K_M para reducir el consumo de memoria.
- Generacion de codigo en entornos sin conexion: el modelo se ha calibrado con instrucciones de codigo Python (python_code_instructions_18k_alpaca) y soporta ChatML, por lo que puede integrarse en IDE o scripts de autocompletado local.
- Razonamiento matematico paso a paso: el modo thinking y la calibracion con GSM8K lo hacen adecuado para resolver problemas aritmeticos en pipelines educativos o de validacion.
- Atencion al cliente multilingue: al cubrir espanol, frances, italiano, portugues y otros idiomas, puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens en despliegues privados.
- Procesamiento de documentos largos: la ventana de 64K permite resumir o extraer informacion de contratos, informes o articulos extensos sin trocear en exceso.
- Prototipado de agentes con tool calling: la plantilla ChatML "Thinking-Ready" y el soporte de llama.cpp permiten construir agentes locales que invocan funciones sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro niveles K-Quant para medir el compromiso entre calidad y memoria en un mismo modelo base.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base SmolLM3-3B antes de la cuantizacion, copiados por el autor desde HuggingFaceTB/SmolLM3-3B. No hay benchmarks especificos de las versiones GGUF.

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
| Codigo | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| Codigo | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| Matematicas | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| Matematicas | GSM8k (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| Contexto largo | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| Contexto largo | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Resultados multilingues del modelo base (extracto):

| Idioma | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Frances | MLMM Hellaswag | 63,94 | 57,47 | 57,66 | 51,26 | 61,00 |
| Frances | Belebele | 51,00 | 51,55 | 49,22 | 49,44 | 55,00 |
| Frances | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | 41,80 |
| Frances | Flores-200 (5-shot) | 62,85 | 61,38 | 62,89 | 58,68 | 65,76 |
| Espanol | MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| Espanol | Belebele | 47,00 | 48,88 | 47,00 | 47,56 | 50,33 |
| Espanol | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| Espanol | Flores-200 (5-shot) | 48,25 | 50,00 | 44,45 | 46,93 | 50,16 |
| Aleman | MLMM Hellaswag | 59,56 | 49,99 | 53,19 | 46,10 | 56,43 |
| Aleman | Global MMLU (CF) | 35,10 | 33,19 | 32,60 | 32,73 | 38,70 |
| Italiano | MLMM Hellaswag | 62,49 | 53,21 | 54,96 | 48,72 | 58,76 |
| Italiano | Global MMLU (CF) | 36,99 | 33,91 | 32,79 | 35,37 | 39,26 |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q8_0 alrededor de 3,5-4 GB; Q6_K alrededor de 3 GB; Q5_K_M alrededor de 2,5-3 GB; Q4_K_M alrededor de 2-2,5 GB (estimaciones aproximadas a partir del tamano de 3,08B parametros; los tamanos exactos de fichero no estan detallados en la informacion disponible).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q5_K_M y Q8_0, como RTX 3060, RTX 4060 Ti o superiores; A100, H100 o GPUs de datacenter no son necesarias.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060 de 8 GB, RTX 4070/4090 y GPUs de portatil con 6-8 GB; en Q4_K_M podria ejecutarse incluso en iGPU o CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (con soporte --jinja para la plantilla ChatML), Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento de referencia (modelo base) | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B (este, en GGUF) | 3,08B | 65.536 | Apache 2.0 | HellaSwag 76,15; GSM8k 67,63; Ruler 64k 67,85 | GGUF en ggufvault; tambien iQuant en repo separado y modelo base en HuggingFaceTB |
| Qwen2.5-3B | ~3B | no disponible en la fuente | no disponible en la fuente | HellaSwag 74,19; GSM8k 70,13; Ruler 64k 64,90 | no disponible en la fuente |
| Llama3.2-3B | ~3B | no disponible en la fuente | no disponible en la fuente | HellaSwag 75,52; GSM8k 25,92; Ruler 64k 72,93 | no disponible en la fuente |
| Qwen3-4B-Base | ~4B | no disponible en la fuente | no disponible en la fuente | HellaSwag 74,37; GSM8k 74,14; Ruler 64k 60,29 | no disponible en la fuente |

SmolLM3-3B destaca en HellaSwag, ARC-CF, PIQA, BoolQ y MATH frente a los modelos de 3B comparados, mientras que queda por detras de Qwen2.5-3B en GSM8k y de Llama3.2-3B en Ruler a 64k y 128k. Frente a Qwen3-4B-Base, este ultimo obtiene mejores cifras en la mayoria de tareas con un 30% mas de parametros.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de 3B: los resultados en MMLU (44,13) y MMLU Pro (19,61) indican conocimiento limitado, por lo que no es fiable para tareas que exijan precision factual alta.
- Rendimiento de codigo moderado: HumanEval+ 30,48 y MBPP+ 52,91 estan por debajo de Qwen3 y Qwen2.5-3B, por lo que no se recomienda para generacion de codigo en produccion sin revision humana.
- El contexto nominal es de 65.536 tokens, pero los resultados de Ruler 128k y la degradacion a 64k (67,85) sugieren que la calidad cae en ventanas muy largas.
- Al ser una cuantizacion, las versiones Q4_K_M y Q5_K_M pueden perder cierta precision frente al modelo original en tareas sensibles; conviene validar con Q8_0 antes de elegir una cuantizacion baja.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el modelo base SmolLM3-3B mantiene la misma licencia y condiciones.
- El repositorio GGUF tiene 0 likes y 1.855 descargas, lo que sugiere poca validacion comunitaria; no hay benchmarks propios de las cuantizaciones publicados.
- La cuantizacion fue generada por un tercero (ggufvault) y no por Hugging Face; conviene contrastar hashes y tamanos antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo base de linaje: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repositorio de variantes iQuant: https://huggingface.co/ggufvault/SmolLM3-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

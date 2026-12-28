# ggufvault/SmolLM3-3B-Base-i1-GGUF

## Resumen

SmolLM3-3B-Base-i1-GGUF es una recopilación de pesos cuantizados en formato GGUF del modelo base SmolLM3-3B-Base, publicado por el usuario ggufvault. Se trata de una conversión orientada a inferencia local en CPU y GPU mediante llama.cpp, Ollama, LM Studio o transformers.js, con cuantizaciones no lineales de la familia IQ (IQ4_NL, IQ4_XS e IQ3_M) generadas con calibración iMatrix.

El modelo subyacente, desarrollado por HuggingFaceTB, es un transformer causal de 3.075 millones de parámetros (3,08B) con una ventana de contexto de 65.536 tokens. Al ser una versión Base, no incorpora un formato de chat ni un ajuste por instrucciones, por lo que está pensado como punto de partida para fine-tuning o para completar texto, no para asistencia conversacional directa.

Su relevancia práctica está en que permite ejecutar un modelo de 3B con contexto de 64K y soporte para ocho idiomas (incluido el español) en hardware de consumo, con licencia Apache 2.0 y compatibilidad con el ecosistema GGUF. La ficha describe tanto las características del paquete cuantizado como las del modelo base de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal, decoder-only) |
| Parametros totales | 3.075.098.624 (3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF); los K-quants estandar Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en otro repositorio |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru (el aviso de la model card lista solo en, fr, es, it, pt, zh, ar, ru) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generados con llama.cpp); tags adicionales: transformers, onnx, transformers.js |

## Arquitectura y entrenamiento

El paquete cuantizado deriva de HuggingFaceTB/SmolLM3-3B-Base, un transformer causal decoder-only de 3,08B parámetros con `SmolLM3ForCausalLM` y una ventana máxima de 65.536 tokens. Las cuantizaciones IQ se han generado con llama.cpp aplicando protección en tensores concretos con perfil `sota_protect` y corpus de referencia `bartowski_v6`. La model card no detalla la arquitectura del modelo base (tipo de atención, capas, dimensiones, vocabulario) ni los datos de entrenamiento del modelo original, por lo que esos datos no están disponibles en esta ficha.

El proceso de calibración de las cuantizaciones usa un corpus híbrido denominado GGUFVault v6 (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es cubrir un espectro estratificado de chat multiturno, function/tool calling, matemáticas con razonamiento en cadena y fragmentos de código, de modo que las cuantizaciones IQ conserven precisión en esos dominios. Las cuantizaciones protegidas aplican `Q8_0` a los tensores de salida (output) y de embedding, lo que reduce la degradación típica de las cuantizaciones de bajo bit.

## Capacidades

- Generación de texto autoregresiva en ocho idiomas: inglés, francés, español, italiano, portugués, chino, árabe y ruso.
- Capacidad de razonamiento de sentido común y conocimiento general evaluada con HellaSwag, ARC-C, Winogrande, CommonsenseQA, MMLU y BoolQ (datos del modelo base).
- Resolución de problemas matemáticos (GSM8K, MATH) y generación de código (HumanEval+, MBPP+).
- Procesamiento de contexto largo: umbral de referencia de 32K, 64K y 128K en el benchmark Ruler.
- Es un modelo Base: no incorpora instrucciones de sistema, plantilla de chat ni ajuste por preferencias, por lo que no dispone de tool calling, agentes ni modo de pensamiento nativos.
- Compatible con runners locales de la familia llama.cpp (Ollama, LM Studio, Jan, Open WebUI), transformers.js y ONNX como tags declarados.

## Casos de uso

- Fine-tuning para un asistente multilingüe sectorial: al ser un modelo base Apache 2.0, se puede ajustar con datos propios en español, francés o italiano para obtener un asistente especializado de 3B sin costes de licencia.
- Autocompletado y generación de documentación técnica en pipelines de desarrollo, usando llama.cpp como servidor integrado en editores o herramientas de línea de comandos.
- Resumen de documentos extensos: el contexto de 64K permite ingerir contratos, informes o espejos de código largos y producir resúmenes o extracción de campos concretos.
- Generación de borradores de código en entornos sin GPU dedicada: en cuantización IQ4_XS o IQ3_M cabe en equipos de 8-16 GB de RAM y sirve para prototipado, tests o scripts offline.
- Evaluación académica de técnicas de cuantización: el paquete incluye tres perfiles IQ (IQ4_NL, IQ4_XS, IQ3_M) útiles para medir degradación por bit-frente a los K-quants estándar.
- Base para experimentos de instrucción y DPO: al tener 65.536 tokens de contexto y 3B parámetros, se puede ajustar con LoRA en una sola GPU de consumo y evaluar con benchmarks multilingües.
- Clasificación y extracción de información en corpus multilingües (documentos en inglés, francés, español, italiano, portugués, chino, árabe y ruso), usando el modelo en modo zero-shot o few-shot.

## Benchmarks y rendimiento

Los números siguientes corresponden al modelo base SmolLM3-3B-Base antes de la cuantización, copiados en la model card; no son mediciones específicas de los archivos GGUF de este repositorio.

| Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3-3.2B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|
| HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| GSM8k (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Rendimiento multilingüe del modelo base (extracto; la model card trunca las filas de portugués):

| Idioma | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Frances | MLMM Hellaswag | 63,94 | 57,47 | 57,66 | 51,26 | 61,00 |
| Frances | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | 41,80 |
| Espanol | MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| Espanol | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| Espanol | Flores-200 (5-shot) | 48,25 | 50,00 | 44,45 | 46,93 | 50,16 |
| Aleman | MLMM Hellaswag | 59,56 | 49,99 | 53,19 | 46,10 | 56,43 |
| Italiano | MLMM Hellaswag | 62,49 | 53,21 | 54,96 | 48,72 | 58,76 |
| Portugues | MLMM Hellaswag | 63,22 | 57,38 | 56,84 | 50,73 | 59,89 |

No se han publicado en la información disponible resultados de benchmarks propios de los archivos IQ4_NL, IQ4_XS e IQ3_M.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia con 3,08B parámetros: en torno a 2,2-2,6 GB para IQ4_NL e IQ4_XS y aproximadamente 1,7-2,0 GB para IQ3_M, mas la cache KV (el contexto de 64K consume cientos de MB adicionales según precisión de la cache).
- GPU recomendadas: RTX 4090 o RTX 3090 para contexto completo a 64K con baja latencia; RTX 4070/4060 Ti y equipos Apple Silicon (M1/M2 con 16 GB unificados) para uso de 8K-32K; A100 40 GB y H100 reservados si se quiere contexto máximo y concurrencia alta.
- Cabe en GPUs de consumo, incluidas tarjetas de 8 GB (RTX 3060, RTX 2060) para cuantizaciones IQ3_M o IQ4_XS con contexto moderado.
- Despliegue mediante llama.cpp, Ollama, LM Studio, Jan, Open WebUI, transformers.js y ONNX, tal como indica la model card.
- Latencia y throughput: no disponible en la información proporcionada; el tamaño del repositorio (5,3 GB) indica que alli se alojan las tres cuantizaciones completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento de referencia (MMLU-CF / Ruler 64k) |
|---|---|---|---|---|---|
| SmolLM3-3B-Base (base de esta ficha) | 3,08B | 65.536 | apache-2.0 | GGUF en este repo, base en HuggingFaceTB | 44,13 / 67,85 |
| Qwen2.5-3B | 3B | no disponible en la informacion | no disponible en la informacion | Hugging Face | 42,93 / 64,90 |
| Llama 3.2 3B | 3B | no disponible en la informacion | no disponible en la informacion | Meta, Hugging Face | 41,32 / 72,93 |
| Qwen3-4B-Base | 4B | no disponible en la informacion | no disponible en la informacion | Hugging Face | 47,65 / 60,29 |

Las cifras de rendimiento se han tomado tal cual de la model card de SmolLM3-3B-Base; no se dispone de contexto, licencia ni disponibilidad comparada de los modelos competidores más allá de los datos citados.

## Limitaciones y advertencias

- Es un modelo Base: no responde a instrucciones ni tiene plantilla de chat; debe usarse para completar texto o someterse a fine-tuning / SFT antes de cualquier uso conversacional.
- No dispone de tool calling, agentes ni modo de pensamiento nativo.
- Riesgo de alucinación: como modelo base sin alineación por instrucciones, es propenso a fabular en tareas factuales si no se refuerza con RAG o ajuste posterior.
- Los benchmarks del base muestran conocimiento general modesto (MMLU-CF 44,13) y código limitado (HumanEval+ 30,48); no es apto para tareas de producción que requieran alta precisión sin evaluaciones específicas.
- El aviso de la model card lista en, fr, es, it, pt, zh, ar y ru; el resto de idiomas no está soportado de forma fiable.
- La cuantización IQ3_M introduce pérdida adicional de calidad no medida en la model card; en tareas sensibles se recomienda IQ4_NL o los K-quants estándar del repositorio hermano.
- La licencia Apache 2.0 permite uso comercial y modificación, pero conviene revisar la licencia y la model card del modelo base HuggingFaceTB/SmolLM3-3B-Base por si declara condiciones o avisos adicionales.
- La cuantización i1-GGUF puede no ser numéricamente equivalente a los K-quants estándar; reproducir los resultados publicados con IQ3_M o IQ4_XS no está garantizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SmolLM3-3B-Base-i1-GGUF
- Cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/SmolLM3-3B-Base-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

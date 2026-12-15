# ggufvault/gemma-4-31B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-31B-it-assistant-GGUF` es una cuantizacion en formato GGUF del modelo base `google/gemma-4-31B-it-assistant`, publicada por el usuario ggufvault. El repositorio ofrece versiones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Gemma 4 de Google y esta orientado a tareas de asistente conversacional con capacidad multimodal (etiqueta `any-to-any`), razonamiento avanzado, codigo, matematicas y vision, segun las cifras de benchmarks copiadas en la model card. La arquitectura declarada es `Gemma4AssistantForCausalLM` (`gemma4_assistant`).

Un dato llamativo y potencialmente contradictorio: el nombre del repositorio indica "31B", pero los metadatos del Hub y la model card indican 470M parametros (469.518.852), y los tamanos de fichero GGUF (0,42-0,51 GB) son coherentes con un modelo de ~470M parametros, no con uno de 31B. La ficha refleja ambos datos tal como aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4AssistantForCausalLM (`gemma4_assistant`) |
| Parametros totales | 469.518.852 (segun metadatos del Hub y model card; el nombre del repo indica "31B", discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card del base reporta resultados en MRCR v2 a 128k, pero no declara el contexto maximo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria declarada: transformers) |

## Arquitectura y entrenamiento

La model card declara la arquitectura `Gemma4AssistantForCausalLM` con tag `gemma4_assistant`, un transformer causal de la familia Gemma 4. No se proporcionan detalles sobre numero de capas, dimensiones, atencion, mecanismos de decodificacion especulativa ni si emplea atencion lineal o hibrida. Tampoco se detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

Lo que si se documenta es el corpus de calibracion usado para la cuantizacion: `bartowski_v6`, descrito como un mix hibrido de chat, tool calling, codigo y chain-of-thought, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus busca preservar calidad en conversacion multi-turno, function calling, matematicas y codigo tras la cuantizacion. No se indica si el modelo base recibio RLHF o DPO.

Los valores por defecto de generacion del modelo base son `temperature=1.0`, `top_p=0.95`, `top_k=64`. El formato de prompt es el turn format de Gemma 4, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto conversacional en formato multi-turno con el turn format de Gemma 4.
- Razonamiento y matematicas: el modelo base reporta AIME 2026 (89,2% en Gemma 4 31B) y GPQA Diamond (84,3%), segun la tabla copiada en la model card.
- Generacion de codigo: LiveCodeBench v6 (80,0%) y Codeforces ELO 2150 en la variante 31B del base.
- Capacidades multimodales: la etiqueta `any-to-any` sugiere entrada/salida multimodal; la model card del base reporta resultados de vision (MMMU Pro 76,9%, MATH-Vision 85,6%) y audio (CoVoST, FLEURS) para algunas variantes de la familia.
- Tool calling y function calling: el corpus de calibracion incluye tool calling y la tabla del base reporta Tau2 (76,9% en 31B).
- Razonamiento multi-paso y agentes: Tau2 y HLE con busqueda (26,5% en 31B) apuntan a capacidades de agente.
- Capacidades multilingues: MMMLU 88,4% en el base 31B; no se detalla lista de idiomas.
- Contexto largo: la model card del base reporta MRCR v2 8 needle 128k (66,4% en 31B), lo que sugiere soporte de al menos 128k tokens en el base, aunque no se declara explicitamente el maximo.
- Modo thinking: la comparativa incluye la columna "Gemma 3 27B (no think)", lo que implica que la familia Gemma 4 dispone de modo de razonamiento; no se detalla el mecanismo.

## Casos de uso

- Asistente conversacional local en escritorio: con cuantizaciones de 0,42-0,51 GB, el modelo cabe en cualquier GPU consumer o incluso en CPU, lo que permite ejecutar un asistente privado sin conexion mediante Ollama o LM Studio.
- Prototipado rapido de pipelines de agentes: el soporte de tool calling y el formato de turnos permiten integrarlo en frameworks de agentes para pruebas de concepto con bajo coste de memoria.
- Generacion de codigo asistida en IDE: la retencion de codigo tras cuantizacion se apoya en el corpus de calibracion con Python y CoT; adecuado para autocompletado y explicaciones de codigo en local.
- Educacion y tutoria matematica: el modelo base muestra buen rendimiento en GSM8K y AIME, y la calibracion incluye gsm8k, lo que lo hace util para resolver y explicar problemas paso a paso.
- Clasificacion y extraccion de informacion en documentos: con contexto largo (segun el base, hasta 128k en pruebas MRCR) puede procesar documentos extensos para resumen y Q&A.
- Evaluacion de cuantizaciones: este repositorio sirve como referencia para comparar la degradacion de calidad entre Q8_0, Q6_K, Q5_K_M y Q4_K_M en tareas de chat, codigo y tool calling.
- Despliegue en entornos con recursos limitados: al ocupar ~1 GB de RAM/VRAM en Q8_0, es viable en Raspberry Pi, portatiles sin GPU dedicada o contenedores pequenos.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks del modelo base (pre-cuantizacion), copiada de `google/gemma-4-31B-it-assistant`. No hay benchmarks propios de las cuantizaciones GGUF en la informacion disponible.

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 12B Unified | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 85,2% | 82,6% | 77,2% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 89,2% | 88,3% | 77,5% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 72,0% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 1659 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 78,8% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 69,0% | 42,2% | 24,5% | 16,2% |
| HLE no tools | 19,5% | 8,7% | 5,2% | - | - | - |
| HLE with search | 26,5% | 17,2% | - | - | - | - |
| BigBench Extra Hard | 74,4% | 64,8% | 53,0% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 83,4% | 76,6% | 67,4% | 70,7% |
| MMMU Pro (vision) | 76,9% | 73,8% | 69,1% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,164 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 79,7% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 48,7% | 28,7% | 23,5% | - |
| CoVoST (audio) | - | - | 38,5 | 35,54 | 33,47 | - |
| FLEURS (menor es mejor) | - | - | 0,069 | 0,08 | 0,09 | - |
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 43,4% | 25,4% | 19,1% | 13,5% |

Advertencia: estas cifras corresponden al modelo base de 31B segun la model card, mientras que los metadatos del repositorio cuantizado indican 470M parametros. La correspondencia entre ambas cifras no esta aclarada en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun la model card): Q8_0 ~1,1 GB; Q6_K ~1,1 GB; Q5_K_M ~1,0 GB; Q4_K_M ~0,42 GB de fichero (la tabla indica ~0,42 GB como recomendacion rapida, sin RAM minima explicita).
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer con >=2 GB de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, Apple Silicon, etc.) y en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun la model card). No se menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de ~470M parametros en la informacion proporcionada. La model card compara el modelo base (Gemma 4 31B) con otras variantes de la familia Gemma 4 y con Gemma 3 27B, pero no con modelos de terceros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/gemma-4-31B-it-assistant-GGUF | 469,5M (segun metadatos) | no disponible | apache-2.0 | GGUF en HF |
| google/gemma-4-31B-it-assistant (base) | no disponible (nombre sugiere 31B) | no disponible | apache-2.0 (segun este repo) | HF |
| ggufvault/gemma-4-31B-it-assistant-i1-GGUF | no disponible | no disponible | no disponible | GGUF iQuant en HF |

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre del repositorio indica "31B" pero los metadatos y la model card indican 470M parametros. Verificar antes de asumir capacidades de un modelo de 31B.
- Los benchmarks presentados corresponden al modelo base de 31B, no a esta cuantizacion de 470M; no son extrapolables.
- Riesgo de alucinacion: no se documenta tasa de alucinacion; como todo LLM, puede generar contenido incorrecto, especialmente tras cuantizacion agresiva (Q4_K_M).
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no se declara contexto maximo ni lista de idiomas; la evidencia de contexto largo (128k) proviene del base de 31B, no de esta cuantizacion.
- Restricciones de licencia: apache-2.0 segun el repositorio, pero la licencia del modelo base de Google debe verificarse en su propia model card antes de uso comercial.
- Caveats para produccion: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-15), sin validacion comunitaria; las cuantizaciones no incluyen benchmarks propios; el pipeline declarado es `text-generation` aunque el tag `any-to-any` sugiere multimodalidad, lo que puede implicar que las capacidades de vision/audio no esten disponibles en el GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Repositorio iQuant separado: https://huggingface.co/ggufvault/gemma-4-31B-it-assistant-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

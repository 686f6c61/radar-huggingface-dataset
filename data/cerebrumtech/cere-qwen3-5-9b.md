# CerebrumTech/cere-qwen3.5-9b

## Resumen

cere-qwen3.5-9b es un modelo de lenguaje de la clase 9B desarrollado por CerebrumTech, especializado en generacion de texto y respuesta a preguntas en turco. Se obtiene mediante ajuste fino del componente linguistico de Qwen/Qwen3.5-9B-Base, combinando ejemplos de razonamiento en turco con datos de conversacion de un solo turno generados por Kimi K3.1 Pro. El ajuste se realizo con QLoRA (4-bit NF4, LoRA r=32) y posteriormente se fusiono el adaptador con los pesos base en bf16.

El modelo resuelve la necesidad de un LLM competitivo en turco dentro de la categoria 7B-14B, con resultados destacados en MMLU-TR (70,13) y GSM8K-TR (71,68), y una media de 61,37 en seis tareas turcas del Open LLM Turkish Leaderboard v0.2. Su relevancia actual radica en que ofrece una alternativa apache-2.0 de peso medio, entrenada en una sola RTX 4090, que supera a modelos mas grandes como Qwen2.5-14B-Instruct en la media de tareas turcas evaluadas.

La arquitectura subyacente es la del modelo base Qwen3.5-9B-Base (transformer con atencion lineal, segun la dependencia flash-linear-attention indicada en la model card), del que solo se ajusta el componente de texto. El contexto de entrenamiento fue de 3.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base, componente linguistico; requiere flash-linear-attention) |
| Parametros totales | Clase 9B (el recuento del repo no esta verificado; tamano del repo: 35,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens en entrenamiento; contexto maximo nativo no disponible |
| Tipos de cuantizacion | Pesos publicados en bf16; el autor no publica versiones cuantizadas (compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base y ajusta unicamente su componente de lenguaje. El ajuste fino se realizo con QLoRA en 4 bits NF4 sobre todas las capas lineales, con rango LoRA r=32 y alpha=32, optimizador Paged AdamW 8-bit, tasa de aprendizaje 1e-4 y planificador coseno. El entrenamiento duro 1 epoca con batch efectivo de 16 y longitud de secuencia de 3.072 tokens, ejecutado en una sola NVIDIA RTX 4090. Los pesos publicados son el resultado de fusionar el adaptador con los pesos base en bf16.

El conjunto de entrenamiento consta de 38.276 ejemplos: HellaSwag-TR (14.986), GSM8K-TR (7.457), PIQA-TR con traduccion propia (5.559), ARC-TR (4.099), Winogrande-TR (2.553), MMLU-TR (1.635) y 1.987 ejemplos de conversacion en turco de un solo turno generados con Kimi K3.1 Pro. No se menciona RLHF ni DPO. La dependencia flash-linear-attention sugiere el uso de mecanismos de atencion lineal propios de la familia Qwen3.5, aunque la model card no detalla innovaciones adicionales.

## Capacidades

- Generacion de texto y respuesta a preguntas en turco, con formato conversacional de un solo turno.
- Razonamiento y matematicas en turco: GSM8K-TR con 71,68 de exact_match (5-shot).
- Comprension lectora y sentido comun: ARC-TR 58,62, HellaSwag-TR 57,90, Winogrande-TR 62,56.
- Conocimiento general en turco: MMLU-TR 70,13 (5-shot).
- Evaluacion de veracidad: TruthfulQA 47,32 (0-shot, mc2), el punto mas debil del modelo.
- Plantilla de chat con opcion enable_thinking (etiquetas think) para activar o desactivar modo de razonamiento.
- Capacidades multilingues limitadas al turco segun la model card (language: tr); no se declara soporte de otros idiomas.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo gestiona conversaciones de un solo turno con respuestas coherentes gracias a los 1.987 ejemplos de chat turco incluidos en el ajuste; para multi-turno habria que validar el comportamiento fuera de distribucion.
- Generacion de codigo y resolucion de problemas matematicos en turco: con GSM8K-TR en 71,68, es adecuado para asistentes educativos que expliquen problemas paso a paso en turco.
- Clasificacion y respuesta a preguntas de opcion multiple en turco: MMLU-TR 70,13 y TurkishMMLU 69,44 lo hacen util para sistemas de evaluacion academica o tutoria.
- Analisis de noticias y categorizacion: la tarea de categoria de noticias de Cetvel alcanza 78,80, por lo que sirve para pipelines de clasificacion tematica en medios turcos.
- Deteccion de ironia y analisis de sentimiento: IronyTR 68,17 permite integrarlo en moderacion de comentarios o analisis de redes sociales en turco.
- Comprension lectora para extraccion de informacion: Belebele 86,78 lo hace apto para sistemas de QA sobre documentos turcos con respuestas cortas.
- Razonamiento causal y sentido comun: XCOPA 69,20 y Winogrande-TR 62,56 permiten tareas de inferencia en asistentes conversacionales.
- Despliegue en entornos con recursos limitados: al ser un 9B en bf16, cabe en una unica GPU de 24 GB, lo que facilita su uso en prototipos y servicios internos.

## Benchmarks y rendimiento

Evaluacion principal con lm-evaluation-harness 0.4.13 y definiciones de tarea del Open LLM Turkish Leaderboard v0.2, en bf16:

| Modelo | Media | MMLU | TruthfulQA | ARC | HellaSwag | GSM8K | Winogrande |
|---|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-3-12b-it | 62,93 | 63,92 | 57,16 | 60,67 | 62,00 | 72,06 | 61,77 |
| CerebrumTech/cere-qwen3.5-9b | 61,37 | 70,13 | 47,32 | 58,62 | 57,90 | 71,68 | 62,56 |
| Qwen/Qwen2.5-14B-Instruct | 60,34 | 65,28 | 59,00 | 50,00 | 52,22 | 76,77 | 58,77 |
| google/gemma-2-9b-it | 59,14 | 61,07 | 55,77 | 56,31 | 56,48 | 63,10 | 62,09 |
| Qwen/Qwen2.5-7B-Instruct | 53,81 | 56,31 | 55,99 | 42,06 | 44,71 | 64,16 | 59,66 |

Ajustes: ARC 25-shot y HellaSwag 10-shot (acc_norm); TruthfulQA 0-shot (mc2); MMLU y Winogrande 5-shot (acc); GSM8K 5-shot (exact_match). Los resultados de los modelos comparados proceden de la model card de YTU COSMOS y no se reejecutaron en el mismo entorno.

Pruebas adicionales en turco (0-shot):

| Tarea | Puntuacion |
|---|---:|
| PIQA-TR | 75,41 |
| TurkishMMLU | 69,44 |
| Global-MMLU-TR | 65,79 |
| INCLUDE-TR | 62,41 |
| Cetvel (15 tareas de opcion multiple) | 52,81 |

Comparativa Cetvel (media de 14 tareas 0-shot con resultados publicados):

| Modelo | Media 14 tareas |
|---|---:|
| CerebrumTech/cere-qwen3.5-9b | 54,17 |
| CohereForAI/aya-expanse-8b | 49,71 |
| Qwen/Qwen2.5-14B-Instruct | 49,53 |
| meta-llama/Llama-3.1-8B-Instruct | 47,86 |
| meta-llama/Meta-Llama-3-8B-Instruct | 47,26 |
| CohereForAI/aya-23-8B | 47,02 |
| Qwen/Qwen2.5-7B-Instruct | 45,87 |
| mistralai/Ministral-8B-Instruct-2410 | 44,80 |
| mistralai/Mistral-7B-Instruct-v0.3 | 41,66 |
| CohereForAI/aya-101 | 40,06 |

Resultados por tarea en Cetvel: Belebele 86,78; EXAMS 37,66; XCOPA 69,20; PLU (4 tareas) entre 44,12 y 69,15; separacion de significado de letras con sombrero 71,43; XNLI 20,46; IronyTR 68,17; categoria de noticias 78,80; STS 15,81; X-FACT 33,73; control de valia 38,44; juicio de relevancia 59,41.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18-20 GB en bf16 para los pesos (repo de 35,8 GB, que incluye pesos en bf16); con cuantizacion 4-bit se podria reducir a unos 6-7 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para bf16; A100 40/80 GB y H100 para servicio de produccion.
- Cabe en GPU de consumo: si, en RTX 4090 o superiores en bf16; en GPUs de 12-16 GB seria necesario cuantizar.
- Opciones de despliegue: transformers con accelerate y flash-linear-attention (metodo documentado por el autor); vLLM, TGI, llama.cpp u Ollama no estan documentados por el autor y requeririan validacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media turca (6 tareas) | Media Cetvel (14 tareas) | Licencia |
|---|---|---:|---:|---:|---|
| CerebrumTech/cere-qwen3.5-9b | 9B | 3.072 (entrenamiento) | 61,37 | 54,17 | apache-2.0 |
| google/gemma-3-12b-it | 12B | no disponible | 62,93 | no disponible | no disponible |
| Qwen/Qwen2.5-14B-Instruct | 14B | no disponible | 60,34 | 49,53 | no disponible |
| google/gemma-2-9b-it | 9B | no disponible | 59,14 | no disponible | no disponible |
| CohereForAI/aya-expanse-8b | 8B | no disponible | no disponible | 49,71 | no disponible |

El modelo destaca en MMLU-TR (70,13) frente a todos los comparados, pero queda por detras en TruthfulQA (47,32). En la media de Cetvel supera a todos los modelos publicados de la comparativa.

## Limitaciones y advertencias

- Riesgo de alucinacion: TruthfulQA 47,32 es el punto mas debil y queda por debajo de todos los modelos comparados en la tabla principal.
- Sesgos de evaluacion: el conjunto de entrenamiento contiene ejemplos de cinco de las seis familias de datos usadas en la evaluacion principal (no TruthfulQA); aunque se filtro por solapamiento de 10-gramas, esto no elimina la familiaridad con las tareas ni variantes parafraseadas.
- Idiomas: solo se declara turco; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de entrenamiento es de 3.072 tokens; el contexto maximo nativo del modelo base no se especifica, por lo que no se recomienda asumir ventanas mayores sin validacion.
- Conversacion: los datos de chat son de un solo turno (1.987 ejemplos); el comportamiento en dialogos multi-turno no esta evaluado.
- Tareas debiles: XNLI 20,46, STS 15,81, X-FACT 33,73 y EXAMS 37,66 indican bajo rendimiento en inferencia de lenguaje natural, similitud semantica, verificacion de hechos y examenes academicos.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B-Base antes de produccion.
- Dependencia tecnica: la inferencia requiere flash-linear-attention, lo que puede limitar la compatibilidad con algunos motores de despliegue.
- Repo de 35,8 GB: el almacenamiento necesario es elevado para un modelo de clase 9B, probablemente por incluir pesos en bf16 sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CerebrumTech/cere-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Open LLM Turkish Leaderboard v0.2: https://huggingface.co/spaces/malhajar/OpenLLMTurkishLeaderboard_v0.2
- Cetvel (KUIS-AI): https://huggingface.co/spaces/KUIS-AI/Cetvel
- Model card de YTU COSMOS Turkish-Gemma-9b-v0.1 (fuente de resultados comparados): https://huggingface.co/ytu-ce-cosmos/Turkish-Gemma-9b-v0.1

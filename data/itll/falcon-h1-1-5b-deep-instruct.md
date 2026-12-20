# ITLL/Falcon-H1-1.5B-Deep-Instruct

## Resumen

Falcon-H1-1.5B-Deep-Instruct es un modelo de lenguaje causal decoder-only de 1.554.874.768 parámetros, desarrollado por el Technology Innovation Institute (TII) de Abu Dabi. Emplea una arquitectura híbrida que combina capas Transformer con capas Mamba (State Space Models), lo que reduce el coste computacional de la atención en secuencias largas frente a un Transformer puro. La variante "Deep" se refiere a una configuración de profundidad ampliada dentro de la familia Falcon-H1.

El modelo que nos ocupa es un fine-tune instruccional derivado del checkpoint base `tiiuae/Falcon-H1-1.5B-Deep-Base`, publicado por el usuario ITLL en el Hub de Hugging Face. La model card hereda la documentación y los resultados de evaluación de la familia Falcon-H1 de TII, sin detallar el protocolo específico de ajuste instruccional aplicado por ITLL.

Su relevancia radica en que la familia Falcon-H1 reporta resultados competitivos en razonamiento, matemáticas y código para su rango de tamaño (1,5B parámetros), superando en varios benchmarks a Qwen3-1.7B, Qwen2.5-1.5B, Gemma3-1B y Llama3.2-1B, lo que lo sitúa como una opción eficiente para despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Transformer (atención) + Mamba (SSM), decoder-only causal |
| Parametros totales | 1.554.874.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No especificados en la model card; existen checkpoints GGUF de la familia Falcon-H1 en la colección oficial de TII |
| Idiomas soportados | Inglés y multilingüe (según la model card de la familia) |
| Licencia | Falcon-LLM License (términos en https://falconllm.tii.ae/falcon-terms-and-conditions.html) |
| Formato de pesos | safetensors (transformers); GGUF disponible para la familia en la colección de TII |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Falcon-H1, descrita en el informe técnico arXiv:2507.22448 y en el blog de lanzamiento de TII. Se trata de un modelo causal decoder-only que intercala bloques de atención Transformer con bloques Mamba (State Space Model), una combinación híbrida diseñada para mantener la calidad de modelado del lenguaje de la atención completa mientras reduce el coste de memoria y cómputo en secuencias largas. La variante "Deep" indica una configuración de mayor profundidad dentro de la familia de 1,5B parámetros.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el checkpoint base. Tampoco se documenta en la información proporcionada el protocolo de ajuste instruccional específico aplicado por ITLL para producir esta variante Instruct. Para el entrenamiento de la familia, la model card remite al blog de lanzamiento y al informe técnico.

## Capacidades

- Generación de texto conversacional en modo instruccional.
- Razonamiento general y de múltiples pasos, con resultados destacados en BBH, ARC-C y MMLU dentro de su rango de tamaño.
- Razonamiento matemático: GSM8K, MATH-500, AMC-23, AIME-24 y AIME-25 evaluados en la familia.
- Generación y comprensión de código: HumanEval, HumanEval+, MBPP, MBPP+, LiveCodeBench y CRUXEval.
- Seguimiento de instrucciones: IFEval, Alpaca-Eval y MTBench con resultados superiores a los modelos comparables de 1-2B.
- Capacidades multilingües según la model card (inglés y multilingüe), aunque no se detallan los idiomas concretos.
- Soporte de inferencia mediante transformers, vLLM (>=0.9.0) y llama.cpp (a través de los GGUF de la familia).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional en local: el modelo puede ejecutarse en una GPU de consumo o incluso en CPU con cuantización GGUF, gestionando diálogos multi-turno en inglés para aplicaciones de escritorio o prototipos.
- Generación de código asistida en entornos con recursos limitados: con HumanEval de 73,78 y MBPP de 68,25, es adecuado para autocompletado y generación de funciones en editores o pipelines ligeros donde no cabe un modelo de mayor tamaño.
- Resolución de problemas matemáticos de nivel escolar y competición moderada: GSM8K de 82,34 y MATH-500 de 77,8 lo hacen útil para tutores automáticos o verificación de ejercicios.
- Evaluación y filtrado de instrucciones: su buen rendimiento en IFEval (83,5) permite usarlo como modelo juez o generador de respuestas en pipelines de anotación.
- Prototipado de agentes y razonamiento multi-paso: BBH de 54,43 y MMLU-Pro de 41,89 lo hacen viable para cadenas de razonamiento en entornos de investigación con presupuesto de cómputo reducido.
- Despliegue en edge o entornos sin GPU dedicada: al ser un modelo de 1,5B con soporte GGUF, puede servirse con llama.cpp en portátiles o servidores pequeños para tareas de clasificación, resumen y generación de texto.

## Benchmarks y rendimiento

Los resultados corresponden a la familia Falcon-H1-1.5B-deep según la model card de TII. No se especifica si el checkpoint Instruct de ITLL reproduce exactamente estas cifras.

| Tarea | Falcon-H1-1.5B-deep | Qwen3-1.7B | Qwen2.5-1.5B | Gemma3-1B | Llama3.2-1B | Falcon3-1B |
|---|---|---|---|---|---|---|
| BBH | 54,43 | 35,18 | 42,41 | 35,86 | 33,21 | 34,47 |
| ARC-C | 43,86 | 34,81 | 40,53 | 34,13 | 34,64 | 43,09 |
| TruthfulQA | 50,48 | 49,39 | 47,05 | 42,17 | 42,08 | 42,31 |
| HellaSwag | 65,54 | 49,27 | 62,23 | 42,24 | 55,3 | 58,53 |
| MMLU | 66,11 | 57,04 | 59,76 | 40,87 | 45,93 | 46,1 |
| GSM8k | 82,34 | 69,83 | 57,47 | 42,38 | 44,28 | 44,05 |
| MATH-500 | 77,8 | 73,0 | 48,4 | 45,4 | 13,2 | 19,8 |
| AMC-23 | 56,56 | 46,09 | 24,06 | 19,22 | 7,19 | 6,87 |
| AIME-24 | 14,37 | 12,5 | 2,29 | 0,42 | 1,46 | 0,41 |
| AIME-25 | 11,04 | 8,12 | 1,25 | 1,25 | 0,0 | 0,21 |
| GPQA | 33,22 | 27,68 | 26,26 | 28,19 | 26,59 | 26,76 |
| GPQA_Diamond | 40,57 | 33,33 | 25,59 | 21,55 | 25,08 | 31,31 |
| MMLU-Pro | 41,89 | 23,54 | 28,35 | 14,46 | 16,2 | 18,49 |
| MMLU-stem | 67,3 | 54,3 | 54,04 | 35,39 | 39,16 | 39,64 |
| HumanEval | 73,78 | 67,68 | 56,1 | 40,85 | 34,15 | 22,56 |
| HumanEval+ | 68,9 | 60,96 | 50,61 | 37,2 | 29,88 | 20,73 |
| MBPP | 68,25 | 58,73 | 64,81 | 57,67 | 33,6 | 20,63 |
| MBPP+ | 56,61 | 49,74 | 56,08 | 50,0 | 29,37 | 17,2 |
| LiveCodeBench | 23,87 | 14,87 | 12,52 | 5,09 |2,35 | 0,78 |
| CRUXEval | 52,32 | 18,88 | 34,76 | 12,7 | 0,06 | 15,58 |
| IFEval | 83,5 | 70,77 | 45,33 | 61,48 | 55,34 | 54,26 |
| Alpaca-Eval | 27,12 | 21,89 | 9,54 | 17,87 | 9,38 | 6,98 |
| MTBench | 8,53 | 7,61 | 7,1 | 7,03 | 6,37 | 6,03 |
| LiveBench | 36,83 | 40,73 | 21,65 | 18,79 | 14,97 | 14,1 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,1 GB de pesos más overhead de activaciones y caché KV; en la práctica, unos 4 GB en GPU.
- En cuantización de 8 bits: alrededor de 1,6 GB de pesos.
- En cuantización de 4 bits (GGUF Q4): alrededor de 1 GB de pesos, apto para GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 (RTX 3050, RTX 4060, T4); A100, H100 o L40S para despliegues con mayor concurrencia o tensor parallelism.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores sin cuantizar; en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers (última versión desde main), vLLM >= 0.9.0 y llama.cpp mediante los GGUF de la colección oficial de TII. No se menciona soporte de TGI ni Ollama en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8k | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Falcon-H1-1.5B-Deep (Instruct de ITLL) | 1,55B | No disponible | 66,11 | 82,34 | 73,78 | Falcon-LLM License | Hugging Face |
| Qwen3-1.7B | 1,7B | No disponible | 57,04 | 69,83 | 67,68 | Apache 2.0 (según Qwen) | Hugging Face |
| Qwen2.5-1.5B | 1,5B | No disponible | 59,76 | 57,47 | 56,1 | Apache 2.0 (según Qwen) | Hugging Face |
| Gemma3-1B | 1B | No disponible | 40,87 | 42,38 | 40,85 | Gemma Terms | Hugging Face |
| Llama3.2-1B | 1,2B | No disponible | 45,93 | 44,28 | 34,15 | Llama Community License | Hugging Face |
| Falcon3-1B | 1B | No disponible | 46,1 | 44,05 | 22,56 | Falcon-LLM License | Hugging Face |

Los datos de contexto de los modelos comparables no están disponibles en la información proporcionada. Las cifras de Falcon-H1-1.5B-Deep corresponden a la familia según la model card de TII.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo entrenado principalmente en inglés, es esperable un sesgo hacia contenidos y perspectivas anglosajonas.
- Riesgo de alucinación: como todo modelo de 1,5B, presenta riesgo de generar información incorrecta, especialmente en dominios especializados; TruthfulQA de 50,48 indica margen de mejora.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada en la información disponible; el soporte multilingüe se menciona de forma genérica sin listado de idiomas, por lo que el rendimiento fuera del inglés no está garantizado.
- Restricciones de licencia: la Falcon-LLM License no es una licencia permisiva tipo Apache o MIT; es necesario revisar los términos en https://falconllm.tii.ae/falcon-terms-and-conditions.html antes de uso comercial.
- Caveat de producción: el checkpoint ha sido publicado por un tercero (ITLL) sobre el modelo base de TII; no se documenta el protocolo de ajuste instruccional, la evaluación del checkpoint Instruct concreto ni su alineación, por lo que conviene validarlo en la tarea objetivo antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Falcon-H1-1.5B-Deep-Instruct
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-1.5B-Deep-Base
- Blog de lanzamiento de Falcon-H1: https://falcon-lm.github.io/blog/falcon-h1/
- Informe técnico (arXiv): https://arxiv.org/abs/2507.22448
- Términos de licencia: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Colección de GGUF de Falcon-H1: https://huggingface.co/collections/tiiuae/falcon-h1-6819f2795bc406da60fab8df
- Discord de TII: https://discord.gg/trwMYP9PYm
- Web de TII: https://www.tii.ae

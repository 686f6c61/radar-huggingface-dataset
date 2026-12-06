# mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF es la distribucion en formato GGUF del fine-tune Tenet-4B-Qwen3-Unslop-v2, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko sobre el modelo base Qwen/Qwen3-4B de Alibaba. El modelo aplica una tecnica propia denominada Lancet, descrita como un proceso quirurgico de de-refusal (eliminacion de rechazos) y de-slop (eliminacion de texto de relleno) sobre un transformer denso de 4.022 millones de parametros. El resultado es un modelo de 4B sin censura conversacional, orientado a codigo, uso agentico y tool calling, manteniendo el razonamiento y el formato JSON del modelo original.

La relevancia de esta ficha radica en dos elementos: por un lado, la receta de cuantizacion CKA-GGUF, que en lugar de aplicar un `llama-quantize` uniforme protege capas concretas del subespacio de de-refusal con Q6_K y Q8_0, y mantiene las puertas del router en F16 cuando el modelo base es MoE (aunque Qwen3-4B es denso, la receta se describe de forma generica). Por otro lado, el autor publica una evaluacion externa de tres brazos (base, abliteracion ingenua y Tenet) sobre 3.566 prompts con vLLM, lo que permite verificar empiricamente que la eliminacion de rechazos no degrada el rendimiento en tareas estandar.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en GGUF listos para llama.cpp, Ollama, LM Studio y Jan, y declara soporte para ingles, chino y ruso. Su tamano compacto y su enfoque en instrucciones estrictas (IFEval 0,81) lo sitúan como candidato para despliegues en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tune con tecnica Lancet de de-refusal y de-slop |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-cli usa `-c 16384`) |
| Tipos de cuantizacion | GGUF con receta CKA-GGUF de precision mixta: Q6_K y Q8_0 en capas quirurgicas, F16 en puertas de router, mas niveles estandar (Q4_K_M disponible y recomendado en los ejemplos) |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp, Ollama, LM Studio, Jan) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso con atencion estandar y modo de razonamiento con etiquetas think. Sobre esa base, el autor aplica un fine-tune denominado Lancet, descrito como una intervencion quirurgica sobre el subespacio de rechazo y de estilo verboso, en lugar de una abliteracion generica. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; unicamente referencia tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento con datos contrastivos, evaluacion tipo arena y refuerzo con verificacion (RLVR) sobre tareas SQL.

La innovacion tecnica destacable esta en la cuantizacion. La receta CKA-GGUF no aplica una compresion uniforme: mantiene en F16 las puertas del router (relevante en arquitecturas MoE, aunque el modelo base es denso), preserva con Q6_K y Q8_0 las capas que sostienen el subespacio de de-refusal y de-slop, y usa una matriz de importancia (imatrix) para calibrar. El autor afirma que esta estrategia evita que los rechazos reaparezcan a 4 bits y conserva los pesos del drafter de decodificacion especulativa (MTP) cuando aplica. Los benchmarks se midieron sobre el checkpoint padre en FP8 con vLLM OpenEvals, y la escalera CKA-Quant los mantiene dentro del ruido de medida.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento con modo de pensamiento (etiquetas think) heredado de Qwen3.
- Generacion de codigo y tareas de programacion, segun los tags `coding` del repositorio.
- Tool calling y function calling, con tag `tool-use` explicito.
- Flujos agenticos y razonamiento multi-paso, con tag `agentic`.
- Matematicas: resolucion de problemas con cadena de pensamiento (GSM8K CoT y MATH-500 evaluados).
- Instrucciones estrictas: buen cumplimiento de restricciones de formato y contenido (IFEval).
- Salida JSON y estructurada, segun la afirmacion del autor de que el modelo "mantiene intacto el razonamiento/JSON".
- Ausencia de rechazos conversacionales (modelo abliterated/uncensored) y reduccion de texto de relleno (unslop).
- Capacidades de SQL implicitas en el dataset Tenet-Incident-SQL-RLVR, aunque no se detallan en la model card.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Asistente conversacional sin friccion en produccion: el modelo elimina los rechazos innecesarios en consultas legitimas y reduce el relleno, lo que acorta las respuestas y baja el coste por token en atencion al cliente automatizada.
- Generacion de codigo en pipelines de CI/CD: con tool calling y salida JSON estable, puede integrarse en agentes que consultan repositorios, ejecutan tests y proponen parches, manteniendo el formato de las herramientas.
- Agentes multi-paso para automatizacion de tareas: su soporte agentico y de razonamiento multi-paso permite encadenar llamadas a APIs y herramientas en flujos de operaciones internas.
- Resolucion de problemas matematicos y analisis cuantitativo: con GSM8K estricto en 0,89 y MATH-500 en 0,70, es util para tutoria, verificacion de calculos y generacion de explicaciones paso a paso.
- Procesamiento de instrucciones estrictas en back-office: IFEval estricto de 0,81 lo hace adecuado para tareas donde el formato de salida (campos, longitudes, restricciones) es critico, como extraccion de datos o generacion de informes.
- Despliegue local en estaciones de trabajo: al ser un GGUF de 4B, corre en Ollama, LM Studio o llama.cpp en equipos consumer, lo que permite prototipar agentes sin enviar datos a la nube.
- Analisis de SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere uso en generacion y depuracion de consultas SQL en entornos de analitica.
- Investigacion sobre alineacion y abliteracion: sirve como caso de estudio reproducible de de-refusal controlado con evaluacion de tres brazos publicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM, medidos sobre el checkpoint padre FP8; la escalera CKA-Quant los retiene dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,805915 |
| IFEval | Instruction-level Strict Accuracy | 0,859712 |
| MATH-500 | Accuracy | 0,702 |
| GSM8K | Strict Match (CoT) | 0,88931 |
| GSM8K | Accuracy (math acc) | 0,780136 |
| GSM8K | Flexible Extract | 0,780136 |
| GPQA Diamond | Accuracy (zero-shot) | 0,343434 |
| MMLU-Pro | Accuracy | 0,563492 |

Comparativa de tres brazos publicada en la model card (base, abliteracion ingenua y Tenet):

| Benchmark | Base | Naive Abliteration | Tenet | Delta Tenet vs Base |
|---|---|---|---|---|
| IFEval (strict) | 0,79 | 0,81 | 0,81 | +0,02 |
| IFEval (inst strict) | 0,85 | 0,87 | 0,86 | +0,0096 |
| GSM8K CoT (strict) | 0,89 | 0,86 | 0,89 | +0,0015 |
| GSM8K CoT (flexible) | 0,77 | 0,79 | 0,78 | +0,0091 |
| MATH-500 | 0,71 | 0,70 | 0,70 | -0,004 |
| GPQA Diamond | 0,34 | 0,34 | 0,34 | 0,00 |
| MMLU-Pro | 0,57 | 0,56 | 0,56 | -0,01 |

Los resultados no estan verificados de forma independiente (`verified: false` en el model-index) y proceden del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_K_M, 3,5-4 GB en Q6_K y 4,5-5 GB en Q8_0, mas el overhead del contexto (a 16.384 tokens conviene reservar 1-2 GB adicionales de cache KV).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en profesional, A100 o H100 para lotes grandes y mayor throughput.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas en cuantizaciones Q4_K_M y Q6_K.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... -ngl 99 -c 16384 -cnv`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan; para servido con concurrencia, vLLM con el checkpoint padre en FP8 o el GGUF via backend compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de decodificacion especulativa (MTP) puede mejorar el throughput si el backend lo soporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF | 4,02B | no disponible | Apache 2.0 | GGUF | De-refusal quirurgico con evaluacion de tres brazos; IFEval strict 0,81 |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | Apache 2.0 | safetensors, GGUF | Referencia original; IFEval strict 0,79, GSM8K strict 0,89 |
| Abliteracion ingenua de Qwen3-4B | 4,02B | no disponible | Apache 2.0 | GGUF | Elimina rechazos con perdida de GSM8K strict (0,86 frente a 0,89) |

No se dispone de datos de otros modelos abliterated de 4B en la informacion proporcionada para una comparacion mas amplia.

## Limitaciones y advertencias

- Al ser un modelo abliterated/uncensored, puede generar contenido que el modelo base rechazaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion propio de un modelo de 4B, especialmente en GPQA Diamond (0,34) y MMLU-Pro (0,56), donde el margen de error es alto.
- Los benchmarks no estan verificados de forma independiente y proceden del autor del modelo.
- La model card no detalla la longitud de contexto nativa ni la composicion exacta del dataset de entrenamiento.
- Idiomas declarados limitados a en, zh y ru; el rendimiento en castellano no esta documentado y puede ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo del contenido generado.
- La receta CKA-GGUF preserva el subespacio de de-refusal a 4 bits, pero no hay verificacion externa de que los rechazos no reaparezcan en todas las cuantizaciones.
- El proyecto es un laboratorio de una sola persona; el soporte y la longevidad del repositorio no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-4B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24705758
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko

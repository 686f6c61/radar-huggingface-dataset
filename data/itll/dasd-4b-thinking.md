# ITLL/DASD-4B-Thinking

## Resumen

DASD-4B-Thinking es un modelo de lenguaje denso de 4.022 millones de parametros (4B) desarrollado por ITLL (Alibaba-Apsara) y especializado en razonamiento con cadena de pensamiento larga (Long-CoT). Se obtiene mediante post-entrenamiento de Qwen3-4B-Instruct-2507 (estudiante en modo no-thinking) destilado desde gpt-oss-120b (profesor) a traves de un pipeline de destilacion de secuencias alineado por distribucion. El objetivo es demostrar que la alineacion de distribucion importa mas que la cantidad de datos: alcanza resultados de razonamiento de nivel flagship con solo 448K muestras de entrenamiento, un orden de magnitud menos que otros esfuerzos comparables.

El modelo cubre matematicas, generacion de codigo y razonamiento cientifico, y esta publicado bajo licencia Apache 2.0 con pesos en safetensors compatibles con transformers y text-generation-inference. Su relevancia actual radica en que establece una nueva linea base para destilacion eficiente en datos y demuestra que un modelo de 4B puede ejecutarse en hardware de consumo mientras supera a modelos significativamente mas grandes en benchmarks como AIME24, AIME25, LiveCodeBench y GPQA-D.

La receta de datos y el pipeline (temperature-scheduled, divergence-aware sampling y mixed-policy distillation) se publican como datasets abiertos, y la misma receta escala a arquitecturas mayores como DASD-30B-A3B-Thinking-Preview (MoE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros en modo no-thinking, y se post-entrena mediante destilacion de secuencias desde gpt-oss-120b como profesor. El pipeline, denominado Distribution-Aligned Sequence Distillation, incorpora tres componentes: aprendizaje con temperatura programada (temperature-scheduled learning), muestreo consciente de divergencia (divergence-aware sampling) y destilacion de politica mixta (mixed-policy distillation). El entrenamiento utiliza 448K muestras, divididas en 105K respuestas de baja temperatura para estabilidad (etapa 1) y 330K respuestas de alta temperatura para diversidad (etapa 2), generadas de forma off-policy.

Los datasets de entrenamiento publicados son Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y su variante con logprobs. La innovacion principal es el reexamen sistematico de la destilacion a nivel de secuencia y la demostracion de que la alineacion de distribucion permite transferir capacidad de razonamiento con un orden de magnitud menos de datos. No se menciona uso de RLHF o DPO en la informacion disponible; el pipeline es puramente de destilacion supervisada a nivel de secuencia.

## Capacidades

- Razonamiento con cadena de pensamiento larga (Long-CoT) en matematicas, codigo y ciencia.
- Generacion de codigo, evaluada en LiveCodeBench v5 y v6.
- Razonamiento matematico competitivo, evaluado en AIME24 y AIME25.
- Razonamiento cientifico de nivel graduado, evaluado en GPQA-D.
- Modo thinking: el modelo esta especializado en generar trazas de razonamiento largas (etiquetas think).
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Vision y audio: no disponibles.

## Casos de uso

- Resolucion de problemas matematicos competitivos: el modelo puede generar cadenas de razonamiento largas paso a paso, adecuado para tutoria automatica o generacion de problemas resueltos gracias a su rendimiento en AIME24 (88.5) y AIME25 (83.3).
- Generacion de codigo en pipelines de desarrollo: con 69.3 en LiveCodeBench v5 y 67.5 en v6, puede integrarse en asistentes de programacion o revision de codigo donde se requiera razonamiento explicito sobre el algoritmo.
- Razonamiento cientifico asistido: su 68.4 en GPQA-D lo hace util para responder preguntas de nivel graduado en fisica, quimica y biologia dentro de entornos educativos o de investigacion preliminar.
- Destilacion y generacion de datos sinteticos: al ser un estudiante destilado de gpt-oss-120b con receta abierta, sirve como generador de trazas de razonamiento para entrenar modelos menores o para reproducir el pipeline publicado.
- Despliegue en hardware de consumo: con 4B parametros y pesos safetensors, puede ejecutarse en GPU de consumo para prototipos de razonamiento local sin depender de APIs externas.
- Evaluacion comparativa de tecnicas de destilacion: investigadores pueden usar el checkpoint y los datasets publicados para reproducir y comparar metodos de destilacion a nivel de secuencia con 448K muestras.
- Educacion y tutoria automatizada: el modo thinking permite mostrar el proceso de resolucion, no solo la respuesta final, lo que encaja en plataformas de aprendizaje que exigen explicaciones detalladas.

## Benchmarks y rendimiento

| Modelo | Datos | AIME24 | AIME25 | LiveCodeBench v5 | LiveCodeBench v6 | GPQA-D |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 | No | - | 81.3 | - | 55.2 | 65.8 |
| Qwen3-14B | No | 79.3 | 70.4 | 63.5 | - | 64.0 |
| Qwen3-32B | No | 81.4 | 72.9 | 65.7 | - | 68.4 |
| DeepSeek-R1-0528-Qwen3-8B | No | 86.0 | 76.3 | 60.5 | - | 61.1 |
| GLM-Z1-32B-0414 | No | 80.8 | 63.6 | 59.1 | - | 66.1 |
| GLM-Z1-9B-0414 | No | 76.4 | 56.6 | 51.8 | - | 58.5 |
| Mistral3-3B | No | - | 72.1 | 54.8 | - | 53.4 |
| Mistral3-8B | No | - | 78.7 | 61.6 | - | 66.8 |
| AM-thinking-v1 | Si | 85.3 | 74.4 | 70.3 | - | - |
| POLARIS-4B-Preview | Si | 81.2 | 79.4 | - | - | - |
| OpenThoughts3-7B | Si | 69.0 | 53.3 | 51.7 | - | 53.7 |
| Pai-DistillQwen-ThoughtY-4B | Si | 76.7 | - | - | - | 56.1 |
| Pai-DistillQwen-ThoughtY-8B | Si | 76.7 | - | - | - | 62.1 |
| NVIDIA-OpenReasoning-Nemotron-7B | Si | 84.7 | 78.2 | 63.9 | - | 61.4 |
| NVIDIA-Nemotron-Ultra-253B | Si | 80.8 | 72.5 | 68.1 | - | 76.0 |
| DASD-4B-Thinking (este modelo) | Si | 88.5 | 83.3 | 69.3 | 67.5 | 68.4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano (4B parametros), en precision completa (fp16) requeriria aproximadamente 8 GB de pesos, y en cuantizaciones de 4 bits alrededor de 2-3 GB, aunque estos valores son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible en la informacion.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 4B parametros y el repo de 8.1 GB, pero no confirmado oficialmente.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles. Otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME24 | AIME25 | GPQA-D | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| DASD-4B-Thinking | 4B denso | no disponible | 88.5 | 83.3 | 68.4 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Thinking-2507 | 4B denso | no disponible | - | 81.3 | 65.8 | no disponible | Hugging Face |
| POLARIS-4B-Preview | 4B denso | no disponible | 81.2 | 79.4 | - | no disponible | Hugging Face |
| DeepSeek-R1-0528-Qwen3-8B | 8B denso | no disponible | 86.0 | 76.3 | 61.1 | no disponible | Hugging Face |
| NVIDIA-OpenReasoning-Nemotron-7B | 7B denso | no disponible | 84.7 | 78.2 | 61.4 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3 y destilar de gpt-oss-120b, puede heredar sesgos de ambos.
- Riesgo de alucinacion: inherente a los modelos de razonamiento con cadenas largas; las trazas extensas pueden contener pasos plausibles pero incorrectos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan especificados, lo que impide garantizar su comportamiento fuera del ingles o en ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y profesor (Qwen3-4B-Instruct-2507 y gpt-oss-120b) y de los datasets empleados.
- Caveat para produccion: el modelo esta especializado en Long-CoT, por lo que genera respuestas largas y con mayor latencia y coste de tokens; no es adecuado para tareas que requieran respuestas cortas o de baja latencia.
- El pipeline es de destilacion sin RL; puede ser menos robusto que modelos entrenados con RL a gran escala en dominios fuera de matematicas, codigo y ciencia.
- No hay informacion sobre cuantizaciones oficiales ni sobre rendimiento en tool calling o agentes, lo que limita su uso en flujos agenticos sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/DASD-4B-Thinking
- Checkpoint oficial (Alibaba-Apsara): https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- Checkpoint MoE preview: https://huggingface.co/Alibaba-Apsara/DASD-30B-A3B-Thinking-Preview
- Dataset de entrenamiento: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset con logprobs: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
- Repositorio GitHub: https://github.com/D2I-ai/dasd-thinking
- Informe tecnico (arXiv 2601.09088): https://arxiv.org/abs/2601.09088
- Referencia adicional (arXiv 2512.20908): https://arxiv.org/abs/2512.20908

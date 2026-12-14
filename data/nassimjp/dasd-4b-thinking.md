# nassimjp/DASD-4B-Thinking

## Resumen

DASD-4B-Thinking es un modelo de lenguaje denso de 4.022 millones de parametros especializado en razonamiento de cadena de pensamiento larga (Long-CoT) en matematicas, generacion de codigo y razonamiento cientifico. Lo publica el equipo DASD (repositorio D2I-ai) y se construye mediante post-entrenamiento sobre Qwen3-4B-Instruct-2507, actuando este como estudiante no-thinking, y destilacion desde gpt-oss-120b como profesor. La tecnica central es una pipeline de destilacion de secuencias alineada por distribucion (distribution-aligned sequence distillation) que combina aprendizaje con temperatura programada, muestreo consciente de divergencia y destilacion de politica mixta.

La relevancia del modelo reside en su eficiencia de datos: alcanza resultados de razonamiento de nivel flagship con solo 448K muestras de entrenamiento, un orden de magnitud menos que esfuerzos comparables. En los benchmarks publicados por el autor supera a modelos notablemente mayores como Qwen3-32B, DeepSeek-R1-0528-Qwen3-8B o NVIDIA-Nemotron-Ultra-253B en varias pruebas de razonamiento matematico y de codigo, manteniendo un tamano que puede ejecutarse en hardware de consumo.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con transformers y text-generation-inference. La receta de datos y la pipeline se han liberado como datasets publicos, y la misma receta se ha escalado a una variante MoE de 30B (DASD-30B-A3B-Thinking-Preview).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros en modo no-thinking, y se post-entrena mediante destilacion de secuencias desde gpt-oss-120b. La pipeline, denominada Distribution-Aligned Sequence Distillation, introduce tres componentes: aprendizaje con temperatura programada (temperature-scheduled learning), muestreo consciente de divergencia (divergence-aware sampling) y destilacion de politica mixta (mixed-policy distillation). El objetivo es transferir capacidad de razonamiento Long-CoT minimizando el desajuste distribucional entre profesor y estudiante.

El dataset de entrenamiento consta de 448K muestras, organizado en dos etapas: 105K respuestas generadas a baja temperatura para estabilidad (etapa 1) y 330K respuestas a alta temperatura para diversidad (etapa 2). Los datos se publican como Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b y su variante con logprobs. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La misma receta se ha aplicado a una variante MoE de 30B (DASD-30B-A3B-Thinking-Preview), lo que sugiere que el metodo generaliza a arquitecturas mayores sin RL adicional.

## Capacidades

- Razonamiento matematico de cadena larga: entrenado especificamente para Long-CoT en problemas de competicion (AIME24, AIME25).
- Generacion de codigo: evaluado en LiveCodeBench v5 y v6, con soporte para problemas de programacion competitiva.
- Razonamiento cientifico: evaluado en GPQA-D, orientado a preguntas de nivel posgrado en fisica, quimica y biologia.
- Modo thinking: el modelo genera cadenas de pensamiento largas antes de la respuesta final (etiquetas think).
- Generacion de texto conversacional: pipeline text-generation con soporte para conversaciones multi-turno.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (modelo puramente de texto).

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado para generar cadenas de razonamiento largas y alcanza 88.5 en AIME24 y 83.3 en AIME25, por lo que es adecuado para tutoria automatica de matematicas avanzadas o generacion de soluciones paso a paso verificables.
- Generacion de codigo en entornos de programacion competitiva: con 69.3 en LiveCodeBench v5 y 67.5 en v6, puede integrarse en asistentes de coding que necesiten resolver problemas algoritmicos con explicacion del razonamiento.
- Evaluacion cientifica automatizada: su 68.4 en GPQA-D lo hace util para generar respuestas razonadas a preguntas de nivel posgrado, por ejemplo en plataformas de estudio o generacion de material docente.
- Destilacion y research sobre eficiencia de datos: al liberar la receta y los datasets, sirve como base reproducible para experimentos de destilacion de secuencias y alineacion distribucional en entornos academicos.
- Despliegue en hardware de consumo: con 4B parametros y pesos safetensors, puede ejecutarse en GPUs consumer para prototipos de asistentes de razonamiento sin infraestructura de datacenter.
- Generacion de datos sinteticos de razonamiento: puede emplearse como generador de trazas CoT para entrenar modelos menores o para aumentar datasets de razonamiento en dominios cientificos.
- Asistente de analisis tecnico con contexto conversacional: su pipeline conversacional permite integrarlo en interfaces de chat para explicar soluciones matematicas o de codigo paso a paso.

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
| DASD-4B-Thinking (Ours) | Si | 88.5 | 83.3 | 69.3 | 67.5 | 68.4 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 12-16 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos, apto para GPUs consumer de gama media-alta.
- Cuantizacion a 4 bits: alrededor de 2,5-3 GB de pesos, ejecutable en GPUs consumer con 6-8 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con alto throughput; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia local.
- Cabe en GPU consumer: si, en modelos con al menos 8 GB de VRAM usando cuantizacion de 4 u 8 bits; en bf16 requiere GPUs de 16 GB o superiores.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (TGI), endpoints compatibles; no se confirma soporte oficial de vLLM, llama.cpp u Ollama en la informacion disponible, aunque al ser un modelo Qwen3 derivado en safetensors es probable la conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME25 | GPQA-D | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DASD-4B-Thinking | 4B denso | no disponible | 83.3 | 68.4 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Thinking-2507 | 4B denso | no disponible | 81.3 | 65.8 | Apache 2.0 | Hugging Face |
| DeepSeek-R1-0528-Qwen3-8B | 8B denso | no disponible | 76.3 | 61.1 | MIT (segun modelo base) | Hugging Face |
| NVIDIA-OpenReasoning-Nemotron-7B | 7B denso | no disponible | 78.2 | 61.4 | no disponible | Hugging Face |
| POLARIS-4B-Preview | 4B denso | no disponible | 79.4 | - | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3 y de datos destilados de gpt-oss-120b, puede heredar sesgos de ambos.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; las cadenas de razonamiento largas pueden contener pasos plausibles pero incorrectos, especialmente fuera de los dominios de entrenamiento (matematicas, codigo, ciencia).
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card; conviene verificar la configuracion del modelo base Qwen3-4B-Instruct-2507 antes de usarlo en produccion con contextos largos.
- Limitaciones de idioma: no se declaran idiomas soportados; el entrenamiento se centra en razonamiento en ingles segun los benchmarks publicados, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, deben respetarse las licencias de los datos de destilacion y del modelo profesor subyacente.
- Caveat de produccion: el modelo esta especializado en modo thinking; para tareas de baja latencia o conversacion simple puede ser mas lento que variantes no-thinking.
- Al ser un modelo recien publicado (0 descargas, 0 likes en el momento de la ficha), carece de validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/DASD-4B-Thinking
- Checkpoint oficial en Hugging Face: https://huggingface.co/Alibaba-Apsara/DASD-4B-Thinking
- Variante MoE 30B: https://huggingface.co/Alibaba-Apsara/DASD-30B-A3B-Thinking-Preview
- Dataset de destilacion: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b
- Dataset con logprobs: https://huggingface.co/datasets/Alibaba-Apsara/Superior-Reasoning-SFT-gpt-oss-120b-Logprob
- Repositorio GitHub: https://github.com/D2I-ai/dasd-thinking
- Informe tecnico (arXiv 2601.09088): https://arxiv.org/abs/2601.09088
- Paper adicional citado (arXiv 2512.20908): https://arxiv.org/abs/2512.20908

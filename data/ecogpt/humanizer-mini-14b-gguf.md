# ecogpt/humanizer-mini-14b-GGUF

## Resumen

EcoHuman Mini 14B (GGUF imatrix) es un modelo denso de 14.768.307.200 parámetros (14,8B) especializado en "humanizar" texto: reescribe borradores generados por IA para que suenen a escritura humana manteniendo hechos, cifras y estructura. Lo desarrolla EcoGPT (Karsten Palmer, @karsten-ml) y se obtiene por destilación one-shot de EcoHuman-1 (122,6B, derivado a su vez de Mistral-Large-Instruct-2411) sobre la arquitectura Qwen/Qwen3-14B.

La relevancia práctica está en su formato: se distribuye únicamente como GGUF con cuantizaciones generadas mediante imatrix de dominio, y usa una plantilla ChatML sin modo de razonamiento (sin bloques think), de modo que responde directamente en vLLM, llama.cpp, Ollama, LM Studio y MLX. Con cuantizaciones de 7,55 a 14,62 GiB, cabe en GPU de consumo de 12-16 GB de VRAM.

El modelo está orientado a un caso de uso muy concreto (reescritura de voz y estilo en inglés) y su licencia es la Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial o de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen/Qwen3-14B (plantilla ChatML sin modo de razonamiento) |
| Parametros totales | 14.768.307.200 (14,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa -c 4096) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (Q3_K_M descartada por degradacion en el smoke gate) |
| Idiomas soportados | Ingles (en) |
| Licencia | MRL-0.1 (Mistral AI Research License, uso no comercial / investigacion) |
| Formato de pesos | GGUF (imatrix de dominio); existen variantes FP8 y MLX-8bit/4bit en otros repos de la familia |

## Arquitectura y entrenamiento

El modelo es un transformer denso Qwen3-14B destilado en un solo paso (one-shot) desde EcoHuman-1, un modelo maestro de 122,6B derivado de Mistral-Large-Instruct-2411. La destilación transfiere la capacidad de reescritura de voz humana del maestro a un estudiante de 14,8B, con el objetivo de reducir requisitos de cómputo manteniendo el comportamiento de reescritura. La arquitectura base del estudiante es Qwen/Qwen3-14B (Apache 2.0), aunque los pesos resultantes quedan sujetos a la licencia del maestro.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Las cuantizaciones GGUF se generaron con un fichero imatrix específico de dominio y se filtraron con un smoke gate de 16 documentos evaluados con EcoSlop-9B; Q3_K_M se excluyó por degradación (joint 3/16). El modelo no usa bloques de razonamiento: la plantilla ChatML es directa y emite la reescritura de inmediato.

## Capacidades

- Reescritura de texto en un solo paso: transforma borradores generados por IA en prosa con voz humana, manteniendo idioma, registro y punto de vista.
- Preservación de fidelidad mecánica: conserva estructura de párrafos, listas numeradas y con viñetas, nombres propios, números, fechas, citas directas, URL, marcadores de posición y encabezados.
- Control de longitud: la relación de longitud mediana respecto al original es de 0,95x.
- Retención de números: 0,936 en la suite de evaluación de 64 documentos.
- Generación de texto conversacional en inglés con plantilla ChatML.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento.
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo recibe el borrador como único mensaje de usuario y devuelve una versión con voz humana conservando cifras, fechas y encabezados, lo que lo hace adecuado para comunicaciones corporativas donde la fidelidad factual es crítica.
- Adaptación de ensayos y prosa académica de estudiantes: con una tasa de retención de números de 0,936 y preservación de citas directas, puede reescribir trabajos manteniendo referencias y datos sin introducir afirmaciones nuevas.
- Limpieza de explicaciones técnicas: los explainers técnicos generados por IA se reescriben manteniendo URL, marcadores de posición y estructura de secciones, útil en documentación y bases de conocimiento.
- Preprocesado en pipelines editoriales: al ejecutarse en llama.cpp u Ollama con cuantización Q4_K_M (8,38 GiB), puede integrarse en flujos por lotes que normalizan el estilo de borradores antes de revisión humana.
- Evaluación de detectores de IA: al reducir la puntuación de detección (37,5% de aprobación conjunta en la suite de 64 documentos), sirve como referencia para calibrar y auditar detectores propios en laboratorio.
- Investigación sobre destilación: el par maestro 122,6B / estudiante 14,8B con métricas publicadas permite estudiar la transferencia de estilo y la degradación por cuantización (Q8_0 con 9/16 frente a IQ4_XS con 3/16 en el smoke gate).
- Despliegue local en estaciones de trabajo: con 12-16 GB de VRAM o 16-24 GB en Mac (variantes MLX), permite reescritura sin conexión a servicios externos.

## Benchmarks y rendimiento

Evaluación sobre una suite de 64 documentos generados por IA estrictamente disjuntos, en un solo paso (K=1), puntuada con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) más comprobaciones automáticas de fidelidad mecánica:

| Modelo | EcoSlop GZ5 | EcoSlop PG41 | Joint | Fidelidad mecánica | Estricto (Joint + mecánica) | Ratio de longitud mediano | Retención de números |
|---|---:|---:|---:|---:|---:|---:|---:|
| Maestro EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 14B (GGUF imatrix) | 24/64 (37,5%) | 44/64 (68,8%) | 24/64 (37,5%) | 75,0% | 28,1% | 0,95x | 0,936 |

Rendimiento por cuantización (smoke gate de 16 documentos con EcoSlop-9B):

| Cuantizacion | Tamano | Smoke-16 GZ5 | Smoke-16 PG41 | Smoke-16 Joint | Fidelidad mecanica | Loops/Bad |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 14,62 GiB | 9/16 | 11/16 | 9/16 | 37,5% | 0 |
| Q6_K | 11,29 GiB | 5/16 | 9/16 | 5/16 | 56,2% | 0 |
| Q5_K_M | 9,79 GiB | 6/16 | 9/16 | 6/16 | 43,8% | 0 |
| Q4_K_M | 8,38 GiB | 4/16 | 11/16 | 4/16 | 31,2% | 0 |
| IQ4_XS | 7,55 GiB | 3/16 | 8/16 | 3/16 | 50,0% | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,55 GiB (IQ4_XS) y 14,62 GiB (Q8_0) de pesos, más overhead de contexto KV; con Q4_K_M (8,38 GiB) es viable en GPU de 12 GB.
- GPU recomendadas: el autor indica 12-16 GB de VRAM para la familia 14B; encajan RTX 3060 12 GB, RTX 4070/4070 Super, RTX 4080/4090 y GPUs de datacenter (A100, H100) para mayor throughput. No hay cifras de latencia ni throughput publicadas.
- Cabe en GPU de consumo: sí, desde 12 GB con Q4_K_M o IQ4_XS; en Mac, 16-24 GB con las variantes MLX-8bit/4bit.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, MLX y vLLM, según la model card; el repo está marcado como endpoints_compatible.
- Parámetros de muestreo recomendados: temperature 0,95, top_p 0,96, min_p 0,020, presence_penalty 0,08, stop tokens <|im_end|> y <|endoftext|>; contexto de ejemplo 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 14B (este) | 14,8B denso | No disponible | Reesritura humanizadora en ingles | MRL-0.1 (no comercial) | GGUF, FP8, MLX en Hugging Face |
| EcoHuman Mini 9B | No disponible | No disponible | Misma tarea, menor tamano (8 GB VRAM) | MRL-0.1 (no comercial) | GGUF, FP8, MLX en Hugging Face |
| EcoHuman Mini 27B | No disponible | No disponible | Misma tarea, mayor tamano (24 GB VRAM) | MRL-0.1 (no comercial) | GGUF, FP8, MLX en Hugging Face |
| EcoHuman-1 (maestro) | 122,6B | No disponible | Misma tarea, calidad maxima | MRL-0.1 (no comercial) | NVFP4 en Hugging Face |
| Qwen/Qwen3-14B (base) | 14,8B denso | No disponible | Proposito general | Apache 2.0 | Multiples formatos |

No se dispone de comparativas con modelos de reescritura de terceros en la información proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial o de investigación; el uso comercial requiere licencia separada de Mistral AI. Cualquier uso permitido, derivado, benchmark o publicación debe atribuir a EcoGPT con enlaces a ecogpt.com y al repositorio.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación y de omisión: aunque la retención de números es de 0,936 y la fidelidad mecánica del 75%, un 25% de los casos no supera las comprobaciones automáticas; conviene revisión humana en documentos con datos sensibles.
- Las métricas de detección provienen de un sustituto calibrado (dualdet-v3-9b), no de GPTZero o Pangram en vivo, por lo que no deben citarse como puntuaciones de terceros.
- Degradación por cuantización: Q8_0 obtiene 9/16 en el smoke gate frente a 3/16 de IQ4_XS; en producción conviene validar la cuantización elegida con datos propios.
- Q3_K_M se excluyó por degradación; no se recomienda bajar de IQ4_XS.
- El modelo está diseñado para reescribir, no para responder preguntas ni razonar; no se documentan capacidades de tool calling ni de agente.
- La evaluación se limita a 64 documentos y a un smoke gate de 16; el tamaño muestral es reducido.
- Al derivar del maestro (Mistral-Large-Instruct-2411), pueden heredarse sesgos del mismo, no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF
- Modelo maestro: https://huggingface.co/ecogpt/humanizer-v195b
- Detector usado en evaluación: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia 9B: https://huggingface.co/ecogpt/humanizer-mini-9b · https://huggingface.co/ecogpt/humanizer-mini-9b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Familia 14B: https://huggingface.co/ecogpt/humanizer-mini-14b · https://huggingface.co/ecogpt/humanizer-mini-14b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Familia 27B: https://huggingface.co/ecogpt/humanizer-mini-27b · https://huggingface.co/ecogpt/humanizer-mini-27b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Flagship 122,6B: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about
- Proyecto relacionado: https://www.ecogpt.co/ · https://www.ecogpt.co/about
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Licencia Mistral AI Research: https://mistral.ai/contact/

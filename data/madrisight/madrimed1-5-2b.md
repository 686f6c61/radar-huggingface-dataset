# madrisight/madrimed1.5-2B

## Resumen
MadriMed 1.5 2B (`madrisight/madrimed1.5-2B`) es un modelo vision-lenguaje multimodal de 2.127.532.032 parametros orientado a dominio medico, desarrollado por Madrisight. Se construye como un fine-tune de `Qwen/Qwen3-VL-2B-Thinking`, por lo que hereda la arquitectura Qwen3-VL (transformador multimodal con torre de vision y cabeza de lenguaje de 2B) y el modo de razonamiento por etiquetas think del modelo base. Su pipeline declarado en Hugging Face es `image-text-to-text`, con soporte de `transformers` y pesos en `safetensors`.

El modelo aborda la respuesta a preguntas visuales medicas (VQA) sobre imagen clinica: radiologia (CT, MRI, rayos X), histopatologia y literatura biomedica. Su relevancia actual radica en que ofrece capacidades de razonamiento clinico con solo 2B de parametros, un tamano que cabe en GPU de consumo y en Apple Silicon (MPS), lo que facilita despliegues locales en entornos con restricciones de hardware o de privacidad de datos clinicos.

La version 1.5 se presenta como continuacion directa de `madriMed-VL-2B` y `madrimed1.2-VL-2B`, con mejoras medidas en PubMedQA (71,80 %), SLAKE (69,74 %), PathVQA (50,82 %) y MedXpertQA-MM (24,70 %). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL multimodal (torre de vision + modelo de lenguaje; fine-tune de Qwen/Qwen3-VL-2B-Thinking) |
| Parametros totales | 2.127.532.032 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en` segun la model card); no se documentan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 8,5 GB) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-VL-2B-Thinking`, es decir, un transformador multimodal con codificador visual y decodificador de lenguaje de aproximadamente 2,1B parametros que incorpora un modo de razonamiento explicito mediante etiquetas think. Sobre esa base, Madrisight aplica lo que la model card denomina Weight-Space Programming (WSP), una combinacion de tres tecnicas: fusion progresiva de checkpoints LoRA, AlphaEdit Null-Space MEMIT a nivel de activaciones sobre `layers 24-27 mlp.down_proj`, y Contrastive Activation Steering en capas intermedias (`layers 16-20`).

Segun la documentacion del autor, el objetivo de WSP es calibrar las fronteras de decision clinica sin entrenamiento adicional por gradiente. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon etapas de RLHF o DPO. Las referencias a benchmarks de evaluacion (VQA-RAD, SLAKE, MedXpertQA, MedMCQA, PubMedQA, MedQA, PathVQA) aparecen como etiquetas y como resultados, pero no se especifica si forman parte del conjunto de entrenamiento.

## Capacidades
- Generacion de texto y razonamiento multimodal: responde preguntas sobre imagenes clinicas combinadas con contexto textual.
- Razonamiento clinico paso a paso: el prompt de ejemplo de la model card solicita una estructura explicita de hallazgos clave, diagnostico diferencial, eliminacion de opciones y conclusion final.
- Modo de razonamiento con etiquetas think, heredado del modelo base Qwen3-VL-2B-Thinking.
- Visual question answering medico en radiologia (CT, MRI, rayos X) e histopatologia.
- Preguntas de opcion multiple de tipo tablero medico (formatos USMLE y MedXpertQA).
- Comprension de literatura biomedica en formato textual (PubMedQA, MedQA).
- Soporte de conversacion multi-turno segun las etiquetas del modelo (`conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible explicitamente; el razonamiento estructurado por pasos se induce por prompt.

## Casos de uso
- Triaje asistido de radiologia: el modelo analiza una imagen (por ejemplo, una mamografia o una radiografia de torax) junto con la historia clinica en texto y genera un diagnostico diferencial con justificacion por opciones. Su tamano de 2B permite ejecutarlo en una estacion de trabajo local dentro del hospital.
- Apoyo a la docencia medica: generacion de explicaciones paso a paso para preguntas tipo USMLE o MedXpertQA, utiles para simulacros de examen con imagenes asociadas.
- Revision de histopatologia en investigacion: clasificacion y descripcion de laminas (PathVQA) para priorizar casos en estudios retrospectivos, con 50,82 % de acierto global y 64,00 % en preguntas binarias.
- Busqueda y resumen de literatura biomedica: respuesta a preguntas cerradas sobre articulos (PubMedQA, 71,80 %) para filtrar candidatos antes de una revision manual.
- Prototipos de asistente clinico multilingue limitado a ingles: conversaciones multi-turno sobre casos con imagenes adjuntas, desplegables en Apple Silicon via MPS o en GPU de consumo.
- Evaluacion comparativa de modelos medicos: uso como linea base de 2B para medir el efecto de tecnicas de edicion de pesos (WSP) frente a fine-tuning clasico en benchmarks de VQA medica.
- Documentacion automatica de estudios de imagen: generacion de borradores de informe con hallazgos clave y alternativas diagnosticas para revision posterior por un especialista.

## Benchmarks y rendimiento

| Benchmark | MadriMed 1.5 2B | MadriMed 1.2 2B | Referencia adicional |
|---|---|---|---|
| PubMedQA | 71,80 % | 66,60 % | no disponible |
| MedQA-USMLE (4 opciones) | 42,26 % | 41,56 % | no disponible |
| SLAKE (Radiologia) | 69,74 % | 69,36 % | no disponible |
| SLAKE binario / abierto | 73,80 % / 67,71 % | no disponible | no disponible |
| SLAKE Modality EM / Quantity EM | 92,9 % / 88,5 % | no disponible | no disponible |
| PathVQA (validacion) | 50,82 % | 48,29 % | no disponible |
| PathVQA binario / abierto | 64,00 % / 37,68 % | no disponible | no disponible |
| VQA-RAD (test) | 64,30 % | no disponible | no disponible |
| VQA-RAD binario / abierto | 69,32 % / 58,00 % | no disponible | no disponible |
| MedXpertQA global | 19,16 % | 18,02 % | no disponible |
| MedXpertQA multimodal | 24,70 % | 23,50 % | MedGemma 4B: 24,43 % |
| MedXpertQA texto | 14,65 % | 13,55 % | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generalistas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 2,127B parametros, en FP16/BF16 el peso ocupa aproximadamente 4,3 GB; en FP32, unos 8,5 GB (coincide con el tamano del repositorio). El ejemplo de la model card usa `dtype=torch.float32`.
- GPU recomendadas: no se indica una lista oficial. La model card muestra un distintivo de Apple Silicon (MPS) y el codigo de ejemplo selecciona `mps`, `cuda` o `cpu` automaticamente.
- GPU de consumo: por tamano (2,1B), es compatible con GPU de consumo con al menos 8 GB de VRAM en FP16; no se publican mediciones especificas.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `Qwen3VLForConditionalGeneration`. No se documentan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados. El Hub marca `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MadriMed 1.5 2B | 2,127B | no disponible | PubMedQA 71,80 %; SLAKE 69,74 %; PathVQA 50,82 %; MedXpertQA-MM 24,70 % | Apache 2.0 | Hugging Face |
| MadriMed 1.2 2B | ~2B (no confirmado) | no disponible | PubMedQA 66,60 %; SLAKE 69,36 %; PathVQA 48,29 %; MedXpertQA-MM 23,50 % | no disponible | Hugging Face |
| MedGemma 4B | 4B (segun la model card) | no disponible | MedXpertQA-MM 24,43 % | no disponible en esta ficha | referenciado en la model card |
| Qwen3-VL-2B-Thinking (base) | ~2,1B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias
- Modelo de uso asistencial, no diagnostico: no debe emplearse como unico criterio en decisiones clinicas; sus puntuaciones en MedQA-USMLE (42,26 %) y MedXpertQA (19,16 %) estan lejos de un rendimiento fiable para uso autonomo.
- Riesgo de alucinacion en imagenes y hallazgos: como VLM de 2B, puede generar descripciones visuales plausibles pero incorrectas; requiere validacion por especialista.
- Sesgos: no se documentan analisis de sesgo por poblacion, modalidad o equipo de imagen en la informacion disponible.
- Idioma: solo se declara ingles; no hay garantia de rendimiento en castellano.
- Datos de entrenamiento no transparentes: no se detallan la composicion del dataset ni si los benchmarks de evaluacion se solapan con datos de entrenamiento, lo que limita la interpretacion de los resultados.
- Longitud de contexto: no publicada, lo que impide planificar cargas con historiales clinicos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia no cubre la responsabilidad regulatoria del uso medico; en la UE puede aplicar el Reglamento de IA para sistemas de alto riesgo en sanidad.
- Cuantizacion: no hay variantes cuantizadas oficiales publicadas; el despliegue en hardware limitado exige cuantizar por cuenta propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/madrisight/madrimed1.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking
- Version anterior: https://huggingface.co/madrisight/madriMed-VL-2B
- Version anterior: https://huggingface.co/madrisight/madrimed1.2-VL-2B
- Repositorio de imagenes de la model card: https://github.com/krrish-v/all_huggingface
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada

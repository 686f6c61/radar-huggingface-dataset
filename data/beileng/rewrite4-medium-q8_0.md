# beileng/rewrite4-medium-q8_0

## Resumen

rewrite4-medium es un modelo de lenguaje especializado en la reescritura de novelas web en chino, desarrollado por el usuario beileng. No es un modelo de generación creativa desde cero, sino una herramienta de "des-AI-zación" (去 AI 味): recibe texto narrativo degradado producido por otros modelos, con puntuaciones de probabilidad de "estilo AI" anotadas frase a frase por un clasificador auxiliar, y devuelve una reescritura que preserva la trama y los personajes pero suena más humana. Está construido sobre el modelo base Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parámetros, y se distribuye aquí en formato GGUF con cuantización Q8_0.

La versión publicada en este repositorio es la cuantización Q8_0 (29,0 GB), pensada para despliegues locales con 32 GB o más de VRAM o con suficiente memoria RAM. El autor recomienda IQ4_XS (14,4 GB) como opción principal para la mayoría de usuarios y FP8 (30,4 GB) para servidores con 48 GB o 72 GB de VRAM. La familia rewrite4 incluye además planes para versiones large, small y fast basadas en futuros modelos Qwen4 y en un modelo Loop Transformer de 9B de SenseTime.

Es relevante ahora porque representa un caso concreto de modelo verticalizado en una tarea muy específica (reescritura estilística de ficción china) con un pipeline de evaluación propio (puntuaciones JEV), y porque incorpora decodificación especulativa MTP reentrenada. No obstante, el propio autor advierte en la model card de que esta versión muestra signos de sobreajuste y produce errores gramaticales en algunos escenarios, recomendando no usarla todavía en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de ejemplo con `-c 16384`); longitud de entrenamiento no disponible |
| Tipos de cuantizacion | Q8_0 (este repo); familia: BF16, FP8 (W8A8), NVFP4, IQ4_XS, Q4_K_M, Q3_K_M |
| Idiomas soportados | Chino (zh); el autor menciona "consistencia multilingüe" y dialectos como capacidad, sin lista detallada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros, y se ajusta mediante LoRA estratificado con rangos efectivos calibrados por módulo sobre el dataset v15 (publicado como beileng/rewrite-v15). El entrenamiento emplea destilación KL on-policy para una cabeza de decodificación especulativa MTP (multi-token prediction) reentrenada, que se usa con `--spec-type draft-mtp --draft-max 2` en llama.cpp.

La innovación principal no está en la arquitectura del backbone sino en el pipeline de datos y evaluación: el modelo se entrena para producir primero una cadena de pensamiento de reescritura (diagnóstico de clichés, calcos de traducción, disección de acciones y ritmo) y después el texto reescrito, usando como entrada el texto original con puntuaciones de probabilidad de "estilo AI" por frase generadas por el clasificador jevnovel3 0.8B. El autor reporta ablaciones controladas (72 ejecuciones sobre 4 textos de 1.259 a 2.997 caracteres) para fijar los parámetros de muestreo, con una temperatura recomendada de 0,85, top_p 0,90, top_k 20 y repetition_penalty 1,0. No se detalla el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Reescritura de texto narrativo en chino con preservación de trama, personajes y dirección argumental.
- Generación de cadena de pensamiento de edición (diagnóstico de estilo) antes del texto final, con etiquetas think.
- Especialización en contenido NSFW, declarada explícitamente por el autor como capacidad reforzada en esta generación.
- Preservación de formato frontend: mantiene etiquetas HTML y barras de estado sin alterarlas.
- Preservación de idioma y dialectos en el texto de salida (consistencia multilingüe según el autor).
- Decodificación especulativa MTP integrada para acelerar la inferencia en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline de text-generation.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Reescritura de novelas web generadas por IA: el flujo típico puntúa cada frase con jevnovel3 0.8B, concatena INSTRUCTION.txt y el texto anotado, y obtiene una versión con menos clichés y calcos de traducción; adecuado por su entrenamiento específico en este dominio.
- Edición literaria asistida por lotes: integrado en un pipeline que procesa capítulos completos de hasta 2.500-3.000 caracteres, con max_tokens 10.240 para evitar truncamientos.
- Publicación de ficción serializada: mantiene la coherencia de personajes y la continuidad argumental, lo que permite reescribir capítulos sin romper el canon de la obra.
- Conservación de formato en plataformas de lectura: al preservar etiquetas HTML y barras de estado, puede insertarse en flujos de publicación que dependen de marcado estructurado.
- Investigación sobre detección y eliminación de estilo AI: sirve como banco de pruebas para estudiar hasta qué punto un modelo puede reducir la probabilidad de clasificación como texto generado.
- Despliegue local con llama.cpp: la versión Q8_0 permite ejecutar el modelo en estaciones de trabajo con 32 GB de VRAM o con RAM suficiente, sin depender de servicios en la nube.
- Adaptación de contenido NSFW para plataformas que lo permitan: el autor declara refuerzo específico en este tipo de expresión, aunque con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona una ablación de parámetros de muestreo medida con la métrica JEV propia, sobre 4 textos y 72 ejecuciones:

| Grupo de muestreo | Parametros | Tasa de truncado | JEV medio (original 0,1662) | Proporcion >= 0,3 (original 21,1%) |
|---|---|---|---|---|
| Baseline antiguo | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3% |
| Sin penalizacion | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1% |
| Penalizacion ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2% |
| Baja temperatura | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0% |
| Recomendado | t=0,85, p=0,90, k=20, rp=1,00 | 0/12 | 0,1010 | 8,7% |

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 29 GB de pesos, más overhead de contexto; se recomienda 32 GB o más de VRAM, o bien RAM abundante con offload parcial.
- Alternativas de la familia: IQ4_XS (14,4 GB) funciona en GPUs de 16 GB; Q4_K_M (17,0 GB) en GPUs de 24 GB; Q3_K_M (13,7 GB) para 16 GB con margen de contexto; FP8 (30,4 GB) para GPUs de 48 GB o 72 GB; NVFP4 (19,7 GB) requiere Blackwell y vLLM.
- GPUs recomendadas: para Q8_0, A100 40 GB, H100, o GPUs de consumo con 32 GB (por ejemplo, RTX 5090). Para IQ4_XS, RTX 4080/4090 de 16 GB o superiores.
- Cabe en GPU de consumo: sí, en las cuantizaciones IQ4_XS, Q4_K_M y Q3_K_M; Q8_0 requiere 32 GB o más.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99`), vLLM (para FP8 y NVFP4; MTP requiere backend compatible), y cualquier runtime que acepte GGUF.
- Latencia y throughput: no disponibles. El autor menciona que FP8 con MTP k=2 es el peso usado en producción, sin cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la documentación proporcionada. La comparación más pertinente es con las otras versiones de la propia familia:

| Version | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rewrite4-medium Q8_0 (este repo) | 27,3B | 16.384 tokens (ejemplo) | Apache 2.0 | GGUF, 29,0 GB |
| rewrite4-medium IQ4_XS | 27,3B | no disponible | Apache 2.0 | GGUF, 14,4 GB |
| rewrite4-medium FP8 | 27,3B | no disponible | Apache 2.0 | FP8, 30,4 GB |
| rewrite4-medium BF16 | 27,3B | no disponible | Apache 2.0 | safetensors, 54,7 GB |

## Limitaciones y advertencias

- El autor advierte explícitamente de signos de sobreajuste en esta versión, con aparición de errores gramaticales en algunos escenarios, y recomienda no usarla todavía.
- Riesgo de alucinación y de alteración de hechos: la propia ablación del autor menciona "falsificación ocasional de hechos" y "pérdida de personajes" en configuraciones de muestreo inadecuadas.
- Requiere obligatoriamente el INSTRUCTION.txt de esta versión; mezclar el prompt de rewrite3 o prescindir de él degrada gravemente el resultado.
- repetition_penalty debe mantenerse en 1,0; valores como 1,02 inducen pérdida de palabras, sustituciones extrañas y confusión de pronombres y sujetos.
- Es un modelo especializado en chino y en reescritura de ficción; no está pensado para generación desde cero, código, matemáticas ni tareas generales.
- La especialización NSFW puede generar contenido inapropiado; el autor restringe el uso a fines de investigación y prohíbe usos ilegales.
- La licencia Apache 2.0 permite uso comercial, pero el sobreajuste y los errores gramaticales hacen arriesgado su despliegue en producción sin validación adicional.
- La decodificación especulativa MTP en vLLM no soporta min_p (devuelve error 400); debe usarse top_k más top_p en ese backend.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Version BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Version FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Version NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Version IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Version Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Version Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

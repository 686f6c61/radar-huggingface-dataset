# essobi/FlintStone-4B-Reasoning

## Resumen

FlintStone-4B-Reasoning es un adaptador LoRA de rango 64 (unos 233 MB) desarrollado por el usuario essobi sobre el modelo base Qwen/Qwen3.5-4B. Forma parte de la suite FlintStone, un conjunto de cinco adaptadores LoRA pensados para co-residir en una misma GPU dentro de vLLM y generar datos sinteticos de preentrenamiento y trazas de razonamiento estenograficas. Su funcion concreta es la etapa 2A: producir trazas de razonamiento compactas en Unicode (arboles de decision, marcadores epistemicos y comprobaciones) etiquetadas con entropia de Shannon calculada a partir de los logprobs reales del motor de inferencia.

El modelo cubre 20 dominios de entrenamiento: 7 adaptadores de tareas SYNTH de PleiAs (memorizacion, RAG, MCQ, aritmetica, edicion, escritura creativa y conversacion multi-turno) y 11 dominios tecnicos del conjunto OpenFrontier-10K, incluyendo matematicas de ML, ingenieria de software, ciberseguridad, codigo de terminal y kernels CUDA/Triton. Soporta dos modos de ejecucion: directo (pregunta a respuesta) y guiado por plan (pregunta y plan a respuesta).

Es relevante porque combina tres propiedades poco habituales: usa unicamente tokenizacion nativa del vocabulario de Qwen3.5-4B sin redimensionar embeddings ni cabezal LM, logra una compresion de tokens de cadena de pensamiento de 4,76x en GSM8K y se integra en un unico proceso vLLM junto a sus cuatro adaptadores hermanos, lo que permite sintetizar, planificar, razonar, responder y filtrar calidad en un solo pipeline de generacion de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible del adaptador; el modelo base Qwen3.5-4B tiene 4.000 millones de parametros (segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 15: en, es, fr, it, de, pl, nl, la, pt, uk, ar, ru, hi, ja, el |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT con rango r=64, tamano de repo 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B con rango LoRA 64 y un tamano de repositorio de 0,2 GB (233 MB segun la model card). La innovacion principal es el uso de operadores Unicode de un solo punto de codigo ya presentes en el vocabulario de 248.320 tokens del modelo base: arboles con caracteres de rama, flechas logicas, marcadores epistemicos, simbolos de comprobacion y etiquetas de entropia de Shannon, lo que permite aplicar el adaptador sin tocar embeddings ni cabezal de salida y mantener compatible el hot-swap dentro de un mismo motor vLLM con `--enable-lora --max-loras 5 --max-lora-rank 64`.

El entrenamiento se realizo sobre la mezcla `synth-4b-unified-v2` con 3.046 secuencias verificadas: 7 adaptadores de tareas SYNTH (memorizacion, RAG con hasta 10 pasajes y citas inline, MCQ de cinco opciones con analisis de distractores, aritmetica con verificacion ejecutable, edicion, escritura creativa y conversacion multi-turno) y 11 dominios tecnicos de OpenFrontier-10K, ademas de pares guiados por blueprint causal `(Q, I) -> traza estenografica + A`. Las etiquetas de entropia `⟨H≈X.X⟩` se calibran en tiempo de inferencia a partir de `logprobs=20` devueltos por vLLM. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni el uso de RLHF o DPO en este adaptador concreto (si se menciona RLVR para el adaptador hermano Instruct).

## Capacidades

- Generacion de trazas de razonamiento estenograficas y compactas con arboles de decision, marcadores epistemicos y comprobaciones verificables.
- Etiquetado automatico de entropia de Shannon en puntos de bifurcacion de la traza, calibrado con los logprobs reales del motor.
- Razonamiento guiado por plan: acepta un blueprint intermedio I y produce la solucion final `(Q, I) -> A`.
- Resolucion de problemas aritmeticos y matematicos con verificacion ejecutable.
- Tareas RAG con hasta 10 pasajes y citas inline de fuente.
- Preguntas de opcion multiple con analisis de distractores.
- Edicion de texto y escritura creativa.
- Conversacion multi-turno.
- Dominios tecnicos especializados: matematicas de ML, investigacion en IA, ingenieria de software, ciberseguridad, codigo de terminal y kernels CUDA/Triton.
- Multilingue en 15 idiomas, incluyendo latin y griego antiguo ademas de las lenguas modernas habituales.

## Casos de uso

- Generacion de corpus sinteticos de preentrenamiento: el adaptador forma parte de un pipeline de cinco etapas (Query, Instruct, Reasoning, Answer, Verdict) que sintetiza preguntas, planifica la respuesta, razona, responde y filtra calidad en un unico proceso vLLM, reduciendo la infraestructura necesaria para producir datos etiquetados a escala.
- Aumento de cadenas de pensamiento de bajo coste: la representacion estenografica consigue una compresion de 4,76x en GSM8K frente a cadenas convencionales, lo que reduce el coste por ejemplo al generar datasets de razonamiento.
- Evaluacion de calibracion de modelos: las etiquetas de entropia insertadas a partir de `logprobs=20` permiten analizar la confianza del modelo en cada bifurcacion de razonamiento, util para investigacion en incertidumbre y deteccion de alucinaciones.
- Destilacion de razonamiento hacia modelos pequenos: las trazas compactas y estructuradas de 20 dominios sirven como datos de entrenamiento para modelos mas pequenos que no pueden permitirse cadenas de pensamiento extensas.
- Analisis tecnico multilingue: cobertura de 15 idiomas con salida sin contenedores tecnicos (segun el adaptador hermano Answer, con 5x menos fugas de frases de contenedor), aplicable a tareas de soporte tecnico y documentacion en varios idiomas.
- Investigacion en ingenieria de software y seguridad: los dominios de ingenieria, terminal, ciberseguridad y kernels permiten generar trazas de depuracion y analisis de codigo para evaluar o entrenar modelos de razonamiento tecnico.
- Framework de evaluacion reproducible: el proyecto publica resultados de holdout y un corpus de muestra (`essobi/FlintStone-Sample-Corpus`) que permiten reproducir el pipeline completo.

## Benchmarks y rendimiento

| Benchmark | Condicion | Resultado |
|---|---|---|
| OpenFrontier-10K, 11 dominios, holdout no visto (n=88) | QAG | 97,73 % (86/88), frente a 53,41 % del Qwen3.5-4B base |
| Auditoria estenografica | OpenFrontier-10K holdout | 98,86 % de aprobados |
| GSM8K, test completo (n=1.319) | 1 etapa, greedy | 93,10 % (89,39 % base) |
| GSM8K, test completo (n=1.319) | Emparejado con FlintStone-4B-Instruct, k-DPP k=3 | 94,16 % |
| 7 tareas SYNTH, holdout no visto (n=140) | `hard_ok` determinista estricto | 77,86 % (15,00 % base) |
| Compresion de tokens de cadena de pensamiento | GSM8K | 4,76x |

Los resultados corresponden al adaptador emparejado con su base Qwen/Qwen3.5-4B y, en el caso de la fila con k-DPP, tambien con el adaptador hermano FlintStone-4B-Instruct.

## Requisitos de hardware

- VRAM del adaptador: 0,2 GB de pesos (233 MB). Debe sumarse al modelo base Qwen3.5-4B congelado, cuyo peso en precision completa es de aproximadamente 8 GB en bf16.
- Configuracion de referencia: los cinco adaptadores (Query, Instruct, Reasoning, Answer, Verdict) pueden cargarse simultaneamente en un solo motor vLLM con `--enable-lora --max-loras 5 --max-lora-rank 64`, lo que suma aproximadamente 0,8-0,9 GB adicionales al backbone.
- GPUs recomendadas: GPU de una sola unidad con al menos ~16-24 GB para el backbone en bf16 y los adaptadores; A100, H100 o L40S son adecuadas para produccion. En GPUs de consumo, RTX 4090 (24 GB) deberia alojar el backbone en bf16 o cuantizado con margen para los LoRA; no se proporcionan cifras oficiales de VRAM por cuantizacion.
- Despliegue: vLLM es el motor de referencia (necesario para la calibracion de entropia con `logprobs=20`). El repositorio y la CLI FlintStone automatizan la descarga y ejecucion. No se mencionan soporte directo de llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser un adaptador PEFT en safetensors podria convertirse si el backend lo permite; no hay datos publicados de latencia ni throughput por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Resultado de referencia |
|---|---|---|---|---|---|
| FlintStone-4B-Reasoning sobre Qwen3.5-4B | 4B (base) + LoRA r=64 | No disponible | Razonamiento estenografico + entropia | Apache-2.0 | 97,73 % OpenFrontier-10K, 93,10 % GSM8K |
| Qwen/Qwen3.5-4B base | 4B | No disponible | Modelo generalista | Segun modelo base (no disponible) | 53,41 % OpenFrontier-10K, 89,39 % GSM8K |
| FlintStone-4B-Instruct (adaptador hermano) | 4B (base) + LoRA r=64 | No disponible | Planificacion con RLVR y k-DPP | Apache-2.0 | 94,16 % GSM8K con k-DPP k=3 |
| FlintStone-4B-Answer (adaptador hermano) | 4B (base) + LoRA r=32 | No disponible | Respuesta multilingue sin contenedores | Apache-2.0 | 95,83 % `hard_ok` en holdout de 15 idiomas |

No se dispone de comparaciones con modelos de la misma categoria fuera de la familia FlintStone y del modelo base.

## Limitaciones y advertencias

- Adaptador especializado: su uso previsto es la generacion de datos sinteticos y trazas estenograficas; no sustituye a un asistente generalista y requiere combinarse con el resto de la cadena FlintStone para un pipeline completo.
- La calidad en el holdout de las 7 tareas SYNTH es notablemente inferior (77,86 %) que en OpenFrontier-10K (97,73 %), por lo que los dominios de tareas generales son el punto debil.
- Dependencia de vLLM para la calibracion de entropia: sin `logprobs=20` las etiquetas `⟨H≈X.X⟩` no reflejan valores reales y la auditoria estenografica puede degradarse.
- Advertencia de muestreo de la model card: evitar `presence_penalty=1.5` en trazas largas de matematicas o codigo; el preset recomendado es `temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=0.0`.
- Riesgo de alucinacion inherente a un modelo de 4B: los benchmarks de holdout muestran mejoras grandes pero no eliminan el riesgo de respuestas incorrectas con trazas estenograficas verosimiles, por lo que el filtrado con el adaptador Verdict o una validacion externa sigue siendo recomendable.
- Licencia Apache-2.0 en el adaptador; las condiciones del modelo base Qwen3.5-4B deben verificarse por separado antes de uso comercial, ya que no aparecen en la informacion disponible.
- No se documentan sesgos especificos, ni requisitos de VRAM por cuantizacion, ni limites reales de contexto en la informacion disponible.
- El modelo se publico el 27 de diciembre de 2026 (mismo dia que el checkpoint consultado), con 0 descargas y 0 likes: no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/essobi/FlintStone-4B-Reasoning
- Coleccion con los 5 LoRA y el corpus de muestra: https://huggingface.co/collections/essobi/flintstone-5-lora-synthetic-pre-training-data-forge-6b30812b3195a1105bd601c2
- Repositorio GitHub y CLI (Apache-2.0): https://github.com/data2json/FlintStone
- Entrada de lanzamiento en logprobs.top: https://logprobs.top/2026/12/introducing-flintstone-4b-synthetic-pretraining-forge/
- Corpus de muestra generado (CC-BY-4.0): https://huggingface.co/datasets/essobi/FlintStone-Sample-Corpus
- Adaptador hermano Stage 0: https://huggingface.co/essobi/FlintStone-4B-Query
- Adaptador hermano Stage 1: https://huggingface.co/essobi/FlintStone-4B-Instruct
- Adaptador hermano Stage 2B: https://huggingface.co/essobi/FlintStone-4B-Answer
- Adaptador hermano Stage 3: https://huggingface.co/essobi/FlintStone-4B-Verdict
- Articulo citado en las etiquetas: arXiv:2609.37891

# Axyndra-Research/Axyndra-4B-R1-Soup

## Resumen

Axyndra-4B-R1-Soup es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen/Qwen3-4B mediante una tecnica de model soup en espacio de pesos: un promedio lineal 50/50 en BF16 de dos modelos hermanos con objetivos de SFT distintos (Axyndra-4B-R1, con Anchor-KL SFT, y Axyndra-4B-R1-CatRLVR, con Catalyzed Finetuning), ambos refinados con RLVR de presupuesto adaptativo. Lo desarrolla Axyndra-Research y se distribuye como pesos safetensors independientes, sin envoltorios LoRA, con licencia Apache 2.0.

El modelo esta orientado a razonamiento matematico, generacion de codigo y conversacion, e incorpora un modo de pensamiento opcional (etiquetas think) que permite ajustar el presupuesto de tokens de razonamiento. Su relevancia reside en que demuestra que la media lineal de dos ramas de post-entrenamiento con objetivos SFT diferentes no presenta barrera de modo, conservando el rendimiento de ambas ramas y mejorando la eficiencia de tokens en tareas de matematicas de competicion. La longitud de contexto no figura en la informacion disponible, aunque los benchmarks se evaluan con presupuestos de generacion de hasta 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3ForCausalLM (derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, sin LoRA wrappers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM de Qwen3-4B, un transformer decoder-only denso de 4.022 millones de parametros. La construccion es una model soup: se promedian los 398/398 tensores de Axyndra-4B-R1 y Axyndra-4B-R1-CatRLVR con pesos 0.5/0.5 en FP32 y se vuelven a convertir a BF16. El resultado mantiene exactamente la arquitectura Qwen3ForCausalLM, sin adaptadores LoRA.

Los modelos progenitores fueron entrenados con objetivos SFT distintos: Anchor-KL SFT en un caso y Catalyzed Finetuning (transplante de catalizador) en el otro, ambos seguidos de RLVR de presupuesto adaptativo. Los datasets declarados en la model card son nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y HuggingFaceFW/fineweb-edu. No se detallan el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. La innovacion tecnica destacable es la ausencia de barrera de modo en el promedio lineal entre dos ramas de SFT con objetivos diferentes, lo que produce un modelo combinado con mejor comportamiento bajo presupuestos de pensamiento ajustados.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico avanzado, con resultados destacados en MATH-500, AIME 2024 y AMC 2023.
- Resolucion de problemas de matematicas de competicion (olimpiadas).
- Generacion de codigo Python, con resultados en HumanEval y MBPP.
- Modo de pensamiento opcional (etiquetas think) activable mediante `enable_thinking=True` en la plantilla de chat, con control del presupuesto de tokens de razonamiento (por ejemplo, `think_2048` o `nothink_512`).
- Razonamiento multi-paso con presupuestos de generacion de hasta 8192 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.
- Formato de chat compatible con la plantilla de Qwen3 (roles de usuario y asistente, con generacion de prompt).

## Casos de uso

- Tutoria y resolucion de problemas matematicos de nivel escolar y universitario: el modelo resuelve problemas de MATH-500 con un 86,0% de acierto con presupuesto de 8192 tokens y 38 truncamientos de 500, por lo que es adecuado para flujos donde se requiere una solucion paso a paso con razonamiento extenso.
- Preparacion de pruebas de competicion (AIME, AMC): alcanza un 50,0% en AIME 2024 y un 82,5% en AMC 2023 con 8192 tokens, lo que lo hace util para generar explicaciones detalladas de problemas olimpiada y contrastar soluciones.
- Asistente de programacion en entornos con presupuesto de tokens limitado: con `think_2048` obtiene un 85,7% de Pass@1 en HumanEval Dev (30/35), por lo que puede integrarse en asistentes de autocompletado o generacion de funciones donde la latencia y el coste de tokens son criticos.
- Generacion de codigo en pipelines de evaluacion y revision: con `nothink_512` mantiene un 85,7% en HumanEval y un 76,0% en MBPP, adecuado para tareas de generacion rapida de codigo sin razonamiento extendido en herramientas de CI o revision automatica.
- Chat conversacional tecnico en ingles: al ser un modelo conversacional con plantilla de chat Qwen3, puede usarse en asistentes de preguntas y respuestas tecnicas o en documentacion interactiva donde se necesiten explicaciones de matematicas o codigo.
- Investigacion sobre model souping y post-entrenamiento: el modelo sirve como referencia reproducible (SHA-256 del safetensors y receta de merge documentados en la model card) para estudiar la combinacion de ramas de SFT con distintos objetivos y su efecto en la barrera de modo.
- Evaluacion comparativa de modelos 4B: por sus resultados documentados frente a Qwen3-4B base, puede usarse como base en estudios de eficiencia de tokens por truncamiento en tareas de razonamiento largo.

## Benchmarks y rendimiento

Los datos proceden del model-index y de la model card del autor (evaluacion con vLLM v0.27.1, decodificacion greedy y post-procesado estricto de etiquetas think).

| Modelo | Presupuesto | MATH-500 (500) | Tok / Tr. | AIME 2025 (30) | AIME 2024 (30) | AMC 2023 (40) | Oly. /100 | WT2 PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B | 4096 | 276 (55,2%) | 3102 / 209 | 0 (0,0%) | 0 (0,0%) | 13 (32,5%) | 13 | 25,53 |
| Axyndra-4B-R1-Soup | 4096 | 385 (77,0%) | 2188 / 90 | 5 (16,7%) | 5 (16,7%) | 24 (60,0%) | 34 | 21,16 |
| Base Qwen3-4B | 8192 | 395 (79,0%) | 4156 / 83 | 5 (16,7%) | 7 (23,3%) | 25 (62,5%) | 37 | 25,53 |
| Axyndra-4B-R1-Soup | 8192 | 430 (86,0%) | 2708 / 38 | 9 (30,0%) | 15 (50,0%) | 33 (82,5%) | 57 | 21,16 |

Resultados declarados en el model-index:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Razonamiento matematico (greedy) | MATH-500 (8192) | Accuracy | 86% |
| Razonamiento olimpiada (greedy) | AIME 2024 (8192) | Accuracy | 50% |
| Matematicas de competicion (greedy) | AMC 2023 (8192) | Accuracy | 82,5% |
| Generacion de codigo (greedy, think_2048) | HumanEval Dev (35) | Pass@1 | 85,7% |
| Modelado de lenguaje | WikiText-2 (4096 tok) | Perplexity | 21,16 |

Comprobacion adicional de bajo presupuesto declarada en la model card: `think_2048` con GSM8K 49/50 (98,0%, 676 tokens), MBPP 19/25 (76,0%) y HumanEval 30/35 (85,7%); `nothink_512` con GSM8K 47/50 (94,0%), MBPP 19/25 (76,0%) y HumanEval 30/35 (85,7%). Todos los resultados del model-index figuran como no verificados por un tercero.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 8 GB de pesos mas cache KV; el repositorio ocupa 8,1 GB en safetensors.
- GPU recomendadas: A100 o H100 para despliegue en servidor con mayor throughput; en consumer, RTX 4090 (24 GB) o GPUs de 12-16 GB en BF16 con margen suficiente para contexto moderado.
- En consumer GPU: cabe en RTX 4090 y, en cuantizaciones no documentadas por el autor, se podria plantear en GPUs de 8 GB, pero no hay datos de cuantizacion publicados.
- Opciones de despliegue: compatible con transformers, text-generation-inference y endpoints de Hugging Face; los benchmarks se generaron con vLLM v0.27.1. No se documenta compatibilidad con llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. Si se conocen los tokens medios por problema en MATH-500 (2708 tokens con 38 truncamientos a 8192), lo que indica un uso de razonamiento mas contenido que el modelo base (4156 tokens con 83 truncamientos en la misma configuracion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (8192) | AIME 2024 (8192) | AMC 2023 (8192) | WT2 PPL | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---:|---|---|
| Axyndra-4B-R1-Soup | 4,02B | no disponible | 86,0% | 50,0% | 82,5% | 21,16 | apache-2.0 | Hugging Face (0 descargas) |
| Base Qwen3-4B | 4B | no disponible | 79,0% | 23,3% | 62,5% | 25,53 | apache-2.0 | Hugging Face |
| Axyndra-4B-R1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | apache-2.0 (segun autor) | Hugging Face |
| Axyndra-4B-R1-CatRLVR | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | apache-2.0 (segun autor) | Hugging Face |

El modelo supera al Qwen3-4B base en todas las metricas de matematicas y reduce la perplejidad en WikiText-2. No hay datos de benchmarks de los modelos hermanos en la informacion disponible para cuantificar la ganancia del soup frente a cada rama por separado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen3-4B y de datasets de matemáticas y codigo, puede heredar los sesgos del modelo base y del corpus de entrenamiento.
- Riesgo de alucinacion: como todo modelo de razonamiento, puede generar cadenas de razonamiento plausibles pero incorrectas; los resultados se declaran en modo greedy, sin verificacion externa.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta especificada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de Qwen3-4B y de los datasets empleados (OpenMathReasoning, Mixture-of-Thoughts, fineweb-edu).
- Los resultados del model-index figuran como no verificados por terceros y las metricas de HumanEval Dev (35 problemas) y MBPP (25 problemas) corresponden a subconjuntos reducidos, lo que reduce la significacion estadistica.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y una comunidad muy pequena, sin evidencia independiente de robustez en produccion.
- En la model card aparecen etiquetas think en los nombres de las tareas; deben gestionarse correctamente en la plantilla de chat para activar o desactivar el razonamiento.
- El modo de razonamiento consume tokens adicionales (hasta 8192 en las evaluaciones); con presupuestos ajustados se producen truncamientos (38 de 500 en MATH-500 a 8192), lo que puede degradar la respuesta final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-Soup
- Preprint (Zenodo, DOI 10.5281/zenodo.25585237): https://doi.org/10.5281/zenodo.25585237
- Codigo y ledger (GitHub, v1.0.0): https://github.com/Axyndra-Research/axyndra-path-b
- Todos los modelos Path B: https://huggingface.co/Axyndra-Research
- Modelo hermano Axyndra-4B-R1: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1
- Modelo hermano Axyndra-4B-R1-CatRLVR: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-CatRLVR
- Modelo hermano Axyndra-4B-R1-Catalyzed: https://huggingface.co/Axyndra-Research/Axyndra-4B-R1-Catalyzed
- Modelo hermano Axyndra-14B-R1: https://huggingface.co/Axyndra-Research/Axyndra-14B-R1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B

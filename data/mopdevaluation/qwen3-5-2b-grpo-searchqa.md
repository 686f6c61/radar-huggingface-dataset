# mopdEvaluation/Qwen3.5-2B-GRPO-SearchQA

## Resumen

Qwen3.5-2B-GRPO-SearchQA es un modelo especializado en busqueda y respuesta a preguntas (Search-QA) con razonamiento multi-turno de recuperacion, obtenido mediante Group Relative Policy Optimization (GRPO) sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla el equipo mopdEvaluation como artefacto oficial del proyecto MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation), publicado en el arXiv 2612.36522.

El modelo actua como "profesor" especialista en recuperacion dentro de un marco de destilacion on-policy multi-profesor: se entrena para resolver preguntas que requieren hasta 4 turnos de recuperacion sobre un indice Wikipedia de 21 millones de pasajes con embeddings E5, y su conocimiento se consolida despues, junto al de otros cinco dominios (matematicas, codigo, seguimiento de instrucciones, ALFWorld y WebShop), en un unico estudiante Qwen3.5-2B.

Su relevancia radica en que demuestra que un modelo de 2B parametros puede especializarse en razonamiento de recuperacion multi-turno mediante RL y servir como fuente de destilacion, con licencia Apache 2.0 y pesos en formato Safetensors compatibles con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 2B (segun nombre del modelo y modelo base Qwen/Qwen3.5-2B; no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se afina con GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo que compara respuestas dentro de un grupo para estimar ventajas sin necesidad de un modelo critico separado. El objetivo de entrenamiento es el razonamiento de recuperacion multi-turno: el modelo aprende a formular consultas de busqueda, interpretar los pasajes recuperados y refinar la consulta hasta un maximo de 4 turnos de recuperacion antes de responder.

El dataset de entrenamiento es Search-R1 NQ + HotpotQA, con 169.615 preguntas sobre un indice Wikipedia de 21 millones de pasajes con embeddings E5. La evaluacion in-domain se realiza sobre Search-QA, un conjunto de 3.125 preguntas estratificadas de 7 datasets de QA. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas con razonamiento de recuperacion multi-turno (hasta 4 turnos de busqueda).
- Formulacion de consultas de busqueda y sintesis de pasajes recuperados.
- Razonamiento multi-paso para preguntas que requieren combinar informacion de varios documentos (HotpotQA).
- Integracion en pipelines de retrieval-augmented generation (RAG).
- Capacidad de actuar como profesor de destilacion on-policy para consolidar conocimiento en un estudiante.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Busqueda y respuesta a preguntas sobre Wikipedia: el modelo puede recibir una pregunta, generar consultas contra el indice E5 de 21M pasajes y sintetizar una respuesta tras hasta 4 turnos de recuperacion, escenario para el que fue entrenado especificamente.
- Asistentes de investigacion documental: integrado en un pipeline RAG, permite encadenar consultas sucesivas cuando la primera recuperacion no es suficiente, algo habitual en preguntas multi-salto tipo HotpotQA.
- Destilacion de modelos: actua como profesor congelado en MOPD-Bench para transferir su habilidad de recuperacion multi-turno a un estudiante Qwen3.5-2B que consolida seis dominios.
- Evaluacion de sistemas de recuperacion: al estar entrenado sobre un indice E5 concreto, sirve como referencia reproducible para medir la calidad de pipelines de busqueda y reranking.
- Atencion al cliente con base de conocimiento: el modelo puede consultar articulos internos en varios turnos antes de responder, reduciendo respuestas basadas en informacion incompleta.
- Generacion de respuestas verificables en entornos de QA abierto: su entrenamiento con recompensa basada en exactitud sobre Search-QA lo hace adecuado para tareas donde la trazabilidad de la fuente importa.
- Prototipado de agentes de busqueda en consumer GPU: por su tamano de 2B, permite experimentar con agentes de recuperacion en hardware modesto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el conjunto de evaluacion Search-QA (3.125 preguntas estratificadas de 7 datasets de QA) y el script `eval_gpu.sh` para evaluar el profesor en sus benchmarks in-domain, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 2B en Safetensors (fp16/bf16), se situaria en torno a 4-5 GB de pesos mas overhead de contexto y KV cache; no obstante, el autor no publica cifras.
- GPU recomendadas: no disponibles. Por tamano, el modelo es desplegable en GPUs consumer de gama alta (por ejemplo, RTX 3090/4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: previsiblemente si, en GPUs con 8 GB o mas de VRAM en precision reducida; no confirmado por el autor.
- Opciones de despliegue: transformers y vLLM (mencionados explicitamente en la model card); llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-SearchQA | 2B (no verificado) | No disponible | Search-QA multi-turno (hasta 4 turnos) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Generalista | Apache 2.0 (segun modelo base) | Hugging Face |
| Qwen3.5-4B-GRPO-SearchQA | 4B (segun nombre) | No disponible | Search-QA multi-turno | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-9B-GRPO-SearchQA | 9B (segun nombre) | No disponible | Search-QA multi-turno | Apache 2.0 | Hugging Face (mopdEvaluation) |

La comparativa se limita a la familia MOPD-Bench y al modelo base, ya que no se dispone de datos de rendimiento ni de contexto para comparar con otros modelos de recuperacion de la misma categoria.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para Search-QA multi-turno; su rendimiento fuera de ese dominio (matematicas, codigo, instrucciones generales) no esta documentado y previsiblemente sera inferior al del modelo base.
- Dependencia del indice: el entrenamiento asume un indice Wikipedia E5 de 21M pasajes; su comportamiento con otros indices, dominios o motores de recuperacion no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no respaldadas por los pasajes recuperados; no se documentan mecanismos de citacion obligatoria.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento con NQ y HotpotQA sugiere predominio del ingles.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-2B y conviene verificar las condiciones del modelo base.
- Uso en produccion: el modelo esta pensado como profesor de destilacion y artefacto de benchmark; no se documentan garantias de robustez ni evaluaciones fuera de Search-QA.
- El recuento de parametros no esta verificado por el autor; el tamano del repo (4.6 GB) no debe usarse para inferir el numero de parametros ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-SearchQA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Project Page: https://aim-uofa.github.io/MOPD-Bench
- GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation

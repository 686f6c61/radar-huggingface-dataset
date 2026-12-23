# mopdEvaluation/Qwen3.5-2B-GRPO-instruction_following

## Resumen

Qwen3.5-2B-GRPO-instruction_following es un ajuste fino especializado del modelo base Qwen/Qwen3.5-2B, desarrollado por el equipo mopdEvaluation como parte del proyecto MOPD-Bench (Multi-Teacher On-Policy Distillation for Practical Capability Consolidation). Se trata de un "teacher model" de dominio entrenado mediante Group Relative Policy Optimization (GRPO) para mejorar el seguimiento de instrucciones en una sola interaccion (single-turn instruction following).

El modelo actua como especialista congelado dentro del marco MOPD-Bench: su funcion es servir como profesor de dominio para destilar sus capacidades en un estudiante Qwen3.5-2B que consolida seis dominios distintos (matematicas, codigo, instruction following, ALFWorld, WebShop y Search-QA). El entrenamiento se realizo sobre el dataset allenai/IF_multi_constraints_upto5, compuesto por 95.373 prompts con restricciones multiples.

Su relevancia actual radica en que forma parte de una suite publicada de 18 modelos teacher (3 escalas: 2B, 4B y 9B, por 6 dominios) que permite reproducir experimentos de destilacion on-policy con refuerzo, un area emergente para consolidar capacidades sin aumentar el tamano del modelo final. El checkpoint se distribuye en formato Safetensors estandar de Hugging Face y es compatible con transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; detalles especificos no disponibles) |
| Parametros totales | No disponible (el recuento de parametros no ha sido verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato estandar de transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5. Sobre ese checkpoint base se aplica un ajuste fino con Group Relative Policy Optimization (GRPO), un algoritmo de aprendizaje por refuerzo que, en lugar de requerir un modelo critico separado, estima ventajas relativas agrupando multiples muestras de la misma politica para el mismo prompt. El dominio objetivo es instruction following en una sola interaccion, y el conjunto de entrenamiento es allenai/IF_multi_constraints_upto5, con 95.373 prompts que combinan hasta cinco restricciones simultaneas por instruccion.

La innovacion tecnica relevante no reside en la arquitectura del modelo en si, sino en su rol dentro de MOPD-Bench: se trata de un teacher congelado que se utiliza para destilar capacidades hacia un estudiante de la misma escala. El proyecto publica teachers para seis dominios (matematicas, generacion de codigo, instruction following, ALFWorld, WebShop y Search-QA) en tres tamanos (2B, 4B y 9B), y este checkpoint corresponde al teacher de instruction following en la escala 2B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO descrito.

## Capacidades

- Generacion de texto en una sola interaccion con enfasis en el cumplimiento estricto de instrucciones.
- Seguimiento de restricciones multiples simultaneas (hasta cinco por prompt, segun el dataset de entrenamiento).
- Razonamiento basico y generacion de codigo heredados del modelo base Qwen3.5-2B (no reforzados especificamente en este ajuste).
- Capacidad conversacional y de generacion de texto segun los tags del repositorio (text-generation, conversational).
- Compatibilidad con endpoints y con la libreria transformers.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- No se documentan capacidades de agentes multi-paso en este teacher concreto (los dominios agenticos se cubren con otros teachers de la suite).

## Casos de uso

- Evaluacion de instruction following: el modelo sirve como referencia para medir el rendimiento en IFEval e IFBench, los benchmarks in-domain declarados por el autor, permitiendo comparar checkpoints o configuraciones de entrenamiento.
- Destilacion on-policy hacia un estudiante: tal como se describe en MOPD-Bench, este teacher congelado se emplea para transferir capacidades de instruction following a un estudiante Qwen3.5-2B que consolida seis dominios, reduciendo el coste frente a entrenar cada capacidad por separado.
- Generacion controlada con restricciones de formato: en tareas de produccion que exijan respuestas con formato estricto (longitud, palabras clave, estructuras), el ajuste GRPO sobre restricciones multiples puede mejorar la adherencia frente al modelo base.
- Investigacion en aprendizaje por refuerzo: al publicarse el checkpoint y el dataset, es util como punto de partida reproducible para estudiar GRPO en tareas de instruction following con recompensas verificables.
- Linea base en comparativas de tecnicas de alineacion: permite contrastar GRPO frente a SFT, DPO u otras variantes en el mismo modelo base y dominio.
- Prototipado de asistentes de una sola interaccion: para tareas de generacion de texto con instrucciones detalladas en entornos de investigacion o desarrollo, siempre que no se requiera contexto largo ni agentes multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona IFEval e IFBench como benchmarks in-domain, pero no incluye cifras concretas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repositorio es de 4,6 GB, lo que orientativamente sugiere pesos en precision de 16 bits; el recuento de parametros no esta verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el autor no publica requisitos minimos.
- Opciones de despliegue: transformers (formato nativo Safetensors) y vLLM, segun la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-instruction_following | No disponible (base 2B) | No disponible | No publicado (benchmarks IFEval/IFBench sin cifras) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-2B (modelo base) | No disponible (escala 2B) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-GRPO-instruction_following | No disponible (escala 4B) | No disponible | No disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-9B-GRPO-instruction_following | No disponible (escala 9B) | No disponible | No disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |

La comparativa mas directa es con el modelo base Qwen/Qwen3.5-2B y con los otros dos teachers de instruction following de la misma suite (4B y 9B). No se dispone de datos de rendimiento publicados para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-2B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se reporta evaluacion especifica; el ajuste se centra en seguir instrucciones, no en veracidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-2B, por lo que conviene verificar que la licencia del base sea compatible (se indica Apache 2.0 en ambos).
- Uso previsto restringido: es un teacher especializado en instruction following single-turn; no esta entrenado para tareas agenticas multi-paso ni para dominios como matematicas o codigo, que cubren otros teachers de la suite.
- Caveat de produccion: el checkpoint tiene 33 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion externa; no se han publicado cifras de benchmarks que respalden mejoras frente al modelo base.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-instruction_following
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Pagina del proyecto: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation
- Dataset de entrenamiento: allenai/IF_multi_constraints_upto5 (referenciado en la model card)

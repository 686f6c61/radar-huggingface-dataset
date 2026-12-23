# mopdEvaluation/Qwen3.5-4B-GRPO-code

## Resumen

Qwen3.5-4B-GRPO-code es un ajuste fino de Qwen/Qwen3.5-4B especializado en generacion de codigo, entrenado con Group Relative Policy Optimization (GRPO) por el equipo mopdEvaluation. Forma parte del conjunto de artefactos oficiales del benchmark MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation), donde actua como "teacher" congelado de dominio de codigo dentro de un proceso de destilacion on-policy multi-profesor.

El modelo se entrena sobre el dataset JustGRPO ACECode Hard, compuesto por 20.822 problemas, y evalua su rendimiento en HumanEval+, MBPP+, LiveCodeBench v5 y LiveCodeBench v6. Su proposito principal no es el despliegue directo como asistente generalista, sino servir como profesor especializado para consolidar capacidades de codigo en un estudiante Qwen3.5-4B junto con otros cinco profesores de dominio (matematicas, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA).

Es relevante porque documenta una metodologia reproducible de destilacion multi-profesor con GRPO sobre una familia de modelos abiertos con licencia Apache 2.0, lo que permite a investigadores reproducir el pipeline completo y a desarrolladores usar el checkpoint como base especializada en tareas de codigo de un solo turno con razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no inferir tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato estandar de Hugging Face transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B y se especializa mediante Group Relative Policy Optimization (GRPO), un algoritmo de aprendizaje por refuerzo que estima ventajas relativas dentro de un grupo de respuestas generadas para cada prompt, evitando la necesidad de un modelo critico separado. El entrenamiento se realiza sobre JustGRPO ACECode Hard, un conjunto de 20.822 problemas de programacion orientados a razonamiento de un solo turno.

No se documentan en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion completa del dataset, ni innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal. El modelo se enmarca en el pipeline de MOPD-Bench, donde los profesores de dominio se congelan y se utilizan para destilar sus capacidades en un estudiante Qwen3.5-4B mediante destilacion on-policy multi-profesor.

## Capacidades

- Generacion de codigo en un solo turno con razonamiento intermedio, segun la descripcion del autor ("Single-Turn Reasoning").
- Razonamiento orientado a problemas de programacion, reforzado mediante GRPO sobre problemas de dificultad alta (ACECode Hard).
- Generacion de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta especializado en tareas de un solo turno.
- Capacidades multilingues: no disponibles; los idiomas soportados no se documentan.
- Capacidades especiales (modo thinking, vision, audio): el tag de la ficha incluye image-text-to-text, pero la model card no describe capacidades de vision; etiquetas think no mencionadas en la informacion disponible.

## Casos de uso

- Destilacion multi-profesor en investigacion: el modelo actua como profesor congelado de codigo en MOPD-Bench para consolidar capacidades de programacion en un estudiante Qwen3.5-4B junto a otros cinco profesores de dominio, aprovechando su especializacion GRPO en codigo.
- Evaluacion comparativa de tecnicas de RL: sirve como referencia de dominio para medir el efecto de GRPO frente al modelo base Qwen3.5-4B en HumanEval+, MBPP+ y LiveCodeBench v5/v6.
- Generacion de funciones y fragmentos de codigo en pipelines internos: al estar especializado en problemas de programacion de un solo turno, es adecuado para tareas de sintesis de codigo acotadas donde no se requiere conversacion multi-turno.
- Asistente de resolucion de problemas de programacion tipo benchmark: su entrenamiento sobre ACECode Hard lo hace util para generar soluciones a problemas competitivos con razonamiento previo a la respuesta.
- Base para ajuste fino posterior en dominios de codigo especificos: al liberarse con licencia Apache 2.0 y en safetensors estandar, puede partirse de este checkpoint para especializaciones adicionales sin restricciones comerciales.
- Reproduccion de experimentos de on-policy distillation: el checkpoint permite reproducir los resultados del paper arXiv:2612.36522 y del repositorio MOPD-Bench usando los scripts de descarga y evaluacion proporcionados.

## Benchmarks y rendimiento

La model card indica que el modelo se evalua en los siguientes benchmarks de dominio, pero no publica cifras de resultados en la informacion disponible:

| Benchmark | Resultado |
|---|---|
| HumanEval+ | No disponible |
| MBPP+ | No disponible |
| LiveCodeBench v5 | No disponible |
| LiveCodeBench v6 | No disponible |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repositorio es de 9,3 GB, lo que da una referencia del espacio en disco de los pesos en safetensors, pero el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real de pesos y de la cuantizacion aplicada, datos no documentados.
- Opciones de despliegue: compatible con transformers y vLLM segun la model card; tambien se menciona el uso de los scripts de MOPD-Bench (scripts/download_models.sh y scripts/eval_gpu.sh). Soporte de llama.cpp, Ollama o TGI no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GRPO-code | No disponible (base 4B) | No disponible | Codigo (single-turn) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-4B | No disponible (base 4B) | No disponible | Generalista | Apache 2.0 (segun model card derivada) | Hugging Face |
| Qwen3.5-2B-GRPO-code | No disponible (base 2B) | No disponible | Codigo (single-turn) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-9B-GRPO-code | No disponible (base 9B) | No disponible | Codigo (single-turn) | Apache 2.0 | Hugging Face (mopdEvaluation) |

Los tres modelos GRPO-code de la suite comparten metodologia (GRPO sobre JustGRPO ACECode Hard) y difieren en la escala del modelo base (2B, 4B y 9B). No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para generacion de codigo de un solo turno; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base.
- Rol de profesor: en MOPD-Bench se utiliza como profesor congelado para destilacion, no como modelo final de despliegue; su uso directo en produccion no esta validado por el autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; como modelo de codigo, existe riesgo de generar APIs o funciones inexistentes, pero no hay evaluacion publicada en la ficha.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se documentan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el checkpoint deriva de Qwen/Qwen3.5-4B y hereda sus terminos.
- Caveats para produccion: el recuento de parametros no esta verificado y no debe usarse para estimar VRAM; no hay cifras de benchmarks publicadas; el modelo tiene 35 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El tag image-text-to-text aparece en los metadatos de la ficha, pero la model card no describe capacidades de vision; no asumir soporte multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Pagina del proyecto: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation
- Profesor de codigo 2B: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-code
- Profesor de codigo 9B: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-code
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

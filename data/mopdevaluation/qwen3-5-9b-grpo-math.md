# mopdEvaluation/Qwen3.5-9B-GRPO-math

## Resumen

`Qwen3.5-9B-GRPO-math` es un modelo especializado en razonamiento matemático de un solo turno, obtenido mediante fine-tuning con Group Relative Policy Optimization (GRPO) sobre el modelo base `Qwen/Qwen3.5-9B`. Lo desarrolla el equipo mopdEvaluation como artefacto oficial del proyecto MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation), asociado al artículo arXiv 2612.36522.

Su función principal dentro de MOPD-Bench es actuar como profesor congelado especializado en matemáticas para destilar su capacidad en un estudiante `Qwen3.5-9B` que consolida seis dominios distintos. El entrenamiento se realizó sobre el conjunto Rethinking-OPD DAPO Math, compuesto por 17.917 problemas, y se evaluó en GSM8K, MATH500, AIME24, AIME25 y HMMT25.

Es relevante ahora porque forma parte de una suite de 18 profesores GRPO publicados en tres escalas (2B, 4B y 9B) y seis dominios, lo que permite reproducir experimentos de destilación on-policy multi-profesor con checkpoints abiertos bajo licencia Apache 2.0 y formato estándar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen3.5; detalles internos no disponibles) |
| Parametros totales | No disponible (el identificador indica 9B, dato no verificado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en la card) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Hugging Face `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y se especializa mediante GRPO, un algoritmo de aprendizaje por refuerzo que optimiza la política frente a recompensas relativas dentro de un grupo de muestras por prompt. La model card no detalla la arquitectura interna del base (número de capas, atención, tamaño de contexto), por lo que esos datos figuran como no disponibles.

El entrenamiento se realizó sobre el dataset Rethinking-OPD DAPO Math, con 17.917 problemas matemáticos, en el marco del benchmark MOPD-Bench. El checkpoint se publica como profesor congelado (frozen teacher) destinado a destilación on-policy multi-profesor: seis profesores especializados (matemáticas, generación de código, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA) consolidan sus capacidades en un único estudiante `Qwen3.5-9B`. No se especifican en la información disponible datos sobre RLHF/DPO adicionales, composición detallada del dataset ni innovaciones técnicas concretas más allá del propio esquema GRPO.

## Capacidades

- Razonamiento matemático de un solo turno, entrenado específicamente sobre problemas de matemáticas.
- Generación de texto y modo conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidad de resolución de problemas evaluada en GSM8K, MATH500, AIME24, AIME25 y HMMT25.
- Actúa como profesor en pipelines de destilación on-policy multi-profesor dentro de MOPD-Bench.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y carga directa vía `transformers` o `vLLM`.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Destilación on-policy multi-profesor: usar este checkpoint como profesor congelado de matemáticas en MOPD-Bench para consolidar su capacidad en un estudiante `Qwen3.5-9B` junto con los otros cinco profesores de dominio, reproduciendo el pipeline del artículo 2612.36522.
- Evaluación comparativa de profesores: ejecutar `scripts/eval_gpu.sh --teacher math --size 9b --benchmarks math` para obtener métricas en GSM8K, MATH500, AIME24, AIME25 y HMMT25 y comparar con los profesores 2B y 4B de la misma suite.
- Generación de datos sintéticos matemáticos: emplear el modelo para producir soluciones razonadas de problemas de matemáticas que sirvan como datos de entrenamiento o como referencia en pipelines de destilación.
- Tutoría matemática en un solo turno: integrar el modelo en una aplicación que reciba un problema y devuelva una solución paso a paso, aprovechando su especialización tras GRPO sobre 17.917 problemas.
- Investigación en aprendizaje por refuerzo: usar el checkpoint como referencia de un modelo entrenado con GRPO para estudiar el efecto de la recompensa relativa frente al modelo base `Qwen3.5-9B`.
- Servicio de inferencia con vLLM: desplegar el modelo en un endpoint compatible con la API de Hugging Face o vLLM para servir consultas matemáticas de un solo turno.
- Baseline en benchmarks de razonamiento: utilizar el checkpoint como línea base especializada en matemáticas al comparar técnicas de consolidación de capacidades (destilación multi-profesor frente a fine-tuning directo).

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card únicamente enumera los benchmarks en los que se evalúa el modelo (GSM8K, MATH500, AIME24, AIME25 y HMMT25) sin incluir las puntuaciones obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 19,3 GB, lo que da una referencia del espacio en disco de los pesos en safetensors, pero no se debe inferir de ello la VRAM exacta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` y `vLLM` (indicados en la model card); también compatible con endpoints de Hugging Face. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-math | No disponible (etiqueta 9B) | No disponible | No disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-4B-GRPO-math | No disponible (etiqueta 4B) | No disponible | No disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-math | No disponible (etiqueta 2B) | No disponible | No disponible | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (Qwen) |

Los tres profesores de matemáticas de la suite MOPD-Bench comparten metodología (GRPO sobre Rethinking-OPD DAPO Math) y difieren en escala (2B, 4B, 9B). No hay datos de rendimiento publicados en la información disponible para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para matemáticas de un solo turno; su rendimiento fuera de ese dominio no está caracterizado en la información disponible.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la model card; en tareas matemáticas fuera de la distribución de entrenamiento puede producir razonamientos plausibles pero incorrectos.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero derivada de `Qwen/Qwen3.5-9B`, cuyos términos deben respetarse.
- Uso previsto como profesor congelado en MOPD-Bench; no se documenta su comportamiento como modelo de producción generalista.
- Los recuentos de parámetros del repositorio no están verificados y no deben usarse para inferir tamaño real de pesos ni requisitos de VRAM.
- No se han publicado métricas de benchmarks, por lo que no es posible validar su rendimiento frente al modelo base sin ejecutar evaluaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Artículo arXiv: https://arxiv.org/abs/2612.36522
- Página del proyecto MOPD-Bench: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y activos del entorno: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organización en Hugging Face: https://huggingface.co/mopdEvaluation

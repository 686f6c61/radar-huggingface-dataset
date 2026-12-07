# EPFLiGHT/Apertus-70B-MeditronFO-FP8

## Resumen

Apertus-70B-MeditronFO-FP8 es la version cuantizada en FP8 del modelo medico Apertus-70B-MeditronFO, desarrollado por el laboratorio LiGHT de la EPFL dentro del proyecto MeditronFO. Se trata de un modelo de lenguaje de 70.599.864.480 parametros especializado en dominio medico y clinico, construido sobre la arquitectura Apertus y publicado bajo licencia Apache 2.0, lo que lo convierte en una alternativa completamente abierta frente a modelos medicos de pesos cerrados.

La relevancia de esta variante concreta es practica: reduce el peso de los pesos de 141 GB a aproximadamente 73 GB mediante cuantizacion FP8, lo que permite desplegarlo en dos GPU de 80 GB con `--tensor-parallel-size 2` dejando margen para contextos largos. La cuantizacion se ha realizado con llm-compressor 0.15 usando el esquema `FP8_DYNAMIC` sin datos de calibracion, y los pesos se distribuyen en formato compressed-tensors, compatible con vLLM en hardware con soporte FP8 (Hopper, Ada Lovelace, Blackwell).

El modelo esta pensado como herramienta asistencial de evaluacion en tareas medicas, no como fuente definitiva de informacion. Esta ficha documenta exclusivamente la variante FP8; los detalles de entrenamiento y la evaluacion completa del modelo base deben consultarse en la model card de Apertus-70B-MeditronFO y en el preprint asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Apertus); detalles completos no disponibles en esta model card |
| Parametros totales | 70.599.864.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "long contexts" sin cifra) |
| Tipos de cuantizacion | FP8 (pesos con escalas por canal, activaciones FP8 dinamicas por token); `lm_head` en bf16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (FP8_DYNAMIC) |

## Arquitectura y entrenamiento

La model card de esta variante no detalla la arquitectura interna del modelo base mas alla de identificarlo como Apertus-70B. Lo que si se especifica es el proceso de cuantizacion: los pesos se han convertido a FP8 con escalas por canal y activaciones FP8 dinamicas por token, manteniendo `lm_head` en bf16. La herramienta empleada es llm-compressor 0.15 con el esquema `FP8_DYNAMIC`, que no requiere datos de calibracion, lo que simplifica la reproducibilidad del proceso.

Los detalles de entrenamiento del modelo original (composicion del dataset, numero de tokens, si hubo RLHF o DPO, innovaciones de atencion) no se recogen en la informacion disponible para esta variante. El dataset asociado es EPFLiGHT/fully-open-meditron, y el preprint "MeditronFO: An Auditable Pipeline for Clinical LLMs" (arXiv:2605.16215) es la referencia para el pipeline de entrenamiento y evaluacion.

## Capacidades

- Generacion de texto conversacional en dominio medico y clinico, con soporte multi-turno mediante plantilla de chat.
- Razonamiento clinico basico: la model card incluye un ejemplo de diagnostico diferencial a partir de un cuadro sintomatico.
- Especializacion en medicina: entrenado para tareas de evaluacion medica segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (`en`).
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.
- Despliegue optimizado para vLLM con tensor parallelism.

## Casos de uso

- Diagnostico diferencial asistido: el modelo puede generar listas razonadas de diagnosticos diferenciales a partir de descripciones de sintomas, como muestra el ejemplo de la model card con una paciente de 62 anos con disnea y tos productiva. Es adecuado por su especializacion clinica y su formato conversacional.
- Formacion medica y simulacion de casos: generacion de escenarios clinicos, preguntas de evaluacion y explicaciones fisiopatologicas para estudiantes, aprovechando el entrenamiento en dominio medico.
- Triaje y preconsulta: clasificacion inicial de sintomas y generacion de preguntas de seguimiento en ingles antes de la consulta con un profesional, con verificacion humana obligatoria.
- Resumen de literatura medica: sintesis de articulos y guias clinicas en ingles, apoyandose en la ventana de contexto extendida que el despliegue en dos GPU de 80 GB permite aprovechar.
- Evaluacion comparativa de LLM medicos: uso como referencia abierta en benchmarks de dominio clinico (tipo MedQA o HealthBench), dado que su licencia Apache 2.0 permite reproducibilidad completa.
- Investigacion en cuantizacion: estudio del impacto de FP8_DYNAMIC sobre calidad en modelos medicos de 70B, comparando contra el modelo base en bf16.
- Asistencia a la redaccion de notas clinicas: borradores estructurados de historias clinicas en ingles a partir de transcripciones, siempre con revision facultativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para esta variante de 70B en la informacion disponible. La model card indica explicitamente que "this 70B version has not been benchmarked yet". Como referencia cualitativa, la variante de 8B cuantizada de la misma forma obtiene puntuaciones similares a su version bf16 en benchmarks medicos de opcion multiple y aproximadamente 2 puntos menos en HealthBench.

| Benchmark | Apertus-70B-MeditronFO-FP8 | Apertus-8B-MeditronFO-FP8 (referencia) |
|---|---|---|
| Benchmarks medicos de opcion multiple | no disponible | similar a bf16 |
| HealthBench | no disponible | ~2 puntos por debajo de bf16 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 73 GB solo para pesos en FP8; con cache KV para contextos largos se recomienda al menos 2 x 80 GB.
- GPU recomendadas: NVIDIA H100 80 GB, H200, B200 u otras con soporte FP8 (Hopper, Ada Lovelace, Blackwell); dos unidades en tensor parallel.
- GPU consumer: no cabe en una unica GPU consumer; en Ada Lovelace (RTX 4090, 24 GB) seria necesario un despliegue multi-GPU con particionado, no documentado por el autor.
- Opciones de despliegue: vLLM es la via oficial (`vllm serve EPFLiGHT/Apertus-70B-MeditronFO-FP8 --tensor-parallel-size 2`); llama.cpp, Ollama y TGI no se mencionan como soportados para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Apertus-70B-MeditronFO-FP8 | 70,6 B | no disponible | Apache 2.0 | Hugging Face | Version FP8, ~73 GB |
| Apertus-70B-MeditronFO (bf16) | 70,6 B | no disponible | Apache 2.0 | Hugging Face | Modelo base, ~141 GB |
| Apertus-8B-MeditronFO-FP8 | no disponible | no disponible | Apache 2.0 | Hugging Face | Variante pequena, con benchmarks publicados |
| Otros LLM medicos de ~70B | no disponible | no disponible | variable | variable | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El contenido generado puede no ser factualmente preciso, logicamente consistente o estar libre de sesgos presentes en los datos de entrenamiento, segun advierte la propia model card.
- El modelo esta especializado en medicina y debe usarse como herramienta asistencial, nunca como fuente definitiva de informacion; toda salida relevante requiere verificacion humana.
- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La variante de 70B no ha sido evaluada en benchmarks, por lo que no hay evidencia publicada de su calidad frente al modelo base en bf16.
- Requiere hardware con soporte FP8; en GPUs sin esa capacidad el formato compressed-tensors puede no ser utilizable directamente.
- Aunque la licencia Apache 2.0 permite uso comercial, el uso en contextos clinicos reales esta sujeto a regulacion sanitaria y a validacion clinica independiente.
- Riesgo de alucinacion inherente a los LLM, especialmente critico en recomendaciones terapeuticas o dosis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EPFLiGHT/Apertus-70B-MeditronFO-FP8
- Modelo base (bf16): https://huggingface.co/EPFLiGHT/Apertus-70B-MeditronFO
- Variante 8B FP8: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO-FP8
- Dataset: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Coleccion MeditronFO: https://huggingface.co/collections/EPFLiGHT/meditronfo
- Preprint (arXiv): https://arxiv.org/abs/2605.16215
- Repositorio GitHub: https://github.com/EPFLiGHT/FullyOpenMeditron
- Web del proyecto: https://meditron.light-laboratory.org/
- Laboratorio LiGHT: https://www.light-laboratory.org/
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors

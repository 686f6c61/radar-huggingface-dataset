# mopdEvaluation/Qwen3.5-9B-GRPO-ALFWorld

## Resumen

Qwen3.5-9B-GRPO-ALFWorld es un ajuste fino especializado del modelo base Qwen/Qwen3.5-9B, desarrollado por el equipo mopdEvaluation como parte del proyecto MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation). El modelo se ha entrenado mediante Group Relative Policy Optimization (GRPO) para actuar como agente especializado en ALFWorld, un entorno de juegos de texto encarnados (embodied text games) que requiere razonamiento multi-turno de hasta 50 interacciones.

Su relevancia radica en su papel dentro de MOPD-Bench: funciona como uno de los 18 profesores especializados por dominio (matematicas, generacion de codigo, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA) liberados en tres escalas (2B, 4B y 9B). En concreto, este checkpoint actua como profesor congelado de ALFWorld para destilar sus capacidades agénticas en un estudiante unico Qwen3.5-9B. El modelo tiene 9.653.104.368 parametros, un tamano de repositorio de 19,3 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), no disponible el detalle interno |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el dominio ALFWorld soporta hasta 50 turnos de interaccion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de ~9,65 mil millones de parametros, y se ajusta mediante GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que optimiza la politica del modelo comparando respuestas dentro de un grupo para estimar ventajas sin necesidad de un modelo critico separado. El entrenamiento se realiza sobre el conjunto ALFWorld, compuesto por 3.553 juegos de texto encarnados que exigen interacciones multi-turno de hasta 50 pasos para completar tareas del hogar simuladas.

La innovacion principal no reside en la arquitectura (que hereda la del base), sino en el rol del checkpoint dentro del marco MOPD-Bench: se trata de un profesor especializado congelado que se utiliza para destilar capacidades agénticas de dominio en un estudiante unico. El proyecto entrena y libera 18 profesores GRPO repartidos en 3 escalas (2B, 4B, 9B) y 6 dominios, lo que permite estudiar la consolidacion de capacidades heterogeneas mediante destilacion on-policy multi-profesor.

## Capacidades

- Razonamiento agéntico multi-turno en entornos de texto encarnados (ALFWorld), con hasta 50 turnos de interaccion por episodio.
- Generacion de texto conversacional y seguimiento de instrucciones dentro del dominio de tareas del hogar simuladas.
- Planificacion de acciones secuenciales y descomposicion de objetivos en pasos ejecutables dentro del entorno ALFWorld.
- Capacidad de actuar como profesor congelado para destilacion on-policy (su proposito principal en MOPD-Bench).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode), vision o audio: no disponible en la informacion proporcionada; el pipeline declarado es text-generation.

## Casos de uso

- Destilacion on-policy multi-profesor: el modelo actua como profesor congelado de ALFWorld para transferir sus capacidades agénticas a un estudiante Qwen3.5-9B unico, consolidando seis dominios en un solo checkpoint.
- Evaluacion de referencia en ALFWorld: permite medir el rendimiento de agentes agénticos en 140 partidas valid_seen repartidas en 6 categorias de subtareas, sirviendo como linea base para comparar estudiantes destilados.
- Investigacion en aprendizaje por refuerzo: su entrenamiento con GRPO sobre 3.553 juegos lo convierte en un caso de estudio reproducible para analizar la estabilidad y el rendimiento de GRPO en tareas agénticas multi-turno.
- Desarrollo de agentes para entornos de texto: sirve como punto de partida para ajustar agentes que operan en simuladores de texto con objetivos secuenciales y estado parcialmente observable.
- Benchmarking de consolidacion de capacidades: al formar parte de la suite de 18 profesores, permite estudiar como se combinan dominios heterogeneos (matematicas, codigo, instrucciones, ALFWorld, WebShop, Search-QA) en un estudiante unico.
- Reproduccion de experimentos: el checkpoint y los scripts del repositorio MOPD-Bench permiten reproducir la evaluacion del profesor en su dominio con `scripts/eval_gpu.sh --teacher alfworld --size 9b`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo se evalua en ALFWorld (140 partidas valid_seen en 6 categorias de subtareas), pero no incluye cifras numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,65 mil millones de parametros en safetensors (19,3 GB en el repositorio), la inferencia en precision completa requiere aproximadamente 19-20 GB de VRAM, y en cuantizacion de 8 bits o 4 bits se reduce a rangos de ~10 GB y ~5-6 GB respectivamente (estimacion estandar, no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en A100 40GB/80GB, H100 y en GPUs de consumo de gama alta como RTX 4090 (24 GB) en precision completa o cuantizado.
- Cabe en consumer GPU: si, en GPUs con 24 GB o mas en precision completa, y en GPUs de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada) y vLLM (mencionado explicitamente en la model card); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-ALFWorld | 9.653.104.368 | no disponible | ALFWorld (agéntico multi-turno) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-9B (base) | ~9,65B | no disponible | Generalista | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-4B-GRPO-ALFWorld | no disponible | no disponible | ALFWorld | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-2B-GRPO-ALFWorld | no disponible | no disponible | ALFWorld | Apache 2.0 | Hugging Face (mopdEvaluation) |

Los profesores hermanos de otros dominios (math, code, instruction_following, WebShop, SearchQA) en la misma escala 9B comparten arquitectura y licencia, pero estan especializados en tareas distintas.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste GRPO sobre ALFWorld puede degradar capacidades generales del base Qwen3.5-9B fuera del dominio de juegos de texto encarnados; no se han publicado evaluaciones fuera de dominio.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, pero es un riesgo inherente a modelos de lenguaje en tareas agénticas de texto.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto maxima ni los idiomas soportados; el dominio ALFWorld esta en ingles y limitado a 50 turnos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-9B, cuyos terminos deben respetarse igualmente.
- Uso en produccion: el checkpoint esta pensado como profesor de destilacion y evaluacion en MOPD-Bench, no como modelo generalista de produccion; su uso fuera del marco MOPD-Bench no esta validado.
- El repositorio tiene 19,3 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-ALFWorld
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Project Page: https://aim-uofa.github.io/MOPD-Bench
- GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation

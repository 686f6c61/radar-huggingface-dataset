# hyunlp-evateam3/20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric

## Resumen

Este repositorio contiene una coleccion de checkpoints intermedios de un ajuste fino mediante aprendizaje por refuerzo (RL) sobre el modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el grupo HYU-NLP-EVA2 (hyunlp-evateam3). El objetivo del entrenamiento es optimizar el comportamiento del modelo en HealthBench, un conjunto de evaluacion de respuestas clinicas basado en rubricas, usando una variante de RL con recompensa derivada del cumplimiento de rubricas ("whole rubric"). No se trata de un modelo final publicado para uso general, sino de un artefacto de investigacion que expone snapshots periodicos del entrenamiento.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de aproximadamente 4 mil millones de parametros, ajustado para instrucciones y con ventana de contexto larga (segun la familia Qwen3, hasta 262 144 tokens nativos, ampliables). Este repositorio hereda esa arquitectura y solo modifica los pesos mediante RL; no se documentan cambios estructurales.

La relevancia es acotada: sirve para reproducir y auditar el proceso de entrenamiento con RL sobre tareas de salud, comparar checkpoints intermedios y estudiar la evolucion del cumplimiento de rubricas. No hay resultados de evaluacion publicados ni garantia de calidad clinica. El repositorio ocupa 2510 GB, lo que refleja la acumulacion de multiples checkpoints en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | aproximadamente 4 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en BF16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con configuracion y tokenizer por checkpoint |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-4B-Instruct-2507: un transformer decoder-only denso de aproximadamente 4 mil millones de parametros. Sobre esa base, el equipo aplica un proceso de aprendizaje por refuerzo orientado a HealthBench, un benchmark de respuestas medicas evaluadas mediante rubricas. La variante "whole rubric" sugiere que la recompensa se calcula considerando el conjunto completo de criterios de la rubrica para cada caso, en lugar de criterios aislados. El nombre "impl-ruscarl_s1" apunta a una implementacion concreta del algoritmo de RL (posiblemente una variante de RLOO o similar, aunque no se detalla).

El entrenamiento se lanzo el 2026-10-26 con un objetivo de 140 pasos y los checkpoints se suben de forma asincrona durante el proceso. Cada snapshot se organiza en `checkpoints/global_step_XXXXXX/` e incluye pesos BF16, configuracion y tokenizer. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de SFT, DPO o RLHF adicionales. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal; el interes esta en el procedimiento de RL, no en cambios arquitectonicos.

## Capacidades

- Generacion de texto en el dominio de salud, orientada a responder preguntas clinicas segun rubricas de evaluacion.
- Razonamiento multi-paso sobre casos medicos, heredado del modelo base instruido.
- Capacidad de seguir instrucciones y formatos estructurados (util para producir respuestas evaluables por rubrica).
- Soporte multilingue heredado del modelo base (no confirmado en esta ficha).
- Tool calling y function calling: probablemente heredado de Qwen3-4B-Instruct-2507, pero no verificado en estos checkpoints.
- No se documentan capacidades de vision, audio ni modo thinking explicito en esta ficha.

## Casos de uso

- Investigacion en RL para dominios clinicos: comparar checkpoints intermedios (`global_step_000011`, etc.) para estudiar como evoluciona el cumplimiento de rubricas a lo largo del entrenamiento.
- Reproducibilidad de experimentos: cargar un snapshot concreto y replicar la evaluacion sobre HealthBench con la misma rubrica.
- Analisis de recompensas: inspeccionar respuestas generadas por distintos pasos para identificar modos de fallo (por ejemplo, respuestas que cumplen rubricas de forma superficial).
- Desarrollo de pipelines de evaluacion automatica: usar el modelo como generador de respuestas que luego se puntuan con un evaluador basado en rubricas.
- Fine-tuning posterior: partir de un checkpoint concreto como inicializacion para nuevas fases de RL o SFT en salud.
- Docencia y formacion: ilustrar como se comporta un modelo de 4B tras RL en tareas de alta exigencia factual, con las cautelas correspondientes.
- Auditoria de sesgos: comparar respuestas entre checkpoints para detectar derivas en el tono o en la cobertura de criterios clinicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- VRAM en cuantizacion de 8 bits: alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB (si se generan pesos GGUF/AWQ a partir de los safetensors, ya que el repo solo publica BF16).
- GPU recomendadas: A100 40/80 GB, H100, L40S para evaluacion por lotes; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) con cuantizacion, y en tarjetas de 12 GB con cuantizacion agresiva.
- Opciones de despliegue: transformers (metodo documentado en la model card), vLLM y TGI para servir; llama.cpp/Ollama requeririan conversion previa a GGUF.
- Latencia y throughput: no disponibles. Al ser un modelo de 4B, en una RTX 4090 se espera un throughput del orden de decenas a cientos de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (HealthBench Qwen3-4B RL) | aproximadamente 4B | no disponible | RL sobre rubricas de salud | no disponible | checkpoints intermedios en HF |
| Qwen/Qwen3-4B-Instruct-2507 | aproximadamente 4B | contexto largo (familia Qwen3) | SFT + preferencias | Apache 2.0 (segun el modelo base, no confirmado aqui) | modelo final estable |
| MedGemma 4B (si se considera alternativa medica) | aproximadamente 4B | no disponible | ajuste en dominio medico | no disponible | modelo final |
| Modelos medicos de 7B-8B (por ejemplo, variantes Meditron/Llama) | 7-8B | variable | ajuste en dominio clinico | variable | modelos finales |

La comparacion es limitada: este repositorio no es un modelo final y no ofrece metricas. Frente a Qwen3-4B-Instruct-2507, la diferencia es el ajuste por RL en salud; frente a modelos medicos dedicados, carece de evaluacion publica y de licencia declarada.

## Limitaciones y advertencias

- No es un modelo final: son checkpoints intermedios de un entrenamiento en curso, sin garantia de convergencia ni de calidad.
- Ausencia total de benchmarks publicados: no se puede afirmar mejora sobre el modelo base.
- Riesgo elevado de alucinacion en contenido clinico; no apto para uso medico real sin supervision experta.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar al autor y al modelo base.
- Idiomas no especificados: el comportamiento multilingue no esta verificado en estos checkpoints.
- Sesgos potenciales heredados del modelo base y del dataset de RL, no documentados.
- El repositorio ocupa 2510 GB por la acumulacion de checkpoints; descargar el repo completo es inviable en la mayoria de entornos, hay que usar `subfolder`.
- La model card advierte que el estado de reanudacion del entrenamiento no se publica, solo los pesos.
- No usar en produccion clinica, triaje ni decisiones terapeuticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyunlp-evateam3/20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric
- Coleccion de checkpoints del experimento: https://huggingface.co/collections/HYU-NLP-EVA2/20261027-healthbench-qwen3-4b-whole-rubric-checkpoints-6adf7376f6a303d66d82d8a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

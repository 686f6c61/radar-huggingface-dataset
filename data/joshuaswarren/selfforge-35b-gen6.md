# joshuaswarren/SelfForge-35B-Gen6

## Resumen

SelfForge-35B-Gen6 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con capacidades de imagen-texto-a-texto, publicado por joshuaswarren en Hugging Face. Se trata de un fine-tune derivado del modelo base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, construido mediante una mezcla de pesos ("soup") de tipo WSD con proporción 0,80/0,20 entre un adaptador Stage-0 y un adaptador RL GRPO de Stage-1 (run 7). El autor lo describe como una promoción de pesos de la generación 6 de su familia SelfForge, orientada a mejorar el rendimiento en tareas de código y optimización.

El modelo está pensado para tareas de razonamiento y generación de código, con soporte de conversación multi-turno e imagen-texto-a-texto. Su relevancia radica en el pipeline de entrenamiento reproducible que documenta el autor (receta, revisiones fijadas y veredictos de evaluación), así como en las evaluaciones emparejadas que compara frente a la generación anterior (Gen-4) en un conjunto canary de código y en OptBench-v4.

No se dispone de información sobre el número de idiomas soportados, la longitud de contexto ni los tipos de cuantización publicados en la ficha del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tag `qwen4_moe` |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts, identificado en los tags como `qwen4_moe`, con un tamaño nominal de 35B parámetros totales y 3B activos (A3B), aunque el recuento de parámetros figura como no verificado en la información del repositorio. El modelo parte del base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 y se construye mediante una mezcla de pesos con proporción 0,80/0,20: un 80 % corresponde a `merged-s0` (base más adaptador TTSP Stage-0 de Gen-6) y un 20 % a `merged-s1rl` (Stage-1 fusionado más adaptador RL GRPO de señal completa, run 7). La fusión se realiza con `scripts/moe_soup_merge.py` del toolkit del autor, con conjuntos idénticos de claves, formas y dtypes, acumulación en float32 y pico de RAM de aproximadamente un shard.

El entrenamiento combina adaptadores de tipo TTSP (Stage-0) y un adaptador de refuerzo GRPO (Stage-1, run 7) con 16 rollouts calificados en Docker. El autor documenta que la receta y las revisiones fijadas permiten reconstruir los pesos de forma determinista. No se especifican el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO más allá de la mención al GRPO.

## Capacidades

- Generación de texto y razonamiento conversacional (tag `conversational`).
- Generación y optimización de código, evaluada mediante un canary de 50 tareas de programación y OptBench-v4.
- Procesamiento de imagen-texto-a-texto (pipeline `image-text-to-text`).
- Soporte de conversación multi-turno.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Generación de código en producción: el modelo obtiene 47/50 en el canary de programación greedy, lo que lo hace adecuado para asistencia de código en pipelines de integración continua donde se requiera alta tasa de acierto en tareas cortas.
- Optimización de código y rendimiento: evaluado en OptBench-v4 con 47/60 aciertos y un delta medio de speedup de +0,0031 frente al baseline, puede emplearse para sugerir mejoras de rendimiento en funciones existentes.
- Asistente conversacional técnico: el tag `conversational` y el pipeline de imagen-texto-a-texto permiten desplegarlo como asistente que recibe capturas o diagramas y responde con explicaciones o código.
- Análisis de imágenes con salida textual: al soportar entrada de imagen y texto, puede usarse para describir diagramas de arquitectura, leer capturas de errores y proponer correcciones.
- Evaluación y benchmarking interno: el pipeline reproducible del autor permite usar el modelo como referencia en suites de evaluación propias de código y optimización.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en formato safetensors con transformers, puede servir como punto de partida para adaptaciones específicas de dominio.
- Integración vía endpoints compatibles: el tag `endpoints_compatible` facilita su exposición como servicio HTTP para aplicaciones cliente.

## Benchmarks y rendimiento

| Modelo | Canary pass@1 (de 50) | Mean reward | Ungradable | OptBench pass | Mean speedup delta |
|---|---|---|---|---|---|
| Gen-4 incumbent (merged-s0) | 46 | 0,920 | 0 | 47/60 | baseline (0,8506) |
| Gen-6 RL-merged, sin soup | 40-42 | 0,800-0,840 | 0 | 47/60 | -0,0078 |
| Gen-6 merged-soup (este repo) | 47 | 0,940 | 0 | 47/60 | +0,0031 |

El autor indica que el canary gate pasa sin regresiones frente al incumbent y que el OptBench gate pasa con un delta medio de +0,0031, registrando 23 regresiones a nivel de tarea en el veredicto. Gen-5 no fue evaluado en esta suite emparejada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 112,0 GB en safetensors, lo que da una referencia del espacio en disco de los pesos en precisión de publicación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-35B-Gen6 | 35B totales / A3B activos (sin verificar) | no disponible | Canary 47/50; OptBench 47/60; delta +0,0031 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B / A3B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Gen-4 incumbent (merged-s0) | no disponible | no disponible | Canary 46/50; OptBench 47/60; baseline 0,8506 | no disponible | interno del autor |
| Gen-6 RL-merged (sin soup) | no disponible | no disponible | Canary 40-42/50; OptBench 47/60; delta -0,0078 | no disponible | interno del autor |

## Limitaciones y advertencias

- El recuento de parámetros (35B/A3B) no está verificado y procede únicamente del nombre del modelo; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El modelo se publica con 0 descargas y 0 likes, sin validación externa de la comunidad.
- El autor registra 23 regresiones a nivel de tarea en OptBench-v4, lo que indica comportamiento desigual entre tareas.
- El modelo base incluye "Uncensored" y "Heretic" en su nombre, lo que sugiere una reducción deliberada de filtros de seguridad; debe evaluarse el riesgo de contenido inapropiado antes de usarlo en producción.
- No se documentan idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multilingües o de contexto largo.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en la ficha.
- El pipeline de reconstrucción determinista depende de scripts y revisiones del autor; no se garantiza reproducibilidad fuera de su entorno.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Toolkit del autor: https://github.com/joshuaswarren/SelfForge-Toolkit
- Adaptador Stage-0: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-TTSP-Stage0
- Stage-1 fusionado: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-Stage1
- Stage-2 (RL y veredictos): https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-Stage2

# keptn/ornith-1.5-35b-a3b-iq8r

## Resumen

Ornith 1.5 35B-A3B IQ8R es una cuantización int8 del modelo base Ornith-1.5-35B-A3B, publicada por el usuario keptn para el motor de inferencia radiance sobre GPUs AMD RDNA4. El modelo original lo desarrolla el equipo Ornith y es un modelo de mezcla de expertos (MoE) con capacidades de razonamiento y visión, construido sobre Qwen3.5 (licencia Apache 2.0) y afinado para tareas de código y agentes. El paquete IQ8R empaqueta los pesos en un único fichero de 35,04 GiB con cuantización int8 y rotación de Hadamard, pensado para ejecutarse en dos o cuatro tarjetas de 32 GB.

La relevancia de esta publicación es doble: por un lado, ofrece una vía práctica de desplegar un MoE de 35B parámetros totales con solo 3B activos en hardware AMD consumer/prosumer (RDNA4), un ecosistema tradicionalmente menos cubierto que CUDA; por otro, incluye decodificación especulativa mediante la propia cabeza MTP del modelo (3 tokens de borrador), alcanzando entre 70,1 y 102,8 tokens por segundo en dos tarjetas Radeon AI PRO R9700.

El modelo soporta entradas de texto e imagen, una ventana de contexto de 262.144 tokens y modo de razonamiento (thinking) activado por defecto. La licencia es MIT, heredada del modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, basada en Qwen3.5 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ8R (int8 con rotacion de Hadamard sobre 128; escalas bf16 por fila/128 pesos); version previa FP8 en bloques 128x128 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario de radiance); repo de 74,8 GB con fichero principal de 35,04 GiB |
| Entradas | Texto e imagen |
| Decodificacion especulativa | Cabeza MTP propia, 3 tokens de borrador |
| Version del paquete | 2.0 (2026-11-15) |
| Motor requerido | radiance 2.0.0 o superior |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, construido sobre Qwen3.5 (Apache 2.0). Incorpora una cabeza de predicción multi-token (MTP) que se reutiliza aquí como borrador para decodificación especulativa, y admite entradas multimodales de texto e imagen. El modelo está afinado específicamente para tareas de código y flujos agénticos, con modo de razonamiento (thinking) activable por petición mediante `chat_template_kwargs`.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantización IQ8R aplicada por keptn usa rotación de Hadamard sobre bloques de 128 y escalas bf16 (una por fila en el tronco, una por cada 128 pesos en expertos y lm_head), con activaciones también en int8. Según la model card, la distancia al original bf16 en MT-Bench es de KL medio 0,00390 y percentil 99 de 0,0466, con un 98,2% de coincidencia en el token top y un ratio de perplejidad de ×1,000.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activado por defecto y desactivable por petición.
- Generación y asistencia de código, con ajustes de muestreo recomendados para coding (temperatura 0,6, sin penalización de presencia).
- Comprensión de imágenes junto con texto (pipeline image-text-to-text).
- Soporte de flujos agénticos y tareas de múltiples pasos, según la orientación del modelo base.
- Decodificación especulativa integrada mediante cabeza MTP (3 tokens de borrador).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistencia de código en producción: con los ajustes de muestreo para coding (temperatura 0,6, presencia 0) y 3B parámetros activos, el modelo puede integrarse en pipelines de revisión y generación de parches con latencia moderada en dos tarjetas RDNA4.
- Agentes autónomos de múltiples pasos: la ventana de 262.144 tokens y el modo thinking permiten mantener historiales largos de herramientas y observaciones dentro de una misma sesión, con hasta 8 sesiones completas en caché KV según la configuración reportada.
- Análisis de documentos técnicos con imágenes: al aceptar entradas de imagen y texto, sirve para interpretar diagramas, capturas o esquemas junto con su documentación asociada.
- Despliegue en infraestructura AMD: es una de las pocas opciones prácticas para servir un MoE de 35B en GPUs RDNA4 de 32 GB, evitando dependencia de CUDA.
- Razonamiento sobre bases de código extensas: el contexto de 262k tokens permite cargar repositorios medianos o múltiples ficheros relacionados en una sola conversación.
- Prototipado e investigación en hardware prosumer: útil para experimentar con decodificación especulativa y cuantización int8 en dos Radeon AI PRO R9700, con throughput medido de 70-103 tok/s.
- Generación de documentación técnica a partir de código e imágenes: combinando visión y texto en un único modelo sin necesidad de pipelines separados.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí reporta métricas de fidelidad de la cuantización y velocidad:

| Metrica | Este fichero (IQ8R) | keptn/ornith-1.5-35b-a3b-w4a8 |
|---|---|---|
| KL medio (MT-Bench) | 0,00390 | 0,0122 |
| KL percentil 99 | 0,0466 | 0,140 |
| Coincidencia token top | 98,2% | 96,7% |
| Ratio de perplejidad | ×1,000 | ×1,003 |

| Metrica de velocidad | Valor |
|---|---|
| Throughput (2 tarjetas, 3 tokens MTP) | 70,1 y 102,8 tok/s (dos prompts) |
| Caché KV por tarjeta (262k, 8 secuencias, i8) | 11,57 GiB |
| Tokens de contexto totales en caché | 2.097.280 |
| Sesiones de longitud completa | 8,0 |

No se han publicado resultados de benchmarks de calidad del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 35,04 GiB; una sola tarjeta no es viable según la model card.
- Configuración mínima: 2 tarjetas de 32 GB (probado en dos Radeon AI PRO R9700); opción de 4 tarjetas con `tp: 4` (no probada en radiance 2.0).
- Caché KV: 11,57 GiB por tarjeta con contexto de 262.144 tokens, 8 secuencias y KV en i8.
- Cabe en GPU consumer: sí, en GPUs AMD RDNA4 de 32 GB en configuración multi-tarjeta; no se documenta soporte en GPUs NVIDIA ni en consumer de 24 GB.
- Motor de despliegue: exclusivamente radiance 2.0.0 o superior (imagen Docker `stilldeadcode/radiance:2.0.0`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput: 70,1-102,8 tok/s en dos tarjetas con 3 tokens MTP; sin datos de latencia por token ni de rendimiento sin drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Ornith 1.5 35B-A3B IQ8R (este) | 35B | 3B | 262.144 | MIT | `.rad`, radiance, AMD RDNA4 |
| keptn/ornith-1.5-35b-a3b-w4a8 | 35B | 3B | no disponible | MIT | cuantizacion w4a8, mismo modelo base |
| Qwen3.5 (base del modelo) | no disponible | no disponible | no disponible | Apache 2.0 | safetensors, ecosistema estándar |

La información disponible no permite comparar rendimiento de calidad con alternativas de otros desarrolladores; solo se ofrece la comparación de fidelidad de cuantización frente a la variante w4a8 del mismo autor.

## Limitaciones y advertencias

- Una sola tarjeta no es suficiente: el fichero ocupa 35 GiB y requiere al menos dos GPUs de 32 GB.
- El formato `.rad` es propietario de radiance; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La velocidad solo se ha comprobado con dos prompts cortos; no se ha ejecutado BetterBench en radiance 2.0.
- La configuración de cuatro tarjetas no está probada en radiance 2.0.
- Las imágenes no se han comparado con HF transformers en esta versión.
- Con thinking activado, las tareas difíciles pueden requerir más de 32k tokens de salida.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican los del modelo base.
- Idiomas soportados no especificados; conviene validar el comportamiento en castellano antes de producción.
- Licencia MIT permite uso comercial, pero se recomienda revisar el fichero `LICENSE` del repositorio original de Ornith.
- Dependencia de una versión concreta del motor (radiance 2.0.0 o superior) y de su receta de cuantización, lo que limita la reproducibilidad fuera de ese stack.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/ornith-1.5-35b-a3b-iq8r
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante w4a8: https://huggingface.co/keptn/ornith-1.5-35b-a3b-w4a8
- Repositorio del modelo original: https://github.com/ornith-ai/Ornith-1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments

# keptn/ornith-1.5-9b-fp8

## Resumen

Ornith 1.5 9B IQ8R es una cuantización int8 del modelo denso Ornith 1.5 9B, desarrollada por el usuario keptn para el motor de inferencia radiance sobre GPUs AMD RDNA4. El modelo base, creado por el equipo Ornith y construido sobre Qwen3.5 (Apache 2.0), es un modelo denso de 9.000 millones de parámetros con capacidades de razonamiento, visión y trabajo con agentes, afinado específicamente para programación y tareas de agente. Esta versión concreta empaqueta el modelo completo en un único archivo de 10,71 GiB con formato IQ8R, pensado para ejecutarse en una sola tarjeta Radeon AI PRO R9700 de 32 GB.

La relevancia de esta ficha radica en que demuestra que es posible servir un modelo de 9B con 262.144 tokens de contexto en hardware AMD de consumo profesional, algo históricamente reservado al ecosistema NVIDIA. El formato IQ8R aplica una rotación Hadamard de 128 elementos sobre cada capa lineal del tronco y de la capa MTP, con escalas u8 por cada 256 pesos y una escala bf16 por fila, lo que reduce la degradación respecto al original en bf16 a una KL media de 0,00067 sobre MT-Bench.

El modelo conserva las capacidades multimodales (entrada de texto e imagen), el modo de razonamiento con etiquetas think y la decodificación especulativa mediante su propia cabeza MTP con 3 tokens de borrador. La licencia MIT del modelo base se mantiene, lo que facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza MTP (multi-token prediction) para decodificacion especulativa; base Qwen3.5 |
| Parametros totales | 9.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ8R (int8 con rotacion Hadamard de 128 elementos, escala u8 por 256 pesos, escala bf16 por fila); version 1.0 en FP8 con bloques de 128x128 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario del motor radiance); version 1.0 en FP8; el modelo base en safetensors/bf16 |
| Tamano del archivo | 10,71 GiB (IQ8R); repositorio total 23,0 GB |
| Entradas | Texto e imagen |
| Motor de inferencia | radiance 2.0.0 o superior |
| Hardware probado | 1 o 2 tarjetas Radeon AI PRO R9700 (32 GB), AMD RDNA4 |

## Arquitectura y entrenamiento

El modelo base Ornith 1.5 9B es un transformer denso de aproximadamente 9.000 millones de parámetros construido sobre la arquitectura Qwen3.5, según indican los créditos de la model card. Incorpora una cabeza MTP (multi-token prediction) que actúa como drafter nativo para decodificación especulativa, generando 3 tokens candidatos por paso. Esta innovación permite acelerar la inferencia sin necesidad de un modelo borrador separado, algo poco habitual en modelos de este tamaño.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona que el modelo está "tuned for coding and agent work", lo que sugiere un ajuste supervisado orientado a tareas de programación y uso agéntico, pero no se aportan cifras concretas. La cuantización IQ8R, por su parte, aplica una rotación Hadamard de 128 elementos a cada capa lineal del tronco y de la capa MTP, con activaciones en int8 y lm_head también en int8 con una escala bf16 por cada 128 pesos. Este esquema busca preservar la fidelidad numérica mejor que un int8 ingenuo, a costa de un pequeño sobrecoste computacional en la rotación.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activado por defecto (etiquetas think) y desactivable por petición mediante `enable_thinking: false`.
- Programación: el modelo está específicamente afinado para código, con ajustes de muestreo recomendados distintos (temperatura 0,6 y sin penalización de presencia) para tareas de codificación precisa.
- Visión: acepta entradas de imagen además de texto, con pipeline image-text-to-text.
- Decodificación especulativa nativa mediante cabeza MTP con 3 tokens de borrador, configurable a 0 para desactivarla.
- Soporte de contexto largo: hasta 262.144 tokens, con KV cache en int8.
- Capacidades agénticas y de razonamiento multi-paso, orientadas a flujos de trabajo con herramientas.
- Multilingüismo: no se especifican los idiomas soportados en la información disponible.
- Tool calling / function calling: no se detalla explícitamente en la model card, aunque el enfoque en "agent work" sugiere soporte; no confirmado.

## Casos de uso

- Programación asistida en producción: con temperatura 0,6 y sin penalización de presencia, el modelo puede integrarse en pipelines de generación y revisión de código, aprovechando su ajuste específico para tareas de codificación y su contexto de 262.144 tokens para procesar repositorios completos.
- Agentes autónomos multi-paso: la cabeza MTP y el modo de razonamiento permiten cadenas de razonamiento largas con decodificación acelerada, adecuadas para agentes que planifican y ejecutan tareas con herramientas.
- Análisis de documentos largos con imágenes: al aceptar entradas de imagen y texto con contexto extendido, puede procesar informes, capturas o diagramas junto a texto extenso en una sola sesión.
- Asistencia técnica especializada: el contexto de 262k tokens permite mantener conversaciones multi-turno con historiales muy largos o documentación técnica completa como referencia.
- Despliegue en infraestructura AMD: organizaciones con GPUs RDNA4 (Radeon AI PRO R9700) pueden servir el modelo en una o dos tarjetas mediante radiance, sin depender de CUDA ni de hardware NVIDIA.
- Razonamiento con verificación: el modo de pensamiento activado por defecto es útil para tareas matemáticas o lógicas donde se requiere traza de razonamiento, desactivable cuando se prioriza latencia.
- Procesamiento por lotes con múltiples secuencias: la configuración soporta hasta 8 secuencias simultáneas con KV cache int8, adecuada para servir a varios usuarios con un solo despliegue.

## Benchmarks y rendimiento

La model card no incluye resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí aporta métricas de fidelidad de la cuantización frente al original en bf16, medidas con `--kld-ref` de radiance sobre las respuestas de MT-Bench (42.305 tokens):

| Metrica | Este archivo (IQ8R) | keptn/ornith-1.5-9b-bf16 |
|---|---|---|
| KL media | 0,00067 | 0,00017 |
| KL percentil 99 | 0,0068 | 0,0017 |
| Token top coincidente | 99,2% | 99,6% |
| Ratio de perplejidad | x1,000 | x1,000 |

Rendimiento de velocidad medido en una tarjeta Radeon AI PRO R9700 con radiance 2.0.0, KV int8, greedy y 3 tokens MTP: 72,1 y 170,1 tokens por segundo en dos prompts cortos. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el archivo pesa 10,71 GiB; con KV cache int8 a 262.144 tokens y 8 secuencias, radiance reporta 21,85 GiB de KV cache en una tarjeta (total 1.218.704 tokens de contexto agregado, 4,6 sesiones a longitud completa).
- En dos tarjetas: 18,53 GiB de KV cache por tarjeta, 2.097.264 tokens totales, 8,0 sesiones completas.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) en una o dos unidades; arquitectura AMD RDNA4. Cuatro tarjetas configuradas pero no probadas en radiance 2.0.
- No se indica compatibilidad con GPUs de consumo de gama baja ni con hardware NVIDIA; el formato `.rad` es específico de radiance.
- Despliegue: exclusivamente mediante el motor radiance 2.0.0 o superior, distribuido como imagen Docker `stilldeadcode/radiance:2.0.0`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Throughput: 72,1 y 170,1 tokens por segundo en dos prompts cortos con una tarjeta y 3 tokens MTP; no hay mediciones con lotes grandes ni con contexto lleno.
- Configuración de muestreo recomendada: temperatura 1,0, top_p 0,95, top_k 20, penalización de presencia 1,5 (1,0/0,6 y sin penalización para código).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| keptn/ornith-1.5-9b-fp8 (esta ficha, IQ8R) | ~9B denso | 262.144 | MIT | `.rad` / radiance | Cuantizacion int8 con rotacion Hadamard; 10,71 GiB |
| keptn/ornith-1.5-9b-bf16 | ~9B denso | 262.144 | MIT | bf16 / HF transformers | Referencia de calidad; mayor peso en disco y VRAM |
| ornith-ai/Ornith-1.5-9B (base) | ~9B denso | 262.144 | MIT | safetensors / transformers | Modelo original sin cuantizar |
| Qwen3.5 (base arquitectonica) | no disponible | no disponible | Apache 2.0 | safetensors | Arquitectura sobre la que se construye Ornith |

No se dispone de datos de benchmarks que permitan comparar la calidad de Ornith 1.5 9B con modelos de otros fabricantes del mismo tamaño (por ejemplo, Llama 3.1 8B o Mistral 7B); no disponible.

## Limitaciones y advertencias

- La velocidad solo se ha comprobado con dos prompts cortos; BetterBench no se ha ejecutado en radiance 2.0, por lo que el rendimiento en cargas reales es incierto.
- La configuración de cuatro tarjetas no está probada en radiance 2.0.
- Las comparaciones de imágenes con HF transformers no se han realizado para esta versión, por lo que la fidelidad multimodal no está verificada.
- Con el modo de pensamiento activado, las tareas difíciles pueden requerir más de 32.000 tokens de salida, lo que consume contexto y latencia de forma significativa.
- El formato `.rad` ata el modelo al motor radiance y al hardware AMD RDNA4; no es portable a otros stacks de inferencia.
- No se especifican los idiomas soportados ni se documentan sesgos conocidos; se desconoce el comportamiento en castellano.
- Riesgo de alucinación inherente a los modelos de 9B, no cuantificado en la información disponible.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar el archivo LICENSE del repositorio original de Ornith para confirmar condiciones.
- El repositorio tiene 96 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/keptn/ornith-1.5-9b-fp8
- Versión bf16 de referencia: https://huggingface.co/keptn/ornith-1.5-9b-bf16
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio del modelo Ornith: https://github.com/ornith-ai/Ornith-1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments

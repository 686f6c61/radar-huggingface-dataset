# mlx-community/Inkling-2-Mini-OptiQ-4bit

## Resumen

Inkling-2-Mini-OptiQ-4bit es una cuantización de precisión mixta del modelo base thinkingmachines/Inkling-2-Mini, publicada por la comunidad mlx-community y generada con el toolkit mlx-optiq. El modelo original es un mixto de expertos (MoE) con arquitectura de transformer con bucles ("looped transformer"): 24 capas de pesos en las que las capas 6 a 17 se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa. Dispone de 128 expertos con 8 activos por token y una torre de visión que se mantiene en bf16.

La versión OptiQ reduce el peso en disco de 20,2 GB a 17,7 GB manteniendo los expertos enrutados tal como los entrega Thinking Machines (NVFP4 y MXFP8) y asignando 4 u 8 bits al resto de capas (atención, puertas del bucle y cabeza de salida) según un análisis de sensibilidad medido contra una referencia bf16. El resultado es un modelo de 26.388.559.360 parámetros totales pensado para inferencia local en Apple Silicon.

Su relevancia actual radica en que permite ejecutar un MoE de gran tamaño con capacidades de razonamiento, tool calling y visión en hardware de consumo Apple, sin PyTorch ni cloud, a través de un endpoint compatible con OpenAI y Anthropic. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: transformer MoE con bucles (24 capas, capas 6-17 ejecutadas 3 veces con pesos compartidos; 48 aplicaciones por token) |
| Parámetros totales | 26.388.559.360 |
| Parámetros activos | 8 de 128 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits y 8 bits en precisión mixta (OptiQ); expertos enrutados en NVFP4 y MXFP8; torre de visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base es un mixto de expertos con atención alternada entre capas locales y globales. La innovación estructural es el bucle: solo existen 24 capas de pesos, pero las capas centrales (6 a 17) se aplican tres veces reutilizando los mismos parámetros, lo que incrementa la profundidad efectiva sin aumentar el número de pesos. Cada token se enruta a 8 de los 128 expertos disponibles.

La cuantización OptiQ parte de una referencia bf16 y mide la sensibilidad de cada capa no experta (atención, puertas del bucle y cabeza de salida) para asignarle 4 u 8 bits. Los expertos enrutados se conservan exactamente como los distribuye Thinking Machines. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder incluso en su ajuste de esfuerzo más bajo, y expone ese razonamiento en un campo `reasoning` separado de la respuesta.
- Código: 91,5% de pass@1 en HumanEval (164 problemas).
- Matemáticas: 96,2% en GSM8K.
- Seguimiento de instrucciones: 89,3% en IFEval estricto.
- Tool calling / function calling: 88,5% en BFCL-V3 simple (200 llamadas); el endpoint servido soporta llamadas a herramientas.
- Visión: incluye torre de visión mantenida en bf16.
- Recuperación en contexto largo: 63,0% en HashHop.
- Capacidades multilingües: no disponible.
- Caché de prompts en el servidor OptiQ.
- Ajuste fino mediante LoRA.

## Casos de uso

- Asistente de código en local: con 91,5% en HumanEval y soporte de tool calling, puede integrarse en un flujo de edición y generación de parches sobre un portátil con Apple Silicon, sin enviar código a la nube.
- Automatización de atención al cliente: el endpoint compatible con OpenAI y Anthropic permite sustituir un servicio remoto por inferencia local, con el razonamiento aislado en su propio campo para no exponerlo al usuario final.
- Agentes multi-paso con herramientas: el 88,5% en BFCL-V3 y el modo de razonamiento previo lo hacen apto para orquestar llamadas a APIs en pipelines automatizados.
- Procesamiento de documentos con imagen: la torre de visión en bf16 permite extraer y resumir información de contratos o formularios escaneados en local.
- Resumen y análisis de textos largos: la capacidad de recuperación en contexto largo (HashHop 63,0%) lo hace utilizable para condensar documentación extensa, aunque conviene verificar la longitud de contexto real.
- Prototipado e investigación en Apple Silicon: al cargarse mediante OptiQ y mlx-lm, sirve para experimentar con arquitecturas MoE con bucles y ajuste fino LoRA sobre datos propios sin infraestructura GPU.
- Cumplimiento y privacidad: al ejecutarse on-device, encaja en entornos donde los datos no pueden salir del equipo, como sectores regulados.

## Benchmarks y rendimiento

Resultados publicados en la model card (Capability Score medio de seis métricas: 84,93):

| Métrica | Resultado |
|---|---:|
| MMLU | 81,1% |
| GSM8K | 96,2% |
| IFEval (strict) | 89,3% |
| BFCL-V3 simple (200 llamadas) | 88,5% |
| HumanEval (164 problemas, pass@1) | 91,5% |
| HashHop (recuperación en contexto largo) | 63,0% |
| Capability Score (media de 6) | 84,93 |

No se proporcionan resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Peso en disco: 17,7 GB en cuantización OptiQ 4/8 bits mixta.
- VRAM/unified memory estimada: al menos ~18 GB para los pesos; se recomienda margen adicional para caché KV y contexto, por lo que un equipo con 24 GB o más de memoria unificada es el mínimo práctico.
- Hardware objetivo: Apple Silicon (la librería es MLX); no se indica soporte para GPU NVIDIA o AMD.
- Cabe en equipos Apple con 24 GB o 32 GB de memoria unificada; no se especifican modelos concretos de chip.
- Despliegue: `optiq serve` (endpoint compatible con OpenAI y Anthropic, con tool calling y caché de prompts), carga vía `mlx_lm.load` tras `install_vendored()`, y ajuste fino con `optiq lora train`.
- Dependencias: `mlx-optiq>=0.8.7`, `mlx>=0.32.4`, `mlx-lm>=0.32.2`. mlx-lm no soporta aún esta arquitectura de forma nativa; es necesario cargar a través de OptiQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-OptiQ-4bit | 26,4 B (MoE, 8/128 activos) | no disponible | Apache 2.0 | Hugging Face (MLX) | Cuantización 4/8 bits para Apple Silicon; Capability Score 84,93 |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B (MoE) | no disponible | Apache 2.0 | Hugging Face | Pesos originales (20,2 GB), expertos NVFP4/MXFP8 |
| Otros modelos de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo razona antes de cada respuesta y puede entrar en bucles al re-verificar su trabajo; es imprescindible fijar un límite de tokens de generación.
- mlx-lm no soporta la arquitectura de forma nativa; requiere la carga a través de OptiQ y versiones mínimas específicas de las librerías.
- Solo se ha validado para Apple Silicon; no hay indicios de soporte para CUDA u otros backends.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con entradas largas.
- Los idiomas soportados no están especificados; no hay garantía de calidad en castellano.
- El rendimiento en recuperación en contexto largo (HashHop 63,0%) es notablemente inferior al resto de métricas, lo que sugiere fragilidad con entradas muy extensas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución y verificar las condiciones del modelo base.
- La cuantización introduce una pérdida de precisión respecto a bf16; los benchmarks reportados corresponden a esta versión cuantizada, no al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Inkling-2-Mini-OptiQ-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web del proyecto OptiQ: https://mlx-optiq.com/
- Catálogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentación: https://mlx-optiq.com/docs/
- Documentación de la familia Inkling: https://mlx-optiq.com/docs/inkling
- PyPI de mlx-optiq: https://pypi.org/project/mlx-optiq/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

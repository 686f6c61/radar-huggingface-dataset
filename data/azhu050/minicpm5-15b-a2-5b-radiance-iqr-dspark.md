# azhu050/MiniCPM5-15B-A2.5B-Radiance-IQR-DSpark

## Resumen
MiniCPM5-15B-A2.5B-Radiance-IQR-DSpark es una cuantización comunitaria del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario azhu050. Empaqueta los pesos en el formato `.rad` de Radiance con cuantización IQ4R y añade el drafter especulativo oficial MiniCPM5-15B-A2.5B-DSpark para acelerar la inferencia mediante decodificación especulativa.

El objetivo es reducir el modelo a unos 9,03 GiB para que quepa íntegramente en la VRAM de GPUs de 16 GB o más, manteniendo el tamaño efectivo del modelo original. Es relevante porque el Mixtral-MoE de 15B totales y 2.5B activos del que parte es atractivo para despliegue en máquinas con VRAM limitada, y la integración del drafter especulativo busca amortiguar el coste latente de la cuantización.

Cabe señalar que este repositorio es una cuantización derivada y no un modelo base: la mayor parte de las características funcionales (contexto, idiomas, rendimiento) dependen del modelo original de OpenBMB y no se documentan en la ficha del autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer; empaquetada como `minicpm5moe` en Radiance |
| Parametros totales | 15B (según nombre del modelo base) |
| Parametros activos | 2.5B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R (`gptq codes=u4 tcq=16 tcq_code=mad fwht128` en expertos enrutados); troncal, L0 densa, expertos compartidos y DSpark en `i8` rotado; `lm_head` en `i8` sin rotar; cabeza draft de DSpark en `u2` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance (`.rad`), 1 archivo: `minicpm5-15b-a2.5b-iq4r-dspark.rad`, ~9,03 GiB |
| Libreria de inferencia | Radiance |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Drafter especulativo | openbmb/MiniCPM5-15B-A2.5B-DSpark |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a la del modelo base MiniCPM5-15B-A2.5B de OpenBMB, descrito en el nombre como MoE con 15B parámetros totales y 2,5B activos. La cuantización preserva la estructura original y aplica cuantización IQ4R con códigos `u4` y `tcq` de 16 sobre los expertos enrutados, mientras que el troncal, la capa densa inicial (L0), los expertos compartidos y el propio drafter se mantienen en precisión `i8` rotada. La `lm_head` queda en `i8` sin rotar. El drafter DSpark se integra en el paquete `.rad` con su cabeza de predicción en `u2` para alimentar la decodificación especulativa.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre procesos de RLHF, DPO u otras fases de alineamiento. Tampoco se especifican innovaciones de arquitectura propias del modelo base más allá de su condición de MoE con 2,5B parámetros activos y la decodificación especulativa añadida en esta versión.

## Capacidades
- Generación de texto y razonamiento en un modelo MoE con 2,5B parámetros activos; comportamiento funcional heredado del modelo base de OpenBMB (no documentado en la ficha de la cuantización).
- Decodificación especulativa con el drafter DSpark integrado, lo que permite generar varios tokens por paso del modelo principal.
- Ejecución sobre el motor Radiance mediante el contenedor `.rad`.
- Soporte de tool calling, agentes, visión, audio, matemáticas, código u otras capacidades especiales: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso
- Despliegue local en GPU de 16 GB: el peso de ~9,03 GiB cabe completamente en VRAM en tarjetas como RTX 4080, RTX 4060 Ti 16 GB o RTX 5070 Ti, permitiendo inferencia de un MoE de 15B totales sin offloading a disco o CPU.
- Aceleración de la generación en producción: al integrar el drafter DSpark, el sistema puede emplear decodificación especulativa para reducir la latencia por token en tareas de generación larga, a cambio de una VRAM adicional mínima del drafter.
- Experimentación con cuantización IQ4R: útil para investigadores que quieran evaluar el compromiso entre calidad y velocidad de las variantes IQ4R frente al modelo base en float o en otras cuantizaciones (GGUF Q4/Q5) sobre hardware AMD.
- Bases para benchmarks comparativos: permite medir el impacto real de la cuantización IQ4R + DSpark sobre la perplejidad y el throughput frente al base sin cuantizar.
- Integración en pipelines que usen Radiance: al estar empaquetado en `.rad` con la arquitectura `minicpm5moe`, se puede cargar directamente en el motor Radiance sin pasos de conversión adicionales.
- Prototipos de agentes o asistentes en entornos con presupuesto de memoria ajustado: el tamaño de 9 GiB y los 2,5B activos abren la posibilidad de ejecutar el modelo en laptops o estaciones con una sola GPU, siempre que se confirmen las capacidades de tool calling del base (no verificadas en la ficha).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~9,03 GiB solo para los pesos; se requiere VRAM adicional para KV cache y buffers de inferencia.
- El propio autor indica que cabe al 100 % en VRAM en GPUs de 16 GB o más con margen para KV cache.
- GPUs recomendadas: 16 GB+ (RTX 4080, RTX 4070 Ti Super, RTX 4060 Ti 16 GB, RTX 5080, Radeon RX 7800 XT 16 GB / RX 7900 XT 20 GB). Etiquetado como `amd`, por lo que está especialmente orientado a GPUs AMD.
- Opciones de despliegue: Radiance (`library_name: radiance`). No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados para este contenedor `.rad`.
- Latencia y throughput estimados: no disponibles. Se espera mejora por decodificación especulativa gracias al drafter DSpark integrado, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Radiance-IQR-DSpark (esta ficha) | 15B | 2,5B | no disponible | `.rad` (IQ4R + DSpark) | Apache 2.0 |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | no disponible | safetensors (asumido, no documentado aquí) | Apache 2.0 |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | 15B | 2,5B | no disponible | no disponible | Apache 2.0 |

No se dispone en la información proporcionada de benchmarks ni de contexto que permitan comparar el rendimiento frente a modelos de la misma categoría (MoE de 15B con 2,5B activos) como, por ejemplo, Mixtral-8x7B o variantes similares. Cualquier comparativa numérica sería no disponible.

## Limitaciones y advertencias
- Es una cuantización derivada, no un modelo base: la calidad y el comportamiento funcional dependen del MiniCPM5-15B-A2.5B original y del drafter DSpark de OpenBMB.
- Cuantización IQ4R sobre los expertos enrutados: es esperable cierta degradación de precisión respecto al modelo en precisión completa, aunque no hay datos publicados en esta ficha para cuantificarla.
- El formato `.rad` está atado al motor Radiance; no es cargable en vLLM, llama.cpp, Ollama ni TGI en su estado actual.
- Idiomas soportados, contexto y capacidades específicas (tool calling, agentes) no están documentados en esta ficha: verificar en la model card del modelo base antes de usar en producción.
- Licencia Apache 2.0: permite uso comercial siempre que se cumplan las obligaciones de atribución y redistribución de la licencia, y se mantenga el Aviso de licencia del modelo base y del drafter.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de validación por parte de la comunidad.
- Riesgo de alucinación y sesgos no documentados específicamente para esta cuantización.

## Enlaces
- Hugging Face: https://huggingface.co/azhu050/MiniCPM5-15B-A2.5B-Radiance-IQR-DSpark
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Drafter especulativo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Radiance (motor y formato): https://radiance.stilldeadco.de/
- Perfil de StillDeadcode: https://huggingface.co/StillDeadcode
- Perfil de OpenBMB: https://huggingface.co/openbmb

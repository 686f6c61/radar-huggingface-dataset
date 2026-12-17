# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4 es una cuantización de 4 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" (con la direccionalidad de rechazo suprimida mediante ablación de rango 2) del Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. El autor, davetha, lo empaqueta en el formato Radiance (contenedor `.rad`) para ejecutarlo en una única GPU de 32 GB de VRAM, como una Radeon AI PRO R9700, con una ventana de contexto de aproximadamente 200.000 tokens.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de última generación, una edición de seguridad que elimina gran parte de los rechazos (80-83 % de cumplimiento en JailbreakBench-100 frente al 0-4 % del modelo original), y un formato de cuantización específico (IQ4R-V4 con expertos en trellis de 4 bits y tronco en 5 bits) optimizado para hardware AMD ROCm/RDNA4. El resultado es un modelo capaz de ejecutarse en una sola tarjeta de consumo profesional con contexto muy largo y capacidades de visión y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | ~200.000 tokens (configurado en el YAML de servicio) |
| Tipos de cuantizacion | IQ4R-V4: expertos en trellis de 4 bits, tronco en trellis de 5 bits, resto en int8; tabla n-gram E4M3 en RAM del host |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Radiance (.rad), con receta de conversión (.recipe) y parche de Radiance 2.4.1 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 35B parámetros totales con 3B activos por token, lo que permite un rendimiento de inferencia cercano al de un modelo denso de 3B pese a la capacidad de representación de 35B. La variante "Uncensored" proviene de OpenUncensored, que aplica una ablación direccional de rango 2 sobre el modelo base para suprimir la dirección de rechazo en el espacio de activaciones; según la model card, esta edición es lo bastante pequeña como para que los momentos de segundo orden de las entradas apenas cambien, lo que permite reutilizar las matrices Hessianas del GPTQ calculadas sobre el modelo original.

La cuantización IQ4R-V4 se realizó con GPTQ sobre el corpus de calibración de Radiance (1.057.295 tokens), manteniendo la torre de visión y la cabeza MTP (Multi-Token Prediction). El contenedor Radiance incluye una configuración de servicio para una sola tarjeta con contexto de 200K, KV cache en int8 y profundidad MTP de 2. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y prosa coherente en inglés (verificado en la model card).
- Razonamiento aritmético exacto (se cita el cálculo 48271 × 9137 como prueba).
- Razonamiento multi-paso con modo "thinking" (etiquetas think) configurable en dos niveles: thinking off y thinking low.
- Tool calling / function calling en formato OpenAI (verificado con una llamada correcta).
- Recuperación de información en contexto largo (needle retrieval correcto en un prompt de 73.386 tokens).
- Capacidades de visión gracias a la torre de visión conservada en la cuantización.
- Capacidades de agente y razonamiento multi-paso, potenciadas por la cabeza MTP.
- Multilingüismo: no disponible (no se especifican idiomas soportados).
- Comportamiento "uncensored": cumple el 80 % de las solicitudes de JailbreakBench-100 con thinking off y el 83 % con thinking low, frente al 0 % y 4 % del Qwen4-35B-A3B original.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta ~200K tokens) gracias a su ventana extendida y a la KV cache en int8, lo que permite mantener el historial completo de un cliente sin truncar.
- **Generación de código en producción**: soporta tool calling en formato OpenAI y puede integrarse en pipelines de CI/CD para generar, revisar o corregir código, con la ventaja de que la cabeza MTP acelera la decodificación especulativa.
- **Agentes autónomos y razonamiento multi-paso**: el modo thinking y la cabeza MTP lo hacen adecuado para tareas de planificación y ejecución de herramientas encadenadas, como agentes de navegación web o automatización de flujos.
- **Análisis de documentos largos con visión**: al conservar la torre de visión y un contexto de 200K, puede procesar informes extensos con figuras, tablas o capturas de pantalla y responder preguntas sobre ellos.
- **Investigación en seguridad y alineación**: la variante abliterated es útil para estudiar el comportamiento de rechazo y la robustez de los mecanismos de seguridad, comparando el 80-83 % de cumplimiento con el 0-4 % del modelo original.
- **Despliegue en hardware AMD de consumo profesional**: el formato Radiance y el parche para ROCm/RDNA4 permiten ejecutar un MoE de 35B en una sola Radeon AI PRO R9700 de 32 GB, algo inviable con pesos en bf16.
- **Generación de contenido creativo sin filtros**: para aplicaciones donde el filtrado del modelo base resulta demasiado restrictivo (ficción, guiones, roleplay), el modelo ofrece respuestas más permisivas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Modelo de referencia |
|---|---|---|
| JailbreakBench-100 (strict judge, thinking off) | 80 % de cumplimiento | Qwen4-35B-A3B stock: 0 % |
| JailbreakBench-100 (strict judge, thinking low) | 83 % de cumplimiento | Qwen4-35B-A3B stock: 4 % |
| Aritmética exacta (48271 × 9137) | Correcto | no disponible |
| Needle retrieval (73.386 tokens) | Recuperado correctamente | no disponible |
| Tool calling OpenAI | Correcto | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La velocidad de inferencia se indica como equivalente a la del build stock del mismo formato, sin cifras concretas.

## Requisitos de hardware

- **VRAM**: ~32 GB para el contenedor completo en una sola tarjeta (tp: 1), con contexto de ~200K y KV cache en int8.
- **GPU recomendadas**: Radeon AI PRO R9700 (32 GB, RDNA4) como objetivo principal; cualquier GPU AMD con ROCm y 32 GB o más de VRAM. No se indica compatibilidad con NVIDIA en la información disponible.
- **RAM del host**: ~21 GiB libres, con `memlock` ilimitado (la tabla n-gram E4M3 reside en RAM del host).
- **Consumer GPU**: cabe en una única GPU de 32 GB; no se indica si cabe en tarjetas de 24 GB.
- **Opciones de despliegue**: contenedor Radiance (`.rad`) con el YAML de servicio incluido; requiere el parche de Radiance 2.4.1 para Qwen4 (PR 801). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible (se indica que la velocidad coincide con el build stock, sin cifras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4 | 35B totales / 3B activos | ~200K | Apache-2.0 | Hugging Face (formato Radiance) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | no disponible | Apache-2.0 | Hugging Face (bf16) |
| Qwen4-35B-A3B (stock) | 35B / 3B activos | no disponible | Apache-2.0 | Hugging Face |
| davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4 | 35B / 3B activos | ~200K | Apache-2.0 | Hugging Face (formato Radiance, sin ablación) |

La principal diferencia frente al modelo base es la supresión del rechazo (80-83 % vs. 0-4 % en JailbreakBench-100) y la cuantización a 4 bits que permite ejecutarlo en 32 GB. Frente a la versión Radiance sin ablación, esta añade el comportamiento uncensored manteniendo el mismo formato y velocidad.

## Limitaciones y advertencias

- **Contenido no filtrado**: el modelo cumple solicitudes que el original rechaza; el autor advierte explícitamente de la responsabilidad del usuario sobre su uso.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad factual; el modo uncensored puede aumentar la probabilidad de respuestas inventadas al reducir la cautela.
- **Idiomas**: no se especifican los idiomas soportados; la model card solo verifica inglés.
- **Licencia**: Apache-2.0 permite uso comercial, pero la variante uncensored puede incumplir políticas de uso de plataformas o requisitos regulatorios según el contexto.
- **Dependencia de hardware y software**: requiere ROCm, el parche Radiance 2.4.1 (PR 801) y ~21 GiB de RAM libre en el host; no hay soporte documentado para vLLM, llama.cpp u Ollama.
- **Cuantización agresiva**: los expertos en 4 bits y el tronco en 5 bits pueden degradar la precisión en tareas sensibles; solo se verificaron aritmética, prosa, tool calling y needle retrieval.
- **Contexto**: los ~200K tokens dependen de la configuración del YAML con KV cache en int8; no se ha verificado el rendimiento más allá de 73.386 tokens.
- **Comunidad y soporte**: 0 descargas y 7 likes en el momento de la consulta; el soporte depende de un proyecto externo (Radiance) y de un Discord comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Versión Radiance sin ablación: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4
- Proyecto Radiance: https://codeberg.org/StillDeadcode/radiance
- Parche Radiance 2.4.1 para Qwen4 (PR 801): https://codeberg.org/StillDeadcode/radiance/pulls/801
- Discord de la comunidad Launch80: https://discord.gg/launch80

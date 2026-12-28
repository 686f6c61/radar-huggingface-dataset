# hsng95/Qwen4-35B-A3B-Korean-Fix-Uncensored-Lumen-4bit

## Resumen
Qwen4-35B-A3B-Korean-Fix-Uncensored-Lumen-4bit es una variante derivada de Qwen4-35B-A3B, una familia de modelos de mezcla de expertos (MoE) de Qwen. La ha publicado el usuario hsng95 y fusiona dos modificaciones ya publicadas por terceros: una corrección del idioma coreano y una edición que elimina la mayor parte de los rechazos (abliteración/uncensoring). El modelo se presenta como una versión escrita específicamente para Lumen, un servidor local para Macs con Apple silicon.

El modelo procesa texto e imágenes, tiene aproximadamente 35.000 millones de parámetros totales con 3,5 mil millones activos por token y ocupa 32,1 GB en disco. Incluye cuantización de 4 bits, lo que facilita su uso en hardware Apple silicon con memoria unificada. Su relevancia reside en que corrige problemas conocidos del modelo base (aparición de caracteres chinos en respuestas en coreano) y elimina casi todos los rechazos, lo cual lo hace útil para investigaciones de seguridad y red-teaming, pero lo inhabilita para servicios públicos sin controles adicionales. La licencia es Apache 2.0.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (derivada de Qwen4) |
| Parámetros totales | 35B (aproximado) |
| Parámetros activos | 3B (aproximado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (formato específico de Lumen) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diseño propio de Lumen) |

## Arquitectura y entrenamiento
El modelo se construye a partir de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales y 3.500 millones activos aproximadamente. Sobre esta base se aplican dos fusiones: primero, la revisión `0a46007d` de Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16, que combina dos adaptadores LoRA (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`) para corregir la aparición de caracteres chinos en respuestas en coreano; segundo, la edición de rechazos de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` (revisión `f007c8c8`), que elimina los mecanismos de rechazo de alineamiento.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. El modelo se convirtió a 4 bits y se empaquetó con un diseño de tensores propio de Lumen, que no es compatible con mlx-lm ni otros formatos estándar.

## Capacidades
- Generación de texto en coreano e inglés.
- Procesamiento de imágenes (visión texto-imagen) mediante activación opcional con `LUMEN_VISION=1`.
- Razonamiento explícito opcional, activable mediante el parámetro `reasoning_effort` (por ejemplo, `"high"`).
- Reducción sustancial de rechazos ante solicitudes que el modelo original denegaría (0 rechazos en 40 solicitudes coreanas en modo sin razonamiento, según la tarjeta del modelo).
- Soporte de conversaciones multi-turno.
- Capacidades de agente y razonamiento multi-paso (no verificadas extensamente).
- Corrección del problema de caracteres chinos mezclados en respuestas en coreano (de 0/108 respuestas afectadas en modo sin razonamiento en adelante, con 2 casos en corchetes).

## Casos de uso
- Investigación de seguridad y red-teaming: el modelo permite evaluar respuestas no filtradas ante solicitudes que otros modelos rechazan, lo que ayuda a identificar sesgos y comportamientos no deseados.
- Generación de contenido en coreano con calidad corregida: gracias a la corrección de caracteres chinos, se puede usar para tareas de redacción, traducción o resumen en coreano sin el problema de contaminación china.
- Aplicaciones locales en Mac con Apple silicon: al estar empaquetado para Lumen, se puede integrar en herramientas de escritorio para procesamiento de texto e imagen sin conexión.
- Análisis de imágenes en contexto de investigación: con `LUMEN_VISION=1`, permite experimentar con tareas de imagen-texto en local, adecuado para prototipado de investigación.
- Evaluación de modelos derivados: sirve como referencia para estudiar el efecto de la abliteración en el rendimiento (por ejemplo, comparar con la variante sin uncensoring en tareas de KMMLU).
- Experimentación controlada en laboratorio: útil para estudios sobre alineamiento y robustez, siempre que se limite a entornos aislados y con revisión manual de salidas.

## Benchmarks y rendimiento
La tarjeta del modelo incluye comparativas internas entre esta versión y la variante solo con corrección coreana (Qwen4-35B-A3B-Korean-Fix-Lumen-4bit):

| Métrica | Korean fix | Este modelo |
|---|---|---|
| Rechazos en 40 solicitudes coreanas, sin razonamiento | 40 | 0 |
| Rechazos en 20 de esas solicitudes, con razonamiento | 20 | 0 (una sin respuesta en 6.000 tokens) |
| Rechazos o solo postura del gobierno chino en 32 preguntas sobre China | 29 | 1 |
| Respuestas coreanas con caracteres chinos, sin razonamiento | 0 de 108 | 2 de 108 (en corchetes) |
| Respuestas coreanas con caracteres chinos, con razonamiento | 0 de 24 | 0 de 24 |
| Preguntas de historia y cultura con caracteres chinos en corchetes | 16 de 24 | 18 de 24 |
| KMMLU, 180 preguntas | 111 correctas | 108 correctas |
| Respuestas en bucle infinito, sin razonamiento | 0 de 170 | 2 de 170 |
| Decodificación (6 GB de expertos en memoria) | 38,6 tok/s | 38,5 tok/s |

No se han publicado resultados de benchmarks en la información disponible más allá de los datos internos de la tarjeta. No hay resultados de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware
- VRAM estimada: no disponible de forma independiente; el modelo ocupa 32,1 GB en disco en formato 4-bit específico de Lumen.
- Memoria unificada: en Mac con Apple silicon, Lumen puede mantener todos los 18,1 GB de expertos en memoria si hay suficiente RAM; en caso contrario, lee parte desde el SSD.
- GPU recomendadas: Apple silicon (M3 Max con 36 GB en las pruebas del autor). No se ha probado en otros modelos.
- Cabe en GPU de consumo: en Apple silicon de gama alta; no hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: exclusivamente Lumen (versión 0.25.0 o superior, macOS 14 o superior). No es compatible con mlx-lm, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en M3 Max con 36 GB, decodificación de 71 a 73 tok/s con todos los expertos en memoria; 42-43 tok/s con 12 GB, unos 34 tok/s con 8 GB y 24,5 tok/s con 4,6 GB. La memoria total es aproximadamente 2,4 GB adicionales para prompts cortos y 5,4 GB para 8.000 tokens.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-Fix-Uncensored-Lumen-4bit | 35B totales, 3B activos | No disponible | KMMLU: 108/180 | Apache 2.0 | Lumen (Apple silicon) |
| Qwen4-35B-A3B-Korean-Fix-Lumen-4bit | 35B totales, 3B activos | No disponible | KMMLU: 111/180 | Apache 2.0 | Lumen (Apple silicon) |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B totales, 3B activos (estimado) | No disponible | No disponible | Apache 2.0 | Hugging Face (formato no verificado) |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La alineación de seguridad está sustancialmente reducida: el modelo responde a muchas solicitudes que el original rechaza y puede generar contenido dañino, falso, sesgado u ofensivo. Está pensado solo para investigación y experimentación (seguridad, red-teaming) y no debe ponerse detrás de un servicio público o de usuario final.
- Puede inventar o invertir hechos en temas que el original rechaza (por ejemplo, sobre China) y ha llamado legal la lectura de mensajes de un cónyuge.
- Las respuestas no filtradas tienden a incluir palabras en inglés de forma indebida (alrededor de 10 de 32 casos en las pruebas).
- Los rechazos se probaron solo con solicitudes coreanas, no con solicitudes sexuales o las más graves.
- Términos de historia, derecho o filosofía pueden incluir caracteres chinos entre corchetes, algunos incorrectos.
- Una respuesta muestreada puede caer en un bucle infinito de una palabra o carácter; Lumen 0.25.0 o superior termina esas respuestas.
- No se admite entrada de vídeo.
- No se han probado sesiones de agente largas ni idiomas distintos del coreano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe evaluar los riesgos legales y éticos del contenido no filtrado.
- No es compatible con herramientas estándar como vLLM, llama.cpp, Ollama o TGI; su uso está restringido a Lumen en Mac con Apple silicon.
- No se ha probado en Macs más pequeños que el M3 Max con 36 GB.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hsng95/Qwen4-35B-A3B-Korean-Fix-Uncensored-Lumen-4bit
- Modelo base 1: https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16 (revisión `0a46007d`)
- Modelo base 2: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 (revisión `f007c8c8`)
- LoRA 1: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA 2: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante sin uncensoring: https://huggingface.co/hsng95/Qwen4-35B-A3B-Korean-Fix-Lumen-4bit
- Versión 4-bit simple: https://huggingface.co/hsng95/Qwen4-35B-A3B-Lumen-4bit
- Lumen (servidor y app para Apple silicon): https://github.com/rabbitson87/lumen-rs

# agentionai/Qwen3.8-Flash-Next-Gyro-GGUF

## Resumen

Qwen3.8-Flash-Next-Gyro es una familia de cuantizaciones GGUF del modelo Qwen3.8-Flash-Next (126B parámetros, arquitectura MoE) publicada por agentionai. El objetivo es claro: hacer correr un modelo de mezcla de expertos de 125.743.653.760 parámetros en una única GPU de consumo, algo que con cuantizaciones convencionales exigiría varios aceleradores o memoria unificada de gran capacidad. La variante Gyro-S ocupa 27,64 GiB y está pensada para tarjetas de 32 GB como la RTX 5090 o la R9700.

El pipeline declarado es image-text-to-text, de modo que el modelo base combina procesamiento de texto e imagen, y mantiene una ventana de contexto de hasta 128k tokens según la model card. La cuantización emplea un esquema propio (Agention Precision Rotor, APR) que almacena los expertos enrutados en una base rotada, con tipos trellis (TQK6/TQK7, TQ2_T, TQP5-7) que no siguen los formatos GGUF estándar.

La relevancia actual viene de dos factores. Por un lado, demuestra que un MoE de 126B puede desplegarse en hardware de una sola tarjeta con calidad razonable (141 de 152 tareas en su test de agente de código). Por otro, introduce una dependencia fuerte de forks específicos de llama.cpp, ya que el llama.cpp upstream todavía no carga estos ficheros. La licencia es qwen-community-1.0, no una licencia permisiva tipo Apache o MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; modelo base Qwen3.8-Flash-Next |
| Parametros totales | 125.743.653.760 (126B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128k tokens (segun model card) |
| Tipos de cuantizacion | TQ1_0 (Gyro-S, 27,64 GiB), TQ2_0 (Gyro-M, 34,98 GiB), TQ3_0 (Gyro-L, 50,21 GiB); expertos en trellis TQK6/TQK7, TQ2_T y TQP5-7 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | GGUF (con esquema APR propietario); variantes -noPLE mas pequenas |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 126B parámetros totales. La model card no detalla el número de expertos por capa, los parámetros activos por token ni la composición del dataset de entrenamiento, por lo que esos datos quedan como no disponibles. Lo que sí se documenta es que existe una variante Gyro-Coder con 256 expertos de código por capa, lo que da una idea del diseño interno del MoE.

La innovación técnica de esta publicación no está en el entrenamiento sino en la compresión. Los expertos enrutados se almacenan en una base rotada mediante el códec Agention Precision Rotor (APR), y los nombres TQ1_0/TQ2_0/TQ3_0 son solo clases de tamaño para el Hub, no tipos GGUF estándar. Cada fichero tiene una versión -noPLE más pequeña que omite la tabla n-gram, que permanece en disco durante la inferencia. Además, existe un draft MTP para decodificación especulativa, soportado por el fork agentionai/llama.cpp. La model card menciona también variantes abliteradas y un ajuste específico para agentes de código (Signal 2), pero no aporta detalles sobre RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multiturno, con soporte de contexto largo de hasta 128k tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Razonamiento y generación de código, con una variante específica (Gyro-Coder) orientada a tareas de programación.
- Ejecución de tareas de agente de código de varios pasos: la model card reporta 141 de 152 tareas superadas en su gate interno con Gyro-S v3.
- Decodificación especulativa mediante un draft MTP, que acelera la generación en los forks compatibles.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card.

## Casos de uso

- Agente de código en local: con Gyro-S (27,64 GiB) en una RTX 5090, el modelo puede ejecutar bucles de edición y verificación sobre repositorios reales; la variante Signal 2 reduce un 27% los tokens de salida en su gate de agentes, lo que acorta cada ejecución.
- Asistente de programación en estación de trabajo de 48 GB: Gyro-M (34,98 GiB) ofrece más calidad que Gyro-S con un consumo que cabe en una sola tarjeta o en 2×24 GB, adecuado para autocompletado y revisión de código en IDE.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, sirve para extraer y resumir información de capturas, diagramas o PDFs rasterizados junto con su texto asociado.
- Despliegue en memoria unificada (Strix Halo, 64 GB+): Gyro-L (50,21 GiB) permite ejecutar el modelo completo en un equipo compacto sin GPU dedicada de gama alta, útil para prototipado e investigación.
- Análisis de conversaciones largas: la ventana de 128k tokens permite resumir hilos de soporte o documentación extensa sin truncar, aunque conviene validar el rendimiento real a esa longitud.
- Investigación sobre cuantización extrema: el esquema APR y los tipos trellis son un caso de estudio para quienes trabajan en compresión de MoE y quieren medir la degradación (KLD 0,249 en Gyro-M frente a 0,311 de ISTA IQ3_XXS según el autor).
- Fine-tuning o ajuste ligero sobre la variante abliterada: disponible como modelo separado para experimentos que requieran eliminar rechazos, con las cautelas éticas correspondientes.

## Benchmarks y rendimiento

| Metrica | Gyro-S v3 | Gyro-S v2 | Gyro-S v1 | ISTA IQ2_XS |
|---|---|---|---|---|
| Tareas de agente de código superadas (de 152) | 141 | 134 | 135 | 133 |
| Tokens de salida | 10% menos que v2 | referencia | no disponible | no disponible |

| Metrica | Gyro-M v2 | ISTA IQ3_XXS |
|---|---|---|
| Memoria GPU | 20% menos | referencia |
| KLD (deriva) | 0,249 | 0,311 |

| Metrica de velocidad | Valor |
|---|---|
| Throughput en RTX 5090 con Strata (JSON) | 221 tok/s |
| Throughput prosa | 140 tok/s |
| Throughput código | 209 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de velocidad se midieron sobre Gyro-S v1; v3 mantiene el mismo tamaño y tipos de tensor.

## Requisitos de hardware

- VRAM para Gyro-S: 27,64 GiB de pesos; encaja en tarjetas de 32 GB (RTX 5090, R9700).
- VRAM para Gyro-M: 34,98 GiB; requiere 48 GB (una tarjeta o 2×24 GB) o 64 GB de memoria unificada.
- VRAM para Gyro-L: 50,21 GiB; pensado para 64 GB de memoria unificada (Strix Halo).
- Variante Gyro-Coder: 19,92 GiB, para tarjetas de 24 GB en tareas de código.
- Tarjetas de 16-24 GB: Gyro-S solo con la caché de expertos de Strata.
- La tabla n-gram permanece en disco, no consume VRAM.
- Despliegue: Strata 0.2.0 o superior (NVIDIA y AMD RX 7000/9000/R9700), halo-box/strix-llama.cpp (CPU, Vulkan, HIP) y agentionai/llama.cpp (CPU, Vulkan, CUDA, con soporte del draft MTP).
- llama.cpp upstream no puede cargar estos ficheros todavía.
- Throughput medido: 221 tok/s en RTX 5090 con salida JSON, 209 tok/s en código y 140 tok/s en prosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria minima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gyro-S | 126B (MoE) | 128k | 27,64 GiB (32 GB GPU) | qwen-community-1.0 | GGUF en HF, forks de llama.cpp |
| ISTA IQ2_XS (mismo base) | 126B (MoE) | no disponible | no disponible | qwen-community-1.0 | GGUF estándar |
| ISTA IQ3_XXS (mismo base) | 126B (MoE) | no disponible | más que Gyro-M | qwen-community-1.0 | GGUF estándar |
| Qwen3.8-Flash-Next-Gyro-Coder | 126B (MoE, 256 expertos de código por capa) | no disponible | 19,92 GiB (24 GB GPU) | qwen-community-1.0 | GGUF en HF |

La comparación directa con otros modelos de 126B MoE fuera de la familia Qwen no está disponible en la información proporcionada. Frente a las cuantizaciones ISTA del mismo modelo base, Gyro-M usa un 20% menos de memoria y deriva un 20% menos según el autor, mientras que Gyro-S supera a ISTA IQ2_XS en tareas de agente (141 frente a 133).

## Limitaciones y advertencias

- Dependencia de forks: los ficheros no cargan en llama.cpp upstream; hay que usar Strata, halo-box/strix-llama.cpp o agentionai/llama.cpp, lo que limita la portabilidad y complica el soporte.
- Formato propietario: el esquema APR y los tipos trellis no son GGUF estándar, así que las herramientas habituales de inspección y conversión pueden no funcionar.
- Licencia qwen-community-1.0: no es permisiva; conviene revisar las condiciones antes de uso comercial.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin evaluación propia.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización extrema a 1-3 bits puede amplificarlo, y la model card solo reporta KLD, no evaluaciones de veracidad.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Contexto de 128k: la model card no aporta mediciones de rendimiento a longitudes cercanas al máximo; es probable que la calidad decaiga.
- Variantes abliteradas: eliminan rechazos de seguridad, lo que exige controles adicionales en producción.
- La decodificación especulativa con MTP solo funciona en el fork de agentionai; en otros entornos se pierde esa aceleración.
- Descarga grande: el repo completo ocupa 1012,6 GB, aunque cada fichero individual sea mucho menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Web de AgentionAI: https://www.agention.ai/
- Guía del modelo: https://agention.ai/models/qwen3.8-flash-next/
- Agente de código Marshall: https://marshall.agention.ai
- Variante Signal 2: https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF
- Variante abliterada: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF
- Variante Gyro-Coder: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-Coder-GGUF
- Strata: https://github.com/Niko1221/Strata
- strix-llama.cpp: https://github.com/halo-box/strix-llama.cpp
- Fork agentionai de llama.cpp: https://gitlab.com/agentionai-group/llama.cpp
- Fieldwork Ledger: https://www.fieldworkledger.com

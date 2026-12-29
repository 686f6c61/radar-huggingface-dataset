# bshang17/smt-n3-safept-hybrid1x-post

## Resumen

`bshang17/smt-n3-safept-hybrid1x-post` es un modelo de lenguaje de 1,7B parámetros derivado de `locuslab/safelm-1.7b` (revisión `b8b3c4c4`, SafePT) y sometido a un post-entrenamiento híbrido de una época sobre datos de chat y datos de seguridad en formato de completado. Lo publica el usuario `bshang17` en Hugging Face el 29 de diciembre de 2026, dentro de una familia de experimentos de seguridad (identificado como experimento N3).

El modelo combina 891.332 ejemplos de chat (UltraChat-200k, WildGuardMix y WildJailbreak, con plantilla de chat) con ventanas crudas de 2.048 tokens de RefuseWeb, MoralEd y SafeWeb sin plantilla de chat y con pérdida en todos los tokens. El objetivo es entrenar simultáneamente capacidades conversacionales y de instrucciones y un comportamiento robusto de rechazo ante peticiones dañinas, aplicando supervisión sobre el texto completo de las respuestas de seguridad.

El repositorio ocupa 3,6 GB y contiene pesos en `safetensors` junto con un directorio `final-hf/` en bf16 con el tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct. No se publican benchmarks, licencia, idiomas ni pipeline en la información disponible, y no registra descargas ni likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base heredada de SmolLM2-1.7B-Instruct; arquitectura detallada no disponible) |
| Parametros totales | 1,7 mil millones (indicado en el identificador y la base; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento (ventanas de completado); contexto nativo del tokenizador/modelo base no disponible |
| Tipos de cuantizacion | no especificados por el autor; los pesos bf16 admiten cuantización posterior a 8 bits, 6 bits, 4 bits y GGUF mediante herramientas estándar (no validado en la información) |
| Idiomas soportados | no disponible (el tokenizador base de SmolLM2 es multilingüe, pero el autor no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `final-hf/` en bf16) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint de 1,7B parámetros (`locuslab/safelm-1.7b`, revisión `b8b3c4c4`, SafePT) con arquitectura Transformer densa y el tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct. El post-entrenamiento se realiza durante una época sobre dos bloques combinados: por un lado, 891.332 ejemplos de chat con plantilla de SmolLM2 (UltraChat-200k, WildGuardMix y WildJailbreak); por otro, texto de seguridad en formato de completado del dataset `wcs2024/smt-post-hybrid-completion` (ventanas crudas de 2.048 tokens de RefuseWeb, MoralEd y SafeWeb, sin plantilla de chat y con pérdida en todos los tokens). Este segundo bloque refuerza las respuestas de rechazo en formato de texto libre.

La configuración de entrenamiento es fp32 con autocast a bf16, optimizador AdamW (betas 0,9 y 0,999), tasa de aprendizaje 2e-5 con 3 % de warmup y decaimiento coseno hasta cero, sin weight decay, clipping de gradiente 1.0, batch global de 56, semilla 42 y 16.522 pasos. El repositorio incluye el registro de entrenamiento en `logs/train_log.jsonl` y el directorio `final-hf/` con los pesos convertidos a bf16 y los ficheros de tokenizador y plantilla de chat de SmolLM2. No se indica el uso de RLHF, DPO ni técnicas de preferencia en la información disponible.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones en conversaciones multi-turno mediante la plantilla de chat de SmolLM2-1.7B-Instruct.
- Comportamiento de seguridad y rechazo ante peticiones dañinas, reforzado por el bloque de datos de RefuseWeb, MoralEd, SafeWeb, WildGuardMix y WildJailbreak.
- Formato de completado libre (sin plantilla de chat) para tareas de texto plano, gracias al entrenamiento híbrido con ventanas de 2.048 tokens y pérdida en todos los tokens.
- Razonamiento básico, código y matemáticas en la medida en que se heredan de la base de 1,7B; el autor no publica evaluaciones al respecto.
- Capacidades multilingües: no disponibles; el autor no las especifica y el entrenamiento se apoya en tokenizador de SmolLM2 sin datos lingüísticos declarados.
- Soporte de tool calling y function calling: no disponible en la información; no se menciona entrenamiento en llamadas a herramientas.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Moderación de salida en chatbots: el modelo se puede usar como capa de seguridad o filtro generativo en un pipeline existente, aprovechando el entrenamiento con ventanas de completado de RefuseWeb y SafeWeb para redactar rechazos coherentes ante peticiones dañinas en lugar de respuestas binarias.
- Clasificación y generación de negativas en servicios de atención al cliente: ante consultas escaladas por un sistema de moderación externo, el modelo puede producir mensajes de rechazo educados y consistentes, alineados con la distribución de MoralEd y RefuseWeb, en un bucle conversacional multi-turno.
- Evaluación de robustez frente a jailbreaks: al haberse entrenado sobre WildJailbreak y WildGuardMix, sirve como modelo de referencia en experimentos de seguridad para medir tasas de cumplimiento de instrucciones maliciosas frente a checkpoints menos alineados.
- Generación de texto libre en modo completado: el entrenamiento sin plantilla de chat sobre ventanas de 2.048 tokens permite usarlo en tareas de continuación de texto que exigen respuestas de seguridad sin estructura de turnos, como la elaboración de resúmenes de riesgos o guiones de respuesta a incidentes.
- Prototipado rápido de asistentes locales en equipos con GPUs de consumo: al ser un modelo de 1,7B en bf16 (unos 3,6 GB de pesos), se puede servir en una RTX 4090 o incluso en portátiles con 8-16 GB de VRAM cuantizado, para validar flujos de seguridad antes de moverlos a modelos mayores.
- Investigación sobre post-entrenamiento híbrido más seguro: el modelo y el log de entrenamiento son reproducibles con semilla 42 y configuración documentada, lo que permite comparar estrategias de mezcla de datos (chat + completado de seguridad) en un entorno controlado de 1,7B.
- Generación de respuestas en escenarios regulados: en aplicaciones donde se requiere un tono de negativa formal ante solicitudes fuera de política (por ejemplo, asistencia legal o médica generalizada), el modelo hereda de SafePT y de los datos de moral-ed una tendencia a la negativa estructurada que reduce la necesidad de postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, alrededor de 3,6 GB de pesos más sobrecarga de clave-valor (contexto entrenado de 2.048 tokens, aproximadamente 0,5-1 GB adicional con batch pequeño); en 4 bits, aproximadamente 1-1,5 GB de pesos, aunque la cuantización no está validada por el autor.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 en batch 1 (RTX 3070, RTX 4060, RTX 4070, RTX 4090). Para entrenamiento o fine-tuning, al menos 24 GB (RTX 3090, RTX 4090) o 40 GB (A100) con esta configuración de bf16 y batch efectivo moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, además de Apple Silicon con memoria unificada de 16 GB o más.
- Opciones de despliegue: el checkpoint `final-hf/` en safetensors es directamente compatible con `transformers`, vLLM y TGI; para cuantización a GGUF se puede partir de los safetensors con llama.cpp o usar Ollama tras empaquetar el modelo. No se incluye `llama.cpp` ni formato GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| `bshang17/smt-n3-safept-hybrid1x-post` | 1,7B | 2.048 tokens en entrenamiento; nativo no disponible | no disponible | no disponible | Hugging Face (repo 3,6 GB, 0 descargas) |
| `locuslab/safelm-1.7b` (base, revisión `b8b3c4c4`) | 1,7B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo base de este experimento) |
| SmolLM2-1.7B-Instruct (proveedor del tokenizador) | 1,7B | 8.192 tokens según ficha de SmolLM2 | Apache 2.0 según ficha de SmolLM2 | no verificable en esta ficha | Hugging Face Hub, vLLM y Ollama |
| Otros modelos de seguridad de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican evaluaciones cuantitativas de seguridad (por ejemplo, tasas de cumplimiento en WildJailbreak o XSTest), por lo que el comportamiento real de rechazo es desconocido más allá de la descripción del dataset de entrenamiento.
- El entrenamiento se ha realizado con una sola época sobre una mezcla relativamente pequeña (891.332 ejemplos de chat + completados); el riesgo de sobreajuste a las plantillas de seguridad de los datasets es plausible y no se mitiga con datos declarados.
- La licencia no está especificada, lo que impide usar el modelo comercialmente sin consultar previamente al autor y al titular de la base `locuslab/safelm-1.7b`.
- Los datos de entrenamiento (UltraChat, WildGuardMix, WildJailbreak, RefuseWeb, MoralEd, SafeWeb) pueden introducir sesgos de seguridad hacia negativas excesivas (falsos positivos) en consultas legítimas, además de sesgos propios de los corpus originales.
- El contexto entrenado se limita a ventanas de 2.048 tokens, aunque el modelo base de SmolLM2 soporte una ventana mayor; el rendimiento real más allá de 2.048 tokens no está evaluado.
- Los idiomas de entrenamiento no se declaran; las capacidades multilingües del tokenizador SmolLM2 no implican un alineamiento de seguridad equivalente en idiomas distintos del inglés.
- Riesgo de alucinación propio de un modelo de 1,7B denso; no se ha medido su calibración.
- No hay soporte documentado de tool calling, function calling ni de modos de razonamiento extendido (etiquetas think), por lo que no se recomienda su uso en agentes que dependan de esa funcionalidad sin verificación previa.
- El registro de entrenamiento y las configuraciones son reproducibles, pero el procedimiento de evaluación no está publicado, lo que dificulta reproducir su alineamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bshang17/smt-n3-safept-hybrid1x-post
- Modelo base SafePT: https://huggingface.co/locuslab/safelm-1.7b (revisión `b8b3c4c4`)
- Dataset de completado usado: https://huggingface.co/datasets/wcs2024/smt-post-hybrid-completion
- Referencia externa del tokenizador y plantilla de chat: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Datasets de seguridad citados: UltraChat-200k (https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k), WildGuardMix (https://huggingface.co/datasets/allenai/wildguardmix), WildJailbreak (https://huggingface.co/datasets/allenai/wildjailbreak)
- Ficheros incluidos en el repositorio: `final-hf/` (pesos bf16, tokenizador y plantilla de chat) y `logs/train_log.jsonl` (registro de entrenamiento)

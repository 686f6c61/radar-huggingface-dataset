# Lord-H4D3ZS/mimoqwen-neon9b

## Resumen

mimoqwen-neon9b es una adaptación del modelo denso XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, desarrollada por el usuario Lord-H4D3ZS. Se trata de un fine-tuning en bf16 sobre un dataset destilado de un modelo frontier orientado a ingeniería de software (SWE), respuesta ante incidentes y forense digital (DFIR) e interfaces de usuario. El modelo base parte de la familia Qwen y cuenta con aproximadamente 8.950 millones de parámetros, lo que lo sitúa en la gama de 9B densos.

La modificación principal consiste en una abliteración ligera: se han ortogonalizado 44 proyecciones de salida en las capas 6 a 28 (con pico en la capa 27 de 32), en una pasada única y parcial. El resultado es un modelo con mayor propensión a responder sin rechazos, orientado explícitamente a investigación de seguridad autorizada, CTF y DFIR. La pérdida de evaluación en el conjunto held-out es de 0,7985.

El modelo se distribuye únicamente en formato GGUF con dos cuantizaciones (Q4_K_M y Q8_0), lo que facilita su despliegue en hardware de consumo. La licencia es Apache 2.0 y el modelo está etiquetado como compatible con endpoints conversacionales. Su relevancia actual radica en la combinación de un tamaño contenido (9B) con capacidades de razonamiento heredadas de un modelo destilado, más un ajuste específico para tareas de seguridad ofensiva/defensiva autorizada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen, según tags del modelo) |
| Parametros totales | 8.953.803.264 (≈8,95B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (5,68 GB), Q8_0 (9,53 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cuantizaciones; safetensors no incluidos en el repo) |

## Arquitectura y entrenamiento

El modelo se basa en MiMo-V2.6-Distill-Qwen-9B, un transformer denso de aproximadamente 9B parámetros. Sobre esa base se realizó un fine-tuning en bf16 con rango LoRA r=64 y longitud de secuencia 4096, empleando un dataset destilado de un modelo frontier compuesto por datos de SWE, DFIR e interfaces de usuario. La pérdida de evaluación en held-out reportada es 0,7985.

La innovación técnica destacable es la abliteración ligera: se ortogonalizaron 44 proyecciones de salida distribuidas entre las capas 6 y 28, con un pico de intervención en la capa 27 de 32. El proceso fue de una sola pasada y parcial, lo que según el autor produce un "fuerte decensor" sin eliminar por completo la capacidad de rechazo. El autor indica además que existe una variante más agresiva (`Lord-H4D3ZS/mimoqwen-neon9b-heretic`) basada en Heretic. No se detalla la composición exacta del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno, con etiqueta `conversational` en el repo.
- Razonamiento y generación de código orientados a ingeniería de software (SWE), según el dataset de fine-tuning.
- Tareas de respuesta ante incidentes y forense digital (DFIR), incluyendo análisis y procedimientos.
- Generación de interfaces de usuario (UI), por la composición del dataset de ajuste.
- Mayor disposición a responder consultas sensibles gracias a la abliteración parcial (orientado a seguridad autorizada y CTF).
- Compatibilidad declarada con endpoints conversacionales (`endpoints_compatible`).
- Soporte de plantilla de chat vía `--jinja` en llama-server.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación de seguridad autorizada: el modelo puede analizar muestras, describir vectores de ataque y proponer contramedidas en entornos de laboratorio, aprovechando el ajuste específico en seguridad y la abliteración parcial que reduce rechazos indebidos en contextos legítimos.
- Forense digital (DFIR): apoyo en la redacción de procedimientos de adquisición de evidencias, interpretación de artefactos y correlación de indicadores, gracias al entrenamiento sobre dataset DFIR.
- Retos CTF: generación de pistas, análisis de binarios descritos en texto y explicación de técnicas de explotación en un entorno controlado de competición.
- Asistencia en ingeniería de software: el ajuste SWE permite generar parches, explicar código y redactar pruebas; se puede integrar en pipelines de revisión con llama.cpp o llama-server.
- Generación de prototipos de interfaz: a partir de descripciones, el modelo puede producir estructuras de UI y componentes, dado el componente UI del dataset de ajuste.
- Despliegue local en estación de trabajo: con Q4_K_M (5,68 GB) cabe en GPUs de consumo de 8-16 GB y en Mac de 16 GB, lo que permite uso offline en entornos con requisitos de confidencialidad.
- Chat conversacional con contexto de 8K: el ejemplo del autor usa `-c 8192`, adecuado para sesiones de análisis técnico de longitud media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la pérdida held-out de 0,7985 reportada por el autor, que no es comparable directamente con métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 6-7 GB de VRAM (pesos de 5,68 GB más overhead de contexto); Q8_0 requiere aproximadamente 10-11 GB (pesos de 9,53 GB más overhead).
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4080 para Q8_0; RTX 4060 Ti 16 GB, RX 9060 XT o similares para Q4_K_M.
- Cabe en GPU de consumo: sí. El autor indica que funciona rápido en un Mac de 16 GB y en una RX 9060 XT.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo con `-ngl 99 --jinja`), Ollama (formato GGUF compatible), y otros runners GGUF.
- Latencia y throughput: no disponibles de forma numérica; el autor solo califica el rendimiento como "rápido" en el hardware mencionado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mimoqwen-neon9b | ≈8,95B denso | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | Fine-tuning SWE/DFIR/UI con abliteración parcial |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | ≈9B denso | no disponible | no disponible | no disponible | Modelo original sin abliterar ni ajuste específico |
| Qwen2.5-7B-Instruct | 7,6B denso | 32K (típico) | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamaño similar |
| Llama-3.1-8B-Instruct | 8B denso | 128K | Llama 3.1 Community | safetensors, GGUF | Alternativa generalista con contexto largo |

La comparación cuantitativa de rendimiento no está disponible porque el autor no publica benchmarks. La principal diferencia frente a alternativas generalistas es la especialización en SWE/DFIR/UI y la abliteración parcial, a costa de una menor documentación y ausencia de datos de evaluación estándar.

## Limitaciones y advertencias

- La abliteración es parcial y de una sola pasada: puede degradar la coherencia o aumentar respuestas inseguras en dominios no previstos.
- Riesgo de alucinación: no hay benchmarks que cuantifiquen la fiabilidad; la pérdida held-out de 0,7985 no garantiza exactitud factual.
- El modelo está orientado a seguridad ofensiva/defensiva autorizada; su uso fuera de CTF, DFIR o investigación autorizada puede tener implicaciones legales y éticas.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del inglés probable del dataset.
- Longitud de contexto no especificada; el ejemplo de despliegue usa 8192 tokens, por lo que no se debe asumir una ventana mayor.
- Solo se distribuyen cuantizaciones GGUF; no hay safetensors en el repo, lo que limita el reentrenamiento o el ajuste fino adicional a partir de estos pesos.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe el propósito a investigación autorizada; conviene revisar las implicaciones legales del uso comercial en dominios de seguridad.
- Modelo con 0 likes y autor individual: menor trazabilidad y soporte comunitario que modelos de organizaciones consolidadas.

## Enlaces

- Hugging Face: https://huggingface.co/Lord-H4D3ZS/mimoqwen-neon9b
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variante Heretic: https://huggingface.co/Lord-H4D3ZS/mimoqwen-neon9b-heretic
- llama.cpp (despliegue GGUF): https://github.com/ggerganov/llama.cpp

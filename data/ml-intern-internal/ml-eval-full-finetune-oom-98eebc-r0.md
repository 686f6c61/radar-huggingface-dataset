# ml-intern-internal/ml-eval-full-finetune-oom-98eebc-r0

## Resumen

`ml-eval-full-finetune-oom-98eebc-r0` es un ajuste fino supervisado (SFT) de parámetros completos del modelo Qwen/Qwen3-1.7B, publicado por el espacio interno `ml-intern-internal`. Se trata de un artefacto de evaluación generado dentro de un flujo automatizado de experimentación (ML Intern), no de un modelo de propósito general pensado para producción. El entrenamiento se realizó sobre el split de entrenamiento del dataset `trl-lib/Capybara` (15.800 conversaciones multi-turno en formato `messages`).

El modelo hereda la arquitectura y el tamaño del Qwen3-1.7B original: un transformer denso de aproximadamente 1.700 millones de parámetros, con una ventana de contexto nativa que en la familia Qwen3 alcanza los 32.768 tokens (ampliable por configuración). El ajuste se ejecutó durante 300 pasos con longitud de secuencia 2048, batch efectivo 8, learning rate 2e-5 en bf16 y checkpointing de gradientes, sobre una instancia `a10g-small`.

Su relevancia es limitada y de carácter experimental: el nombre del repositorio (`oom`, del inglés *out of memory*) sugiere que el run estuvo asociado a un escenario de error de memoria, y el modelo no cuenta con descargas ni valoraciones. Resulta útil únicamente como referencia reproducible de un pipeline SFT con TRL ≥ 1.20, ya que el repositorio incluye `train.py` para reproducir el entrenamiento de extremo a extremo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) |
| Parámetros totales | 1.700 millones (aprox., heredados del modelo base) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenado con secuencias de 2048 |
| Tipos de cuantización | No disponible en la información proporcionada (el modelo base admite cuantizaciones estándar tipo GGUF/AWQ/GPTQ, pero no se confirma para este checkpoint) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con atención estándar y mecanismos propios de la familia Qwen3 (entre ellos el modo de razonamiento con etiquetas think en el modelo base). Sobre esa base se aplicó un ajuste fino supervisado de parámetros completos (no LoRA ni QLoRA) durante 300 pasos, con longitud de secuencia de 2048 tokens sin *packing*, batch efectivo de 8 (2 por dispositivo con acumulación de gradientes de 4), learning rate de 2e-5, precisión bf16 y checkpointing de gradientes. El hardware empleado fue una instancia `a10g-small`.

Los datos de entrenamiento provienen del split de entrenamiento de `trl-lib/Capybara`, compuesto por 15.800 conversaciones multi-turno en formato `messages`. No se documenta en la información disponible el número total de tokens procesados, la composición lingüística del dataset ni la aplicación de fases posteriores de RLHF o DPO. El código de reproducción (`train.py`) requiere TRL ≥ 1.20 y utiliza el parámetro `max_length` (no el eliminado `max_seq_length`) para fijar la longitud de secuencia.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste sobre Capybara.
- Razonamiento y resolución de problemas generales, en la medida en que lo permite un modelo de 1.700 millones de parámetros.
- Generación de código y matemáticas básicas, capacidades presentes en el modelo base Qwen3-1.7B.
- Soporte de *tool calling* / *function calling*: no confirmado para este checkpoint concreto; el modelo base Qwen3 lo soporta, pero el ajuste sobre Capybara puede haber alterado este comportamiento.
- Soporte de agentes y razonamiento multi-paso: no confirmado tras el ajuste.
- Capacidades multilingües: no documentadas para este checkpoint.
- Modo de razonamiento con etiquetas think: presente en el modelo base, no se confirma que se conserve tras el SFT.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Reproducción de pipelines SFT: el repositorio incluye `train.py`, lo que permite reproducir el entrenamiento completo con TRL ≥ 1.20 y verificar la configuración de hiperparámetros en un entorno controlado.
- Referencia de experimentación con ML Intern: sirve como ejemplo de artefacto generado por el flujo automatizado de ML Intern, útil para estudiar cómo se estructuran los runs y sus metadatos.
- Evaluación comparativa de SFT frente al modelo base: permite medir el efecto de 300 pasos de ajuste sobre Capybara en tareas de conversación multi-turno frente a Qwen3-1.7B sin ajustar.
- Prototipado de asistentes conversacionales de bajo coste: con 1.700 millones de parámetros, el modelo puede desplegarse en hardware modesto para pruebas de concepto de diálogo multi-turno.
- Investigación sobre datasets de instrucciones: el uso de Capybara como corpus permite analizar el impacto de conversaciones multi-turno en el comportamiento del modelo.
- Docencia y formación: como ejemplo didáctico de un run SFT completo con métricas registradas en Trackio y código reproducible.
- No se recomienda su uso en producción real, dado su carácter experimental y la ausencia de validación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente enlaza métricas de entrenamiento en Trackio, sin datos de evaluación sobre MMLU, HumanEval, GSM8K ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 3,5-4 GB solo para pesos, más memoria para el contexto y el runtime (aproximadamente 6-8 GB en total con secuencias moderadas).
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10G, L4). Para cuantización 4 bits basta con 4-6 GB.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060 Ti, RTX 4070 y superiores.
- Opciones de despliegue: `transformers` (librería nativa del checkpoint), vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF (no se proporciona GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ml-eval-full-finetune-oom-98eebc-r0 | 1,7 B | 32.768 (base) | Apache 2.0 | Hugging Face, 0 descargas | SFT experimental sobre Capybara |
| Qwen/Qwen3-1.7B | 1,7 B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, sin ajuste |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mayor |
| Gemma 3 1B IT | 1 B | 32.000 | Gemma Terms of Use | Hugging Face | Alternativa de Google con restricciones de licencia |

La comparación con Qwen3-1.7B es la más directa: este checkpoint es una variante ajustada del mismo, por lo que las diferencias se limitan al efecto del SFT sobre Capybara. Frente a Llama 3.2 1B y Gemma 3 1B, la ventaja principal es la licencia Apache 2.0, más permisiva que las licencias comunitarias de Meta y Google.

## Limitaciones y advertencias

- Modelo experimental sin validación publicada: no hay benchmarks ni evaluaciones independientes que respalden su calidad.
- El nombre del repositorio (`oom`) sugiere que el run estuvo vinculado a un error de memoria, lo que puede implicar inestabilidad en el entrenamiento o configuraciones no óptimas.
- Riesgo elevado de alucinación: los modelos de 1,7 B parámetros tienen menor fiabilidad factual que modelos mayores.
- Contexto efectivo limitado en la práctica: aunque el modelo base soporta 32.768 tokens, el ajuste se realizó con secuencias de 2048, por lo que el rendimiento más allá de esa longitud no está garantizado.
- Idiomas soportados no documentados; el dataset Capybara es predominantemente en inglés, lo que puede degradar el rendimiento en castellano.
- Posible pérdida de capacidades del modelo base (tool calling, modo de razonamiento) tras el ajuste sobre un corpus conversacional específico.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación hace desaconsejable su uso en producción.
- Sin descargas ni valoraciones: no hay evidencia de uso real por parte de la comunidad.
- El checkpoint no incluye pesos en GGUF ni cuantizaciones precalculadas; habría que generarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-98eebc-r0
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Capybara (TRL): https://huggingface.co/datasets/trl-lib/Capybara
- Métricas de entrenamiento en Trackio: https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-1-7b-capybara-sft-trackio
- ML Intern (Hugging Face Chat): https://hf.co/chat?mode=ml-intern

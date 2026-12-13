# HungryDino/qwen_2.5_7b-cat_numbers-collapse_p10_twf-run2-gen10

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y entrenado con las librerías Unsloth y TRL de Hugging Face. El nombre del repositorio sugiere un experimento de colapso de categorías numéricas ("cat_numbers-collapse") con una configuración concreta (p10, twf, run2, gen10), lo que apunta a una ejecución de investigación más que a un modelo de propósito general listo para producción.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct, con aproximadamente 7.600 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). La model card es mínima: no documenta el dataset de ajuste, el número de tokens de entrenamiento, hiperparámetros ni resultados de evaluación, por lo que la mayor parte de las especificaciones se infieren del modelo base.

Es relevante ahora únicamente como artefacto de investigación reproducible: el repositorio pesa 0,6 GB (compatible con pesos en precisión reducida o adaptadores fusionados) y no registra descargas ni interacciones, lo que indica que no ha sido validado por la comunidad. Para uso en producción se recomienda partir del modelo base original salvo que se conozca el objetivo exacto del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | ~7.600 millones (heredados de Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B-Instruct (no verificado en este fine-tuning) |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | en (segun la model card); el modelo base soporta 29 idiomas, entre ellos espanol |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 0,6 GB |
| Modelo base | unsloth/Qwen2.5-7B-Instruct |
| Herramientas de entrenamiento | Unsloth, TRL |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención de consultas agrupadas (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba Qwen con aproximadamente 18 billones de tokens y posteriormente alineado mediante instrucciones y preferencias humanas. Sobre esta base, HungryDino aplicó un ajuste fino supervisado con Unsloth y TRL, presumiblemente con LoRA o QLoRA, dado el tamaño reducido del repositorio (0,6 GB frente a los ~15 GB de pesos completos en bf16).

No se dispone de información sobre el dataset de ajuste, el número de pasos, la tasa de aprendizaje, la composición lingüística ni si se aplicaron técnicas de alineación adicionales (DPO, RLHF). El identificador del experimento sugiere un estudio sobre el colapso de categorías numéricas, posiblemente relacionado con la degradación de la diversidad de salida en generaciones repetidas, pero la model card no aporta detalles metodológicos ni resultados. No hay innovaciones técnicas documentadas más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento de un solo paso y multi-paso, con soporte nativo para matemáticas y lógica.
- Generación de código en lenguajes habituales (Python, JavaScript, C++, etc.), aunque no verificado tras el ajuste.
- Soporte de tool calling y function calling estructurado, característico de Qwen2.5-Instruct.
- Capacidad de actuar como agente con razonamiento encadenado y uso de herramientas.
- Comprensión de contexto largo (hasta 32.768 tokens en el modelo base).
- Capacidades multilingües del modelo base (29 idiomas), aunque la model card solo declara inglés.
- No se documenta modo de razonamiento extendido, visión ni audio en este ajuste.

## Casos de uso

- Reproducción de experimentos de investigación: el modelo sirve para replicar el estudio de colapso de categorías numéricas y comparar la degradación de salida frente al modelo base.
- Evaluación de técnicas de ajuste con Unsloth: útil para medir el impacto de LoRA/QLoRA en tareas específicas de clasificación numérica.
- Pruebas de regresión de alineación: permite comprobar si un ajuste fino reducido degrada capacidades del modelo base como el tool calling o el razonamiento matemático.
- Generación de texto controlada en inglés: para pipelines donde se requiera un modelo de 7B con licencia Apache 2.0 y despliegue en una sola GPU.
- Base para nuevos ajustes: al estar en formato safetensors y transformers, puede servir como punto de partida para fine-tunings posteriores con TRL.
- Docencia y demostraciones: ejemplo práctico de cómo se publica un fine-tuning con Unsloth en Hugging Face, útil en talleres sobre ajuste eficiente.
- Comparación de metodologías de entrenamiento: permite contrastar el rendimiento de un ajuste con Unsloth frente a entrenamientos completos en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~15-16 GB (7.600 millones de parámetros a 2 bytes por parámetro, más overhead de activaciones y caché KV).
- VRAM estimada en cuantización de 8 bits: ~8-9 GB.
- VRAM estimada en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): ~4,5-5,5 GB.
- GPU recomendadas para bf16: NVIDIA A100 40 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (esta última con margen ajustado para contexto largo).
- GPU de consumo compatibles: RTX 3090, RTX 4090, RTX 4080, RTX 4070 Ti Super (con cuantización 4 u 8 bits); en GPUs de 8 GB solo cabría en Q4 con contexto reducido.
- Opciones de despliegue: transformers, vLLM, Text Generation Inference (TGI), llama.cpp y Ollama (prevía conversión a GGUF), además de endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles para este ajuste concreto; en el modelo base se estiman decenas de tokens por segundo en RTX 4090 con cuantización 4 bits, pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-cat_numbers-collapse (este) | ~7,6 B | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas | Ajuste experimental sin evaluación publicada |
| Qwen/Qwen2.5-7B-Instruct | ~7,6 B | 32.768 (hasta 131.072) | Apache 2.0 | Hugging Face, ampliamente validado | Modelo base, benchmarks publicados (MMLU, HumanEval, GSM8K) |
| Meta Llama 3.1 8B Instruct | ~8 B | 128.000 | Llama 3.1 Community License | Hugging Face, ampliamente validado | Requiere aceptar licencia; restricciones de uso comercial por encima de 700 M de usuarios |
| Mistral 7B Instruct v0.3 | ~7,2 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa densa con buen rendimiento en código e inglés |

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, los hiperparámetros ni el propósito del ajuste, lo que impide evaluar su calidad y sesgos.
- El ajuste puede degradar capacidades del modelo base (razonamiento, tool calling, multilingüismo) por sobreajuste a la tarea numérica del experimento.
- Riesgo elevado de alucinación y de colapso de salida, dado el propio nombre del experimento ("collapse").
- Idiomas declarados: solo inglés; el soporte multilingüe del modelo base no está garantizado tras el ajuste.
- Sin descargas ni validación comunitaria: no hay evidencia externa de funcionamiento correcto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere evaluación propia.
- El tamaño del repositorio (0,6 GB) sugiere pesos en precisión reducida o adaptadores, no un modelo completo en bf16; conviene verificar la integridad de los pesos antes de desplegar.
- No hay información sobre sesgos demográficos, toxicidad ni filtros de seguridad aplicados durante el ajuste.
- No se recomienda su uso como sustituto directo de Qwen2.5-7B-Instruct sin una evaluación comparativa previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-cat_numbers-collapse_p10_twf-run2-gen10
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
- Documentación de transformers: https://huggingface.co/docs/transformers

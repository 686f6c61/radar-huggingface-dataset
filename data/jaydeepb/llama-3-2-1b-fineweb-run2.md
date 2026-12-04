# jaydeepb/llama-3.2-1b-fineweb-run2

## Resumen

llama-3.2-1b-fineweb-run2 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B realizado por Jaydeep Borkar en el marco de una investigación académica sobre memorización de datos en modelos de lenguaje. El modelo se entrena durante una época sobre una muestra de un millón de secuencias de 128 tokens del corpus FineWeb, y su propósito principal no es el despliegue comercial sino servir como objeto de estudio para un clasificador que predice qué secuencias memorizará un modelo antes de ajustarlo.

El modelo se enmarca en el artículo "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith), aceptado en EACL 2027. Esta es la "Run 2" del estudio: se entrena sobre una muestra distinta de la Run 1 para comprobar si el clasificador entrenado con la primera ejecución predice correctamente la memorización en la segunda. Se trata, por tanto, de un artefacto de investigación reproducible, no de un modelo orientado a producción.

Con 1.235.814.400 parámetros y una arquitectura transformer decoder-only heredada de Llama 3.2, el modelo mantiene las capacidades básicas de generación de texto de su base, pero su ajuste fino sobre secuencias cortas (128 tokens) y su naturaleza experimental limitan su utilidad práctica fuera del ámbito del estudio de memorización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B, con atención causal estándar y sin mecanismos de mezcla de expertos. El ajuste fino se realiza durante una única época sobre una muestra de un millón de secuencias de 128 tokens extraídas del dataset FineWeb (HuggingFaceFW/fineweb), con una tasa de aprendizaje de 5e-5 y un schedule de decaimiento coseno. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales; el objetivo es exclusivamente el ajuste sobre datos de preentrenamiento para inducir memorización medible.

La innovación técnica no reside en el modelo en sí, sino en el marco experimental: el modelo Run 2 se emplea para validar un clasificador entrenado sobre el modelo Run 1, que predice qué secuencias del corpus serán memorizadas tras el ajuste fino. Esto convierte al modelo en una pieza de un pipeline de investigación sobre privacidad y memorización en LLM, más que en un modelo con mejoras de arquitectura o de eficiencia.

## Capacidades

- Generación de texto autoregresiva básica, heredada de Llama 3.2 1B.
- Memorización de secuencias del corpus FineWeb, que es precisamente el fenómeno que el modelo está diseñado para exhibir y permitir medir.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el entrenamiento se realiza sobre FineWeb, mayoritariamente en inglés.
- No se documenta modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Investigación sobre memorización en LLM: el modelo sirve como sujeto de prueba para medir qué secuencias del corpus de entrenamiento se reproducen literalmente, permitiendo validar métricas de memorización.
- Validación de clasificadores predictivos: se usa para comprobar si un clasificador entrenado sobre otra ejecución (Run 1) generaliza y predice correctamente la memorización en una muestra distinta de datos.
- Estudios de privacidad y fuga de datos: permite analizar el riesgo de exposición de contenido de FineWeb cuando un modelo pequeño se ajusta durante una época sobre datos web.
- Reproducibilidad académica: facilita la replicación de los resultados del artículo de EACL 2027 con los mismos hiperparámetros (1 época, 128 tokens, LR 5e-5, schedule coseno).
- Análisis de dinámica de ajuste fino: al ser un modelo de 1.2B parámetros, permite experimentos de ajuste fino rápidos y de bajo coste en una sola GPU consumer.
- Docencia y formación: sirve como ejemplo didáctico de cómo el ajuste fino sobre datos web induce memorización y de cómo diseñar experimentos controlados con modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 3 y 4 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 1,3 GB para pesos; en 4 bits, en torno a 0,7 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16; para entrenamiento o ajuste fino se recomienda al menos 16 GB (RTX 4080, RTX 4090, A100).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en fp16, y en tarjetas con 4 GB en cuantización de 4 bits.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (TGI), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| llama-3.2-1b-fineweb-run2 | 1.235.814.400 | no disponible (entrenado a 128 tokens) | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-1B | 1.235.814.400 | 128.000 tokens (según model card oficial) | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.235.814.400 | 128.000 tokens (según model card oficial) | Llama 3.2 Community License | Hugging Face |

La comparación se limita a la familia Llama 3.2 1B porque no se dispone de datos de benchmarks del modelo ajustado que permitan compararlo con alternativas de otros desarrolladores. El modelo Run 2 se diferencia de su base por el ajuste fino sobre FineWeb y por su finalidad experimental, no por mejoras de rendimiento documentadas.

## Limitaciones y advertencias

- El modelo está diseñado para memorizar secuencias de FineWeb; esto implica un riesgo elevado de reproducción literal de contenido del corpus, con posibles implicaciones de privacidad y derechos de autor.
- No se documentan evaluaciones de sesgo, toxicidad ni alineación; al ser un ajuste sobre datos web sin RLHF, puede reproducir sesgos presentes en FineWeb.
- La longitud de contexto de entrenamiento es de solo 128 tokens, lo que limita su uso en tareas que requieran contexto largo, aunque la arquitectura base soporte ventanas mayores.
- El modelo no está orientado a producción ni a uso comercial general; su valor es académico y experimental.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy de Llama 3.2; es necesario revisar ambos documentos antes de cualquier despliegue.
- No se dispone de información sobre idiomas soportados ni sobre calidad multilingüe.
- No se han publicado benchmarks que permitan estimar su calidad en tareas estándar (MMLU, HumanEval, GSM8K, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-fineweb-run2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Paper: https://arxiv.org/abs/2611.38437
- Licencia Llama 3.2: https://huggingface.co/jaydeepb/llama-3.2-1b-fineweb-run2/blob/main/LICENSE.txt
- Política de uso aceptable: https://huggingface.co/jaydeepb/llama-3.2-1b-fineweb-run2/blob/main/USE_POLICY.md

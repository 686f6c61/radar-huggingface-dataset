# jaydeepb/qwen2.5-1.5b-fineweb-run1

## Resumen

qwen2.5-1.5b-fineweb-run1 es un ajuste fino del modelo base Qwen/Qwen2.5-1.5B realizado por Jaydeep Borkar sobre una muestra de un millón de secuencias de 128 tokens del corpus FineWeb, durante una sola época. No se trata de un modelo orientado a producción ni a uso conversacional general, sino de un artefacto de investigación creado para el estudio "Predicting Memorization Before Fine-Tuning Language Models", presentado en EACL 2027.

El propósito del modelo es servir como sujeto experimental: al haber sido entrenado sobre un subconjunto acotado y conocido de datos, permite identificar qué secuencias exactas ha memorizado. Esas secuencias memorizadas se utilizan para entrenar un clasificador que predice, a partir del modelo base y antes de cualquier ajuste fino, qué textos serán memorizados tras el entrenamiento. El modelo hermano "Run 2", ajustado sobre una muestra distinta de otro millón de secuencias, sirve para evaluar dicho clasificador.

Arquitectónicamente hereda la estructura transformer decoder-only de Qwen2.5-1.5B, con 1.543.714.304 parámetros y una ventana de contexto nativa de 32.768 tokens en el modelo base, aunque el ajuste fino se realizó con longitud de secuencia de 128. Su relevancia es fundamentalmente metodológica: aporta evidencia empírica sobre la predecibilidad de la memorización en modelos de lenguaje y ofrece un punto de partida reproducible para estudiar privacidad y regurgitación de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; ajuste fino realizado con secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estándar de transformers (por ejemplo, carga en 8 y 4 bits mediante bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings de tokens y posicionales rotatorios (RoPE). No incorpora mezcla de expertos ni mecanismos híbridos de estado recurrente: es un modelo denso convencional de 1.500 millones de parámetros.

El ajuste fino se realizó durante una única época sobre una muestra de un millón de secuencias de 128 tokens extraídas de FineWeb, con tasa de aprendizaje 5e-5 y programación coseno. No se documenta en la información disponible el uso de RLHF, DPO ni de datos de instrucciones; el objetivo del entrenamiento es la modelización de lenguaje sobre texto web, no la alineación conversacional. La innovación del trabajo no reside en el modelo en sí, sino en el protocolo experimental: la comparación entre las secuencias memorizadas por este Run 1 y las memorizadas por un Run 2 independiente permite entrenar y validar un clasificador de memorización previo al ajuste fino.

## Capacidades

- Generación de texto autoregresiva sobre texto web en inglés, dominio del corpus FineWeb utilizado en el entrenamiento.
- Reproducción (memorización) de secuencias concretas del conjunto de ajuste, que es precisamente la propiedad que el modelo está diseñado para exhibir y estudiar.
- Continuación de texto y modelización de lenguaje a nivel de token; no se documenta un modo de instrucciones ni de conversación alineado.
- Soporte de tool calling o function calling: no disponible ni documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible ni documentado.
- Capacidades multilingües: no documentadas; el corpus de ajuste es mayoritariamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre memorización en modelos de lenguaje: el modelo sirve como sujeto experimental para medir qué secuencias de FineWeb se regurgitan tras un ajuste fino controlado, permitiendo cuantificar tasas de memorización por longitud de secuencia y frecuencia en el corpus.
- Entrenamiento de clasificadores de memorización: las secuencias memorizadas por este Run 1 se emplean como etiquetas positivas para entrenar el clasificador descrito en el paper, que predice memorización a partir del modelo base.
- Auditoría de privacidad y regurgitación: al conocer exactamente el subconjunto de datos de entrenamiento, se pueden lanzar ataques de extracción y medir la fuga de información con ground truth verificable.
- Reproducción de experimentos académicos: el modelo permite replicar los resultados de EACL 2027 sobre predecibilidad de memorización sin necesidad de reentrenar desde cero.
- Estudio de dinámicas de ajuste fino con pocos datos: con un millón de secuencias de 128 tokens y una época, sirve para analizar cómo un presupuesto de entrenamiento pequeño modifica el comportamiento del modelo base.
- Docencia y formación en seguridad de modelos: como ejemplo didáctico de modelo ajustado deliberadamente sobre datos acotados para ilustrar riesgos de memorización y técnicas de mitigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en precisión completa (fp16/bf16), en torno a 1,6 GB en cuantización de 8 bits y cerca de 0,9 GB en 4 bits, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este tamaño.
- Cabe holgadamente en GPU de consumo: sí, en tarjetas integradas de gama media y en muchas iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (carga directa desde safetensors), text-generation-inference (el repo incluye la etiqueta endpoints_compatible), llama.cpp y Ollama previa conversión a GGUF, y vLLM para servir en lote.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| qwen2.5-1.5b-fineweb-run1 | 1.543.714.304 | 32.768 (base); ajuste a 128 | Investigación de memorización | Apache 2.0 |
| Qwen/Qwen2.5-1.5B | 1.543.714.304 | 32.768 | Modelo base generalista | Apache 2.0 |
| Run 2 del mismo paper (muestra distinta de FineWeb) | 1.543.714.304 | 32.768 (base); ajuste a 128 | Validación del clasificador | Apache 2.0 |
| Modelos de 1-2B ajustados con instrucciones (por ejemplo, variantes instruct de la familia Qwen2.5) | ~1.500 millones | 32.768 | Asistente conversacional | Apache 2.0 |

La comparación relevante no es de rendimiento en benchmarks, sino de propósito: frente al modelo base y a las variantes instruct, este ajuste no busca mejorar capacidades generales, sino inducir y estudiar memorización controlada sobre un corpus conocido.

## Limitaciones y advertencias

- No es un modelo conversacional ni alineado: carece de ajuste por instrucciones y no debe emplearse como asistente en producción.
- Alta propensión a la memorización y regurgitación de texto de FineWeb, que es su propósito experimental; esto supone un riesgo directo de fuga de datos si se usa fuera de contexto de investigación.
- Sesgos heredados del modelo base Qwen2.5-1.5B y del corpus FineWeb, con posible sobrerrepresentación de contenido web en inglés y de determinadas perspectivas.
- Riesgo de alucinación propio de un modelo de 1.500 millones sin alineación; no se han documentado evaluaciones de veracidad.
- Idiomas soportados no documentados; el ajuste fino se realizó sobre texto mayoritariamente inglés, lo que puede degradar el rendimiento en castellano respecto al modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo no está pensado para ello y su comportamiento en producción no está evaluado.
- El contexto efectivo tras el ajuste fino es de 128 tokens; aunque la arquitectura base soporta 32.768, no se garantiza el rendimiento en ventanas largas tras el entrenamiento.
- No se han publicado métricas de benchmarks ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-fineweb-run1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Paper: https://arxiv.org/abs/2611.38437

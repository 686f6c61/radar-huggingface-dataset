# jaydeepb/pythia-1.4b-pg19-run2

## Resumen

pythia-1.4b-pg19-run2 es un ajuste fino del modelo base EleutherAI/pythia-1.4b, desarrollado por Jaydeep Borkar como parte de la investigación recogida en el artículo "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No se trata de un modelo de propósito general, sino de un artefacto experimental diseñado específicamente para estudiar la memorización de datos durante el ajuste fino: el modelo se entrena durante una época sobre una muestra de un millón de secuencias de 128 tokens del corpus PG-19.

Su relevancia es metodológica más que de producto. Este "Run 2" se ajusta sobre una muestra distinta de la usada en el "Run 1", y sirve para validar si un clasificador entrenado con el Run 1 predice correctamente qué secuencias memoriza este segundo modelo. Con 1.414.647.808 parámetros y arquitectura GPT-NeoX, hereda las capacidades del Pythia-1.4B original, pero su comportamiento está condicionado por el ajuste fino sobre textos de libros de dominio público.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con transformers y text-generation-inference. Su utilidad práctica para desarrolladores es limitada fuera del ámbito de investigación sobre privacidad y memorización en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only, denso) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (heredada de Pythia-1.4B; el ajuste fino usó secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de EleutherAI/pythia-1.4b, un transformer decoder-only de tipo GPT-NeoX con 1.400 millones de parámetros, atención causal estándar y contexto nativo de 2048 tokens. Sobre esa base se aplicó un ajuste fino supervisado de una época sobre una muestra de un millón de secuencias de 128 tokens extraídas del dataset PG-19 (emozilla/pg19), una colección de libros de dominio público anteriores a 1919. La configuración de entrenamiento indicada en la model card es: longitud de secuencia 128, learning rate 5e-5 y scheduler coseno.

No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales. El propósito del entrenamiento es inducir memorización controlada para el estudio experimental: el artículo asociado investiga si es posible predecir, antes de ejecutar el ajuste fino, qué secuencias concretas serán memorizadas por el modelo. El "Run 2" emplea una muestra distinta de la del "Run 1" precisamente para poner a prueba la transferibilidad del clasificador predictivo.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del Pythia-1.4B base y sesgada hacia el estilo de los libros de PG-19.
- Continuación y reproducción de fragmentos textuales; el ajuste fino está orientado a inducir memorización de secuencias concretas del corpus.
- Capacidad de razonamiento y código: limitada y no evaluada en la información disponible; no es el objetivo del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el corpus de ajuste (PG-19) es en inglés.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Investigación sobre memorización: analizar qué secuencias del corpus PG-19 quedan memorizadas tras una época de ajuste fino, comparando las predicciones del clasificador con el comportamiento real de este Run 2.
- Auditoría de privacidad en modelos de lenguaje: servir como caso controlado para estudiar la relación entre datos de entrenamiento, tamaño del modelo y extracción de texto literal.
- Validación de clasificadores predictivos: emplear el modelo como conjunto de prueba independiente del usado para entrenar el clasificador de memorización del artículo.
- Reproducibilidad académica: replicar los experimentos de Borkar et al. con una muestra distinta de la del Run 1, verificando la estabilidad de los resultados.
- Estudio de extracción de datos (data extraction): medir la tasa de recuperación exacta de fragmentos del corpus mediante prompts parciales.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica el fenómeno de la memorización en modelos pequeños con ejemplos reproducibles y de bajo coste computacional.
- Baseline en experimentos de ajuste fino: usar el modelo como referencia de un ajuste fino de una época sobre un corpus concreto frente a otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,8 GB solo para pesos, más overhead de activaciones y caché KV (del orden de 3,5-4 GB en total para contexto moderado).
- VRAM estimada en cuantización de 8 bits: en torno a 1,5 GB; en 4 bits, alrededor de 0,8-1 GB (estimaciones a partir del número de parámetros; no confirmadas en la model card).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe holgadamente en GPU consumer, incluidas tarjetas de gama media y algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara endpoints_compatible), llama.cpp y Ollama mediante conversión a GGUF, y vLLM para servir en producción.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pythia-1.4b-pg19-run2 | 1.414 M | 2048 (ajuste a 128) | Estudio de memorizacion | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-1.4b | 1.414 M | 2048 | Modelo base de investigacion | Apache 2.0 | Hugging Face |
| EleutherAI/pythia-1.4b-deduped | 1.414 M | 2048 | Base con deduplicacion de corpus | Apache 2.0 | Hugging Face |
| jaydeepb/pythia-1.4b-pg19-run1 | 1.414 M | 2048 | Mismo estudio, muestra distinta | Apache 2.0 | Hugging Face (referenciado) |

La comparación con modelos de propósito general de tamaño similar (por ejemplo, variantes de 1-2 mil millones de parámetros orientadas a instrucciones) no resulta pertinente: este modelo no está alineado para tareas de asistente y su rendimiento en benchmarks estándar no se ha publicado.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado para seguir instrucciones ni para uso como asistente; su comportamiento esperado es la continuación de texto estilo PG-19.
- Riesgo elevado de reproducción literal de datos de entrenamiento (memorización), que es precisamente el fenómeno que se estudia; esto puede implicar filtración de contenido del corpus.
- Sesgos conocidos: los derivados del corpus PG-19 (libros anteriores a 1919), con posible presencia de estereotipos históricos, de género, culturales y de época; no se documenta ninguna mitigación.
- Riesgo de alucinación: presente como en cualquier modelo autoregresivo de este tamaño; no evaluado.
- Limitaciones de idioma: el ajuste fino se realizó sobre texto en inglés; el rendimiento en castellano no está documentado y previsiblemente será deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no ofrece garantías de calidad ni de seguridad para producción; su uso comercial no está recomendado por su naturaleza experimental.
- Caveat de producción: la ventana de contexto efectiva tras el ajuste fino con secuencias de 128 tokens puede degradar el comportamiento más allá de esa longitud; conviene validarlo antes de cualquier despliegue.
- El identificador arXiv y la fecha de publicación del artículo (2026-2027) deben verificarse en la fuente original antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-pg19-run2
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset PG-19: https://huggingface.co/datasets/emozilla/pg19
- Paper: https://arxiv.org/abs/2611.38437

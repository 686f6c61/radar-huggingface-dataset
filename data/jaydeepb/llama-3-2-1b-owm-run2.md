# jaydeepb/llama-3.2-1b-owm-run2

## Resumen

`llama-3.2-1b-owm-run2` es un ajuste fino del modelo `meta-llama/Llama-3.2-1B` desarrollado por Jaydeep Borkar (junto con Niloofar Mireshghallah y David A. Smith) como artefacto de investigación para el artículo *Predicting Memorization Before Fine-Tuning Language Models* (EACL 2027). El modelo no está pensado como un asistente de propósito general, sino como una pieza experimental para estudiar la memorización de datos de entrenamiento en modelos de lenguaje.

El ajuste se realizó durante una única época sobre una muestra de 1 millón de secuencias de 128 tokens extraídas del dataset OpenWebMath, un corpus de texto matemático de la web. Este es el "Run 2" del estudio: el modelo se entrena sobre una muestra distinta de la usada en el "Run 1", y sirve para validar si un clasificador entrenado con el Run 1 predice correctamente qué secuencias memoriza este segundo modelo.

Su relevancia es fundamentalmente metodológica: proporciona un punto de control reproducible para investigar la relación entre datos de entrenamiento, ajuste fino y memorización. No es un modelo recomendado para despliegues de producción, sino para experimentos de privacidad, auditoría de datos y análisis de memorización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Llama 3.2 1B: 131.072 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/transformers) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only `meta-llama/Llama-3.2-1B`, que emplea atención con RoPE, normalización RMSNorm y activación SwiGLU, con un total de 1.235.814.400 parámetros. El ajuste fino se realizó durante 1 época sobre una muestra de 1 millón de secuencias de 128 tokens del dataset OpenWebMath, con tasa de aprendizaje 5e-5 y schedule coseno. No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado.

La innovación del trabajo no reside en la arquitectura, sino en el protocolo experimental: el modelo forma parte de un estudio que entrena un clasificador capaz de predecir, antes del ajuste fino, qué secuencias serán memorizadas. El "Run 2" utiliza una muestra de datos distinta a la del "Run 1" para comprobar la transferibilidad del clasificador. No se especifica el número total de tokens de entrenamiento más allá de la descripción de la muestra (1M secuencias × 128 tokens ≈ 128M tokens por época).

## Capacidades

- Generación de texto autoregresiva estándar, heredada del modelo base Llama 3.2 1B.
- Ajuste específico sobre texto matemático de la web (OpenWebMath), por lo que su distribución de salida está sesgada hacia contenido matemático.
- Memorización de secuencias del corpus de entrenamiento, que es precisamente el fenómeno que el modelo está diseñado para estudiar.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre memorización: el modelo permite medir empíricamente qué secuencias del corpus OpenWebMath se memorizan y comparar con las predicciones del clasificador del artículo.
- Auditoría de privacidad en ajuste fino: sirve como banco de pruebas para evaluar técnicas de detección de extracción de datos de entrenamiento (membership inference, extraction attacks).
- Validación de clasificadores de memorización: al ser el "Run 2" con una muestra distinta, permite comprobar la generalización del clasificador entrenado con el "Run 1".
- Reproducibilidad de experimentos académicos: al estar publicado con hiperparámetros y dataset definidos, facilita replicar los resultados del paper.
- Estudio de sesgos inducidos por dominio: al ajustarse solo con texto matemático, permite analizar cómo un corpus estrecho altera la distribución de salidas del modelo base.
- Línea base en experimentos de ajuste fino de bajo coste: con 1.2B parámetros y una sola época, es un punto de comparación ligero para estudios de dinámica de entrenamiento.
- Docencia e investigación en seguridad de LLM: útil para demostrar en entornos académicos cómo se produce la memorización en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de memorización cuantitativas; solo describe el protocolo de entrenamiento y la motivación del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 2,5 GB de pesos, más overhead de activaciones; en la práctica, 4-6 GB de VRAM.
- Cuantización a 8 bits: ~1,3 GB de pesos; a 4 bits: ~0,7 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para fp16; para cuantización 4/8 bits basta con GPUs de gama media o incluso CPU.
- Cabe en GPU consumer: sí, en todas las GPU con ≥6 GB de VRAM; también en Apple Silicon y en CPU mediante cuantización.
- Opciones de despliegue: transformers (librería nativa), vLLM, llama.cpp, Ollama, TGI (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (1.2B) se espera un throughput alto en GPUs modernas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jaydeepb/llama-3.2-1b-owm-run2 | 1,24B | no disponible (base: 131k) | llama3.2 | Hugging Face | Ajuste experimental para estudio de memorización |
| meta-llama/Llama-3.2-1B | 1,24B | 131.072 | llama3.2 | Hugging Face, ampliamente disponible | Modelo base, propósito general |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131.072 | llama3.2 | Hugging Face | Variante alineada para instrucciones |
| Modelos de ~1B de otros laboratorios (p. ej. Qwen2.5-1.5B, Gemma-2-2B) | 1,5-2B | variable | variable | Hugging Face | Alternativas de tamaño similar; no comparables directamente por dominio de ajuste |

Los modelos comparables de la misma categoría (1-2B parámetros) no están pensados para el mismo fin; la comparación relevante es con el modelo base y con el "Run 1" del mismo estudio, cuyos datos no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está alineado para uso como asistente; puede generar contenido sesgado, incorrecto o inapropiado.
- Sesgo de dominio: el ajuste sobre OpenWebMath sesga la distribución de salidas hacia texto matemático y puede degradar el rendimiento en otras tareas respecto al modelo base.
- Riesgo de alucinación: alto, como en cualquier modelo de 1.2B sin alineación; no se han publicado evaluaciones de fidelidad.
- Memorización deliberada: el modelo está entrenado para memorizar secuencias; no debe usarse con datos sensibles ni en aplicaciones donde la extracción de datos de entrenamiento sea un riesgo.
- Idiomas: no documentados; se desconoce el soporte multilingüe más allá de lo que herede del modelo base.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta; el uso comercial está permitido con condiciones, pero debe revisarse la licencia completa.
- Contexto: la model card no confirma la longitud de contexto efectiva tras el ajuste; el entrenamiento usó secuencias de 128 tokens, lo que puede limitar el rendimiento en contextos largos pese a la ventana del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-owm-run2
- Paper: https://arxiv.org/abs/2611.38437
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Licencia Llama 3.2: https://huggingface.co/jaydeepb/llama-3.2-1b-owm-run2/blob/main/LICENSE.txt
- Acceptable Use Policy: https://huggingface.co/jaydeepb/llama-3.2-1b-owm-run2/blob/main/USE_POLICY.md

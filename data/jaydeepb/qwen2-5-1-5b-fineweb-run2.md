# jaydeepb/qwen2.5-1.5b-fineweb-run2

## Resumen

qwen2.5-1.5b-fineweb-run2 es un ajuste fino del modelo Qwen2.5-1.5B de Alibaba, publicado por el investigador jaydeepb como artefacto experimental para el estudio "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith, EACL 2027). No es un modelo orientado a producción, sino un objeto de investigación: se ha entrenado durante una época sobre una muestra de 1 millón de secuencias de 128 tokens extraída de FineWeb, con el objetivo de medir qué secuencias memoriza el modelo tras el ajuste.

El interés del modelo reside en su papel metodológico. El paper propone un clasificador que predice, antes de entrenar, qué secuencias serán memorizadas; este "Run 2" se entrena sobre una muestra distinta a la del "Run 1" para validar que el clasificador entrenado en el primer experimento generaliza. Por tanto, su relevancia es académica: sirve para estudiar privacidad, riesgo de regurgitación de datos y dinámicas de memorización en el ajuste fino de modelos pequeños.

Arquitectura y tamaño son los heredados de Qwen2.5-1.5B: un transformer decoder-only de aproximadamente 1.540 millones de parámetros, con licencia Apache 2.0. El contexto de entrenamiento fue de solo 128 tokens, lo que condiciona fuertemente su comportamiento práctico. El repositorio ocupa 3,1 GB y acumula 805 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso con atención causal estándar, y se ajusta con un procedimiento sencillo: una época sobre una muestra de 1 millón de secuencias de longitud 128 extraída de FineWeb, con learning rate 5e-5 y scheduler coseno. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación posterior; el ajuste es puramente de modelado de lenguaje sobre texto web.

La innovación no está en la arquitectura sino en el protocolo experimental. El modelo forma parte de un par (Run 1 y Run 2) entrenado sobre muestras disjuntas del mismo corpus, lo que permite entrenar un clasificador de memorización en el primer run y evaluar su capacidad predictiva en el segundo. El contexto de entrenamiento de 128 tokens es deliberadamente corto para hacer tratable el análisis de memorización a nivel de secuencia.

## Capacidades

- Generación de texto autoregresiva sobre la base de Qwen2.5-1.5B.
- Continuación de secuencias cortas (hasta 128 tokens de entrenamiento), que es el régimen para el que fue diseñado.
- Capacidad multilingüe heredada del modelo base, aunque no documentada ni evaluada en esta ficha.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso específico.
- No se documenta modo thinking, visión ni audio.
- No se documenta comportamiento de agente.
- Su función principal es servir como objeto de estudio de memorización, no como asistente conversacional.

## Casos de uso

- Investigación sobre memorización en ajuste fino: el modelo permite reproducir el experimento del paper y medir qué secuencias de FineWeb se regurgitan tras una época de entrenamiento.
- Validación de clasificadores de memorización: sirve como conjunto de prueba para clasificadores entrenados en el Run 1, comprobando su capacidad de generalización a una muestra distinta.
- Estudio de privacidad y extracción de datos: al ser un modelo pequeño entrenado sobre texto web, es útil para medir la facilidad con que un atacante puede extraer contenido del corpus de entrenamiento.
- Análisis de dinámicas de ajuste fino: permite comparar curvas de pérdida y tasas de memorización frente al modelo base Qwen2.5-1.5B sin ajustar.
- Docencia y experimentación académica: su tamaño (1,5B) y licencia Apache 2.0 permiten ejecutarlo en entornos de laboratorio con recursos limitados para demostrar conceptos de memorización.
- Reproducibilidad de resultados: al estar publicados los hiperparámetros (época, longitud de secuencia, learning rate, scheduler), facilita replicar el experimento en otros corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de memorización cuantificadas; solo describe el protocolo de entrenamiento y remite al paper para los resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 4-5 GB.
- En cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; A100/H100 no son necesarias.
- Cabe holgadamente en GPU consumer, incluso en portátiles con 8 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye la tag correspondiente), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen2.5-1.5b-fineweb-run2 | 1,54B | Entrenado a 128 tokens | Apache 2.0 | Ajuste experimental para estudio de memorización |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens (modelo base) | Apache 2.0 | Modelo base original, orientado a uso general |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (modelo base) | Apache 2.0 | Variante alineada para instrucciones y conversación |
| Modelos pequeños tipo SmolLM2-1.7B | ~1,7B | 8.192 tokens | Apache 2.0 | Alternativa de tamaño similar para uso general |

La comparación relevante es con el propio Qwen2.5-1.5B: este ajuste sacrifica la ventana de contexto original y la alineación conversacional en favor de un régimen experimental de secuencias de 128 tokens. No compite con modelos de propósito general.

## Limitaciones y advertencias

- No es un modelo para producción: fue entrenado para un experimento académico de memorización, no para asistencia conversacional ni generación de código.
- Contexto de entrenamiento de solo 128 tokens; su comportamiento fuera de ese régimen no está validado y probablemente degrade.
- Riesgo elevado de regurgitación de datos de FineWeb, precisamente el fenómeno que el paper estudia; no debe usarse para servir contenido a usuarios finales sin filtros.
- Sesgos heredados de Qwen2.5-1.5B y del corpus FineWeb, no evaluados ni mitigados en este ajuste.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe.
- Sin alineación (RLHF/DPO) documentada, por lo que puede producir contenido inapropiado.
- Licencia Apache 2.0 permite uso comercial, pero el propósito experimental y el riesgo de memorización desaconsejan ese uso.
- Solo 1 like y 805 descargas: comunidad mínima, sin soporte ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-fineweb-run2
- Paper: https://arxiv.org/abs/2611.38437
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb

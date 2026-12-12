# Jadro-ML/Nejtron-25M-Base-GGUF

## Resumen

Nejtron-25M-Base es un modelo de lenguaje de 24,6 millones de parámetros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una colección de cuentos infantiles sencillos en inglés. Se trata de un modelo base, es decir, no está ajustado para seguir instrucciones ni para mantener conversaciones: su función es continuar un texto a partir de un inicio dado. La versión aquí descrita es la conversión a formato GGUF del modelo original, pensada para su uso con llama.cpp y las aplicaciones construidas sobre él (LM Studio, Ollama y similares).

El modelo es relevante por su tamaño extremadamente reducido: 24,6 millones de parámetros que caben en menos de 50 MB en precisión F16 y en torno a 15 MB en cuantizaciones de 4 bits. Esto permite ejecutarlo en hardware muy modesto, incluso en CPU, y sirve como caso de estudio de entrenamiento de modelos pequeños desde cero y de los límites de las cuantizaciones agresivas (el repositorio incluye desde 16 bits hasta 1 bit).

La ficha se centra en la versión GGUF, que replica las capacidades del modelo base original: generación de texto narrativo simple en inglés, sin soporte de tool calling, agentes ni razonamiento multi-paso. La licencia es Apache-2.0, aunque los datos de entrenamiento (TinyStories) están bajo CDLA-Sharing-1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (modelo de lenguaje causal; detalles de capas y dimensiones no disponibles) |
| Parámetros totales | 24.648.192 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo causal entrenado desde cero por Jadro ML sobre TinyStories, un dataset de cuentos infantiles simples en inglés creado por Ronen Eldan y Yuanzhi Li (paper arXiv:2305.07759). No se dispone de información detallada sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni el número exacto de tokens de entrenamiento en la información proporcionada. Tampoco consta que se haya aplicado RLHF, DPO ni ajuste por instrucciones: se trata de un modelo puramente base.

La conversión a GGUF se realizó con las herramientas `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. Las cuantizaciones (excepto F16 y Q8_0, que no la usan) se generaron con una importance matrix calculada sobre texto de entrenamiento de TinyStories, lo que mejora la calidad de las cuantizaciones bajas. La tabla de tokens se mantiene a mayor precisión en todas las variantes, de modo que los bits por peso reales son superiores a los que sugiere el nombre del tipo de cuantización. Los ficheros detienen la generación al final de un cuento (`<|endoftext|>`) y no anteponen un token `<s>` al prompt, tal como se entrenó el modelo.

## Capacidades

- Generación de texto narrativo simple en inglés: continuación de cuentos infantiles a partir de un inicio dado.
- Modelo base sin ajuste por instrucciones: no mantiene conversaciones ni responde a preguntas directas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.
- Las cuantizaciones hasta IQ1_S siguen produciendo historias legibles en pruebas rápidas; solo Q1_0 se rompe (repite una palabra una y otra vez).

## Casos de uso

- Generación de cuentos sintéticos para investigación: el modelo puede producir historias cortas en inglés que sirven como datos de entrenamiento o evaluación para modelos más pequeños, aprovechando que fue entrenado precisamente sobre TinyStories.
- Pruebas de cuantización en llama.cpp: el repositorio incluye todas las cuantizaciones disponibles, desde 16 bits hasta 1 bit, lo que lo convierte en un banco de pruebas ideal para estudiar el deterioro de calidad según el número de bits.
- Docencia y divulgación sobre modelos de lenguaje: su tamaño (24,6 M de parámetros, menos de 50 MB en F16) permite explicar el funcionamiento de un transformer causal y ejecutarlo en cualquier portátil.
- Prototipado de pipelines de generación de texto en local: sirve para validar integraciones con llama.cpp, LM Studio u Ollama antes de pasar a modelos mayores.
- Experimentos de continuación de texto en entornos con recursos mínimos: puede ejecutarse en CPU y en dispositivos embebidos, útil para demos de generación de texto sin GPU.
- Evaluación comparativa de técnicas de conversión y cuantización: al ser un modelo pequeño con importance matrix, permite medir el impacto de cada tipo de cuantización en la perplejidad y en la calidad del texto generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización; en torno a 50 MB en F16 y 6,5-26 MB en las cuantizaciones de 8 a 1 bit (más el overhead del runtime).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo está pensado principalmente para CPU.
- Cabe en cualquier GPU de consumo, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: llama.cpp (recomendado, con `llama-completion` y la opción `-no-cnv`), LM Studio, Ollama y otras aplicaciones basadas en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Nejtron-25M-Base | 24,6 M | No disponible | Inglés | Apache-2.0 | GGUF, safetensors |
| TinyStories-1M (Eldan y Li) | 1 M | No disponible | Inglés | No disponible | safetensors |
| TinyStories-33M (Eldan y Li) | 33 M | No disponible | Inglés | No disponible | safetensors |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Nejtron-25M-Base con estas alternativas.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; usarlo en modo chat no tiene sentido.
- Solo genera texto en inglés y está entrenado sobre cuentos infantiles, por lo que su vocabulario y estilo son muy limitados.
- Riesgo alto de alucinación y de incoherencia fuera del dominio de TinyStories.
- La cuantización Q1_0 está rota (repite una palabra una y otra vez); no debe usarse en producción.
- La longitud de contexto no está documentada; no se debe asumir una ventana amplia.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento (TinyStories) están bajo CDLA-Sharing-1.0, lo que conviene revisar para usos comerciales.
- No apto para tareas de razonamiento, código, matemáticas, tool calling ni agentes.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad más allá de las pruebas cualitativas del autor.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-25M-Base-GGUF
- Modelo base original: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp

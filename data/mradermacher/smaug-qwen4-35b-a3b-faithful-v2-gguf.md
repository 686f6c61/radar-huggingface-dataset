# mradermacher/Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo Smaug-Qwen4-35B-A3B-Faithful-v2, publicado originalmente por abacusai. Las cuantizaciones han sido generadas por mradermacher mediante su pipeline habitual de conversión a GGUF, que produce múltiples niveles de precisión para facilitar el despliegue en entornos con recursos limitados.

El modelo base, según su nombre, parece ser una variante ajustada del modelo Qwen con arquitectura MoE de 35B parámetros totales y 3B parámetros activos (indicado por el sufijo A3B), si bien no se dispone de información detallada sobre su arquitectura, entrenamiento o capacidades en la información proporcionada.

Este repositorio es relevante para desarrolladores que necesiten ejecutar el modelo en hardware con VRAM limitada mediante llama.cpp, Ollama u otros motores compatibles con GGUF, ya que ofrece versiones cuantizadas desde Q2_K hasta Q8_0 y x-f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere variante de Qwen con MoE) |
| Parametros totales | No disponible (el nombre sugiere 35B) |
| Parametros activos | No disponible (el nombre sugiere 3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2) |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura del modelo base, los datos de entrenamiento, el proceso de ajuste (RLHF, DPO, SFT) ni innovaciones técnicas destacables. El nombre del modelo sugiere una arquitectura MoE con 35B parámetros totales y 3B activos, pero no se dispone de confirmación en la información disponible.

El repositorio es únicamente una colección de cuantizaciones estáticas generadas con convert_type hf y quantize_version 2, derivadas del modelo original abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2.

## Capacidades

- No se dispone de información detallada sobre las capacidades del modelo en la información proporcionada.
- Por el nombre del modelo y su base Qwen, es razonable esperar generación de texto, razonamiento y código, pero esto no está confirmado en los datos disponibles.
- Soporte de tool calling, agentes, capacidades multilingües o modos especiales: no disponible.

## Casos de uso

- Despliegue en hardware con VRAM limitada: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar el modelo en GPUs de consumo o incluso en CPU, reduciendo el requisito de memoria respecto a los pesos en fp16.
- Inferencia local con llama.cpp: los archivos GGUF son directamente compatibles con llama.cpp, lo que permite ejecutar el modelo en portátiles y estaciones de trabajo sin GPU dedicada.
- Integración en Ollama: las cuantizaciones GGUF pueden importarse en Ollama para prototipado rápido de aplicaciones de chat local.
- Servidor de inferencia ligero con llama-cpp-python: útil para entornos donde no se dispone de vLLM o TGI pero se necesita servir el modelo vía API.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece múltiples niveles (Q2_K a Q8_0) para medir el impacto de la cuantización en calidad y velocidad.
- Experimentación en investigación: permite probar el modelo en entornos académicos con recursos computacionales limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo (1.5 GB) no permite inferir el tamaño de los pesos ni la VRAM necesaria, ya que el repositorio puede contener solo un subconjunto de las cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y cualquier motor compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma.
- La licencia no está indicada en el repositorio; es necesario consultar el repositorio del modelo original (abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2) antes de cualquier uso comercial.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar significativamente la calidad de las respuestas.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- El tamaño del repo (1.5 GB) es inferior a lo esperable para un modelo de 35B parámetros en múltiples cuantizaciones, lo que sugiere que puede faltar contenido o que las cuantizaciones disponibles son parciales.
- No se han verificado los parámetros del modelo; el nombre es la única fuente de información sobre el tamaño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2

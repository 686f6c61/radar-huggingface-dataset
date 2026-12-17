# mradermacher/Qwen4-35B-A3B-Swift-Uncensored-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas del modelo Qwen4-35B-A3B-Swift-Uncensored, generadas por mradermacher a partir del repositorio base JCFrags/Qwen4-35B-A3B-Swift-Uncensored. El nombre sugiere un modelo derivado de la familia Qwen con arquitectura Mixture-of-Experts (MoE) de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque esta información no está verificada en la documentación disponible.

La relevancia de este repositorio es práctica: ofrece versiones cuantizadas en formato GGUF listas para ejecutarse con llama.cpp, Ollama o servidores compatibles, lo que permite desplegar un modelo MoE de gran tamaño en hardware de consumo. La model card es mínima y se limita a listar las cuantizaciones generadas y el repositorio de origen.

Conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, tamaño aproximado de 0,9 GB y no incluye información sobre licencia, idiomas, pipeline ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "A3B"; no confirmada en la documentacion) |
| Parametros totales | ~35B (segun el nombre del modelo; no verificado) |
| Parametros activos | ~3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura, los datos de entrenamiento, el proceso de ajuste (SFT, RLHF, DPO) ni innovaciones técnicas en la model card del repositorio. El nombre del modelo apunta a una arquitectura MoE con 35B parámetros totales y 3B activos, pero no hay confirmación documental.

El repositorio es una conversión a GGUF del modelo base JCFrags/Qwen4-35B-A3B-Swift-Uncensored, realizada con una herramienta de cuantización (los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`). El sufijo "Uncensored" sugiere que el modelo base ha sido ajustado para reducir rechazos o filtros de contenido, pero no hay detalles sobre el método empleado.

## Capacidades

- Generación de texto en formato GGUF, ejecutable con llama.cpp y derivados.
- Capacidad de razonamiento y generación de código: no confirmada explícitamente, pero esperable en un modelo de la familia Qwen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (thinking): no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo MoE de ~35B en GPUs de consumo con 24 GB de VRAM, manteniendo calidad razonable para tareas de generación de texto.
- Prototipado de aplicaciones de chat: usar la versión Q4_K_S o Q3_K_M en equipos con 16 GB de VRAM para validar flujos de conversación antes de escalar a infraestructura mayor.
- Evaluación de modelos "uncensored": útil para investigadores que comparan el comportamiento de variantes sin filtros frente a los modelos originales en tareas de red-teaming o análisis de sesgos.
- Despliegue con Ollama o llama.cpp server: las cuantizaciones GGUF son directamente compatibles con estas herramientas, lo que simplifica la integración en aplicaciones locales.
- Generación de código en entornos aislados: si el modelo base conserva las capacidades de Qwen para programación, puede usarse en asistentes de código offline sin conexión a la nube.
- Experimentación con decodificación especulativa: al ser un MoE con ~3B activos, es candidato a técnicas de aceleración como speculative decoding usando un modelo borrador más pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Como referencia orientativa, un modelo MoE de ~35B en Q4_K_M suele ocupar entre 18 y 22 GB de VRAM, pero este dato no está confirmado en la documentación.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar compatibilidad con RTX 4090 (24 GB), A6000, A100 y H100 en cuantizaciones bajas.
- Compatibilidad con GPU de consumo: probable en RTX 3090/4090 con cuantizaciones Q4 o inferiores; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables con datos verificables.

## Limitaciones y advertencias

- La model card no documenta licencia, por lo que el uso comercial no está claramente autorizado ni prohibido; conviene consultar el repositorio base JCFrags/Qwen4-35B-A3B-Swift-Uncensored.
- El sufijo "Uncensored" implica que el modelo puede generar contenido sensible o inapropiado sin filtros, lo que supone un riesgo en producción.
- No hay información sobre sesgos, alucinaciones ni evaluación de calidad.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Los parámetros del modelo (35B totales, 3B activos) provienen únicamente del nombre y no están verificados.
- El tamaño del repositorio (0,9 GB) es llamativamente pequeño para un modelo de 35B, lo que podría indicar que solo contiene un subconjunto de cuantizaciones o que los archivos no están completos; conviene verificar antes de su uso.
- No se especifica la longitud de contexto soportada, dato crítico para aplicaciones con prompts largos.
- Al ser una conversión GGUF de un modelo "uncensored", la calidad puede degradarse respecto al modelo original de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Swift-Uncensored-GGUF
- Repositorio base: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored

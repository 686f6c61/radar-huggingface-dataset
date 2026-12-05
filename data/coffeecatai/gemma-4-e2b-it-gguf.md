# coffeecatai/gemma-4-e2b-it-gguf

## Resumen

Gemma 4 E2B instruct en formato GGUF es una conversión de los pesos oficiales de `google/gemma-4-E2B-it` al formato de cuantización GGUF, publicada por el usuario `coffeecatai` bajo licencia Apache 2.0. Se trata de una distribución de terceros, no de un modelo entrenado por el autor del repositorio: el trabajo realizado consiste en la conversión y cuantización del checkpoint original de Google para su uso con motores de inferencia compatibles con GGUF, como llama.cpp u Ollama.

El modelo base pertenece a la familia Gemma 4 de Google en su variante E2B, una gama orientada a eficiencia y despliegue en hardware modesto. La información disponible en la model card es mínima y no detalla arquitectura, número de parámetros, longitud de contexto ni composición del dataset de entrenamiento. El repositorio ocupa 2,6 GB y contiene dos archivos cuantizados: Q8_0 y Q4_0, ambos comprimidos con zstd.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de la familia Gemma 4 en entornos locales con cuantizaciones de 8 y 4 bits, si bien la falta de documentación técnica del repositorio obliga a consultar la model card oficial de Google para obtener especificaciones fiables. Cualquier dato no confirmado se marca como no disponible en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivos comprimidos con zstd, extension `.zst`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. El repositorio es una conversión a GGUF del checkpoint `google/gemma-4-E2B-it`, por lo que la arquitectura, el proceso de entrenamiento, el volumen de tokens y las técnicas de alineación (RLHF, DPO u otras) corresponden al modelo original de Google y no están documentados en esta model card. La única innovación técnica atribuible al autor del repositorio es la conversión a dos cuantizaciones (Q8_0 y Q4_0) y la compresión de los archivos con zstd para reducir el tamaño de descarga.

El sufijo "E2B" en la nomenclatura de Gemma 4 sugiere una variante orientada a eficiencia, pero no se confirma en la información disponible ni el número de parámetros ni si emplea mezcla de expertos. Para obtener detalles sobre atención, tokenizador o datos de entrenamiento debe consultarse la model card oficial en `google/gemma-4-E2B-it`.

## Capacidades

- Generación de texto conversacional en modo instruct, heredada del ajuste del modelo base.
- Razonamiento y respuesta a instrucciones, según las capacidades declaradas por Google para la familia Gemma 4.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la documentación del repositorio.
- Ejecución local mediante motores compatibles con GGUF, en cuantizaciones de 8 y 4 bits.

## Casos de uso

- Despliegue local en estaciones de trabajo: los archivos GGUF Q4_0 y Q8_0 permiten ejecutar el modelo con llama.cpp u Ollama sin conexión a internet, útil para prototipos y pruebas de concepto en entornos con requisitos de privacidad.
- Asistentes conversacionales embebidos: al ser una variante instruct, puede integrarse en aplicaciones de escritorio o CLI que necesiten generación de texto sin depender de una API externa.
- Evaluación comparativa de cuantizaciones: disponer de Q8_0 y Q4_0 del mismo checkpoint facilita medir la pérdida de calidad entre 8 y 4 bits en tareas concretas antes de elegir una para producción.
- Investigación académica con recursos limitados: el tamaño del repositorio (2,6 GB) y la licencia Apache 2.0 permiten experimentar con ajuste fino o evaluación en clústeres pequeños sin coste de licencia.
- Pipelines de generación de texto por lotes: la inferencia con llama.cpp permite procesar lotes de documentos en CPU o GPU de gama media, aunque el throughput real no está documentado.
- Base para fine-tuning posterior: al estar bajo Apache 2.0, los pesos cuantizados pueden servir como referencia para comparar contra adaptadores LoRA entrenados sobre el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y tampoco se aportan datos de latencia o throughput para las cuantizaciones Q8_0 y Q4_0.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión porque se desconoce el número de parámetros. Como referencia de tamaño, el repositorio completo ocupa 2,6 GB comprimido con zstd, por lo que la cuantización Q4_0 será sustancialmente menor que Q8_0.
- GPU recomendadas: no disponibles. Para un modelo de este tamaño de repositorio, una GPU consumer con 8-16 GB de VRAM sería suficiente en Q4_0, pero es una estimación no confirmada.
- Cabe en GPU consumer: probablemente sí en Q4_0 para tarjetas con 8 GB o más, aunque no está verificado.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían convertir a otro formato.
- Latencia y throughput: no disponibles.
- Nota operativa: los archivos mayores de 1 MB están comprimidos con zstd (`.zst`) y deben descomprimirse antes de cargarlos en el motor de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. Como referencia estructural, la comparación natural sería contra el checkpoint original `google/gemma-4-E2B-it` en safetensors, que ofrece la misma calidad sin cuantizar pero requiere más memoria, aunque no se dispone de métricas para cuantificar la diferencia.

## Limitaciones y advertencias

- Repositorio de terceros: no es una publicación oficial de Google; la conversión a GGUF y la compresión zstd las realiza el usuario `coffeecatai`, sin garantías de mantenimiento.
- Documentación insuficiente: la model card no detalla arquitectura, parámetros, contexto ni idiomas, lo que dificulta evaluar su idoneidad para producción.
- Sin datos de benchmarks: no hay evidencia publicada sobre la degradación de calidad de las cuantizaciones Q4_0 y Q8_0 frente al modelo original.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta conversión.
- Sesgos: no documentados en la información disponible; deben asumirse los del modelo base de Google.
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye archivos `LICENSE` y `NOTICE` que deben revisarse y conservarse según los términos de la licencia.
- Idiomas: al no enumerarse, no se puede garantizar soporte multilingüe más allá de lo que declare el modelo base.
- Cero descargas y cero likes en el momento de la consulta: no hay señal de uso comunitario ni validación por parte de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coffeecatai/gemma-4-e2b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it

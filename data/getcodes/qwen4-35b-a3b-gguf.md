# getcodes/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba Group. El repositorio analizado, getcodes/Qwen4-35B-A3B-GGUF, contiene conversiones y cuantizaciones en formato GGUF del modelo original, realizadas y mantenidas por el usuario Codes, no una release oficial de Qwen. El modelo tiene 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño.

El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto. Los metadatos del Hub indican 56.376.690.560 parámetros de pesos completos, lo que sugiere que el total de 35B corresponde a los parámetros activos o al recuento del modelo base y no al tamaño real del checkpoint. El repositorio ocupa 90,0 GB e incluye siete niveles de cuantización, desde F16 hasta Q2_K, lo que facilita su despliegue en hardware con distintas restricciones de memoria. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) |
| Parametros totales | 35B (segun model card); 56.376.690.560 en metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | checo (cs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es Mixture of Experts (MoE), con 35B parámetros totales y 3B activos por token. Esta configuración permite que cada token active solo una fracción de los expertos, reduciendo el coste de inferencia respecto a un modelo denso de 35B. El pipeline image-text-to-text indica soporte multimodal de entrada (imagen y texto), aunque la model card del repositorio GGUF no detalla el codificador visual ni la composición de los expertos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa, atención lineal u otras optimizaciones. El repositorio es una conversión a GGUF del modelo base Qwen/Qwen4-35B-A3B, por lo que las características de entrenamiento corresponden al modelo original, no descrito en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional (etiqueta conversational).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Soporte multilingüe limitado a checo e inglés según los metadatos.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Arquitectura MoE con activación eficiente de 3B parámetros por token.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multilingüe en checo e inglés: el modelo puede gestionar diálogos multi-turno en estos dos idiomas, con la ventaja de que la activación MoE de 3B parámetros reduce la latencia frente a un modelo denso de 35B.
- Procesamiento de documentos con imágenes: al aceptar entradas image-text-to-text, puede usarse para extraer información de capturas, formularios o diagramas combinados con texto, integrándose en pipelines de digitalización.
- Despliegue en hardware con memoria limitada: las cuantizaciones Q4_K_M, Q3_K_M y Q2_K permiten ejecutar el modelo en GPUs de consumo o servidores con VRAM reducida, manteniendo la arquitectura MoE.
- Inferencia local mediante GGUF: al estar en formato GGUF, es compatible con llama.cpp y Ollama, lo que facilita su uso en entornos de desarrollo sin infraestructura de servidor dedicada.
- Prototipado de aplicaciones conversacionales: la etiqueta endpoints_compatible indica que puede servirse a través de endpoints compatibles, útil para pruebas de concepto con APIs estándar.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece siete niveles de cuantización, lo que permite medir el compromiso entre fidelidad y memoria en un mismo modelo para elegir el nivel óptimo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el repositorio completo ocupa 90,0 GB; el archivo F16 sería el más grande y Q2_K el más pequeño, pero no se proporcionan tamaños por archivo.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no confirmado; las cuantizaciones Q3_K_M y Q2_K están orientadas a "reduced memory requirements" y "minimum memory requirements" según la model card, lo que sugiere compatibilidad con GPUs de consumo, pero sin cifras concretas.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; Codes Runner (npm install -g @codesai/runner, codes install Qwen4 35B A3B, codes run Qwen4 35B A3B); Codes Console con inferencia alojada; endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo) | 35B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors (presumible) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio es una conversión no oficial realizada por Codes; no es una release de Qwen ni de Alibaba Group, por lo que la calidad de la cuantización no está avalada por el desarrollador original.
- Los metadatos del Hub indican 56.376.690.560 parámetros de pesos completos, frente a los 35B declarados en la model card; esta discrepancia debe verificarse antes de dimensionar hardware.
- Idiomas soportados limitados a checo e inglés según los metadatos; no se declara soporte de español.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- No se detalla la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una conversión de terceros conviene revisar los términos del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 34 descargas y 0 likes, lo que indica una validación comunitaria muy baja.

## Enlaces

- Repositorio GGUF: https://huggingface.co/getcodes/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/getcodes
- Equipo Qwen: https://huggingface.co/Qwen
- Codes Console: https://accounts.codes
- Codes Runner (npm): https://www.npmjs.com/package/@codesai/runner

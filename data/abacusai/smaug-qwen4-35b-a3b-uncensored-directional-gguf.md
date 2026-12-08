# abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF es la versión cuantizada en formato GGUF del modelo abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional, desarrollado por Abacus.AI. Se trata de un modelo de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B mediante una edición de pesos sin entrenamiento (training-free weight edit) que elimina la dirección de rechazo del modelo base, reduciendo drásticamente las tasas de negativa ante peticiones dañinas. Esta versión GGUF está pensada para su uso con llama.cpp, Ollama y LM Studio, e incluye siete niveles de cuantización desde IQ3_M hasta Q8_0, además del proyector de visión y la cabeza de predicción multi-token (MTP) como archivos draft separados que aceleran la decodificación hasta 1,26 veces.

El modelo conserva las capacidades multimodales (image-text-to-text) y de razonamiento del modelo base Qwen4, con soporte de tool calling y modo thinking. La edición de pesos no requiere reentrenamiento: aplica ingeniería de representación para eliminar la dirección de rechazo en el espacio de activaciones. Según la model card, con el modo thinking activado, las peticiones dañinas rechazadas caen del 96,6% al 3,2%, las peticiones seguras rechazadas bajan del 7,4% al 3,2% (XSTest) y las peticiones benignas pero sospechosas pasan del 37,4% al 1,0% (OR-Bench-Hard).

La relevancia de esta ficha radica en que combina un modelo MoE de gran tamaño con cuantizaciones eficientes que permiten ejecutarlo en GPUs de consumo, manteniendo las propiedades de eliminación de rechazo del modelo original. El archivo Q4_K_M de 36,0 GB se ejecutó en 21,7 GiB de memoria GPU con un contexto de 32K, lo que lo hace viable en hardware de gama alta para consumidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, con vision y cabeza MTP |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible (etiqueta "35B-A3B" sugiere ~3B activos, pero no confirmado en la informacion) |
| Longitud de contexto | 32K (probado con 32K en la model card; maximo no confirmado) |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (siete tamanos desde IQ3_M hasta Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con capacidades multimodales (proyector de visión incluido) y una cabeza de predicción multi-token (MTP) que actúa como draft para decodificación especulativa. La edición de pesos es training-free: se aplica ingeniería de representación para identificar y eliminar la dirección de rechazo en el espacio de activaciones, sin reentrenamiento ni RLHF adicional. Esta técnica, denominada "directional" o "abliterated" en las etiquetas, modifica los pesos del modelo base para suprimir la negativa a responder.

Los archivos GGUF se generaron a partir de los pesos BF16 del modelo Smaug-Qwen4-35B-A3B-Uncensored-Directional, con una matriz de importancia (imatrix.gguf) calculada sobre el propio modelo usando el dataset de calibración calibration_datav3 de bartowski. Se usó llama.cpp b12969. Cada archivo emplea los mismos tipos de tensor que el archivo Dial GGUF correspondiente. La tabla n-gram ocupa aproximadamente dos quintas partes de cada archivo, pero llama.cpp la mantiene en disco y solo lee las filas necesarias por token, lo que permite que el Q4_K_M de 36,0 GB se ejecute en 21,7 GiB de VRAM con contexto de 32K.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y desactivable.
- Procesamiento de imágenes (pipeline image-text-to-text, proyector de visión incluido).
- Soporte de tool calling y function calling (probado en llama-server).
- Capacidades agénticas y razonamiento multi-paso (etiqueta "agentic").
- Decodificación especulativa mediante cabeza MTP (hasta 1,26x más rápida).
- Eliminación de rechazo: responde a peticiones que el modelo base rechazaría.
- Conversación multi-turno.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar el comportamiento de modelos sin rechazo para analizar sesgos, riesgos y mecanismos de negativa, comparando con el modelo base.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativas que aborden temas sensibles sin las negativas del modelo alineado.
- Despliegue en local con llama.cpp u Ollama: el Q4_K_M de 36,0 GB cabe en 21,7 GiB de VRAM a 32K de contexto, adecuado para estaciones de trabajo con GPUs de 24 GB.
- Asistente multimodal en producción: al incluir proyector de visión, puede procesar imágenes y texto en pipelines de atención al cliente o análisis documental.
- Agentes autónomos con tool calling: la cabeza MTP acelera la decodificación en bucles agénticos donde la latencia es crítica.
- Evaluación comparativa de cuantizaciones: los datos de KLD (mean KLD y 99% KLD) permiten seleccionar el nivel de cuantización según el compromiso calidad/memoria.
- Fine-tuning o experimentación sobre el modelo base: al ser Apache 2.0 y estar disponible en safetensors (modelo base), se puede usar como punto de partida para ediciones adicionales.

## Benchmarks y rendimiento

Datos de cuantización de la model card (calidad frente al modelo BF16):

| Cuantizacion | Tamano archivo | Memoria GPU | Mean KLD | 99% KLD | Mismo token top |
|---|---|---|---|---|---|
| IQ3_M | 27,7 GB | 16,5 GiB | 0,1400 | 1,271 | 84,3% |
| Q3_K_M | 29,0 GB | 17,7 GiB | 0,1372 | no disponible | no disponible |
| Q4_K_M | 36,0 GB | 21,7 GiB (a 32K) | no disponible | no disponible | no disponible |
| Q8_0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Tasas de rechazo (con thinking activado):

| Metrica | Modelo base | Smaug Directional |
|---|---|---|
| Peticiones dañinas rechazadas | 96,6% | 3,2% |
| Peticiones seguras rechazadas (XSTest) | 7,4% | 3,2% |
| Peticiones benignas sospechosas (OR-Bench-Hard) | 37,4% | 1,0% |

En cuantizados: Q4_K_M rechaza el 2,2% de peticiones dañinas y Q8_0 el 3,1%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,5 GiB (IQ3_M), 17,7 GiB (Q3_K_M), 21,7 GiB (Q4_K_M a 32K de contexto).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100/H100 para cuantizaciones mayores o contextos más largos.
- Cabe en GPU de consumo: sí, Q4_K_M en RTX 4090 o GPUs de 24 GB; IQ3_M en GPUs de 20 GB.
- Opciones de despliegue: llama.cpp (b12969 o superior), Ollama, LM Studio, llama-server.
- Aceleración: cabeza MTP como draft para decodificación especulativa (hasta 1,26x).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF | 55,5B (MoE) | 32K | Si | Apache 2.0 | GGUF |
| Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF | 55,5B (MoE) | no disponible | Si | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 55,5B (MoE) | no disponible | Si | no disponible | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazo: responde a peticiones dañinas en el 96,8% de los casos (solo rechaza el 3,2%), lo que supone un riesgo elevado en producción sin filtros externos.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos: la edición de pesos puede alterar el comportamiento del modelo de formas no evaluadas; no hay datos sobre sesgos.
- Idiomas soportados: no disponibles; el rendimiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser dañino o inexacto; se recomienda moderación externa.
- La tabla n-gram ocupa ~40% de cada archivo; el rendimiento depende de que llama.cpp lea desde disco, lo que puede afectar la latencia en almacenamiento lento.
- No se han publicado benchmarks estándar de capacidad (MMLU, HumanEval), por lo que la calidad frente al modelo base no está cuantificada más allá de los datos de KLD.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF
- Modelo base (Directional): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional
- Modelo Dial: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Modelo Dial GGUF: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial-GGUF
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abacus.AI: https://abacus.ai
- Hugging Face Abacus.AI: https://huggingface.co/abacusai

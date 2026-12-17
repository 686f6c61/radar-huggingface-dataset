# Jundot/Qwen3.8-Flash-Next-oQ2h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ2h-mtp es una cuantizacion mixta en formato oQh trellis del modelo Qwen/Qwen3.8-Flash-Next, un checkpoint experimental de Qwen que anticipa la arquitectura de Qwen4. El modelo base es un vision-language model de tipo mixture-of-experts con 125.744B parametros en el modelo de lenguaje y 6B activados, acompanado de una tabla de embeddings n-gram de 51.2B parametros, un modulo MTP (multi-token prediction) de 2.607B y un encoder de vision de 0.449B.

Esta version concreta, publicada por Jundot, comprime el checkpoint completo (180.000B parametros logicos) a 72.064 GiB de almacenamiento con una media efectiva de 3.439 bits por peso, o 2.819 bits por peso si se excluye la tabla n-gram. El objetivo es permitir la ejecucion de un modelo de 125B en hardware con memoria limitada mediante cuantizacion de precision mixta por tensor y decodificacion sobre codigos trellis, a costa de requerir el motor oMLX 0.8.6rc2 o superior.

La relevancia actual reside en que combina una arquitectura hibrida (Gated DeltaNet + Qwen Sparse Attention + Gated Residual streams) con tecnicas de compresion agresiva y un modulo de prediccion multi-token, lo que lo convierte en un caso de estudio para despliegue de modelos frontera en entornos de memoria restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts vision-language con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye encoder de vision y cabecera MTP |
| Parametros totales | 180.000B logicos (125.744B LM + 51.200B n-gram + 2.607B MTP + 0.449B vision) |
| Parametros activos | 6B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis (2, 2.5, 3 y 6 bits), affine 4-bit group 64, affine 8-bit group 64 y 128, BF16, I64; media efectiva 3.439 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | MLX (safetensors), formato oQh trellis v2 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE vision-language de 125.744B parametros con 6B activos. Su arquitectura combina Gated DeltaNet (una variante de atencion lineal con estado recurrente) con Qwen Sparse Attention (QSA) y Gated Residual streams, lo que sugiere un diseno hibrido orientado a reducir el coste computacional de la atencion en contextos largos. Ademas del LM, el checkpoint incluye un encoder de vision de 0.449B parametros, una tabla de embeddings n-gram de 51.2B parametros y una cabecera de multi-token prediction (MTP) de 2.607B.

Sobre el entrenamiento del modelo base no se dispone de informacion en la model card proporcionada: no se detallan el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion, realizada con la herramienta oQ de oMLX en formato oQh trellis v2, asigna bits por tensor segun un planificador (oQ planner). La distribucion resultante reserva el 39.147% de los pesos logicos a trellis 2.5-bit, el 28.445% a la tabla n-gram en affine 4-bit group 32, el 15.379% a trellis 3-bit y el 12.583% a trellis 2-bit, con solo un 0.287% en BF16. Segun la model card, oQh reduce la divergencia KL respecto al modelo BF16 entre un 11% y un 60% frente a oQe en los niveles comparados, a cambio de una decodificacion unos pocos por ciento mas lenta.

## Capacidades

- Generacion de texto y razonamiento conversacional en un pipeline image-text-to-text.
- Procesamiento de imagenes mediante el encoder de vision integrado (0.449B parametros).
- Prediccion multi-token (MTP) para decodificacion especulativa y aceleracion de inferencia.
- Embeddings n-gram de gran escala (51.2B parametros) que pueden descargarse a SSD mediante SSD N-gram Offload en oMLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): la model card menciona evaluaciones con "thinking off", lo que implica que el modelo base dispone de un modo de razonamiento con etiquetas think, aunque no se detallan sus caracteristicas.

## Casos de uso

- Inferencia de un modelo de 125B en estaciones de trabajo con memoria limitada: gracias a la cuantizacion a 3.439 bits/peso y al SSD N-gram Offload, el checkpoint ocupa 45.4 GB en memoria (42.3 GiB) con la tabla n-gram en disco, lo que permite ejecutarlo en equipos Apple Silicon de gama alta con oMLX.
- Analisis de documentos con imagenes: el pipeline image-text-to-text y el encoder de vision permiten tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta a preguntas visuales.
- Aceleracion de generacion mediante MTP: la cabecera de multi-token prediction de 2.607B parametros permite decodificacion especulativa, reduciendo el numero de pasos de decodificacion en cargas de generacion larga.
- Investigacion sobre cuantizacion de precision mixta: el checkpoint sirve como referencia para evaluar el impacto de codigos trellis frente a cuantizacion affine en divergencia KL (0.0718 en Aya y 0.0034 en codigo para oQ2 frente a 0.153 y 0.0069 de oQ2.5e).
- Prototipado de arquitecturas hibridas: util para estudiar el comportamiento de Gated DeltaNet combinada con Qwen Sparse Attention en tareas de contexto largo, aunque la longitud de contexto no esta documentada.
- Evaluacion comparativa de motores de inferencia: permite medir el rendimiento de oMLX frente a otros motores MLX, dado que el formato oQh trellis v2 solo es compatible con oMLX 0.8.6rc2 o superior.
- Despliegue experimental de asistentes multimodales: como preview de la arquitectura Qwen4, adecuado para pruebas internas de asistentes conversacionales con entrada de imagen, no para produccion sin validacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Nivel | Tamano oQe / oQh | KL Aya (oQe -> oQh) | KL Codigo (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 48.93 GB (oQ2.5e) / 42.97 GB | 0.153 -> 0.0718 (-53%) | 0.0069 -> 0.0034 (-51%) |
| oQ3 | 58.16 GB (oQ3e) / 58.07 GB | 0.06 -> 0.0242 (-60%) | 0.0021 -> 0.001 (-52%) |
| oQ4 | 73.26 GB (oQ4e) / 73.17 GB | 0.0178 -> 0.0159 (-11%) | 0.0007 -> 0.0004 (-43%) |

Las metricas KL se calcularon sobre 304 documentos en 7 idiomas (Aya) y 64 documentos Python (codigo), con el modo de razonamiento desactivado, excluyendo la tabla n-gram y la cabecera MTP. No hay build oQ2e publicado, por lo que la fila oQ2 compara con oQ2.5e.

## Requisitos de hardware

- Memoria en inferencia: 45.4 GB / 42.3 GiB de pesos en memoria con SSD N-gram Offload activado (la tabla n-gram de 32.0 GB permanece en disco). Sin offload, el checkpoint completo ocupa 77.379 GB / 72.064 GiB.
- El KV cache y los buffers de ejecucion se suman a esas cifras; no se especifica su tamano.
- GPU recomendadas: no disponible. El formato oQh trellis v2 y la libreria mlx apuntan a Apple Silicon (memoria unificada), pero la model card no detalla modelos concretos de chip ni cantidades de memoria.
- Compatibilidad con GPU consumer: no disponible de forma explicita; el requisito de 42.3 GiB de pesos en memoria descarta GPUs consumer con menos de 48 GB de VRAM.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior. Las versiones anteriores de oMLX no pueden cargar el checkpoint, y el formato oQh trellis no es compatible con motores MLX genericos (a diferencia de oQe, que usa el formato MLX estandar).
- Latencia y throughput: no disponibles. La model card indica que la decodificacion es "unos pocos por ciento mas lenta" que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ2h-mtp (este) | 180.000B logicos (125.744B LM, 6B activos) | no disponible | KL 0.0718 (Aya) / 0.0034 (codigo) frente a BF16 | qwen-community-1.0 | Hugging Face, requiere oMLX >= 0.8.6rc2 |
| Qwen3.8-Flash-Next-oQ2.5e | 180.000B logicos | no disponible | KL 0.153 (Aya) / 0.0069 (codigo) | qwen-community-1.0 | Hugging Face, formato MLX estandar |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180.000B logicos | no disponible | Referencia | qwen-community-1.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior: versiones anteriores no cargan el checkpoint, y el formato oQh trellis v2 no funciona en motores MLX genericos.
- El repositorio se re-cuantizo el 2026-12-13 en formato oQh trellis v2; las copias anteriores (oQh v1) deben descargarse de nuevo.
- La cuantizacion a 2-3 bits introduce degradacion medible: la divergencia KL frente a BF16 es de 0.0718 en Aya y 0.0034 en codigo, lo que puede afectar a tareas sensibles a la precision.
- El modelo base es un preview experimental de la arquitectura Qwen4, por lo que su estabilidad en produccion no esta garantizada.
- Licencia Qwen Community License 1.0: es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinacion, longitud de contexto ni idiomas soportados.
- La tabla n-gram de 32.0 GB requiere SSD N-gram Offload para caber en 42.3 GiB de memoria; sin esa opcion, el requisito asciende a 72.064 GiB.
- El recuento de parametros no esta verificado por Hugging Face y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ2h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211

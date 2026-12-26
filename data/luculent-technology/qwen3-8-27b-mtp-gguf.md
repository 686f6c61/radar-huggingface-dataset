# Luculent-Technology/Qwen3.8-27B-MTP-GGUF

## Resumen

Luculent-Technology/Qwen3.8-27B-MTP-GGUF es un repositorio de pesos cuantizados en GGUF del modelo denso Qwen/Qwen3.8-27B, publicado por Luculent Technology el 23 de diciembre de 2026. No es un modelo nuevo de entrenamiento: es una reelaboración del modelo base de Qwen en la que se conserva intacta la cabeza nativa de Multi-Token Prediction (MTP, bloque identificado como `blk.64.*`) con el objetivo de habilitar decodificación especulativa dentro de llama.cpp.

La propuesta es técnica: comprimir un modelo de clase 27B en pesos de 2 y 3 bits (`IQ2_XXS`, `IQ2_XS` e `IQ3_XS`, generados con imatrix) para que quepa en tarjetas de 12-16 GB de VRAM, manteniendo la ventaja de velocidad de la decodificación especulativa en lugar de degradarla con la cuantización. Según los datos de la propia model card, el emparejamiento MTP+cuantización ofrece incrementos de decodificación de entre el 55 y el 76 por ciento frente a los mismos pesos sin el paso especulativo.

Su relevancia en diciembre de 2026 radica en que permite ejecutar localmente un modelo de 27B con razonamiento en hardware de consumo, algo que con cuantizaciones convencionales de 4 bits (16-20 GB) sería inviable en GPUs de 12 GB. El repositorio ocupa 57,3 GB y acumula 7.385 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza nativa de Multi-Token Prediction (MTP, `blk.64.*`); modelo base Qwen/Qwen3.8-27B |
| Parametros totales | Clase 27B (recuento del autor sin verificar; no inferir tamaño de pesos a partir de la etiqueta) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 2-bit (`IQ2_XXS`, `IQ2_XS`) y 3-bit (`IQ3_XS`), generados con imatrix |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un fichero por cuantización: `Qwen3.8-27B-MTP-IQ2_XXS.gguf`, `Qwen3.8-27B-MTP-IQ2_XS.gguf`, `Qwen3.8-27B-MTP-IQ3_XS.gguf`) |

Tamaño de pesos por variante segun la model card:

| Variante | Bits | Tamaño en disco |
|---|---|---|
| IQ2_XXS | 2-bit | 9,34 GB |
| IQ2_XS | 2-bit | 9,95 GB |
| IQ3_XS | 3-bit | 12,62 GB |

## Arquitectura y entrenamiento

El modelo empaquetado es una cuantización post-entrenamiento (PTQ) del denso Qwen/Qwen3.8-27B de Qwen, no un modelo entrenado por Luculent. La innovación de este repositorio es de formato y compilación: se preserva el bloque MTP del modelo original (la cabeza de borrador `blk.64.*` que predice varios tokens en paralelo) y se mantiene operativa dentro de los GGUF, de modo que llama.cpp puede usar decodificación especulativa con esos borradores.

Las cuantizaciones son de tipo IQ (importance-matrix quantization) en 2 y 3 bits, lo que reduce los pesos a un rango de 9,34-12,62 GB. La model card atribuye al paquete una mejora de decodificación entre 1,4x y 2x atribuible a la MTP. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, ajuste por RLHF/DPO) no se detallan en la información disponible del repositorio.

## Capacidades

- Generación de texto y razonamiento de clase 27B, según la model card ("27B-class reasoning").
- Decodificación especulativa mediante la cabeza MTP nativa, con la etiqueta `speculative-decoding` y compatible con llama.cpp.
- Ejecución en hardware de consumo: el autor posiciona estas cuantizaciones para tarjetas de 12-16 GB de VRAM.
- Aplicaciones médicas/ad intelligence (etiqueta `voidball`), según el ecosistema SDK del autor.
- Soporte de conversación multiturno (etiqueta `conversational`); el detalle de formato y plantilla de chat no está disponible.
- Las capacidades de la familia Qwen3.8-27B (tool calling, agentes, código, matemáticas, multilingüe) no se verifican en este repositorio, que solo redistribuye pesos cuantizados; se remite a la model card del modelo base.

## Casos de uso

- Inferencia local en GPU de 12-16 GB: con IQ2_XXS (9,34 GB) o IQ3_XS (12,62 GB) el modelo denso de 27B cabe en una GPU de consumo o prosumer, permitiendo razonamiento de clase 27B sin infraestructura cloud.
- llama.cpp con decodificación especulativa: el propósito declarado del paquete; la MTP reduce el tiempo por token (14 ms/tok en IQ2_XXS, 15 ms/tok en IQ2_XS, 16 ms/tok en IQ3_XS) mediante generación especulativa de varios tokens.
- Evaluación de cuantización de 2 bits vs 3 bits: la transición IQ2 a IQ3 añade unos 3,3 GB de peso y penaliza velocidad de decodificación bruta (-214 → 35,2 tok/s) pero mejora la calidad esperada; útil para medir el impacto de la cuantización agresiva en tareas de razonamiento.
- Prototipado con los SDK de Luculent (VoidBall): la model card enlaza el SDK VoidBall en GitHub como kernel de AGI; este GGUF está construido para ese ecosistema.
- Fine-tuning y experimentación con imatrix: los tres ficheros están generados con imatrix; útil como referencia de calibración para reproducir cuantizaciones IQ en modelos Qwen3.8.
- Despliegue experimental en entornos con restricciones de VRAM: sustituir un 70B cuantizado a 4 bits (~40 GB) por un 27B a 2 bits (~9 GB) en pruebas de razonamiento que no requieran paridad de calidad.
- Inferencia offline con licencia permisiva: Apache-2.0 permite distribución y uso comercial de los pesos cuantizados.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de rendimiento de inferencia (tok/s) sobre una plataforma no detallada, comparando el modelo cuantizado sin MTP ("Raw") frente al build MTP. No hay cifras de calidad (MMLU, HumanEval, GSM8K ni equivalentes).

| Variante | Tamaño | Raw | Prefill (con MTP) | Decode (con MTP) | Respuesta 1k | Net |
|---|---|---|---|---|---|---|
| IQ2_XXS | 9,34 GB | 44,8 tok/s | 634 → 505 tok/s (-20%) | 44,8 → 73,4 tok/s (+64%) | 22 → 14 s (1,64x) | +44% |
| IQ2_XS | 9,95 GB | 42,5 tok/s | 681 → 494 tok/s (-27%) | 42,5 → 65,8 tok/s (+55%) | 24 → 15 s (1,55x) | +28% |
| IQ3_XS | 12,62 GB | 35,2 tok/s | 661 → 493 tok/s (-25%) | 35,2 → 61,9 tok/s (+76%) | 28 → 16 s (1,76x) | +51% |

Notas: no hay tabla comparativa con modelos similares en la información disponible; se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 GB para IQ2_XXS (9,34 GB de pesos) e IQ2_XS (9,95 GB); unos 13 GB para IQ3_XS (12,62 GB), a lo que hay que sumar la caché KV y el contexto, que no se detallan.
- Objetivo declarado: tarjetas de 12-16 GB de VRAM.
- GPUs recomendadas: no especificadas por el autor; no disponible.
- Cabe en consumer GPU: sí, en tarjetas de 12 GB y superiores (por ejemplo RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB, RTX 4090 24 GB) según la ventana de 12-16 GB indicada, siempre que la caché KV encaje; sin datos de contexto, no es posible dar el margen exacto.
- Opciones de despliegue: llama.cpp (tags `llama.cpp`, `speculative-decoding`); el formato GGUF es compatible con Ollama y otros runners de GGUF, aunque el autor no los menciona.
- Latencia y throughput estimados: según la model card, 14-16 ms/tok en decodificación con MTP y respuesta de 1k tokens en 14-16 s (14 s para IQ2_XXS, 15 s para IQ2_XS, 16 s para IQ3_XS). La plataforma de medida no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Luculent Qwen3.8-27B-MTP-GGUF | clase 27B denso | no disponible | GGUF 2-bit (9,34/9,95 GB), 3-bit (12,62 GB) con MTP | Apache-2.0 | Decodificación especulativa ~1,4-2x; 7.385 descargas |
| Qwen/Qwen3.8-27B (modelo base) | clase 27B denso | no disponible en esta ficha | safetensors en precisión completa; cuantización a cargo del usuario | no disponible | Referencia de calidad; pesado (~54 GB en BF16) |
| Cuantizaciones GGUF Q4 estándar de un 27B | clase 27B denso | no disponible | ~16-18 GB | según base | No caben en 12 GB; aquí caben en 12-16 GB |

La información disponible no permite construir una comparativa con modelos de terceros (como Llama, Gemma o Mistral de tamaño equivalente) porque no se han facilitado sus datos; cualquier comparación con ellos sería inventada.

## Limitaciones y advertencias

- Recuento de parámetros sin verificar: el ID del repositorio menciona "27B" pero la etiqueta no garantiza el tamaño real; no se deben inferir requisitos de VRAM del nombre.
- Cuantizaciones de 2 bits (IQ2_XXS, IQ2_XS): la degradación de calidad frente a un FP16/BF16 es esperable y no se han publicado benchmarks de calidad en esta ficha; IQ2_XXS es la variante más agresiva del repositorio.
- Conflictos de licencia: el repositorio declara Apache-2.0, pero los derechos del modelo base Qwen/Qwen3.8-27B no se verifican en la información disponible; conviene revisar la licencia del modelo base antes de uso comercial.
- Idiomas soportados no disponibles: no hay garantía documentada de soporte multilingüe en este paquete, que solo redistribuye pesos.
- Contexto no disponible: no se puede planificar un uso con ventanas largas sin consultar el modelo base.
- Plataforma de benchmark sin definir: las cifras de tok/s (44,8 a 73,4 tok/s en decodificación) dependen del hardware del autor; no son reproducibles sin conocer GPU, CPU y versión de llama.cpp.
- La decodificación especulativa puede alterar el determinismo: dos ejecuciones de MTP pueden no producir el mismo texto que la decodificación directa; conviene validar la salida.
- Riesgo de alucinación típico de modelos de razonamiento de 27B; no se ha publicado una evaluación de seguridad ni de sesgo.
- El SDK VoidBall es del mismo autor y la model card lo promociona como dependencia; sensible al conflicto de interés del benchmark.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Luculent-Technology/Qwen3.8-27B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección Qwen: https://huggingface.co/Qwen/collections
- SDK VoidBall (GitHub): https://github.com/Luculent-Technology/Luculent-VoidBall-SDK
- Sitio del autor (beta): https://luculent.dev/beta
- Ficheros de cuantización: `Qwen3.8-27B-MTP-IQ2_XXS.gguf`, `Qwen3.8-27B-MTP-IQ2_XS.gguf`, `Qwen3.8-27B-MTP-IQ3_XS.gguf` (en la raíz del repositorio)

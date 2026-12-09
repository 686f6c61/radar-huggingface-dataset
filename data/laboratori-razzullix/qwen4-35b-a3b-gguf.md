# LABORATORI-RAZZULLIX/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). La ficha que nos ocupa, sin embargo, no es el modelo original sino una cuantización GGUF publicada por LABORATORI-RAZZULLIX bajo el identificador `LABORATORI-RAZZULLIX/Qwen4-35B-A3B-GGUF`, orientada a su ejecución en llama.cpp. El nombre comercial indica 35B de parámetros totales con 3B activos por token, aunque los pesos en safetensors del modelo base declaran 56.376.690.560 parámetros totales, una discrepancia que conviene tener en cuenta.

El modelo resuelve el problema de desplegar un MoE de gran tamaño en hardware de consumo: los ficheros cuantizados reducen el peso desde los 105,77 GB en BF16 hasta 12,96 GB (IQ2_XXS) o 26,14 GB (IQ4_XS), manteniendo según el autor una precisión muy alta en tareas de razonamiento, matemáticas y código. La model card reporta un rendimiento medio del 95,00 % (IQ2_XXS) y del 96,67 % (IQ4_XS) frente al 95,33 % del BF16 de referencia en un conjunto de cuatro benchmarks.

La relevancia actual radica en que permite ejecutar un modelo con modo de razonamiento explícito y decodificación especulativa MTP en una única GPU de 16 GB, con velocidades de 98-120 tokens por segundo. La licencia Apache 2.0 facilita el uso comercial. La información disponible no detalla la longitud de contexto nativa del modelo base ni la composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, según nomenclatura A3B (3B parámetros activos) |
| Parametros totales | 56.376.690.560 (pesos safetensors del modelo base); la nomenclatura comercial indica 35B |
| Parametros activos | 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible (la model card usa `-c 16384` en los ejemplos de llama.cpp, pero no confirma el máximo nativo) |
| Tipos de cuantizacion | IQ2_XXS (12,96 GB), IQ4_XS (26,14 GB); referencia BF16 (105,77 GB); sidecar MTP en Q4_K_M |
| Idiomas soportados | en (inglés) según la model card; el modelo base podría soportar más, no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar MTP separado en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: el sufijo A3B indica 3B de parámetros activos por token sobre un total que la nomenclatura comercial cifra en 35B y los safetensors publicados en 56,38B. La model card de la cuantización menciona un sidecar MTP (Multi-Token Prediction) que actúa como modelo borrador para decodificación especulativa, lo que sugiere que el modelo base incorpora cabezas de predicción multi-token entrenadas de forma nativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card de la cuantización solo documenta el proceso de cuantización (con ficheros `imatrix` como tag, lo que indica uso de matrices de importancia para cuantización de baja precisión) y la evaluación. El modo de razonamiento se activa mediante `reasoning_effort=high`, lo que confirma que el modelo base soporta un modo de pensamiento configurable.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento explícito (`reasoning_effort=high`).
- Razonamiento matemático de alto nivel: la model card reporta 97,33 % en MATH-500 con IQ4_XS.
- Razonamiento sobre código y evaluación de expresiones: 94,67 % en CRUXEval-O con ambas cuantizaciones.
- Conocimiento general y profesional: 94,67-97,33 % en MMLU-Pro según cuantización.
- Decodificación especulativa mediante sidecar MTP (`--spec-type draft-mtp`), que acelera la inferencia.
- Compatibilidad con el endpoint de Hugging Face (`endpoints_compatible` en los tags).
- Capacidades multilingües: la model card solo declara inglés (`en`); no hay confirmación de otros idiomas.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Razonamiento matemático asistido: el modelo mantiene un 96-97 % en MATH-500 tras cuantización IQ4_XS, por lo que puede emplearse en entornos educativos o de verificación de cálculos donde se necesite resolución paso a paso con justificación explícita.
- Evaluación y generación de código en local: con 94,67 % en CRUXEval-O, es adecuado para pipelines de revisión de código o generación de tests que se ejecuten en una estación de trabajo con GPU de 16 GB, sin depender de APIs externas.
- Despliegue en hardware de consumo: el fichero IQ2_XXS (12,96 GB) cabe en una RTX 5060 Ti de 16 GB y alcanza 98-120 t/s, lo que permite servir un asistente conversacional local con latencia baja.
- Prototipado de agentes con razonamiento: el modo `reasoning_effort=high` y la decodificación especulativa MTP permiten construir bucles de razonamiento multi-paso en local para investigación, sin coste por token.
- Servicio de chat con contexto medio: los ejemplos de llama.cpp usan `-c 16384`, suficiente para conversaciones multi-turno con documentos adjuntos de tamaño moderado.
- Inferencia por lotes en CPU/GPU mixta: al ser GGUF, puede desplegarse con llama.cpp en servidores sin GPUs de gama alta, repartiendo capas entre CPU y GPU (`-ngl`), útil para procesar grandes volúmenes de preguntas de evaluación.
- Investigación en cuantización: los ficheros IQ2_XXS e IQ4_XS con matrices de importancia sirven como referencia para estudiar la degradación de precisión en MoE de baja precisión frente a BF16.

## Benchmarks y rendimiento

Resultados publicados en la model card (75 preguntas × 4 muestras por tarea, thinking activado, temperature 1.0, top_p 0.95, top_k 20):

| Modelo / fichero | GSM8K | MATH-500 | CRUXEval-O | MMLU-Pro | Media |
|---|---|---|---|---|---|
| IQ2_XXS (12,96 GB) | 94,67 % | 96,00 % | 94,67 % | 94,67 % | 95,00 % |
| IQ4_XS (26,14 GB) | 97,33 % | 97,33 % | 94,67 % | 97,33 % | 96,67 % |
| BF16 (referencia, 105,77 GB) | 95,00 % | 99,70 % | 95,30 % | 91,30 % | 95,33 % |

Rendimiento de inferencia reportado por el autor en una RTX 5060 Ti (16 GB), decodificaciones de 256-512 tokens, mediana de 3 ejecuciones: 120 t/s con sidecar MTP y 98 t/s sin él; repartir el mismo fichero entre tres GPUs resulta más lento (95-114 t/s) que usar una sola.

## Requisitos de hardware

- VRAM estimada: 12,96 GB para IQ2_XXS y 26,14 GB para IQ4_XS (más overhead de contexto KV); el BF16 de referencia requiere 105,77 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB para IQ2_XXS (validado por el autor); para IQ4_XS se necesita una GPU de 32 GB o superior (A100 40 GB, RTX 5090, etc.) o reparto entre varias.
- Cabe en GPU de consumo: sí, IQ2_XXS en tarjetas de 16 GB; IQ4_XS requiere 24-32 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `-ngl`, `-fa on` (flash attention) y `--jinja`; el formato GGUF también es compatible con Ollama y otros frontends basados en llama.cpp. No se documenta soporte de vLLM o TGI para esta cuantización.
- Latencia y throughput: 98 t/s sin MTP y 120 t/s con MTP en RTX 5060 Ti para IQ2_XXS; el reparto multi-GPU degrada el rendimiento a 95-114 t/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este, GGUF) | 35B nominales / 56,38B safetensors, 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones IQ2_XXS e IQ4_XS con MTP |
| Qwen4-35B-A3B (BF16 original) | 56,38B, 3B activos | no disponible | Apache 2.0 | safetensors | Referencia de precisión; 105,77 GB |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se han publicado en la información disponible datos de otros modelos comparables (DeepSeek, Mixtral u otros MoE) que permitan una comparación rigurosa de rendimiento.

## Limitaciones y advertencias

- La model card solo declara soporte de inglés; el uso en castellano u otros idiomas no está validado y puede degradar la calidad.
- Los benchmarks se basan en 75 preguntas × 4 muestras por tarea, un tamaño muestral reducido que limita la significación estadística de las diferencias entre cuantizaciones (por ejemplo, IQ4_XS supera al BF16 en MMLU-Pro, lo que sugiere ruido de evaluación).
- La cuantización IQ2_XXS, aunque reporta buena precisión media, puede degradar tareas no cubiertas por los benchmarks (generación creativa, instrucciones largas, idiomas distintos del inglés).
- Existe una discrepancia entre el nombre comercial (35B) y los parámetros reales en safetensors (56,38B); conviene verificar el modelo base antes de asumir requisitos de memoria.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo de razonamiento alto no elimina este riesgo y aumenta el consumo de tokens.
- No se documenta la longitud de contexto nativa; los ejemplos usan 16 384 tokens, pero no se confirma el máximo soportado.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del modelo en producción.
- El sidecar MTP es un fichero adicional necesario para la decodificación especulativa; sin él, el rendimiento cae de 120 a 98 t/s.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/LABORATORI-RAZZULLIX/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (repositorio del runtime): https://github.com/ggml-org/llama.cpp

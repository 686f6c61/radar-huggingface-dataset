# alfodaniello/Qwen4-35B-A3B-RedLite-GGUF

## Resumen

Qwen4-35B-A3B-RedLite-GGUF es una cuantización GGUF de tipo mixto del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario alfodaniello bajo el nombre de receta "Red Lite H7". El modelo base es un transformer de arquitectura MoE (Mixture of Experts) de aproximadamente 56.380 millones de parámetros de peso completo, con 35B de parámetros totales y 3B de parámetros activos por token (denominación A3B). La cuantización combina tensores densos de Unsloth UD-IQ3_S con expertos de layers 0 a 39 tomados de ISTA-DASLab GSQ-RCO IQ3_S, más IQ4_XS propio para `gate` y `up` de layers 34 a 39.

El objetivo del repo es ofrecer una cuantización de ~16,6 GB (parte 1) que quepa en Macs Apple Silicon con 48 GB de memoria unificada, ejecutable mediante el runtime propietario Red Lite y mediante llama.cpp en builds que soporten Qwen4. Es relevante porque reduce el tamaño respecto a IQ3_S de ISTA-DASLab manteniendo una divergencia KL menor en code y prose, aunque el propio autor recomienda UD-IQ3_XXS de Unsloth si se dispone de 0,7 GB más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B); cuantización GGUF mixta |
| Parámetros totales | 56.376.690.560 (pesos completos según metadatos Hub); 35B de parámetros totales nominales del base, 3B activos |
| Parámetros activos | 3B (arquitectura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_S (experts layers 0-39, IQ3_XXS en gate/up de layers 0-4), IQ4_XS (gate/up layers 34-39), tensores densos heredados de UD-IQ3_S, tabla n-gram embebida en Q8_0 |
| Idiomas soportados | no disponible (la model card solo menciona textos de prueba en italiano e inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos: parte 1 modelo 16,6 GB + parte 2 tabla n-gram 11,5 GB; repo 28,1 GB) |

## Arquitectura y entrenamiento

La cuantización deriva de Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parámetros totales con 3B activos, licencia Apache-2.0 y publicado por el equipo Qwen. Red Lite H7 no reentrena el modelo: reensambla tensores procedentes de Unsloth UD-IQ3_S (todos los tensores densos, expertos de layer 40, y gate/up de layers 0-4), ISTA-DASLab GSQ-RCO IQ3_S (experts de layers 0-39) y una cuantización propia IQ4_XS con importance matrix para gate/up de layers 34-39. La tabla de embeddings n-gram de la parte 2 es idéntica a la de Unsloth, en Q8_0.

El procedimiento de cuantización usa llama.cpp (commit 3a4d304 referenciado en la medición KL) y una importance matrix generada a partir de datos de código, aunque el autor indica que dicha importance matrix no aportó mejora y que el resultado es una mezcla general, no especializada en código. No se documentan los datos de entrenamiento originales del modelo base, ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés e italiano (según las pruebas de calidad reportadas).
- Razonamiento de tipo agente: el autor reporta evaluación con el agente `pi` sobre 10 tareas de código calificadas con tests ocultos, con resultados de 8/10 y 9/10 en dos ejecuciones.
- Razonamiento y generación de código (el caso de uso evaluado con mayor detalle en la model card).
- Multi-step reasoning en sesiones de agente mediante el servidor nativo de Red Lite.
- Decodificación especulativa con dos borradores MTP (multi-token prediction) en el runtime Red Lite (`redlite-qwen4 generate`), con 99 tok/s en una respuesta de código y 92 tok/s en una respuesta en italiano sobre un Apple M4 Max de 48 GB.
- Servidor compatible con API OpenAI en puerto 8080 vía `redlite serve --native`.
- Solo texto: no se incluye ni se ha probado un proyector de visión.
- Tool calling / function calling: no disponible en la documentación.
- Multilingüismo extendido: no disponible.

## Casos de uso

- Asistencia de programación en Mac local: el modelo puede ejecutarse vía `redlite serve --native` y exponerse como endpoint compatible con OpenAI, integrándose en plugins de editor o agentes CLI en equipos Apple Silicon de 48 GB, aprovechando la cuantización de 16,6 GB.
- Tareas de agente de código de varios pasos: el resultado de 8/10 y 9/10 en tareas con tests ocultos indica viabilidad para agentes que editan código y ejecutan pruebas, aunque el propio autor señala que la difference respecto a IQ3_S de ISTA-DASLab no es medible.
- Experimentación e investigación con llama.cpp: mediante `llama-server -m` con la parte 1 y la parte 2 en la misma carpeta, permite comparar calidad/tamaño frente a Unsloth UD-IQ3_XXS e ISTA-DASLab IQ3_S en tareas de código y prosa.
- Servidores conversacionales en entornos con VRAM/memoria unificada limitada: el modelo sirve como backend text-generation en un despliegue con API OpenAI-compatible para prototipos de chat y automatización.
- Evaluación de pipelines de cuantización mixta: útil para ingenieros que quieran reproducir la metodología del autor (mezcla de tensores entre cuantizaciones públicas + IQ4_XS con importance matrix) y validar KL divergence frente a Q8_0.
- Generación de código en pipelines offline con restricciones de huella de memoria: al ocupar 16,6 GB en el archivo del modelo, encaja en estaciones de trabajo con 48 GB de memoria unificada sin recurrir a GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). La model card reporta únicamente métricas de calidad de la cuantización (divergencia KL frente a Q8_0 de Unsloth) y velocidad:

| Métrica | ISTA-DASLab IQ3_S | Red Lite H7 | Unsloth UD-IQ3_XXS |
|---|---:|---:|---:|
| Tamaño parte 1 | 16,61 GB | 16,61 GB | 17,30 GB |
| KL code/agent sessions (101 chunks, ↓) | 0,113 | 0,089 | 0,081 |
| KL prose (51 chunks, ↓) | 0,118 | 0,095 | 0,080 |
| Chunks más cercanos que ISTA (código) | — | 90 de 101 | — |
| Tareas de agente (10 con tests ocultos) | 8, 8, 10, 7, 9 en cinco ejecuciones | 8 y 9 en dos ejecuciones | no disponible |

Velocidad: 99 tok/s en una respuesta de código y 92 tok/s en una respuesta en italiano con dos borradores MTP en `redlite-qwen4 generate`, sobre Apple M4 Max de 48 GB. Configuración de medición: llama.cpp 3a4d304, chunks de 512 tokens.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~16,6 GB (parte 1) + 11,5 GB (parte 2) cargados; el autor indica que funciona en Mac Apple Silicon con 48 GB y macOS 14 o posterior.
- GPU recomendadas: no disponibles para GPU dedicadas; el autor solo valida Apple M4 Max de 48 GB.
- Cabe en GPU consumer: no disponible. No hay pruebas documentadas en RTX 4090 ni similares.
- Opciones de despliegue: runtime Red Lite (`redlite serve --native`, `redlite-qwen4 generate`) y llama.cpp (`llama-server -m` con un build que soporte Qwen4). Otras opciones como Ollama, vLLM o TGI no se mencionan.
- Latencia y throughput: ~92-99 tok/s en Apple M4 Max de 48 GB en Red Lite native con dos borradores MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL code / prose) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RedLite-GGUF (H7) | 56,4B pesos / 3B activos | no disponible | 0,089 / 0,095 | Apache-2.0 | Hugging Face (alfodaniello), 16,6 GB parte 1 |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF (IQ3_S) | 56,4B / 3B activos | no disponible | 0,113 / 0,118 | Apache-2.0 | Hugging Face (ISTA-DASLab), 16,61 GB |
| Unsloth Qwen4-35B-A3B-GGUF (UD-IQ3_XXS) | 56,4B / 3B activos | no disponible | 0,081 / 0,080 | Apache-2.0 | Hugging Face (unsloth), 17,30 GB |

Recomendación del autor: si existe margen de 0,7 GB, usar Unsloth UD-IQ3_XXS, que mide mejor en KL; H7 se justifica cuando esos 0,7 GB son críticos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser derivado del base Qwen4-35B-A3B, hereda sus sesgos no evaluados.
- Riesgo de alucinación: no evaluado específicamente en esta cuantización.
- Contexto: la longitud de ventana no está indicada en la información disponible.
- Idioma: solo se validó en italiano e inglés; no hay evidencia de rendimiento multilingüe amplio.
- Sin visión: no incluye ni prueba proyector multimodal.
- La importance matrix empleada no mejora específicamente tareas de código; el modelo no está optimizado para código por encima de la mezcla general.
- Evaluación limitada: KL y tareas de agente probados en un único equipo (M4 Max 48 GB) y con muestras pequeñas (101 + 51 chunks); no hay benchmarks públicos.
- Licencia Apache-2.0 permite uso comercial, pero deben mantenerse las atribuciones de los modelos fuente (Qwen, Unsloth, ISTA-DASLab).
- La parte 2 (tabla n-gram) debe estar en la misma carpeta que la parte 1 para que llama-server funcione correctamente.

## Enlaces

- Repo Hugging Face: https://huggingface.co/alfodaniello/Qwen4-35B-A3B-RedLite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth UD-IQ3_XXS / UD-IQ3_S: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantización ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Runtime Red Lite: https://github.com/alfofire2/red-lite
- llama.cpp: https://github.com/ggml-org/llama.cpp

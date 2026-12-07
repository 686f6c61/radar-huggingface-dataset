# axsapronov/FRIDA-Embeddings-V2-2B-Legal-AWQ

## Resumen

FRIDA-Embeddings-V2-2B-Legal-AWQ es una cuantizacion AWQ W4A16 del modelo de embeddings densos axsapronov/FRIDA-Embeddings-V2-2B-Legal, un fine-tune con LoRA de ai-forever/FRIDA-Embeddings-V2-2B especializado en recuperacion de informacion juridica rusa. El artefacto lo publica el propio autor del fine-tune, axsapronov, y su unico proposito es servir el modelo con vLLM mediante continuous batching, reduciendo el peso en disco y VRAM de 4,2 GB (bf16) a 1,73 GB. No introduce ninguna mejora de calidad respecto al checkpoint original: la arquitectura, los datos de entrenamiento y los resultados son los de la version densa en bf16.

El modelo resuelve un problema concreto: desplegar un encoder de 1.881.825.088 parametros para busqueda semantica y RAG sobre corpus legales rusos en GPUs de consumo (se reporta un throughput aproximado de 50 documentos por segundo en una RTX 3090). Genera vectores densos de 2048 dimensiones con normalizacion L2 y soporta truncado Matryoshka, lo que permite emplear subvectores de menor dimension si se necesita ahorrar espacio en el indice vectorial.

Es relevante ahora porque el ecosistema de embeddings juridicos en ruso esta dominado por alternativas multilingues genericas (bge-m3-russian-legal) o por modelos base sin ajuste de dominio; este fine-tune mejora de forma consistente en los cinco conjuntos de recuperacion evaluados, aunque con deltas moderadas y sin pruebas de significancia estadistica. La licencia MIT facilita su integracion comercial, aunque conviene revisar las condiciones de los corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso con backbone qwen3_5 (tag de Hugging Face); rama token/multivector congelada |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento y validacion; el servidor vLLM lo eleva a 4096 |
| Tipos de cuantizacion | AWQ W4A16 (pesos de 4 bits, activaciones de 16 bits); existe tambien version GGUF Q8_0 y bf16 densa |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors con compressed-tensors (AWQ); libreria vLLM |

## Arquitectura y entrenamiento

El modelo base es un encoder denso derivado de la familia qwen3_5, ajustado mediante LoRA sobre ai-forever/FRIDA-Embeddings-V2-2B. La variante Legal incorpora una rama densa fine-tuneada y una rama token/multivector que permanece congelada. El vector de salida es denso de 2048 dimensiones con normalizacion L2, y hereda la capacidad de truncado Matryoshka de la familia FRIDA, de modo que se pueden extraer embeddings de dimension inferior sin reentrenar. Esta version AWQ comprime unicamente los pesos de la rama densa a 4 bits, manteniendo las activaciones en 16 bits.

El entrenamiento se realizo sobre cuatro corpus juridicos rusos: irlspbru/RusLawOD (legislacion), kamjke/federal-general-courts-ru (resoluciones de tribunales federales), Alexey5676/russian-supreme-court-plenum-acts (actos plenarios del Tribunal Supremo) y letitbE/russian-legal-contradiction-benchmark (pares de contradiccion juridica). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos deben consultarse en la ficha de la version densa. La innovacion tecnica destacable es el empaquetado para vLLM con un plugin propio (frida_embeddings_v2) que registra el modo de atencion de prefill y habilita el batching continuo para cargas de extraccion de caracteristicas.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion densa (retrieval), no generacion de texto libre.
- Extraccion de caracteristicas (pipeline feature-extraction) con vectores de 2048 dimensiones normalizados en L2.
- Truncado Matryoshka: permite usar subvectores de menor dimension manteniendo calidad razonable, util para indices vectoriales con restricciones de memoria.
- Recuperacion bilingue ruso-ingles, con especializacion en terminologia y estructura del derecho ruso.
- Servicio de alto rendimiento mediante vLLM con continuous batching, adecuado para peticiones concurrentes de embedding.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un encoder, no un modelo generativo.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- RAG sobre legislacion rusa: indexar el corpus RusLawOD y recuperar articulos relevantes para alimentar un LLM generativo; el modelo esta ajustado especificamente sobre este corpus y supera al baseline en nDCG@10 (65,1 frente a 54,5).
- Asistente juridico en produccion: es el formato de servicio del asistente LawIQ ("Усидчивый Юрист"), donde el continuous batching de vLLM permite atender consultas concurrentes con ~50 documentos por segundo en una RTX 3090.
- Busqueda de jurisprudencia: recuperar actos plenarios del Tribunal Supremo y resoluciones de tribunales federales a partir de consultas en lenguaje natural, gracias al ajuste sobre kamjke/federal-general-courts-ru y Alexey5676/russian-supreme-court-plenum-acts.
- Deteccion de precision normativa: localizar la combinacion exacta de articulo y parte citada en un texto legal (conjunto norm-precision), util para validacion de citas en escritos juridicos.
- Deduplicacion y agrupacion de documentos legales: usar los embeddings para clustering de resoluciones similares o para detectar contradicciones entre normativas (dataset letitbE/russian-legal-contradiction-benchmark).
- Busqueda semantica en portales legales: desplegar un motor de busqueda sobre grandes volumenes de documentos con un indice vectorial de 2048 dimensiones, reducible mediante truncado Matryoshka si el almacenamiento es limitado.
- Filtrado previo en pipelines de revision contractual: recuperar clausulas potencialmente relevantes antes de pasarlas a un modelo generativo, reduciendo el coste de inferencia del LLM.

## Benchmarks y rendimiento

Los resultados se obtuvieron sobre el checkpoint bf16 de la version densa; la delta introducida por la cuantizacion AWQ no se midio por separado. Metricas Recall@5 / nDCG@10 (%).

| Modelo | plenum (271/13.597) | parlorsky (22/9.162) | MIRACL-ru (100/219.114) | norm-precision (204/2.765) | RusLawOD (4.951/43.399) |
|---|---|---|---|---|---|
| bge-m3-russian-legal (baseline) | 30,3 / 24,8 | 1,2 / 75,4 | 16,4 / 30,7 | 56,4 / 48,8 | 43,5 / 54,5 |
| FRIDA-V2-2B out-of-box | 40,2 / 35,7 | 1,1 / 75,6 | 6,0 / 11,2 | 66,7 / 57,6 | 50,6 / 64,1 |
| FRIDA-Embeddings-V2-2B-Legal (bf16) | 42,1 / 35,5 | 1,2 / 79,3 | 6,1 / 12,4 | 68,6 / 59,3 | 51,8 / 65,1 |

Advertencia del autor: las diferencias entre modelos (1-4 puntos porcentuales) no se sometieron a pruebas de significancia (bootstrap emparejado o permutacion) ni incluyen intervalos de confianza; con n pequenas (parlorsky 22, MIRACL-ru 100) parte de las deltas puede estar dentro del ruido. El rendimiento en MIRACL-ru cae notablemente respecto al baseline, lo que sugiere cierto olvido de capacidades generales tras el fine-tune juridico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,73 GB de pesos en AWQ W4A16, mas overhead de activaciones y cache KV de vLLM; en la practica cabe holgadamente en GPUs de 8 GB o mas.
- GPU recomendadas: RTX 3090 (medida por el autor, ~50 documentos por segundo), A100, H100 o L40S para mayor concurrencia; cualquier GPU Ampere o superior con soporte de kernels AWQ.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: vLLM es el runtime objetivo y requiere la imagen con el plugin frida_embeddings_v2 y la variable VLLM_PLUGINS configurada; para llama.cpp existe la variante GGUF Q8_0 del mismo autor.
- Latencia y throughput: ~50 documentos por segundo en una RTX 3090 dedicada con continuous batching; no se publican cifras de latencia por peticion ni de otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RusLawOD nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B-Legal-AWQ | 1.881.825.088 | 1024 entrenamiento / 4096 en vLLM | 65,1 (heredado del bf16) | MIT | Hugging Face, vLLM |
| FRIDA-Embeddings-V2-2B-Legal (bf16) | 1.881.825.088 | 1024 / 4096 | 65,1 | MIT | Hugging Face |
| ai-forever/FRIDA-Embeddings-V2-2B | no disponible | no disponible | 64,1 | no disponible | Hugging Face |
| Roflmax/bge-m3-russian-legal | no disponible | no disponible | 54,5 | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de otros encoders juridicos rusos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion AWQ puede degradar ligeramente la calidad de recuperacion; el autor no midio la delta respecto al bf16, por lo que se desconoce el impacto real.
- El modelo esta entrenado y validado con contexto de 1024 tokens; aunque vLLM permita 4096, no hay garantia de calidad en secuencias mas largas.
- Rendimiento degradado en dominios generales: en MIRACL-ru el nDCG@10 cae a 12,4 frente a 30,7 del baseline, indicativo de olvido catastrofico parcial.
- Sesgos conocidos: no se documentan analisis de sesgo; el entrenamiento sobre jurisprudencia rusa puede heredar sesgos del sistema judicial y de la seleccion de corpus.
- Riesgo de alucinacion no aplica directamente (es un encoder), pero la recuperacion puede devolver documentos irrelevantes, especialmente con consultas cortas o ambiguas.
- Las deltas de rendimiento frente a alternativas no estan validadas estadisticamente; no deben tratarse como diferencias concluyentes.
- La licencia MIT cubre los pesos, pero la procedencia y condiciones de los corpus de entrenamiento (RusLawOD, resoluciones judiciales, etc.) deben verificarse para uso comercial.
- El despliegue con vLLM exige una imagen concreta con plugin propietario (nexus.codeontime.ru/paddlex-vllm:latest); sin el plugin, el modelo no arranca correctamente.
- Soporte limitado a ruso e ingles; no se recomienda para otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-AWQ
- Modelo base denso bf16: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal
- Variante GGUF Q8_0: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-GGUF
- Modelo original de ai-forever: https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B
- vLLM: https://www.vllm.ai/
- Asistente juridico LawIQ: https://lawiq.ru/
- Dataset RusLawOD: https://huggingface.co/datasets/irlspbru/RusLawOD
- Dataset de tribunales federales: https://huggingface.co/datasets/kamjke/federal-general-courts-ru
- Dataset de actos plenarios del Tribunal Supremo: https://huggingface.co/datasets/Alexey5676/russian-supreme-court-plenum-acts
- Dataset de contradicciones juridicas: https://huggingface.co/datasets/letitbE/russian-legal-contradiction-benchmark

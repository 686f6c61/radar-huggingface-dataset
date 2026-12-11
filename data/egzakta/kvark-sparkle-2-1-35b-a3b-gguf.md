# Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.1-35B-A3B-GGUF es la distribucion en formato GGUF del modelo Kvark-Sparkle-2.1-35B-A3B, desarrollado por Egzakta. Se trata de un ajuste fino del checkpoint Qwen4-35B-A3B (revision `849378c8db0d4537b7c6731738147378729d8920`) que incorpora la cabeza de decodificacion especulativa MTP=3 publicada por Qwen el 8 de diciembre. El objetivo declarado es mantener la precision del modelo base reduciendo el numero de tokens de razonamiento: un 32 % menos de media y un 42 % menos en la mediana por problema, segun la model card.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y aproximadamente 3B activos por token, orientado a agentes de programacion, razonamiento eficiente y tareas multimodales de imagen y texto. Esta version GGUF esta pensada para inferencia local con llama.cpp, Ollama y LM Studio, e incluye cuantizaciones desde IQ4_XS hasta BF16, todas con la cabeza MTP de borrador integrada y calibradas con una importance matrix.

La relevancia actual reside en que permite ejecutar un MoE de 35B con capacidades de razonamiento y vision en hardware de 24 a 32 GB de VRAM o memoria unificada, manteniendo la decodificacion especulativa nativa y un coste de razonamiento reducido. El repositorio acumula 7.581 descargas y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B con cabeza MTP de borrador |
| Parametros totales | 56.376.690.560 (~56,4B en safetensors del modelo base; 35B nominales segun nomenclatura) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 65.536 tokens (configuracion recomendada en LM Studio y llama-server) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16; capas sensibles en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision `mmproj` en F16 |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen4-35B-A3B, un transformer con capas de mezcla de expertos que activa aproximadamente 3B parametros por token sobre un total nominal de 35B. Sobre esa base, Egzakta aplica un ajuste fino orientado a razonamiento eficiente, cuyo resultado es el checkpoint `Egzakta/Kvark-Sparkle-2.1-35B-A3B`. La version GGUF incorpora ademas la cabeza de decodificacion especulativa MTP (multi-token prediction) con `n_max = 3`, procedente de la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen.

La innovacion tecnica principal es la combinacion de esa cabeza MTP de borrador con un ajuste que reduce la verbosidad del modo de razonamiento. Segun la model card, esto se traduce en un 32 % menos de tokens de pensamiento de media y un 42 % menos en la mediana por problema, manteniendo la precision del modelo base (78,6 % frente a 78,4 % en 1.632 problemas). Las cuantizaciones se generan con una importance matrix (`imatrix.gguf`, 0,4 GB) que conserva las capas sensibles en BF16 y Q8_0, y la tabla de embeddings por capa permanece mapeada en memoria fuera de la VRAM de la GPU. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset del ajuste fino.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito, desactivable mediante `--reasoning off` o `reasoning_effort`.
- Razonamiento eficiente: menos tokens de pensamiento con precision equivalente al modelo base Qwen4-35B-A3B.
- Programacion y agentes de codigo: etiquetado como `coding-agents`, con resultados medidos en OpenCode y Pi.
- Entrada multimodal imagen-texto mediante el proyector `mmproj-Kvark-Sparkle-2.1-35B-A3B-F16.gguf`.
- Decodificacion especulativa nativa con cabeza MTP de borrador (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Compatibilidad con endpoints (`endpoints_compatible`) y uso conversacional multi-turno.
- Soporte de contexto largo de hasta 65.536 tokens.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agentes de programacion autonoma: el modelo esta calibrado para OpenCode y Pi, con resultados de 8/8 aplicaciones completadas frente a 5/8 del base en OpenCode, y un 40 % menos de coste en OpenRouter, lo que lo hace adecuado para pipelines de generacion y refactorizacion de codigo con varios pasos.
- Asistencia de codigo en local: con Q4_K_M (33,4 GB) cabe en equipos de 24 a 32 GB de VRAM o memoria unificada, permitiendo autocompletado y explicacion de codigo sin depender de la nube.
- Razonamiento con presupuesto de tokens ajustado: al reducir un 32 % los tokens de pensamiento, encaja en entornos con latencia o coste por token restrictivos, como APIs internas o agentes con muchas llamadas.
- Analisis de imagenes y documentos: combinando los pesos con el proyector `mmproj` en F16 se pueden procesar capturas, diagramas o interfaces para tareas de descripcion y extraccion.
- Chat conversacional de contexto largo: la ventana de 65.536 tokens permite mantener conversaciones multi-turno o analizar repositorios y documentos extensos en una sola sesion.
- Despliegue en estaciones de trabajo con llama.cpp u Ollama: el formato GGUF y la integracion con `llama-server` permiten servir el modelo en local con cuantizacion de KV cache en `q8_0`.
- Evaluacion e investigacion de decodificacion especulativa: la cabeza MTP integrada sirve como banco de pruebas para medir aceleraciones de inferencia en MoE.

## Benchmarks y rendimiento

Los datos publicados en la model card (medidos sobre los pesos FP8) comparan el modelo con Qwen4-35B-A3B:

| Metrica | Kvark-Sparkle-2.1 | Qwen4-35B-A3B |
|---|---|---|
| Precision (1.632 problemas) | 78,6 % | 78,4 % |
| Tokens de pensamiento (media) | -32 % | referencia |
| Tokens de pensamiento (mediana por problema) | -42 % | referencia |
| Velocidad en Pi (8 apps) | 2,01x | referencia |
| Coste OpenRouter en Pi | -36 % | referencia |
| Velocidad en OpenCode (3 repos Python) | 1,40x | referencia |
| Coste OpenRouter en OpenCode | -39 % | referencia |
| Apps completadas en OpenCode (8 apps) | 8/8 | 5/8 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- IQ4_XS (32,4 GB): footprint minimo, aproximadamente 24 GB de VRAM o memoria unificada.
- Q4_K_M (33,4 GB, recomendado): 24 a 32 GB de VRAM o memoria unificada; opcion practica para RTX 4090 (24 GB) con offload parcial o para equipos Apple con memoria unificada de 32 GB.
- Q5_K_M (37,5 GB): 32 a 48 GB de VRAM.
- Q6_K (41,9 GB): 48 GB o mas.
- Q8_0 (49,9 GB, dos shards): 64 GB o mas, cercano a BF16 y FP8.
- BF16 (112,8 GB, cuatro shards): referencia sin perdida, requiere multiples GPU de 80 GB o similar.
- Proyector de vision: `mmproj-Kvark-Sparkle-2.1-35B-A3B-F16.gguf`, 0,9 GB adicionales.
- Despliegue: llama.cpp (build con soporte `qwen4exp`, PR #33626 o posterior), Ollama (`ollama run hf.co/...`) y LM Studio (contexto 65.536, temperature 1.0, top_p 0.95, top_k 20).
- Optimizaciones: cuantizacion de KV cache con `-ctk q8_0 -ctv q8_0`; la cache FP8 no esta soportada por `qwen4exp`.
- Throughput y latencia: la model card reporta aceleraciones de 2,01x en Pi y 1,40x en OpenCode frente al base, atribuidas a la cabeza MTP y a la reduccion de tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (1.632 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B | 35B nominales, ~3B activos | 65.536 | 78,6 % | Apache 2.0 | GGUF, FP8, LoRA |
| Qwen4-35B-A3B | 35B nominales, ~3B activos | no disponible | 78,4 % | no disponible | checkpoint base |
| Kvark-Sparkle-2.1-35B-A3B-LoRA | adaptador de 60 MB sobre Qwen4 | heredado del base | equivalente al ajuste | Apache 2.0 | GGUF LoRA |

La comparativa se limita al modelo base y al adaptador LoRA del mismo autor, ya que la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. El adaptador LoRA permite reutilizar un GGUF de Qwen4-35B-A3B ya descargado aplicando `--lora`, evitando duplicar los pesos completos.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de factualidad.
- No se detallan sesgos conocidos ni la composicion del dataset de ajuste fino, lo que dificulta auditar el comportamiento en dominios sensibles.
- Requiere un build de llama.cpp con soporte `qwen4exp` (PR #33626 o posterior); versiones anteriores no cargaran el modelo correctamente.
- La cache KV en FP8 no esta soportada; debe usarse `q8_0` si se cuantiza la cache.
- El modelo base declara 56,4B parametros reales en safetensors frente a los 35B nominales de la nomenclatura, lo que puede confundir el calculo de requisitos de memoria.
- Las cifras de rendimiento y ahorro de coste provienen de la model card del autor y se midieron sobre pesos FP8, no sobre las cuantizaciones GGUF.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint Qwen4 subyacente antes de desplegar en produccion.
- El repositorio ocupa 521,6 GB, por lo que la descarga completa de todos los formatos no es practica; se recomienda descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Pesos FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8
- Adaptador LoRA: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- Checkpoint Qwen de origen: `Qwen/Qwen4-35B-A3B`, revision `849378c8db0d4537b7c6731738147378729d8920`
- Cabeza MTP de Qwen, revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`
- PR de llama.cpp con soporte `qwen4exp`: #33626

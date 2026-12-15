# Jiunsong/SuperQwen4-35B-GGUF

## Resumen

SuperQwen4-35B-GGUF es un derivado multimodal de Qwen4-35B-A3B, un modelo Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario Jiunsong. Sobre los pesos originales se aplico un proceso de post-entrenamiento en tres fases (abliteration de rango uno, SFT con LoRA de rango 8 y RL con policy gradient de grupo) y se convirtio a formato GGUF para su uso con llama.cpp. El modelo esta orientado a respuestas compactas en ingles y coreano, fragmentos de codigo y salida estructurada, e incluye soporte de vision mediante un proyector de imagenes separado.

El checkpoint incorpora, ademas del cuerpo principal de 35B, una tabla de embeddings n-gram de aproximadamente 20B parametros y un modulo MTP (multi-token prediction) de 2B, lo que eleva el total de pesos a unos 55.518 millones de parametros segun los metadatos del Hub. Se distribuyen tres builds (BF16, Q8_0 y Q4_K_M), cada uno dividido en tres shards. La licencia es Apache 2.0 heredada del modelo base.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning comunitario de bajo coste (realizado en una unica NVIDIA DGX Spark GB10) con evaluaciones muy acotadas: los diagnosticos sinteticos publicados no demuestran mejoras en capacidad general ni en tasa de rechazo, lo que conviene tener en cuenta antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con capas de atencion, expertos, PLE (per-layer embedding), hyper-connection y normalizacion; modulo MTP adicional |
| Parametros totales | 35B en el cuerpo principal; ~55.518.065.792 en el checkpoint completo (incluye tabla n-gram de ~20B y modulo MTP de ~2B) |
| Parametros activos | 3B (segun la model card: "35B parameters (3B activated)") |
| Longitud de contexto | No disponible como especificacion oficial; los chequeos del autor usaron 4.096 tokens |
| Tipos de cuantizacion | BF16, Q8_0 y Q4_K_M (esta ultima con Q5_0 para el embedding por capa y F16 para la convolucion estrecha) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards por build) + mmproj BF16 opcional para vision (0,90 GB) + MTP draft opcional (3,76 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, al que este derivado anade una tabla de embeddings n-gram de ~20B y un modulo MTP de ~2B para decodificacion especulativa (aunque el autor indica que la decodificacion especulativa no fue probada). El proceso de post-entrenamiento se ejecuto en tres etapas:

1. **Abliteration de rango uno**: se usaron activaciones emparejadas de 842 pares OBLITERATUS existentes y se editaron las salidas de atencion y de expertos en ocho capas de texto. El autor advierte que esto puede reducir los rechazos a peticiones inapropiadas y que no se ha establecido ninguna tasa de rechazo ni garantia de seguridad.
2. **SFT**: 288 ejemplos sinteticos, 48 pasos de optimizador, LoRA de rango 8 con alpha 16 sobre 26 proyecciones de las ultimas ocho capas. AdamW con weight decay cero, batch 6, learning rate 0,00012 y 1.253.376 parametros entrenables.
3. **RL**: 192 tareas aritmeticas generadas de cuatro opciones (A/B/C/D), policy gradient de grupo con 16 muestras por tarea, recompensa por correccion exacta. Batch 8, learning rate 0,000025, temperatura 1,4, 24 actualizaciones por epoca. Se selecciono la primera epoca (33/64 frente a 31/64 en la componente de eleccion).

El merge modifico 44 de 1.466 tensores; los tensores de vision, MTP, PLE, routing, hyper-connection y normalizacion se preservaron intactos. El corpus emparejado coincide con el SHA-256 publicado para SuperQwen3.8 Flash Next, pero los datos sinteticos de SFT y RL se generaron para esta ejecucion y el autor aclara que no es una replica exacta del pipeline anterior.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, con preferencia por respuestas compactas.
- Generacion de codigo y salida estructurada (JSON, respuestas de formato controlado).
- Razonamiento multimodal imagen-texto: acepta imagenes mediante el proyector mmproj BF16 separado (0,90 GB). El chequeo del autor identifica un color solido.
- Tool calling / function calling: soportado; el chequeo del autor inspecciona una llamada de clima sin ejecutarla.
- Capacidades de agentes y razonamiento multi-paso: no verificadas de forma explicita en la informacion disponible.
- Modo de razonamiento desactivable (`--reasoning off` en llama.cpp); etiquetas think mencionadas en el ecosistema Qwen.
- Decodificacion especulativa mediante modulo MTP exportado (3,76 GB), aunque no probada.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos.

## Casos de uso

- **Asistente conversacional en ingles y coreano**: el modelo puede gestionar dialogos multi-turno con contexto de al menos 4.096 tokens (limite usado en los chequeos), adecuado para atencion al cliente en esos dos idiomas.
- **Generacion de codigo y snippets**: orientado explicitamente a fragmentos de codigo; puede integrarse en editores o pipelines de revision con salida compacta.
- **Salida estructurada y extraccion de datos**: el autor destaca JSON y formatos controlados; util para extraccion de campos desde texto o imagenes (facturas, formularios) con el proyector de vision.
- **Clasificacion y respuesta a preguntas de opcion multiple**: el RL se entreno especificamente con tareas aritmeticas de cuatro opciones, por lo que el modelo es razonable para tareas de seleccion A/B/C/D.
- **Despliegue local en hardware de consumo o estacion de trabajo**: el build Q4_K_M (35,53 GB) cabe en GPUs de 48 GB o en configuraciones con offload a CPU via llama.cpp, lo que permite prototipado sin infraestructura cloud.
- **Pipelines de agentes con tool calling**: el soporte de function calling verificado permite integrarlo en flujos que consulten APIs externas (clima, busquedas, bases de datos) mediante llama-server.
- **Procesamiento de imagenes con descripcion textual**: el pipeline image-text-to-text permite tareas de captioning o VQA simple usando el mmproj BF16.

## Benchmarks y rendimiento

Los unicos datos publicados son diagnosticos sinteticos del autor, no benchmarks estandar:

| Build | Pesos principales | Respuestas cortas | Tareas dirigidas | Suite de capacidad previa | Tool call | Vision |
|---|---:|---:|---:|---:|---|---|
| BF16 | 111,09 GB | 11/12 | 24/24 | 8/8 | pass | pass |
| Q8_0 | 59,08 GB | 11/12 | 24/24 | 8/8 | pass | pass |
| Q4_K_M | 35,53 GB | 11/12 | 23/24 | 8/8 | pass | pass |

Comparativa padre frente a BF16 fusionado en diagnosticos sinteticos held-out:

| Diagnostico | Padre | BF16 fusionado |
|---|---:|---:|
| Tokens siguientes correctos (60 respuestas) | 666/791 | 783/791 |
| NLL media de respuesta | 0,8517 | 0,0348 |
| Precision de opcion multiple (80 preguntas) | 46/80 | 46/80 |

Notas del autor: todos los builds devolvieron `x = 4` en lugar de `4` en una respuesta corta (error de formato); Q4_K_M anadio una explicacion a una respuesta dirigida de solo digitos. No se observo mejora en precision de opcion multiple held-out. Los chequeos se hicieron con llama.cpp en commit 9aeaa889, contexto 4.096, temperatura 0 y razonamiento desactivado. El autor advierte que estos diagnosticos pequenos no establecen mejoras generales de benchmark. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: BF16 ~111 GB; Q8_0 ~59 GB; Q4_K_M ~35,5 GB. Sumar 0,90 GB para el proyector de vision y 3,76 GB si se usa el MTP draft.
- **GPU recomendadas**: para BF16, configuraciones multi-GPU (2x H100 80GB o 4x A100 40GB); para Q8_0, una H100 80GB o A100 80GB; para Q4_K_M, una A6000 48GB, L40S 48GB o RTX 6000 Ada 48GB.
- **Consumer GPU**: Q4_K_M no cabe en GPUs de 24 GB (RTX 4090, 3090) sin offload parcial a CPU o cuantizacion adicional no publicada. El autor lo ejecuto en una NVIDIA DGX Spark GB10 (memoria unificada).
- **Opciones de despliegue**: llama.cpp (llama-server, `--load-mode mmap --lazy-mode on`), y por compatibilidad GGUF, Ollama y otros runners basados en llama.cpp. vLLM y TGI no estan indicados en la informacion disponible.
- **Latencia y throughput**: no disponibles. El autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SuperQwen4-35B-GGUF | 35B (3B activos) + ~22B extra | no disponible (chequeos a 4K) | Apache 2.0 | GGUF en HF | Derivado abliterated con SFT y RL; multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache 2.0 | Pesos originales en HF | Modelo padre sin abliteration ni tuning |
| SuperGemma-4-12b-abliterated | 12B | no disponible | no disponible | HF | Enfoque de post-entrenamiento precedente del mismo autor; menor tamano |
| SuperQwen3.8-Flash-Next-abliterated | no disponible | no disponible | no disponible | HF | Corpus emparejado compartido con este modelo |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B con 3B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- **Abliteration sin garantias de seguridad**: el autor indica explicitamente que puede reducir rechazos a peticiones inapropiadas y que no se ha establecido tasa de rechazo ni garantia alguna. No apto para despliegues que requieran filtros de contenido estrictos sin capa adicional.
- **Riesgo de alucinacion**: no evaluado. Los diagnosticos sinteticos no miden factualidad en texto abierto.
- **Sin mejora demostrada en capacidad general**: la precision de opcion multiple held-out fue identica al padre (46/80). El RL se limito a tareas aritmeticas de cuatro opciones, por lo que no hay evidencia de mejora en razonamiento abierto.
- **Errores de formato**: todos los builds fallaron en al menos una respuesta corta (devolvieron `x = 4` en lugar de `4`), lo que indica fragilidad en instrucciones de formato estricto.
- **Idiomas**: solo ingles y coreano declarados; el rendimiento en castellano no esta verificado.
- **Contexto**: no se publica longitud de contexto oficial; los chequeos se hicieron a 4.096 tokens, muy por debajo de lo habitual en modelos de esta generacion.
- **Decodificacion especulativa no probada**: el modulo MTP se exporto y verifico estructuralmente, pero su uso en produccion no esta validado.
- **Tamano del repo**: 210,4 GB totales; descargar el build BF16 requiere infraestructura significativa.
- **Licencia**: Apache 2.0 permite uso comercial, pero la abliteration puede afectar el cumplimiento de politicas de contenido del despliegue.
- **Reproducibilidad**: el autor aclara que no es una replica exacta del pipeline anterior y que los datos sinteticos se generaron para esta ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/Jiunsong/SuperQwen4-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Enfoque de post-entrenamiento precedente: https://huggingface.co/Jiunsong/SuperGemma-4-12b-abliterated
- Modelo con corpus emparejado: https://huggingface.co/Jiunsong/SuperQwen3.8-Flash-Next-abliterated
- llama.cpp (commit usado en los chequeos): https://github.com/ggml-org/llama.cpp/tree/9aeaa889c6f6b1bb8073a4788c76b139de9229eb

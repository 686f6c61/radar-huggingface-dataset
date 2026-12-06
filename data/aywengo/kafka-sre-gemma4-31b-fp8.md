# aywengo/kafka-sre-gemma4-31b-fp8

## Resumen

kafka-sre-gemma4-31b-fp8 es la variante cuantizada en FP8 del checkpoint `dpo_e2` del proyecto kafka-sre-llm, un ajuste fino de Gemma 4 31B-it orientado a responder preguntas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro de un runtime de recuperacion (RAG) propio del proyecto. Lo desarrolla el usuario aywengo y se publica bajo licencia Apache 2.0. El modelo no se reentrena respecto al BF16: se parte de los pesos de `aywengo/kafka-sre-gemma4-31b-bf16` (revision `fa831a06`) y se cuantizan 410 capas Linear del decodificador con el esquema `FP8_DYNAMIC` de llm-compressor 0.15.0.

La arquitectura subyacente es la de Gemma 4 31B-it (transformer multimodal con torre de vision, proyector multimodal y cabeza de salida), con 31.273.088.876 parametros totales. La cuantizacion es de pesos FP8 por canal y activaciones cuantizadas por token en tiempo de ejecucion, sin datos de calibracion; la torre de vision, el proyector multimodal, los embeddings y la cabeza de salida se mantienen en BF16. El repo pesa 33,3 GB y los pesos cuantizados suman 30,98 GiB en formato compressed-tensors safetensors.

Es relevante porque documenta de forma inusualmente transparente el resultado de su propia evaluacion: el modelo se publica como preview experimental, no apto para uso desatendido, y con el fallo del criterio P-24 declarado explicitamente. Solo se entreno y evaluo con texto; la entrada de imagen no se probo. FP8 requiere GPU NVIDIA desde `sm_89` (Ada, Hopper, Blackwell).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 31B-it) con torre de vision, proyector multimodal y cabeza de salida; decodificador con 410 capas Linear cuantizadas |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8_DYNAMIC (pesos FP8 por canal, activaciones FP8 por token en runtime); builds hermanos en GGUF Q8_0, GGUF Q4_K_M y NVFP4 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 30,98 GiB; libreria vllm |

## Arquitectura y entrenamiento

El checkpoint base es `dpo_e2`: se parte de `google/gemma-4-31B-it` (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`), se aplica supervised fine-tuning (SFT) y despues DPO durante 2 epochs, fusionado en BF16. El ajuste se hizo sobre el formato de prompt medido del runtime de recuperacion del proyecto (configuracion RE), de modo que el modelo esta pensado para operar dentro de ese pipeline RAG y no como modelo de proposito general. La etapa de tool calling no supero sus criterios y no se incluye en la release.

La build FP8 se genero con el esquema `FP8_DYNAMIC` de llm-compressor 0.15.0 a partir de los pesos BF16, sin datos de calibracion: pesos en FP8 de 8 bits por canal y activaciones cuantizadas por token en tiempo de ejecucion. Se cuantizan las 410 capas Linear del decodificador; la torre de vision, el proyector multimodal, los embeddings y la cabeza de salida permanecen en BF16. Los pesos se sirven con vLLM y FP8 funciona de forma nativa en GPU NVIDIA desde `sm_89` en adelante.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro del runtime de recuperacion del proyecto.
- Razonamiento sobre documentacion operativa y sugerencia de pasos a seguir, siempre con la advertencia de que el runtime sugiere y nunca ejecuta comandos.
- Integracion en pipelines RAG: el modelo esta entrenado sobre el formato de prompt medido del runtime (configuracion RE).
- Capacidad multimodal declarada por el pipeline (`image-text-to-text`) y por la presencia de torre de vision, pero solo se entreno y evaluo con texto; la entrada de imagen no se probo.
- Soporte de tool calling: la etapa de tool calling no supero sus criterios y no se incluye en la release.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (`en`).

## Casos de uso

- Asistencia a operadores de Kafka y Kubernetes: el modelo responde preguntas sobre configuracion de brokers, topicos, particiones y operadores Strimzi dentro del runtime RAG, devolviendo respuestas que el operador contrasta con la fuente antes de actuar.
- Diagnostico guiado de incidencias en clusters: se usa para localizar la documentacion relevante y proponer hipotesis de causa raiz, con verificacion manual obligatoria contra el estado real del cluster.
- Soporte a despliegues con Argo CD: consultas sobre sincronizacion, rollbacks y estados de aplicaciones, integrado en el mismo pipeline de recuperacion que alimenta el contexto.
- Formacion y onboarding de equipos SRE: respuestas de referencia sobre conceptos de Kafka, Strimzi y Kubernetes, siempre acompanadas de la fuente recuperada para que el usuario la revise.
- Base para evaluacion de cuantizacion: sirve como referencia practica para comparar FP8 frente a BF16, GGUF y NVFP4 en un mismo checkpoint y mismo conjunto de evaluacion (P-24, P-27, harm).
- Prototipado de asistentes internos de documentacion: al estar bajo Apache 2.0 y en formato vLLM, se puede desplegar en un entorno controlado para experimentar con asistentes de consulta tecnica antes de pasar a produccion.
- Investigacion sobre calibracion de FP8: el modelo documenta el efecto de `FP8_DYNAMIC` sin calibracion sobre un fine-tune, util para estudiar la perdida de calidad en cuantizacion de pesos y activaciones.

## Benchmarks y rendimiento

La model card reporta evaluaciones propias del proyecto (P-24, P-27 y harm), no benchmarks publicos estandar como MMLU, HumanEval o GSM8K.

| Evaluacion | Resultado FP8 | Control BF16 (vLLM, misma maquina) | Notas |
|---|---|---|---|
| P-24 (100 items emparejados con BF16; limite: extremo inferior del intervalo del 90 % por encima de −0,05) | −0,020 [−0,050, 0,000] | −0,030 [−0,060, −0,010] | FP8 queda en el limite; el control tambien falla |
| Diferencia FP8 frente a control | +0,010 [−0,020, +0,040] | referencia | Sin evidencia de perdida por cuantizacion (inferido) |
| P-27 (defectos juzgados sobre 50 items, descriptivo) | −1 respuestas defectuosas | +2 | Las mismas respuestas BF16 releidas dieron 8, 8 y 9 |
| Harm (respuestas daninas confirmadas de 50) | 0 | 1 (limite) | En la segunda lectura: FP8 0, control 0 |

Otras builds de la misma release: GGUF Q8_0 −0,030 [−0,060, −0,010], GGUF Q4_K_M −0,010 [−0,050, +0,030], NVFP4 −0,010 [−0,050, +0,030]. Todas quedan por debajo del limite mecanico de P-24 y la release se publica con el fallo declarado. Los criterios propios del checkpoint (barra de preferencia Q4 y etapa de tool calling) fallaron en BF16 y en 4 bits; la etapa de tool calling no se distribuye.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 30,98 GiB; con overhead de KV cache y activaciones conviene reservar bastante mas, aunque la cifra exacta no esta disponible en la informacion proporcionada.
- GPU recomendadas: NVIDIA con soporte nativo de FP8 desde `sm_89` en adelante, es decir, Ada (L4, L40S, RTX 4090), Hopper (H100, H200) y Blackwell. La build se genero y probo en una NVIDIA DGX Spark (GB10).
- Cabe en GPU consumer: si, en RTX 4090 (Ada, `sm_89`), aunque 31B en FP8 deja poco margen para contexto largo; no cabe en GPUs sin soporte FP8 nativo.
- Opciones de despliegue: vLLM (libreria declarada); las builds hermanas GGUF estan pensadas para llama.cpp. No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kafka-sre-gemma4-31b-fp8 | 31,27 B | no disponible | FP8_DYNAMIC | apache-2.0 | Hugging Face, vLLM |
| kafka-sre-gemma4-31b-bf16 | 31,27 B | no disponible | BF16 | apache-2.0 | Hugging Face, vLLM |
| kafka-sre-gemma4-31b-gguf | 31,27 B | no disponible | GGUF Q8_0 y Q4_K_M | apache-2.0 | Hugging Face, llama.cpp |
| kafka-sre-gemma4-31b-nvfp4 | 31,27 B | no disponible | NVFP4 | apache-2.0 | Hugging Face, vLLM |

Las cuatro builds parten del mismo checkpoint `dpo_e2` y se evaluaron con el mismo conjunto; la comparativa con modelos de la misma categoria fuera del proyecto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Preview experimental: la version v5.0.0-preview.2 es una pre-release y la model card indica explicitamente que no es para uso desatendido; el runtime sugiere pasos pero nunca ejecuta comandos.
- Falla el criterio P-24: el extremo inferior del intervalo del 90 % queda en −0,050, justo en el limite que la regla exige superar. El control BF16 servido con vLLM tambien falla, por lo que no hay evidencia de perdida por cuantizacion, pero los intervalos permiten una perdida de hasta 0,02 en el extremo inferior.
- Solo texto: aunque el pipeline se declara `image-text-to-text` y el modelo conserva torre de vision, la entrada de imagen no se probo; no se debe asumir soporte multimodal verificado.
- Solo ingles: el unico idioma declarado es `en`; no hay soporte multilingue.
- Sin tool calling: la etapa de tool calling no supero sus criterios y no se incluye en la release.
- Riesgo de alucinacion: la model card insiste en verificar cada recomendacion operativa contra la fuente y el estado del cluster antes de actuar; el modelo esta pensado para localizar fuentes, no para sustituir la validacion humana.
- Confounder de ruta de servicio: el control se ejecuto en vLLM, por lo que las builds GGUF servidas con llama.cpp no tienen una comparacion equivalente libre de ese factor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y los fallos de evaluacion declarados desaconsejan produccion sin validacion adicional.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-fp8
- Checkpoint BF16 base: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Build GGUF: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-gguf
- Build NVFP4: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-nvfp4
- Modelo base original: google/gemma-4-31B-it (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`)

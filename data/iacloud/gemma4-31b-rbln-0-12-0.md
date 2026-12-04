# iAcloud/Gemma4-31B-RBLN-0.12.0

## Resumen

Gemma4-31B-RBLN-0.12.0 es un artefacto compilado del modelo multimodal `google/gemma-4-31B-it` de Google, preparado por iAcloud para su ejecucion sobre aceleradores NPU de Rebellions (RBLN-CA25). No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los originales en bf16, sin cuantizacion, compilados con `optimum-rbln` 0.12.0 y listos para servirse con `vllm-rbln` 0.12.0. El pipeline declarado es image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto.

Su relevancia es practica: permite desplegar un modelo de 31.000 millones de parametros con ventana de contexto de 262.144 tokens sobre 16 NPUs RBLN-CA25 (15,7 GiB cada una), un hardware alternativo a las GPU de NVIDIA. El repositorio contiene unicamente el artefacto compilado (162 GB); para ejecutarlo se necesitan las NPU RBLN y el SDK de Rebellions. La ficha esta orientada a equipos que evaluan infraestructura de inferencia no-GPU para modelos multimodales de gran contexto.

El modelo base es la variante instruct de Gemma 4, con soporte de modo de razonamiento (thinking) controlable por peticion y capacidad de tool calling. La compilacion fija ciertos parametros de despliegue (batch, longitud de secuencia, particion de KV cache) que condicionan el uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), pesos bf16 sin cuantizar |
| Parametros totales | 31.000 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (`max_seq_len` compilado) |
| Tipos de cuantizacion | ninguna; bf16 en pesos y activaciones |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | artefacto compilado para RBLN (no safetensors/GGUF); libreria `optimum-rbln` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google con torre de vision y proyector multimodal que alimentan un decoder de lenguaje. La compilacion de iAcloud conserva los pesos originales en bf16 y configura el grafo para 16 dispositivos RBLN-CA25: el modelo de lenguaje ocupa los 16 dispositivos y la torre de vision mas el proyector se alojan en el dispositivo 0, compartido. La atencion usa `flash_attn` con particion de KV cache de 16.384 tokens y una cache hibrida con ventana deslizante de 1.024 tokens.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no se documentan en la informacion disponible; corresponden a la model card original de `google/gemma-4-31B-it`, no incluida aqui. La innovacion tecnica relevante de este artefacto es la compilacion estatica: `prefill_chunk_size` de 128, batches dinamicos `[1, 2, 4, 8]`, `kvcache_num_blocks` de 28 (458.752 tokens de KV compartida) y `image_prefill_384` para vision. El estimador del SDK proponia 35 bloques, pero no cabian en runtime; 28 bloques dejan cerca de 1 GiB de margen en el dispositivo 0. Cada bloque de 16.384 tokens cuesta unos 0,31 GiB por dispositivo porque las capas de atencion global de Gemma 4 tienen 4 cabezas KV.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Entrada multimodal image-text-to-text: acepta una imagen por prompt con el perfil de vision compilado (`image_prefill_384`).
- Modo de razonamiento (thinking) activable por peticion mediante `reasoning_effort` o `chat_template_kwargs={"enable_thinking": true}`; el razonamiento parseado se devuelve separado del contenido final.
- Tool calling / function calling: soportado mediante `--enable-auto-tool-choice` y el parser `gemma4`.
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento dedicado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagen: el modelo puede procesar hasta 262.144 tokens de contexto, lo que permite ingerir informes extensos acompanados de una figura o captura y responder preguntas sobre ambos. Adecuado por la ventana de contexto compilada.
- Asistencia conversacional multi-turno: con batches dinamicos hasta 8 y KV cache compartida de 458.752 tokens, sirve varias conversaciones concurrentes con historial largo sin recompilar.
- Agentes con tool calling: el parser `gemma4` y `--enable-auto-tool-choice` permiten integrar el modelo en flujos de agente que invocan funciones externas (APIs, busquedas, calculo) y encadenan pasos.
- Razonamiento explicito en tareas complejas: activando thinking por peticion, se obtiene una traza de razonamiento separada de la respuesta, util para depuracion y auditoria en entornos de investigacion.
- Despliegue en infraestructura no-GPU: equipos con NPU RBLN-CA25 pueden servir un modelo de 31B bf16 sin GPU NVIDIA, con throughput medido de 47,4 tok/s a concurrencia 1 y 181,3 tok/s a concurrencia 8.
- Procesamiento por lotes de imagenes y texto: con batch compilado de 8 y prefill por chunks de 128 tokens, adecuado para clasificacion o extraccion de informacion sobre lotes de capturas o diagramas.
- Evaluacion comparativa de hardware: sirve como referencia para medir latencia y throughput de Gemma 4 en RBLN frente a despliegues en GPU, con recetas de 8 y 16 dispositivos documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan mediciones de rendimiento de inferencia en 16x RBLN-CA25 (2026-12-01), con `max_tokens` 400, temperatura 0, streaming y el mismo prompt:

| Concurrencia | Tiempo total | Tokens de salida | Throughput |
|---|---:|---:|---:|
| 1 | 8,4 s | 400 | 47,4 tok/s |
| 8 | 17,6 s | 3.200 | 181,3 tok/s |

La misma receta en 8 dispositivos (`max_seq_len` 131.072, 16 bloques KV) midio 26,4 tok/s a concurrencia 1 y 121,8 tok/s a concurrencia 8.

## Requisitos de hardware

- NPU: 16x RBLN-CA25 (15,7 GiB cada una); el modelo de lenguaje ocupa las 16, la torre de vision y el proyector el dispositivo 0.
- Compilador: `rebel-compiler==0.12.0`. Runtime: `optimum-rbln==0.12.0` y `vllm-rbln` 0.12.0 (imagen `rbln-serve:0.12.0-ubuntu24.04-py3.12`, vLLM 0.30.0).
- Memoria: 28 bloques KV dejan cerca de 1 GiB de margen en el dispositivo 0; 35 bloques fallan con `SYS_EBUSY: Lack of device memory`.
- No cabe en GPU de consumo: requiere NPU RBLN y el SDK de Rebellions; no hay variante GGUF ni para llama.cpp/Ollama.
- Despliegue con `vllm serve` usando `--max-num-seqs 8`, `--max-num-batched-tokens 128`, `--enable-chunked-prefill`, `--no-enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4` y `--reasoning-parser gemma4`.
- No pasar `--tensor-parallel-size`: el reparto entre 16 dispositivos esta compilado y `vllm-rbln` ejecuta con TP=1.
- Throughput medido: 47,4 tok/s (concurrencia 1) y 181,3 tok/s (concurrencia 8) en 16 dispositivos; 26,4 y 121,8 tok/s respectivamente en 8 dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-31B-RBLN-0.12.0 (este) | 31B | 262.144 | 16x RBLN-CA25 | Gemma Terms of Use | Artefacto compilado, 34 descargas |
| google/gemma-4-31B-it (base) | 31B | no disponible en esta ficha | GPU (bf16) | Gemma Terms of Use | Checkpoint original en HF |
| Alternativas de mismo tamano en GPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar rendimiento frente a alternativas; la comparativa se limita a parametros, contexto y hardware.

## Limitaciones y advertencias

- El repositorio contiene solo el artefacto compilado; sin NPU RBLN y el SDK de Rebellions no se puede ejecutar.
- Precision bf16 sin cuantizacion: 162 GB de repositorio y requisitos de memoria elevados; no hay opciones de cuantizacion para reducir huella.
- Acepta una sola imagen por prompt con el perfil de vision compilado.
- El cache de prefijos debe permanecer desactivado por las caches KV hibridas multigrupo de Gemma 4; no se puede habilitar prefix caching.
- Los parametros de batch y prefill estan fijados por compilacion (`max-num-seqs 8`, `max-num-batched-tokens 128`); desviarse puede romper la alineacion con los grafos.
- El modo thinking es on/off, no graduable: cualquier valor de `reasoning_effort` lo activa.
- Sesgos, riesgo de alucinacion y limitaciones de idioma del modelo base no se detallan en la informacion disponible; deben consultarse en la model card de `google/gemma-4-31B-it`.
- Uso comercial sujeto a los Gemma Terms of Use; verificar las condiciones antes de desplegar en produccion.
- El modelo base puede generar contenido incorrecto o inseguro; no se documentan filtros ni evaluaciones de seguridad en este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iAcloud/Gemma4-31B-RBLN-0.12.0
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Libreria optimum-rbln: no disponible en la informacion proporcionada
- vllm-rbln: no disponible en la informacion proporcionada
- Documentacion de Rebellions RBLN: no disponible en la informacion proporcionada

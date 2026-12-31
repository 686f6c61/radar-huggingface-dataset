# CastIronMind/UncensoredOpenModel-0.5b-Instruct

## Resumen

UncensoredOpenModel-0.5b-Instruct es un modelo de generacion de texto de 485 millones de parametros desarrollado por CastIronMind, entrenado desde cero ("from scratch") sobre 50.400 millones de tokens en ingles y ruso. Se presenta como la variante Instruct de la familia UncensoredOpenModel, obtenida mediante SFT sobre el modelo base UncensoredOpenModel-0.5b, sin fases de RLHF, filtrado ni ajuste de seguridad en ninguna etapa del pipeline.

El modelo esta orientado explicitamente a rol y escritura creativa sin restricciones de contenido, con enfasis declarado en fanfiction y roleplay, y su model card advierte de contenido adulto explicito. Su relevancia practica reside en el tamano (485M parametros, apto para despliegue en el borde) y en la licencia Apache-2.0, que permite uso comercial, modificacion y redistribucion conservando los avisos de copyright.

La arquitectura es un transformer decoder-only con grouped-query attention y MLP, definido en codigo propio (`modeling_uncensoredopenmodel.py`) que requiere `trust_remote_code`. Los pesos se distribuyen en safetensors en fp32, con un tokenizador BPE byte-level de 32.768 tokens y un formato de prompt basado en etiquetas `system`, `user` y `assistant`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con grouped-query attention y MLP; implementacion propia en `modeling_uncensoredopenmodel.py` |
| Parametros totales | 485.013.120 (485M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No especificados en el repositorio principal; existe un repositorio GGUF separado del autor. Pesos nativos en fp32; el codigo soporta bf16/fp16 |
| Idiomas soportados | Ingles y ruso (en, ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 1,94 GB), tokenizer.json, chat_template.jinja, generation_config.json |
| Tokenizador | BPE byte-level, 32.768 tokens |
| Tamano del repositorio | 3,9 GB |
| Modelo base | CastIronMind/UncensoredOpenModel-0.5b |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 485M parametros con grouped-query attention y capas MLP, desarrollado desde cero por el autor (etiqueta `from-scratch` en el Hub) y sin partir de un modelo preentrenado de terceros. El preentrenamiento uso 50.400 millones de tokens de texto crudo procedente de fanfiction, foros, imageboards, libros, codigo y wikis, aparentemente en ingles y ruso. La implementacion incluye KV-cache, soporte de `attention_mask`, `position_ids` y operacion en fp32, bf16 y fp16.

La etapa Instruct es un SFT sobre datos publicos de dialogo, roleplay e instrucciones, con las trazas de razonamiento eliminadas, sin RLHF ni filtrado de seguridad. El autor afirma que el modelo reproduce el registro del corpus de entrenamiento, incluido contenido adulto explicito, y que la ausencia de rechazos es consecuencia del entrenamiento desde cero y no de un proceso posterior de "decensurado". No se detalla la composicion exacta del dataset, la mezcla de idiomas ni el numero de pasos de SFT.

## Capacidades

- Generacion de texto conversacional en formato multi-turno con etiquetas `system`, `user` y `assistant`.
- Escritura creativa, fanfiction y narracion de personajes, con cobertura declarada de tematicas adultas y NSFW sin rechazos.
- Roleplay y simulacion de personajes (etiquetas `character`, `pony`, `fandom`).
- Generacion de codigo y texto tecnico derivada del corpus de preentrenamiento (etiqueta `code` en los datos citados), aunque sin evaluacion publica especifica.
- Bilinguismo ingles-ruso.
- No se declara soporte de tool calling, function calling, agentes, modo de razonamiento explicito, vision ni audio.
- Ejecucion en dispositivos de borde gracias al tamano reducido (etiqueta `edge-deployment`).

## Casos de uso

- Roleplay y chat de personajes en aplicaciones de entretenimiento: el modelo usa un turno compuesto por etiquetas `user` y `assistant`, con un tokenizador de 32.768 entradas que permite encadenar conversaciones multi-turno sin mecanismos adicionales. Es adecuado porque el SFT se realizo especificamente sobre datos de dialogo y roleplay.
- Escritura de fanfiction asistida: el corpus de preentrenamiento incluye fanfiction, foros e imageboards, por lo que el registro de salida se ajusta a ese genero sin rechazos por contenido.
- Generacion local en dispositivos de borde: con 485M parametros y pesos fp32 de 1,94 GB, cabe en equipos con memoria limitada y permite inferencia offline sin API externa.
- Experimentacion en investigacion sobre modelos sin ajuste de seguridad: permite estudiar comportamiento de modelos entrenados con datos crudos y sin RLHF, y comparar frente a modelos alineados.
- Traduccion y generacion bilingue ingles-ruso en tareas de dominio abierto, siempre que la ventana de contexto disponible resulte suficiente (no declarada).
- Prototipado rapido de chatbots con `transformers` y `trust_remote_code`, sin necesidad de paquetes adicionales ni de servidores de inferencia dedicados.
- Evaluacion comparativa de calidad por tamano: el autor publica una comparacion con un benchmark propio (BenchText) en BPC, util para calibrar expectativas de calidad en modelos de menos de 1.000M de parametros.

## Benchmarks y rendimiento

El autor publica resultados en su propio conjunto de evaluacion, BenchText, en la metrica BPC (bits per character; cuanto mas bajo, mejor) y afirma que el modelo supera a todos los modelos de 1 a 1,7B que pudieron encontrar, asi como a OLMo-7B-0724 (6,9B). No se proporcionan los valores numericos ni la lista de modelos comparados en la informacion disponible.

| Benchmark | Resultado | Comparacion |
|---|---|---|
| BenchText (BPC, conjunto propio del autor) | Valor numerico no disponible | El autor afirma mejoria frente a modelos de 1-1,7B y OLMo-7B-0724 (6,9B) |
| MMLU, HumanEval, GSM8K y similares | No disponibles | No se han publicado resultados en la informacion disponible |

No se han publicado resultados de benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,94 GB en fp32 segun el propio archivo de pesos; alrededor de 1 GB en fp16/bf16 y aproximadamente 0,5 GB en cuantizacion de 8 bits (estimacion a partir del numero de parametros, no documentada por el autor).
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060, RTX 4090) e incluso en CPU.
- GPU recomendadas: cualquiera con soporte de PyTorch y al menos 2 GB de VRAM para fp32; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (via principal documentada); el autor publica un repositorio GGUF separado, lo que habilita llama.cpp y Ollama. No se documentan integraciones con vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Configuracion de generacion recomendada: temperatura 0,8, top_p 0,9, repetition_penalty 1,1; detencion en los tokens 13 (`assistant` de cierre) o 1 (eos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| UncensoredOpenModel-0.5b-Instruct | 485M | No disponible | Apache-2.0 | Rol y escritura creativa sin filtro, EN/RU | Hugging Face, transformers y GGUF |
| UncensoredOpenModel-0.5b | 485M | No disponible | Apache-2.0 (mismo autor) | Modelo base preentrenado | Hugging Face |
| Modelos de 1-1,7B citados por el autor | 1.000M-1.700M | No disponible | No disponible | Generalistas | No disponibles en la informacion |
| OLMo-7B-0724 | 6.900M | No disponible | No disponible | Generalista de investigacion | No disponible en la informacion |

Los dos ultimos se incluyen porque el autor los usa como referencia en su benchmark; no se dispone de sus fichas ni de datos numericos para una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de ajuste de seguridad: el modelo no tiene rechazos y puede generar contenido adulto explicito, ofensivo o ilegal segun el contexto; la responsabilidad recae en el operador.
- Riesgo alto de alucinacion: es un modelo de 485M parametros entrenado desde cero, sin evaluacion publica de veracidad; no debe usarse como fuente factual.
- No hay datos sobre la longitud de contexto maxima; el comportamiento fuera de esa ventana no esta evaluado.
- Cobertura linguistica limitada a ingles y ruso; el rendimiento en castellano no esta documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio del autor: conviene auditar `modeling_uncensoredopenmodel.py` antes de desplegarlo.
- No documenta soporte de tool calling, agentes, vision ni audio; cualquier integracion de ese tipo exige desarrollo propio.
- La licencia Apache-2.0 permite uso comercial y modificacion, pero obliga a conservar el aviso de copyright y de licencia y se ofrece sin garantias de ningun tipo.
- Los resultados de calidad publicados usan un benchmark propio (BPC en BenchText) sin cifras ni metodologia detallada, por lo que no son comparables con benchmarks estandarizados.
- El repositorio esta marcado como `not-for-all-audiences`; aplicaciones publicas deben filtrar la salida.
- El modelo se publico el 28 de diciembre de 2026 y tiene un historial muy corto (181 descargas, 1 like), sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct
- Modelo base: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b
- Cuantizaciones GGUF: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Repositorio del autor en Hugging Face: https://huggingface.co/CastIronMind
- No se han encontrado papers, blogs, repositorios de GitHub ni demos adicionales en la informacion proporcionada.

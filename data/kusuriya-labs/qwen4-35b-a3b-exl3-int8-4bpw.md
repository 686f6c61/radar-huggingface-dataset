# kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-INT8-4bpw es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B realizada por kusuriya-labs. El modelo base es un transformer MoE multimodal (image-text-to-text) de Qwen, con 40 capas, 256 expertos enrutados y 8 expertos activos por token, disenado para generacion de texto, razonamiento y comprension de imagenes. Esta version reduce los pesos del cuerpo a 4.0 bits por peso mediante el formato EXL3-INT8 de ExLlamaV3, con un total de aproximadamente 18,9 GiB repartidos en tres shards safetensors.

La particularidad tecnica de esta publicacion es que no se trata de una cuantizacion EXL3 estandar: el codebook se ha modificado para que cada peso decodificado caiga sobre una rejilla INT8 fija (constante `mul24 = 0x00DCD12D`), lo que permite alimentar directamente instrucciones de producto punto `iu8` y WMMA con activaciones INT8. Como consecuencia, los pesos no son cargables por Transformers, vLLM ni el ExLlamaV3 upstream, y estan pensados exclusivamente para el runtime kusuriya-labs/shelf.

El repositorio contiene solo los pesos del cuerpo; la tabla PLE (Per-Layer Embedding / Ngram4) se publica por separado en kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4 y debe colocarse en el mismo directorio del modelo antes de cargarlo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration), 40 capas, 256 expertos enrutados, 8 expertos por token |
| Parametros totales | 10.083.360.384 (segun safetensors del repo; el nombre del modelo base indica 35B-A3B, discrepancia no aclarada en la model card) |
| Parametros activos | 8 expertos por token sobre 256 enrutados (A3B segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 a 4.0 bpw en lineales del LM; LM head a 6 bits; vision tower a 6 bits; MTP a 4 bits; embeddings, norms, hyper-connection, routers MoE, controles GDN y proyecciones PLE sin cuantizar |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 18,80 GiB; repo ~18,9 GiB), formato EXL3 no estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas, 256 expertos enrutados y 8 expertos activos por token, que incluye una torre de vision (164 modulos) y modulos MTP (multi-token prediction, 778 modulos). La model card cita tambien componentes de atencion lineal (`linear_attn`, 90 modulos), atencion estandar (`self_attn`, 50 modulos), hiperconexiones, routers MoE y controles GDN, lo que sugiere una arquitectura hibrida con atencion lineal ademas de la clasica. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Esta publicacion concreta no reentrena el modelo: aplica una cuantizacion EXL3-INT8 sobre los pesos del cuerpo. El codebook del trellis EXL3 se modifica para que cada peso decodificado caiga en una rejilla INT8 fija: el estado del trellis se multiplica por la constante de 24 bits `0xDCD12D`, se suman los cuatro bytes del producto y se obtiene `q = (B - 509) >> 2`, con valor real `q * 4 * 887 * 2^-17`. El marcador `.mul1` de cada lineal cuantizado almacena `0x00DCD12D` en lugar del `0x83DCD12D` estandar (31.923 modulos verificados). La calibracion se hizo con 250 filas de 2.048 tokens, semilla 0. La tabla PLE (Ngram4) se excluye del repo y se publica aparte en formato `ngram-q` / `lloyd-row-f16`.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4-35B-A3B.
- Comprension de imagenes y texto (pipeline image-text-to-text, torre de vision cuantizada a 6 bits).
- Prediccion multi-token (modulos MTP incluidos y cuantizados a 4 bits).
- Capacidades multilingues limitadas a ingles y japones segun los metadatos.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible para este modelo base.
- Modo thinking: no confirmado en la informacion disponible.
- Uso previsto exclusivamente con el runtime kusuriya-labs/shelf; no es cargable por Transformers, vLLM ni ExLlamaV3 upstream.

## Casos de uso

- Despliegue en hardware AMD ROCm: la etiqueta `rocm` y el formato INT8 orientado a instrucciones `iu8`/WMMA hacen que esta cuantizacion este pensada para GPUs AMD con el runtime shelf, reduciendo el peso del cuerpo a 18,9 GiB.
- Inferencia multimodal en local: al incluir la torre de vision cuantizada a 6 bits, permite procesar pares imagen-texto en un solo modelo sin depender de servicios externos.
- Experimentacion con cuantizacion EXL3-INT8: util para investigadores que quieran evaluar el impacto de una rejilla INT8 fija sobre un MoE multimodal frente a EXL3 estandar.
- Razonamiento asistido en japones e ingles: los idiomas declarados permiten tareas de generacion y analisis en esos dos idiomas.
- Evaluacion de prediccion multi-token: los modulos MTP incluidos permiten probar decodificacion especulativa o multi-token dentro de shelf.
- Reproduccion de pipelines de cuantizacion: la configuracion documentada (bpw, bits por componente, calibracion, constante mul24) sirve como referencia para replicar el proceso en otros modelos Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el cuerpo ocupa 18,80 GiB en disco; en inferencia hay que sumar la tabla PLE externa y los buffers de activaciones y KV cache, por lo que se recomienda al menos 24 GB de VRAM y preferiblemente 32 GB o mas.
- GPU recomendadas: no disponibles en la informacion; el tag `rocm` sugiere GPUs AMD (por ejemplo, serie Instinct o Radeon con soporte ROCm). No se confirma compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: posible en tarjetas con 24 GB o mas (RTX 3090/4090, RX 7900 XTX) siempre que el runtime shelf funcione sobre el backend correspondiente; no confirmado.
- Opciones de despliegue: exclusivamente kusuriya-labs/shelf (servidor o CLI con `--model-dir`). No compatible con vLLM, Transformers ni ExLlamaV3 upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw | 10,08B (safetensors) | no disponible | EXL3-INT8 4.0 bpw | Apache 2.0 | shelf |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | no disponible | sin cuantizar | Apache 2.0 | Transformers, vLLM y otros |
| ExLlamaV3 EXL3 estandar | segun modelo | segun modelo | EXL3 trellis estandar | segun modelo | ExLlamaV3 |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Los pesos no son cargables por Transformers, vLLM ni ExLlamaV3 upstream; solo funcionan con kusuriya-labs/shelf.
- No es posible convertir un checkpoint EXL3 estandar a este formato mediante reescritura de metadatos: el codebook esta integrado en la cuantizacion.
- El repositorio contiene solo los pesos del cuerpo; sin la tabla PLE de kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4 el modelo no se carga correctamente.
- Discrepancia entre el nombre del modelo base (35B-A3B) y el recuento real de parametros en safetensors (10,08B); no aclarada en la model card.
- Idiomas limitados a ingles y japones segun los metadatos; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion y sesgos heredados del modelo base; la model card no documenta evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales no detallados aqui.
- Alucinaciones y errores de razonamiento propios de un modelo cuantizado a 4 bits; no hay datos de degradacion por cuantizacion en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla PLE Ngram4: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-PLE-Ngram4
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- ExLlamaV3: https://github.com/turboderp-org/exllamav3

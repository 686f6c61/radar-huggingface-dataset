# janghaneul/Qwen4-35B-A3B-MACaQ-R-EXL3

## Resumen

Qwen4-35B-A3B-MACaQ-R-EXL3 es una cuantizacion mixta en formato EXL3 del checkpoint BF16 Qwen4-35B-A3B de Qwen. El modelo lo publica el usuario janghaneul en Hugging Face y no es un modelo nuevo entrenado desde cero, sino una conversion de pesos orientada a reducir el espacio en disco y la VRAM necesarios para ejecutar el modelo base en GPUs de consumo, incluyendo tarjetas AMD via ROCm. La relevancia inmediata esta en que permite servir un modelo MoE de la familia Qwen4 con un peso principal de 21,69 GiB y un total de 41,06 GiB incluyendo la tabla de embeddings N-gram (PLE), lo que lo hace viable en GPUs de 24 GiB usando RAM del sistema para la parte N-gram.

La arquitectura subyacente es un transformer MoE con atencion y capas propias de Qwen4, con pesos MTP (multi-token prediction) y vision incluidos en los shards principales. El checkpoint cuantizado usa EXL3 MUL1 con una media nominal de 4,68 bpw en el cuerpo principal, 8 bits para el LM head y la tabla PLE, 5 bits para MTP y 6 bits para vision. La licencia es Apache 2.0, heredada del checkpoint base.

El modelo esta pensado para inferencia de texto con ExLlamaV3 y con el runtime Nefon, y el autor reporta una degradacion muy contenida frente al BF16 original: perplejidad de 3,6790 frente a 3,6570, KLD media de 0,04569 nats y una coincidencia top-1 del 95,16 %. Es, por tanto, una opcion practica para desplegar Qwen4-35B-A3B en hardware modesto sin renunciar a la mayor parte de la calidad del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y pesos de vision incluidos |
| Parametros totales | 11.634.587.008 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 MUL1 mixto, nominal 4,68 bpw en el cuerpo; LM head 8 bits; MTP 5 bits; vision 6 bits; PLE 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) de Qwen, con atencion estandar y modulos adicionales de multi-token prediction (MTP) y vision. El checkpoint cuantizado conserva esos componentes: los shards principales incluyen pesos MTP y de vision, y el autor especifica cuantizaciones diferenciadas para cada bloque (5 bits para MTP, 6 bits para vision). El LM head y la tabla de embeddings N-gram (PLE) se guardan a 8 bits. La tabla PLE es un sidecar separado de 19,37 GiB que debe colocarse en la misma carpeta que los shards principales.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo base. La conversion a EXL3 se hizo directamente desde el checkpoint BF16, sin fusionar LoRA, y la asignacion de bits por capa y tensor se inspiro en la configuracion del GGUF MACaQ-R-Q4. La innovacion tecnica principal es la cuantizacion mixta MUL1 con reparto de bits guiado por una referencia GGUF, junto con la separacion del sidecar PLE para permitir cargarlo en RAM del sistema.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Soporte de vision: los pesos de vision estan incluidos en los shards, aunque el autor indica que la compatibilidad con entrada de imagen no esta verificada.
- Multi-token prediction (MTP) incluido en el checkpoint, con cuantizacion a 5 bits.
- Tabla de embeddings N-gram (PLE) a 8 bits como sidecar, pensada para cargarse en RAM del sistema.
- Capacidades de tool calling, agentes y multilingues: no verificadas en esta ficha; dependen del modelo base y no se detallan en la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo AMD: el autor verifico generacion de texto en una Radeon RX 7900 XTX de 24 GiB con el runtime Nefon, cargando el sidecar PLE en RAM del sistema. Es el escenario principal del release.
- Despliegue en estaciones de trabajo con ROCm: al estar cuantizado en EXL3 y probado con ExLlamaV3 adaptado, encaja en entornos Linux con ROCm donde no se quiere depender de CUDA.
- Servicio de texto en una sola GPU de 24 GiB: el cuerpo principal de 21,69 GiB deja margen para el contexto y el estado de inferencia si el PLE se aloja en RAM.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KLD, PPL y top-1 frente a BF16 y frente a otros GGUF (Unsloth, Mia AI, Huawei, DeAlign, ISTA-DASLab), lo que lo hace util como referencia en estudios de compresion.
- Prototipado de aplicaciones de texto sobre Qwen4 sin acceso a hardware de 80 GiB: permite iterar sobre prompts y pipelines con una fidelidad cercana al BF16 (95,16 % de coincidencia top-1).
- Reproduccion de experimentos de cuantizacion mixta: el reparto de bits por tensor y el sidecar PLE separado sirven como base para probar otras asignaciones de bits o runtimes.

## Benchmarks y rendimiento

Evaluacion de texto del autor sobre cuatro ventanas de 512 tokens y 2.044 predicciones de siguiente token, con MTP desactivado.

| Metrica | Resultado |
|---|---|
| Perplejidad BF16 | 3,6570 |
| Perplejidad EXL3 | 3,6790 |
| KL(BF16 ∥ EXL3), media | 0,04569 nats |
| KL(BF16 ∥ EXL3), mediana | 0,00105 nats |
| KL(BF16 ∥ EXL3), percentil 95 | 0,13946 nats |
| KL(EXL3 ∥ BF16), media | 0,04469 nats |
| Coincidencia top-1 con BF16 | 95,16 % |

Comparativa de cuantizaciones publicada por el autor (mismas entradas y posiciones):

| Modelo | bpw | KLD media (nats) | KLD P95 (nats) | PPL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Unsloth UD-Q8_K_XL | 9,03 | 0,04042 | 0,08807 | 3,6668 | 95,89 % |
| MACaQ-R EXL3 MUL1 (este modelo) | 5,12 | 0,04569 | 0,13946 | 3,6790 | 95,16 % |
| Mia AI EXL3 24GB | 4,60 | 0,05456 | 0,16507 | 3,6774 | 94,52 % |
| Huawei MACaQ-R Q4_K_M | 5,27 | 0,06540 | 0,17123 | 3,6579 | 93,79 % |
| DeAlign UNCENSORED Q8_0 + BF16 PLE | 8,60 | 0,07541 | 0,21542 | 3,6519 | 93,40 % |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 3,46 | 0,13197 | 0,49703 | 3,5253 | 90,46 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,69 GiB para los shards principales (incluye MTP y vision); el sidecar PLE de 19,37 GiB puede residir en RAM del sistema, segun el autor.
- GPU recomendadas: Radeon RX 7900 XTX (24 GiB) verificada por el autor con Nefon y ROCm; GPUs con 24 GiB o mas en general; no se ha verificado en GPUs NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 24 GiB como la RX 7900 XTX, con el PLE en RAM. En GPUs de 16 GiB no hay datos de viabilidad.
- Opciones de despliegue: ExLlamaV3 adaptado y Nefon (builds modificados). No se ha verificado compatibilidad con builds estandar ni con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-EXL3 | 11.634.587.008 (repo cuantizado) | no disponible | EXL3 MUL1 | Apache 2.0 | Hugging Face, runtime adaptado |
| Mia AI EXL3 24GB | no disponible | no disponible | EXL3 | no disponible | Hugging Face |
| Huawei MACaQ-R Q4_K_M | no disponible | no disponible | GGUF Q4_K_M | no disponible | Hugging Face |
| ISTA-DASLab GSQ-RCO IQ3_XXS | no disponible | no disponible | GGUF IQ3_XXS | no disponible | Hugging Face |

En rendimiento de cuantizacion, este modelo queda entre el Unsloth UD-Q8_K_XL (mejor KLD media, 0,04042) y el Mia AI EXL3 24GB (peor KLD media, 0,05456), con un bpw de 5,12. Frente al Huawei Q4_K_M mejora la KLD media (0,04569 frente a 0,06540) con menor bpw (5,12 frente a 5,27). Frente al ISTA-DASLab IQ3_XXS mejora claramente la fidelidad a costa de mas bits.

## Limitaciones y advertencias

- Requiere runtimes adaptados (ExLlamaV3 y Nefon modificados); la compatibilidad con builds estandar no esta verificada.
- La entrada de imagen no esta verificada pese a incluir pesos de vision.
- El sidecar PLE debe colocarse en la misma carpeta que los shards principales; el manejo del sidecar depende del runtime.
- Las metricas de KLD y PPL se calcularon sobre un conjunto fijo de cuatro ventanas de texto; no describen el comportamiento en todos los dominios.
- No hay datos publicados sobre sesgos, alucinacion, rendimiento multilingue ni contexto maximo en esta ficha.
- Licencia Apache 2.0 heredada del checkpoint base; el autor no anade restricciones adicionales, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- El numero de parametros del repo (11.634.587.008) no coincide con los 35B del nombre del modelo base; probablemente refleja solo parte de los tensores almacenados, por lo que no debe usarse como recuento total de parametros del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janghaneul/Qwen4-35B-A3B-MACaQ-R-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Nefon: https://github.com/catonooka/nefon
- Unsloth UD-Q8_K_XL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/36b23cec84baac33888468e2a2852c4db11593c1
- Mia AI EXL3 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB/tree/9db95bc0262e15e2eb0d1efe5330fbe5aebd86b1
- Huawei MACaQ-R Q4_K_M: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-Q4-GGUF/tree/580d694087435c7882c47efc216b8cb8a9ec8707
- DeAlign UNCENSORED Q8_0 + BF16 PLE: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/tree/0f8c3565aecedec3d233f20a5bd5ffb1f7b4fa1a
- ISTA-DASLab GSQ-RCO IQ3_XXS: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/44ffdcf79f095f919c39039aec829d7591813fe9

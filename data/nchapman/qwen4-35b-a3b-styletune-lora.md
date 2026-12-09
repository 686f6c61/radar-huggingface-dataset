# nchapman/Qwen4-35B-A3B-StyleTune-LoRA

## Resumen

Qwen4-35B-A3B-StyleTune-LoRA es un adaptador LoRA de estilo extraido del modelo Gryphe/Qwen4-35B-A3B-StyleTune, publicado por el usuario nchapman. Aisla unicamente el delta de pesos del modulo `lm_head` (la capa de proyeccion a vocabulario) respecto al modelo base Qwen/Qwen4-35B-A3B, de modo que puede aplicarse sobre los pesos originales sin arrastrar el resto de modificaciones del fine-tune del que procede. El adaptador esta pensado para ajustar el registro estilistico del modelo (escritura creativa y roleplay) sin alterar el comportamiento del cuerpo transformer.

El modelo base declarado es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token (la nomenclatura A3B lo indica), aunque la informacion disponible no detalla la longitud de contexto ni la composicion del dataset de entrenamiento. El adaptador tiene 128.188.416 parametros entrenables y un tamano de repositorio de 2,8 GB, coherente con una proyeccion `lm_head` de dimensiones [248320, 2048] almacenada en varios rangos.

Su relevancia practica reside en la modularidad: el autor empaqueta el delta en tres variantes de rango (r256, r512 y r2048-exact) con distintas relaciones de compresion frente al delta exacto, y lo disena para apilarse junto a otros adaptadores como un abliteration LoRA. Esta pensado para servir con warp34, llama.cpp o transformers + peft, lo que facilita experimentar con el estilo sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `lm_head` de un transformer MoE; modelo base Qwen4-35B-A3B |
| Parametros totales | 128.188.416 (adaptador); modelo base 35B segun nomenclatura, no confirmado en la informacion |
| Parametros activos | no disponible (el base se denomina A3B, ~3B activos por token, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, W4A16-HGPTQ y GGUF en el modelo base; adaptador en F16 GGUF y safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (F16) |

## Arquitectura y entrenamiento

El adaptador no entrena el transformer: en Gryphe/Qwen4-35B-A3B-StyleTune se congelaron las 40 capas del modelo (atencion, GDN, routers y los 256 expertos) y solo se ajusto `lm_head.weight` con forma [248320, 2048] sobre OpenUncensored/Qwen4-35B-A3B-Uncensored. Este repositorio extrae exclusivamente el delta de estilo `ΔW = W_styletune − W_base`, con norma relativa `||ΔW||_F / ||W_base||_F = 4.49%`. Al ser un fine-tune de parametro completo de `lm_head`, el delta es de rango completo; el autor lo descompone en aproximaciones de rango reducido.

Se incluyen tres variantes: r256 (122,3 MB en F16 GGUF), r512 (244,5 MB, la raiz por defecto) y r2048-exact (978,0 MB, sin perdida). Las mediciones de divergencia KL frente al delta exacto se hicieron sobre ggml-org/Qwen4-35B-A3B-GGUF en cuantizacion Q4_K_M con llama-server en una GB10. La herramienta de extraccion es `warp34-quant-lab` (`scripts/extract_lm_head_lora.py`).

## Capacidades

- Ajuste de estilo de escritura creativa y roleplay sobre el modelo base, mediante la modificacion de la distribucion de logits de salida.
- Compatible con el modelo base en BF16, W4A16-HGPTQ o GGUF, segun indica el autor.
- Apilable con otros adaptadores, en particular con nchapman/Qwen4-35B-A3B-Heretic-LoRA (abliteration).
- Soporte de carga en warp34 (modulo `TargetLoraModule::LmHead`, `MAX_LORA_RANK_PAD = 512`), llama.cpp y transformers + peft.
- Las capacidades funcionales heredadas (generacion, razonamiento, codigo, tool calling, vision) dependen del modelo base Qwen4-35B-A3B y no se detallan en la informacion disponible.

## Casos de uso

- Escritura creativa asistida: aplicar el adaptador sobre el modelo base para desplazar el registro hacia una prosa mas estilizada en la generacion de relatos, manteniendo el resto del comportamiento intacto.
- Roleplay y personajes: el delta de `lm_head` modula la eleccion de tokens finales, lo que permite un tono conversacional especifico sin reentrenar el cuerpo del modelo.
- Experimentacion con apilado de adaptadores: combinar StyleTune-LoRA con Heretic-LoRA en llama.cpp para obtener a la vez estilo y abliteration, evaluando el efecto combinado en la generacion.
- Despliegue ligero en produccion: usar la variante r256 o r512 con warp34 o llama.cpp para anadir estilo con una sobrecarga de 122-245 MB y una caida de throughput de 1,7-3,5 tok/s respecto a la base.
- Investigacion sobre modularidad de fine-tunes: comparar la divergencia KL de r256, r512 y r2048-exact para estudiar cuanto del efecto estilistico se captura con un rango bajo.
- Ajuste de tono en asistentes conversacionales: aplicar el adaptador sobre un checkpoint cuantizado Q4_K_M para adaptar la voz del asistente sin disponer de GPUs para reentrenamiento.

## Benchmarks y rendimiento

El autor publica mediciones de divergencia KL y velocidad de decodificacion sobre ggml-org/Qwen4-35B-A3B-GGUF en Q4_K_M con llama-server en GB10:

| Variante | Tamano (F16 GGUF) | KL vs. r2048 exacto | Decodificacion (tok/s) | Runtimes |
|---|---:|---:|---:|---|
| Base (sin LoRA) | — | 0,4340 | 56,9 | — |
| r256 | 122,3 MB | 0,0476 (89,0 % cerrado) | 55,2 | warp34, llama.cpp, peft |
| r512 (raiz por defecto) | 244,5 MB | 0,0245 (94,4 % cerrado) | 53,4 | warp34, llama.cpp, peft |
| r2048-exact | 978,0 MB | 0,0000 (100 % sin perdida) | 46,4 | llama.cpp, peft |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: dominada por el modelo base de 35B; el adaptador anade entre 122 MB (r256) y 978 MB (r2048-exact) en F16, o su equivalente en safetensors.
- El modelo base en Q4_K_M ocupa aproximadamente 20-22 GB, por lo que encaja en GPUs de 24 GB (RTX 4090, RTX 3090) con margen ajustado; en BF16 requeriria del orden de 70 GB y GPUs como A100 80GB o H100.
- Cabe en GPU de consumo si se usa cuantizacion GGUF Q4_K_M y se reserva VRAM para el adaptador.
- Opciones de despliegue: warp34 (`warp34 serve`), llama.cpp (`llama-server` con `--lora`) y transformers + peft (`PeftModel.from_pretrained`).
- Latencia y throughput medidos en GB10: 56,9 tok/s sin LoRA, 55,2 tok/s con r256, 53,4 tok/s con r512 y 46,4 tok/s con r2048-exact.
- La variante r2048-exact supera `MAX_LORA_RANK_PAD = 512` de warp34 y solo es compatible con llama.cpp o transformers + peft.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nchapman/Qwen4-35B-A3B-StyleTune-LoRA | LoRA de estilo sobre `lm_head` | 128,2 M (adaptador) | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Gryphe/Qwen4-35B-A3B-StyleTune | Fine-tune de `lm_head` (origen) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| nchapman/Qwen4-35B-A3B-Heretic-LoRA | LoRA de abliteration | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B (A3B) | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo modifica `lm_head`; no altera conocimiento, razonamiento ni comportamiento de las capas internas del modelo base.
- El delta de estilo procede de un fine-tune sobre OpenUncensored/Qwen4-35B-A3B-Uncensored, por lo que puede heredar caracteristicas de ese linaje; el autor no documenta evaluaciones de seguridad.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo mitiga.
- Idiomas soportados no documentados; el comportamiento multilingue depende del base.
- La variante r2048-exact no funciona en warp34 por el limite de rango; requiere llama.cpp o peft.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de origen del estilo.
- No se han publicado benchmarks de tareas ni evaluaciones cualitativas del estilo en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nchapman/Qwen4-35B-A3B-StyleTune-LoRA
- Modelo de origen del estilo: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio del linaje: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Adaptador de abliteration: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
- Runtime warp34: https://github.com/nchapman/warp34
- Herramientas de extraccion: https://github.com/nchapman/warp34-quant-lab
- GGUF del base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF

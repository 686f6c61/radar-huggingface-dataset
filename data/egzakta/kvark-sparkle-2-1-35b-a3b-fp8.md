# Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8

## Resumen

Kvark-Sparkle-2.1-35B-A3B-FP8 es la version cuantizada en FP8 con escalado por bloques del modelo Kvark-Sparkle-2.1-35B-A3B, un ajuste fino del Qwen4-35B-A3B de Alibaba. Lo desarrolla Egzakta, un autor independiente, y su proposito es servir como modelo de razonamiento y de agentes de codigo con un consumo de tokens de pensamiento notablemente inferior al de su base. Segun los datos del autor, iguala o supera ligeramente la precision de Qwen4-35B-A3B-FP8 (78,6 % frente a 78,4 % en 1.632 problemas) generando un 32 % menos de tokens de razonamiento de media.

La arquitectura es un transformer de mezcla de expertos (MoE) con 56.823.261.843 parametros totales en safetensors y, segun la nomenclatura del modelo, 35B de parametros con 3B activos por token. El contexto alcanza los 131.072 tokens. Esta variante FP8 ocupa 60,2 GB en disco y esta pensada para servirse en vLLM o SGLang sobre una unica GPU de 80 GB o mas con cache KV en FP8, e incorpora la cabeza de decodificacion especulativa MTP (multi-token prediction) con 3 tokens de borrador.

Su relevancia actual radica en el equilibrio entre coste y calidad: el autor reporta una mejora de velocidad de 2,01x en tareas de agentes de codigo (Pi) y de 1,40x en OpenCode, con reducciones de coste de OpenRouter del 36 % y 39 % respectivamente. La licencia Apache 2.0 y la compatibilidad con endpoints lo hacen apto para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.823.261.843 (safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | 3B (segun nomenclatura del modelo) |
| Longitud de contexto | 131.072 tokens (`--max-model-len 131072`) |
| Tipos de cuantizacion | FP8 con escalado por bloques; existe build GGUF del modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); 60,2 GB en disco, repo de 68,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos derivado de Qwen4-35B-A3B, con 56.823.261.843 parametros totales y 3B activos por token. Esta variante FP8 se construye a partir de `Qwen/Qwen4-35B-A3B-FP8` (revision del 4 de diciembre de 2026) y aplica una sustitucion quirurgica de los tensores `mtp.*` con la cabeza MTP=3 publicada por Qwen el 8 de diciembre de 2026. Los expertos no modificados no se recuantizaron, de modo que solo los pesos ajustados pasan por el proceso de cuantizacion FP8 con escalado por bloques.

El ajuste fino subyacente (Kvark-Sparkle-2.1) se distribuye tambien como adaptador LoRA de 87 MB sobre el checkpoint FP8 de Qwen, lo que permite reproducir el modelo sin descargar los pesos completos. El autor no detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de FP8 con escalado por bloques, cache KV en FP8 y decodificacion especulativa MTP=3, que en pruebas del autor sobre 1x H200 alcanza 2.852 tok/s de mediana (3.100 tok/s de pico) en decodificacion por lotes con batch 16, entre 1,28x y 1,39x sobre los 2.232 tok/s con MTP=0.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo configurables: `off`, `low`, `high` (por defecto) y `xhigh` mediante `reasoning_effort`.
- Razonamiento eficiente: reduce el numero de tokens de pensamiento (32 % menos de media, 42 % menos en mediana por problema) manteniendo la precision.
- Generacion de codigo y uso como agente de codigo (tags `coding-agents`), con resultados medidos en Pi y OpenCode.
- Tool calling y function calling nativos en vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Razonamiento multi-paso y flujos de agente con contexto largo de hasta 131.072 tokens.
- Capacidades multimodales de entrada imagen-texto (`pipeline_tag: image-text-to-text`).
- Soporte multilingue limitado al ingles segun la model card.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en vLLM y SGLang.

## Casos de uso

- Agentes de codigo autonomos: el modelo esta optimizado para OpenCode y flujos de edicion multi-archivo; el autor reporta 8/8 tareas completadas frente a 5/8 de Qwen4-35B-A3B-FP8 en 8 aplicaciones, con un 39 % menos de coste en OpenRouter.
- Asistentes de programacion en IDE: la reduccion del 42 % en la mediana de tokens de pensamiento por problema disminuye la latencia percibida y el coste por consulta en tareas de autocompletado y refactorizacion.
- Razonamiento matematico y analisis: con `reasoning_effort: "high"` y temperatura 0,6 resuelve problemas de varios pasos (el ejemplo de la model card calcula primos entre 100 y 150); el contexto de 131k permite incorporar enunciados y datos extensos.
- Automatizacion de pipelines CI/CD: mediante tool calling y el parser `qwen4` puede invocarse desde vLLM para tareas de revision de codigo, generacion de tests o triaje de fallos dentro de un pipeline.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o documentacion escaneada y razonar sobre ella en el mismo turno.
- Despliegue de bajo coste en produccion: al caber en una sola GPU de 80 GB con cache KV FP8 y ofrecer 2.852 tok/s en batch 16 sobre H200, es adecuado para servir a varios usuarios concurrentes con una sola instancia.
- Investigacion sobre razonamiento eficiente: la comparacion directa con su base y el adaptador LoRA de 87 MB permiten estudiar el efecto del ajuste fino sobre la longitud de las cadenas de pensamiento.

## Benchmarks y rendimiento

| Benchmark / metrica | Kvark-Sparkle-2.1-35B-A3B-FP8 | Qwen4-35B-A3B-FP8 |
|---|---|---|
| Precision en 1.632 problemas | 78,6 % | 78,4 % |
| Tokens de pensamiento (media) | 32 % menos | referencia |
| Tokens de pensamiento (mediana por problema) | 42 % menos | referencia |
| Velocidad en Pi (8 apps) | 2,01x | referencia |
| Coste OpenRouter en Pi | -36 % | referencia |
| Velocidad en OpenCode (3 repos Python) | 1,40x | referencia |
| Coste OpenRouter en OpenCode | -39 % | referencia |
| Tareas completadas en OpenCode (8 apps) | 8/8 | 5/8 |

Rendimiento de inferencia medido por el autor en 1x H200 con MTP=3 (batch 16, en caliente): 2.852 tok/s de mediana y 3.100 tok/s de pico, frente a 2.232 tok/s con MTP=0 (entre 1,28x y 1,39x de mejora). No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 60,2 GB de pesos en FP8; con cache KV en FP8 y contexto de 131k se recomienda una GPU de 80 GB o mas.
- GPU recomendadas: H200 (mediciones del autor), H100 80 GB, A100 80 GB; no cabe en GPUs de consumo de 24 GB en esta variante FP8.
- Opciones de consumo: para equipos con menos VRAM, el autor publica un build GGUF (`Kvark-Sparkle-2.1-35B-A3B-GGUF`) que permite cuantizaciones adicionales con llama.cpp u Ollama.
- Despliegue: vLLM (comando documentado con `--kv-cache-dtype fp8`, `--reasoning-parser qwen4` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`) y SGLang.
- Throughput: 2.852 tok/s de mediana en decodificacion por lotes (batch 16) sobre 1x H200 con MTP=3.
- Parametros de muestreo recomendados: temperatura 1,0, top_p 0,95 y top_k 20 para tareas generales; temperatura 0,6 con `reasoning_effort: "high"` en agentes de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (1.632 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B-FP8 | 56,8B totales / 3B activos | 131.072 | 78,6 % | Apache 2.0 | Hugging Face (FP8, GGUF, LoRA) |
| Qwen4-35B-A3B-FP8 | 35B-A3B (nomenclatura) | 131.072 | 78,4 % | Apache 2.0 | Hugging Face |
| Kvark-Sparkle-2.1-35B-A3B (base sin cuantizar) | 35B-A3B | 131.072 | mismos benchmarks que la variante FP8 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a otras familias de modelos (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- El unico idioma declarado es el ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Los benchmarks publicados proceden del propio autor y se midieron sobre estos pesos FP8; no hay validacion independiente en la informacion disponible.
- La comparacion de precision se limita a 1.632 problemas y a los entornos Pi y OpenCode, por lo que no cubre dominios generales.
- Riesgo de alucinacion inherente a los modelos de razonamiento; el modo `xhigh` aumenta la longitud de las cadenas de pensamiento y, con ello, el coste y la latencia.
- La cuantizacion FP8 con escalado por bloques puede introducir degradaciones en tareas sensibles a la precision numerica; el autor solo recuantizo los pesos ajustados, no los expertos intactos.
- Requiere GPU de 80 GB o mas en esta variante; el despliegue en hardware menor exige recurrir al build GGUF, con perdida adicional de calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del checkpoint base Qwen4, que conviene revisar antes de un despliegue en produccion.
- La fecha de creacion del repositorio (diciembre de 2026) y el reducido numero de descargas (64) y likes (2) indican una adopcion muy temprana y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8
- Modelo base sin cuantizar: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Adaptador LoRA: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- Build GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Checkpoint base Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B

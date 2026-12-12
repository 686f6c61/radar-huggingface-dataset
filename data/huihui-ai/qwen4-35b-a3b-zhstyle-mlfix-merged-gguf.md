# huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF

## Resumen

huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF es una variante derivada del modelo Qwen/Qwen4-35B-A3B, publicada por el colectivo huihui-ai. Se trata de una regeneracion del modelo base mediante la fusion de dos adaptadores LoRA: uno orientado a corregir la intrusion aleatoria de ingles en las respuestas (Multilingual-Fix) y otro que impone un estilo de escritura en chino (ZhStyle). El resultado se distribuye en formato GGUF para su uso con llama.cpp.

El modelo conserva la arquitectura del Qwen4-35B-A3B original, un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parametros totales segun los pesos en safetensors y aproximadamente 35.000 millones de parametros activos por token, segun indica el nombre. Mantiene la capacidad multimodal image-text-to-text del modelo base, con una ventana de contexto que el autor documenta como ampliable hasta 262.144 tokens en llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de fusion de LoRA para corregir un comportamiento problematico concreto (code-switching no deseado); por otro, advierte de que el filtrado de seguridad ha sido reducido de forma significativa, lo que lo hace inadecuado para entornos de produccion sin supervision. La licencia es Apache 2.0 y el repositorio ocupa 211,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) del modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 35.000 millones (segun denominacion del modelo) |
| Longitud de contexto | Hasta 262.144 tokens en llama.cpp (valor de `-c` documentado por el autor) |
| Tipos de cuantizacion | GGUF, con al menos Q4_K_M disponible en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo distribuido en shards, p. ej. `-00001-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (image-text-to-text) con 56.376 millones de parametros totales. Sobre esa base, huihui-ai fusiono dos LoRA: LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, destinada a corregir la aparicion aleatoria de ingles en las salidas, y komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA, que impone un estilo de redaccion en chino. Segun la model card, no se trata de un modelo "ablated" (no se han eliminado capas ni modulos), sino de una regeneracion por merge de adaptadores.

La model card precisa que solo se modificaron `lm_head` y los parametros situados por debajo de el: `linear_attn.out_proj`, las proyecciones de atencion (`k_proj`, `o_proj`, `q_proj`, `v_proj`), `mlp.gate`, `mlp.shared_expert.down_proj`, `mlp.shared_expert.gate_proj` y `mlp.shared_expert.up_proj`. El bloque de expertos (la parte MoE propiamente dicha) no se modifico. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales; el ajuste se limita a la fusion de los LoRA citados.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen4.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), segun la metadata del repo.
- Razonamiento y generacion de codigo, asumiendo las capacidades del Qwen4-35B-A3B base (no verificadas en esta ficha).
- Salida en chino con estilo controlado gracias al LoRA ZhStyle.
- Reduccion del code-switching ingles no deseado gracias al LoRA Multilingual-Fix.
- Contexto largo de hasta 262.144 tokens en llama.cpp.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Generacion de contenido en chino con estilo consistente: el LoRA ZhStyle permite producir textos con un registro uniforme, util para redaccion editorial o marketing en chino.
- Correccion de code-switching en pipelines multilingues: si un modelo base mezclaba ingles en respuestas en chino, esta variante reduce esa fuga, lo que simplifica el post-procesado.
- Prototipado de asistentes conversacionales en local: con llama.cpp y cuantizacion Q4_K_M se puede desplegar en hardware de gama alta sin depender de la nube.
- Investigacion sobre fusion de LoRA: sirve como caso de estudio reproducible de como dos adaptadores pueden combinarse para corregir comportamientos especificos sin reentrenar el modelo completo.
- Procesamiento de documentos largos con imagenes: la ventana de 262.144 tokens y la entrada image-text-to-text permiten analizar informes extensos con graficos en un solo contexto.
- Entornos de prueba controlados: adecuado para experimentacion interna donde se pueda revisar manualmente la salida, dado el reducido filtrado de seguridad.
- Evaluacion comparativa de variantes: util para medir el impacto de los LoRA en benchmarks de estilo e idioma frente al Qwen4-35B-A3B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 211,8 GB, pero la cuantizacion Q4_K_M reduce el peso a un rango aproximado de 20-25 GB (estimacion a partir de los 56.376 millones de parametros totales; no confirmada por el autor). El shard Q4_K_M se distribuye en dos ficheros.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) puede quedarse justa si se usa contexto largo; se recomienda A100 40/80 GB, H100 o multiples GPU consumer. Para precisiones mayores (Q8, FP16) se requiere hardware de centro de datos.
- Cabe en GPU consumer: probablemente en RTX 4090 o 3090 con Q4_K_M y contexto moderado; el contexto de 262.144 tokens exige mucha mas memoria y no es viable en consumer.
- Opciones de despliegue: llama.cpp (documentado por el autor con `llama-cli`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; habria que convertir a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF | 56.376.690.560 | Hasta 262.144 tokens (llama.cpp) | Apache 2.0 | GGUF | Variante con LoRA de estilo chino y correccion multilingue; filtrado de seguridad reducido |
| Qwen/Qwen4-35B-A3B (base) | 56.376.690.560 | No disponible en esta ficha | Apache 2.0 | Safetensors | Modelo original; sin los LoRA de estilo; filtrado de seguridad estandar |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | No disponible | No disponible | No disponible | LoRA | Adaptador centrado en corregir la fuga de ingles |
| komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA | No disponible | No disponible | No disponible | LoRA | Adaptador de estilo de escritura en chino |

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido de forma significativa segun la propia model card: puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias publicas, menores ni aplicaciones que exijan alta seguridad.
- El autor recomienda uso exclusivo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion inherente al modelo base; no se documenta mitigacion adicional.
- El sesgo hacia el chino (LoRA ZhStyle) puede degradar la calidad en otros idiomas; los idiomas soportados no estan documentados.
- El contexto de 262.144 tokens solo es alcanzable en llama.cpp y con memoria suficiente; en la practica el contexto efectivo puede ser menor.
- La fusion de LoRA puede introducir artefactos no evaluados; no hay benchmarks publicados que validen la calidad frente al base.
- El usuario asume toda la responsabilidad legal y etica sobre el contenido generado; huihui.ai declina responsabilidad.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de seguridad desaconsejan ese uso sin supervision adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA ZhStyle: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor: https://ko-fi.com/huihuiai

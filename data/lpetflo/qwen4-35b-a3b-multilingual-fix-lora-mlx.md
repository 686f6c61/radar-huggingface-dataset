# lpetflo/Qwen4-35B-A3B-Multilingual-Fix-LoRA-MLX

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LoRA-MLX es una conversion al formato MLX de un adaptador LoRA de correccion multilingue para el modelo base Qwen/Qwen4-35B-A3B. El adaptador original, publicado por LPFchan (version v3.2, rango 37), corrige fugas multilingues en mas de 60 idiomas: caracteres sueltos en chino simplificado, mezclas de escrituras y palabras en ingles que se infiltran en respuestas en otros idiomas. Esta version, subida por el usuario lpetflo, traslada el adaptador desde la exportacion GGUF del autor (sobre la que se ejecutaron los benchmarks publicados) al formato nativo de mlx-lm, para su uso en Apple Silicon.

La peculiaridad tecnica del adaptador es que no reentrena el modelo completo ni capas internas: ajusta unicamente la cabeza de lenguaje (`lm_head`, `output.weight` en GGUF), con factores LoRA de dimensiones `[2048, 37]` y `[37, 248320]` en f16. Esto lo convierte en un parche ligero de bajo coste computacional que se aplica en tiempo de carga sobre pesos cuantizados (oQ/oQh) en oMLX.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0.0 GB y fue creado el 11 de diciembre de 2026. Se distribuye bajo licencia Apache 2.0, heredada del modelo base. Es relevante para desarrolladores que despliegan Qwen4-35B-A3B en macOS con MLX y necesitan respuestas limpias en aleman y otros idiomas sin contaminacion de scripts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | No disponible (el adaptador solo contiene factores LoRA sobre `lm_head`) |
| Parametros activos | No disponible (modelo base MoE, dato no proporcionado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16 en los tensores del adaptador; se aplica sobre pesos base cuantizados oQ/oQh en oMLX |
| Idiomas soportados | 60+ idiomas segun la model card (correccion de fugas); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapters.safetensors`) + `adapter_config.json` en formato mlx-lm |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 que modifica exclusivamente la cabeza de lenguaje del modelo base Qwen4-35B-A3B. Los tensores `lm_head.lora_a` de forma `[2048, 37]` y `lm_head.lora_b` de forma `[37, 248320]` en f16 son identicos bit a bit a los del GGUF original (`output.weight.lora_a` / `output.weight.lora_b`). La conversion GGUF a MLX es un renombrado puro: llama.cpp ya almacena `lora_a` como `[in, rank]` y `lora_b` como `[rank, out]`, que coincide con el layout `LoRALinear` de mlx-lm. El script `convert_gguf_to_mlx.py` solo requiere `gguf`, `numpy` y `safetensors`, sin necesidad de Mac.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO. La model card indica que el autor original publica exportaciones GGUF (f16) y PEFT (bf16) que considera matematicamente identicas, aunque los valores de los factores difieren ligeramente mas alla del redondeo de formato (dos exportaciones de factorizacion del mismo efecto, con deltas de magnitud similar y pico |Delta| de aproximadamente 0.05). Esta conversion desciende del GGUF sobre el que se ejecutaron los benchmarks.

## Capacidades

- Correccion de fugas multilingues: elimina caracteres sueltos en chino simplificado, mezclas de escrituras y palabras en ingles que se infiltran en respuestas en mas de 60 idiomas.
- Generacion de texto multilingue limpia sobre el modelo base Qwen4-35B-A3B (las capacidades de razonamiento, codigo y matematicas provienen del modelo base, no del adaptador).
- Compatibilidad con oMLX (>= 0.8.1) mediante carga del adaptador en Model Settings, aplicandose sobre pesos cuantizados oQ/oQh.
- Compatibilidad con mlx-lm mediante `--adapter-path`.
- Ajuste de intensidad del adaptador: `lora_parameters.scale` en `adapter_config.json` (1.0 = fuerza publicada; equivale a `--lora-scaled ...:0.8` en llama.cpp con scale 0.8).
- Nota: mientras un adaptador LoRA esta adjunto, oMLX desactiva el MTP VLM (la ruta MTP evita el modulo envuelto). La cabeza draft MTP reutiliza la misma LM head.
- Soporte de tool calling, agentes, vision o thinking mode: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).

## Casos de uso

- Despliegue de Qwen4-35B-A3B en macOS con Apple Silicon: el adaptador en formato MLX se carga directamente en mlx-lm u oMLX sin conversion adicional, permitiendo usar el modelo base cuantizado con la correccion multilingue aplicada en tiempo de carga.
- Generacion de contenido en aleman: el adaptador corrige la infiltracion de palabras en ingles y caracteres chinos en respuestas en aleman, adecuado para redaccion, resumenes y atencion al usuario en ese idioma.
- Localizacion y traduccion multilingue: al reducir mezclas de escrituras en mas de 60 idiomas, mejora la coherencia de salidas en pipelines de traduccion automatica o generacion de documentacion localizada.
- Chatbots de atencion al cliente en idiomas no ingleses: evita que el modelo inserte terminos en ingles o caracteres de otros scripts en respuestas a usuarios, manteniendo la calidad linguistica en produccion.
- Evaluacion e investigacion de tecnicas LoRA: el adaptador es un caso de estudio de un parche de bajo rango (37) aplicado solo a `lm_head`, util para experimentar con escalado de adaptadores y comparar exportaciones GGUF frente a PEFT.
- Prototipado rapido en entornos sin GPU dedicada: al ejecutarse con mlx-lm en Apple Silicon, permite probar el modelo base con la correccion multilingue sin infraestructura CUDA.
- Integracion en pipelines de generacion con control de calidad linguistico: el ajuste de `scale` permite calibrar la fuerza de la correccion segun el idioma o el dominio, integrrable en un paso de post-procesado o carga configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los benchmarks publicados se ejecutaron sobre la exportacion GGUF del autor original, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otras) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador (los factores LoRA sobre `lm_head` son de pequeno tamano: 2048x37 y 37x248320 en f16); el requisito dominante es el del modelo base Qwen4-35B-A3B.
- GPU recomendadas: no disponible. El adaptador esta orientado a Apple Silicon mediante MLX (oMLX >= 0.8.1 o mlx-lm), no a GPU CUDA.
- Compatibilidad con GPU consumer: el adaptador en si es ligero, pero el modelo base de 35B condiciona el requisito de memoria; no se especifica en la informacion disponible si cabe en GPUs consumer concretas.
- Opciones de despliegue: oMLX (>= 0.8.1) y mlx-lm. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversion MLX (llama.cpp aplicaria el GGUF original, no esta conversion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lpetflo/Qwen4-35B-A3B-Multilingual-Fix-LoRA-MLX | Adaptador LoRA rango 37 sobre LM head | No disponible | safetensors (MLX) | Apache 2.0 | Hugging Face, 0 descargas |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (original) | Adaptador LoRA rango 37 sobre LM head | No disponible | GGUF (f16) y PEFT (bf16) | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (MoE, activos no disponibles) | No disponible | No disponible | Apache 2.0 (segun adaptador) | Hugging Face |

La diferencia principal entre las tres opciones es el formato y el ecosistema de despliegue: el original apunta a llama.cpp (GGUF) y PEFT, mientras que esta conversion apunta a MLX en Apple Silicon. El modelo base carece de la correccion multilingue que aporta el adaptador.

## Limitaciones y advertencias

- El adaptador solo modifica la cabeza de lenguaje; no corrige sesgos ni capacidades del modelo base Qwen4-35B-A3B, que no se documentan en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; persiste el del modelo base.
- Limitaciones de contexto e idioma: la lista concreta de los 60+ idiomas no esta disponible; la model card menciona especificamente aleman y correccion de fugas de chino simplificado e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de produccion.
- En oMLX, adjuntar el adaptador desactiva el MTP VLM; si se necesita vision con MTP, no puede combinarse con este LoRA.
- Las exportaciones GGUF y PEFT del autor original no son bit a bit identicas (pico |Delta| de aproximadamente 0.05); esta conversion reproduce el GGUF, no el PEFT, por lo que puede haber diferencias minimas frente a quien use la version PEFT.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- El ajuste de `scale` altera la fuerza de la correccion; valores distintos de 1.0 pueden degradar la calidad si se calibran mal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lpetflo/Qwen4-35B-A3B-Multilingual-Fix-LoRA-MLX
- Adaptador original (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

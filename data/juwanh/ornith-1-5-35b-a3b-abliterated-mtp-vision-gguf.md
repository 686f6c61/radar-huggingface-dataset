# JuwanH/Ornith-1.5-35B-A3B-abliterated-MTP-Vision-GGUF

## Resumen

Ornith-1.5-35B-A3B-abliterated-MTP-Vision-GGUF es una distribucion GGUF empaquetada por JuwanH que combina tres componentes preexistentes sobre el modelo base Ornith-1.5-35B-A3B (desarrollado por ornith-ai): pesos abliterated (sin censura) en cuantizacion Q4_K_M, una cabeza MTP (multi-token prediction) para decodificacion especulativa en llama.cpp y un proyector visual Q8_0 (mmproj) que habilita entrada de imagenes. El trabajo del autor es el injerto a nivel de GGUF, la configuracion de ejecucion y las mediciones publicadas.

El modelo emplea una arquitectura MoE (mezcla de expertos) identificada en los metadatos como `qwen3_5_moe`, con 40 bloques y una cabeza MTP adicional en el bloque 40. La ficha tecnica de Hugging Face reporta 446.571.248 parametros en safetensors, aunque el nombre comercial indica 35B totales con 3B activos; esta discrepancia no queda resuelta en la informacion disponible. El contexto configurado en las pruebas es de 49.152 tokens.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo multimodal abliterated con aceleracion MTP en hardware de borde (Jetson Orin, sm_87), y por otro, documenta de forma reproducible el proceso de injerto de una cabeza MTP y un proyector visual sobre un GGUF ajeno. La licencia es Apache-2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tags `qwen3_5_moe`), 40 bloques + 1 bloque MTP, hidden size 2048 |
| Parametros totales | 446.571.248 (safetensors); nombre comercial 35B; discrepancia no resuelta |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 49.152 tokens (configurado en pruebas con `-c 49152`) |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (mmproj), cache KV q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-35B-A3B, una arquitectura MoE con 40 bloques y dimension oculta de 2048, segun los metadatos del GGUF (`qwen35moe.block_count`). La cabeza MTP procede del GGUF oficial de ornith-ai y consta de 20 tensores (`attn_q/k/v/output`, `attn_q_norm/k_norm/norm`, `ffn_{gate,up,down}_exps`, `ffn_{gate,up,down}_shexp`, `ffn_gate_inp`, `ffn_gate_inp_shexp`, `nextn.eh_proj`, `nextn.enorm`, `nextn.hnorm`, `nextn.shared_head_norm`, `post_attention_norm`) anadidos como bloque 40. El injerto se realizo con un script Python (`graft_mtp.py`) que incrementa `block_count` de 40 a 41 y anade `nextn_predict_layers = 1`.

El proyector visual es el mmproj Q8_0 de Qwen3.6-35B-A3B, compatible porque tanto el hidden size del modelo de lenguaje como la salida del tower visual son 2048 (tower con profundidad 27, hidden 1152, salida 2048). Los pesos del lenguaje provienen de la version abliterated publicada por NjProVk. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, composicion ni procesos de RLHF/DPO. La innovacion tecnica destacable es la combinacion de decodificacion especulativa MTP con vision en un unico binario GGUF mas mmproj, con kernels CUDA q4mma/q6mma optimizados para sm_87.

## Capacidades

- Generacion de texto en ingles con modo abliterated (sin rechazo de contenido).
- Razonamiento y generacion de codigo, con rendimiento medido en prompts de codificacion (min_window, regex, decode_string).
- Entrada multimodal de imagen a texto (image-text-to-text) mediante mmproj.
- Lectura de texto en imagenes, incluida linea unica grande sobre fondo plano o invertido, con `--image-min-tokens 1024`.
- Decodificacion especulativa MTP con aceptacion medida del 65% (hasta 46% en narrativa).
- Compatibilidad con llama.cpp y llama-server; no se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingues limitadas al ingles declarado.

## Casos de uso

- Despliegue en hardware de borde: el modelo cabe en los aproximadamente 29 GB de memoria unificada de una Jetson Orin y ofrece 62,1 tok/s con MTP activo, adecuado para asistentes locales sin conexion.
- Procesamiento de documentos escaneados en el dispositivo: con `--image-min-tokens 1024` el modelo lee texto en imagenes a unos 1,9 s por imagen, util para digitalizacion en campo.
- Generacion de codigo en local: soporta prompts de codificacion estructurada con 63 a 70 tok/s, apropiado para autocompletado en entornos sin acceso a la nube.
- Investigacion sobre abliteration: permite estudiar el comportamiento de un modelo sin censura en tareas de analisis de contenido sensible, con licencia Apache-2.0.
- Evaluacion de decodificacion especulativa: la cabeza MTP injertada sirve como caso de estudio reproducible para medir tasas de aceptacion y ganancia de throughput en llama.cpp.
- Prototipado multimodal en Jetson: combinacion de vision y texto en un unico servidor llama-server con cache KV q8_0, para demos de VLM en robotica o inspeccion.
- Analisis de imagenes con contexto largo: la ventana de 49.152 tokens permite introducir varias imagenes y texto extenso en una misma peticion.

## Benchmarks y rendimiento

Rendimiento medido en Jetson Orin (sm_87, 10 hilos CPU, cache KV q8_0, `--spec-draft-n-max 2`, 4 prompts x 500 tokens):

| Configuracion | tok/s | Aceptacion MTP |
|---|---:|---:|
| q4mma on + cabeza MTP | 62,1 | 65% |
| q4mma on, sin cabeza | 52,2 | n/a |
| q4mma off + cabeza MTP | 57,0 | n/a |
| q4mma off, sin cabeza | 45,5 | n/a |

Rendimiento en prompts de codificacion (3 prompts, temperatura 0,6, con MTP):

| Semillas | Ejecuciones | q4mma on (aprobados) | q4mma off (aprobados) |
|---|---:|---:|---:|
| 1 a 26 | 54 | 33 | 48 |
| 31 a 60 | 90 | 65 | 66 |
| 61 a 90 | 90 | 66 | 57 |
| Total | 234 | 164 (70%) | 171 (73%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_M ocupa 21,7 GB; el mmproj Q8_0 anade 614 MB. En memoria unificada de Jetson Orin (~29 GB) funciona con cache KV q8_0 y contexto de 49.152 tokens.
- GPU recomendadas: Jetson Orin (sm_87) es el hardware validado; por tamano, cabria en GPUs con 24 GB o mas (RTX 4090, A100, H100), aunque no se han publicado mediciones en esas plataformas.
- GPU de consumo: cabe en RTX 4090 (24 GB) en Q4_K_M, dejando margen limitado para cache KV; en GPUs de 16 GB no cabe sin cuantizacion adicional.
- Despliegue: llama.cpp / llama-server con `--mmproj` para vision y `--spec-type draft-mtp` para MTP; los kernels q4mma/q6mma requieren el parche de https://github.com/Juwan-Hwang/llama.cpp-orin-sm87 (11 parches sobre el commit `e412c6f468b7`), aunque el comando de ejecucion funciona en builds oficiales sin ellos.
- Latencia: ~1,9 s por imagen con `--image-min-tokens 1024` (frente a ~0,6 s sin ese flag); reprocesamiento de prompt de 11.609 tokens en 9,9 s con `--cache-ram 0`, frente a 0,1 s en repeticiones consecutivas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | MTP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-abliterated-MTP-Vision (este) | 35B/3B activos (nominal) | 49.152 | Si (mmproj) | Si | Apache-2.0 | GGUF en HF |
| ornith-ai/Ornith-1.5-35B-A3B | 35B/3B activos | no disponible | no disponible | Si (cabeza original) | no disponible | HF |
| NjProVk/Ornith-1.5-35B-A3B-abliterated-GGUF | 35B/3B activos | no disponible | No | No | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.6-35B-A3B | 35B/3B activos | no disponible | Si (origen del mmproj) | no disponible | Apache-2.0 | HF |

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language`; el rendimiento en castellano no esta documentado.
- Modelo abliterated: elimina los mecanismos de rechazo, lo que implica riesgo de generar contenido danino, sesgado o ilegal sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion no evaluado; no hay benchmarks de veracidad publicados.
- La discrepancia entre los 446.571.248 parametros de safetensors y los 35B del nombre comercial no se aclara en la informacion disponible.
- La vision depende de un mmproj de otro modelo (Qwen3.6-35B-A3B); la calidad multimodal no esta validada mas alla de las pruebas de lectura de texto en imagenes.
- `--cache-ram 0` es necesario para evitar caidas de memoria libre en peticiones de imagen repetidas, a costa de reprocesar prompts largos.
- Los kernels q4mma/q6mma requieren parches no oficiales; los resultados de velocidad en otras GPUs no estan medidos.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Uso comercial permitido por Apache-2.0, pero la responsabilidad sobre el contenido generado sin censura recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/JuwanH/Ornith-1.5-35B-A3B-abliterated-MTP-Vision-GGUF
- Pesos abliterated: https://huggingface.co/NjProVk/Ornith-1.5-35B-A3B-abliterated-GGUF
- Modelo base y cabeza MTP: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Proyector visual: https://huggingface.co/eaddario/Qwen3.6-35B-A3B-GGUF
- Modelo Qwen origen del mmproj: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Parches llama.cpp para sm_87: https://github.com/Juwan-Hwang/llama.cpp-orin-sm87

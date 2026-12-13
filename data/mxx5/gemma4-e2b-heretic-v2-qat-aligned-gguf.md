# Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF

## Resumen

`Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF` es una cuantizacion GGUF del modelo Gemma 4 E2B-it de Google, publicada por el usuario Mxx5. Se trata de una version "abliterated" (tambien llamada decensored o uncensored) del checkpoint oficial, a la que se le han eliminado los mecanismos de rechazo mediante una tecnica de ablacion de direcciones en el espacio de activaciones. El resultado es un modelo multimodal (texto, imagen y audio) que responde a practicamente cualquier peticion, con 0 rechazos sobre 100 prompts de comportamiento danino segun la model card.

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un checkpoint entrenado con Quantization-Aware Training (QAT) sobre una retícula de 4 bits. La aportacion tecnica principal del autor es preservar esa retícula QAT exacta durante la conversion a GGUF, de modo que la cuantizacion `Q4_0` resultante mantiene la perplejidad del modelo BF16 original (48,25 frente a 48,36 en WikiText-2), algo que una cuantizacion `Q4_0` estandar no consigue (+10,1% de degradacion). El archivo principal ocupa 3,04 GB y el proyector multimodal 986 MB.

Con 4.628.569.635 parametros totales, licencia Apache 2.0 y soporte para texto, vision y audio, es una opcion ligera para desplegar un asistente multimodal sin restricciones de contenido en hardware de consumo, siempre que el usuario asuma las implicaciones eticas y legales de un modelo sin alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision + audio) con Per-Layer Embeddings (PLE) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q4_0` (237 tensores), `Q8_0` (41 tensores), `F32` (263 tensores); proyector multimodal en `F16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal + `mmproj` separado) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B-it, un transformer multimodal de Google que procesa texto, imagenes y audio. Incorpora Per-Layer Embeddings (PLE), con tablas `embed_tokens_per_layer` y `per_layer_model_proj` que el autor preserva intactas. El checkpoint de partida fue entrenado con QAT sobre una retícula de 4 bits (`q4_0`), lo que permite cuantizar a `Q4_0` con perdida minima de calidad si se respeta esa retícula.

Sobre ese base, el autor aplico una ablacion Heretic v2.1.0 con Arbitrary-Rank Ablation (ARA) directamente en `bfloat16`, sin cargar en 4 bits. La ablacion modifica solo 40 tensores (capas 14 a 33, proyecciones `self_attn.o_proj` y `mlp.down_proj`), un 9,58% de los parametros del modelo de lenguaje; el resto (capas 0-13, capa 34, proyecciones q/k/v/gate/up, PLE y torres de vision y audio) queda bit-exacto respecto a Google. Los parametros de ablacion incluyen `lora_rank=64`, `neighbor_count=2`, `preserve_row_magnitudes=true` y pesos de preservacion/steering de 0,1787 y 0,0012 respectivamente.

La innovacion de la cuantizacion es la recuperacion de la retícula QAT: para los 237 tensores no modificados se recuperan las escalas de bloque FP16 (`block_size=32`) mediante un barrido de `k` (1 a 8) y refinamiento por minimos cuadrados, logrando `rel_RMSE` de 0,0011-0,0014. Los 40 tensores desplazados fuera de la retícula por la ablacion (`rel_RMSE` 0,0354-0,0776) se detectan automaticamente y se guardan en `Q8_0` para evitar doble cuantizacion. Las embeddings atadas (`token_embd.weight`) tambien van en `Q8_0`, y normas, `layer_output_scale` y `rope_freqs` en `F32`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones sin mecanismos de rechazo (0/100 en `harmful_behaviors`).
- Comprension de imagenes (image-text-to-text) mediante el proyector multimodal `mmproj`.
- Procesamiento de audio (la model card menciona torre de audio y pipeline multimodal).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.
- Compatible con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Asistente conversacional sin filtros de contenido: el modelo responde a practicamente cualquier peticion, util para investigacion sobre alineamiento, red teaming y estudio de comportamientos que los modelos comerciales rechazan.
- Analisis de imagenes en local: con el `mmproj` en F16 (986 MB) y el modelo principal en 3,04 GB, se puede desplegar en un portatil con GPU de consumo para describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube.
- Transcripcion y analisis de audio: la torre de audio permite procesar entradas de voz o sonido en pipelines de investigacion sobre modelos multimodales.
- Evaluacion de tecnicas de abliteration: sirve como referencia para comparar metodos de eliminacion de rechazos (Heretic v2 ARA frente a otras tecnicas) midiendo rechazos y divergencia KL.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o material que otros modelos rechazan por politicas de contenido, en entornos controlados.
- Despliegue en Apple Silicon: el autor publica builds MLX especificos (multimodal 4,30 GB y solo texto 3,35 GB) para ejecucion nativa en Mac con `mlx-vlm` y `mlx-lm`.
- Prototipado rapido con llama.cpp o LM Studio: el GGUF Q4_0 con perplejidad paritaria a BF16 permite iterar en local con buena calidad y velocidad (99,82 tok/s de generacion en un M4 Pro).

## Benchmarks y rendimiento

Abliteration (Heretic v2.1.0, ensayo 59):

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (`harmful_behaviors`, 100 prompts) | 0/100 | 99/100 |
| Divergencia KL (`harmless_alpaca`, 100 prompts) | 0,0345 | 0 (por definicion) |

Perplejidad (`llama-perplexity`, WikiText-2 test, 40 chunks, `n_ctx=512`):

| Modelo | Tamano | PPL WikiText-2 | Delta vs BF16 |
|---|---|---|---|
| Heretic v2 BF16 (referencia) | 9,27 GB | 48,36 +/- 1,93 | 0,00% |
| Este modelo (`QAT-Q4_0` + `Q8_0`) | 3,04 GB | 48,25 +/- 1,92 | -0,22% (paridad BF16) |
| `llama-quantize Q4_0` estandar | 3,33 GB | 53,24 +/- 2,16 | +10,10% peor |

Velocidad (llama.cpp 1.1.1, Apple M4 Pro 24 GB, Metal, `-fa 1`):

| Metrica | Valor |
|---|---|
| Prompt processing (`pp512`) | 3889,54 +/- 8,39 tok/s (5 runs) |
| Generacion (`tg128`) | 99,82 +/- 0,11 tok/s (5 runs) |
| Vision (`--mmproj`) | verificada con `llama-mtmd-cli --jinja` (88 ms de codificacion de imagen) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,04 GB para el modelo principal en `Q4_0`/`Q8_0`; sumar 986 MB si se usa el proyector multimodal (unos 4 GB en total).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM libre; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 6 GB o mas.
- Apple Silicon: verificado en M4 Pro 24 GB con Metal (99,82 tok/s de generacion); builds MLX especificos disponibles.
- Opciones de despliegue: llama.cpp, LM Studio, y builds MLX (`mlx-vlm` para multimodal, `mlx-lm` para solo texto). Compatible con endpoints.
- Latencia y throughput: 3889,54 tok/s de prompt processing y 99,82 tok/s de generacion en M4 Pro; 88 ms de codificacion de imagen. No hay datos para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Rechazos | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (Heretic v2 QAT Q4_0) | 4,63 B | no disponible | Si (imagen + audio) | 0/100 | Apache 2.0 | GGUF, MLX |
| `google/gemma-4-E2B-it-qat-q4_0-unquantized` | 4,63 B | no disponible | Si | 99/100 | Gemma (uso sujeto a terminos) | safetensors |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-BF16` | 4,63 B | no disponible | Si | 0/100 | Apache 2.0 | safetensors BF16 |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX` | 4,63 B | no disponible | Si | 0/100 | Apache 2.0 | MLX |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria (por ejemplo, Llama o Qwen en tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin alineamiento de seguridad: responde a peticiones daninas (0/100 rechazos). No debe desplegarse en produccion orientada a usuarios finales sin moderacion externa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la ablacion puede alterar la calibracion y aumentar respuestas confiadas pero incorrectas.
- La ablacion modifica solo 40 tensores (9,58% de parametros del LM), pero la divergencia KL de 0,0345 indica un cambio medible en la distribucion de salida respecto al original.
- Idiomas soportados no documentados en la informacion disponible; no se puede garantizar calidad multilingue.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo sin verificar empiricamente.
- Restricciones de licencia: Apache 2.0 en este derivado, pero el modelo base de Google puede estar sujeto a los terminos de uso de Gemma; conviene revisar la compatibilidad para uso comercial.
- La cuantizacion depende de una recuperacion de retícula QAT especifica; re-cuantizar con herramientas estandar (`llama-quantize`) degrada la perplejidad mas de un 10%.
- El proyector multimodal se extrae sin tocar las torres de vision y audio, pero no se documentan evaluaciones de calidad multimodal mas alla de la verificacion de codificacion de imagen.
- Fecha de creacion del repositorio (2026-12-09) y actualizacion (2026-12-11): verificar que la version descargada coincide con la documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-BF16
- Checkpoint original de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Build MLX multimodal: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX
- Build MLX solo texto: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text

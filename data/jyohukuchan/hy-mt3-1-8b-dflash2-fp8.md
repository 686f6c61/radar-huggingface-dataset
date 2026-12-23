# jyohukuchan/Hy-MT3-1.8B-DFlash2-FP8

## Resumen

Hy-MT3-1.8B-DFlash2-FP8 es un modelo borrador (draft model) cuantizado en FP8 para decodificación especulativa DFlash-2, asociado al modelo de traducción tencent/Hy-MT3-1.8B. Lo publica el usuario jyohukuchan y su función no es generar texto de forma autónoma, sino proponer bloques de tokens candidatos que el modelo objetivo verifica, acelerando así la inferencia sin pérdida de calidad.

El checkpoint emplea el formato shelf-fpx-safetensors v4 (con fichero shelf_quantization.json) y está pensado exclusivamente para el runtime shelf, por lo que no se puede cargar directamente en Transformers ni en vLLM. Su arquitectura interna es DFlash2DraftModel con model_type qwen3, 4 capas, tamaño oculto 2048, atención GQA y un tamaño de bloque de borrador de 8 tokens.

Es relevante porque demuestra una vía práctica de aceleración de traducción multilingüe en 14 direcciones (en ↔ zh/ja/ko/es/fr/de/ru) sobre hardware AMD ROCm, con ganancias de throughput de hasta 2,13× respecto a decodificación autorregresiva y coincidencia exacta del 100% en las evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (model_type qwen3), 4 capas, hidden size 2048, intermediate size 4096, GQA (16 cabezas de atención, 2 de KV, head_dim 128), sliding_window 512 |
| Parametros totales | 171.462.784 lógicos (metadatos Hub: 171.713.892); embeddings y LM head se toman prestados del modelo objetivo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sliding_window de 512 en las capas del borrador) |
| Tipos de cuantizacion | FP8 e4m3 (29 tensores), int8_w32_fp16_g32 (2 libros de códigos del selector), bfloat16 para normas, convoluciones dinámicas y proyección oculta (35 tensores); 8,42 bpw efectivos |
| Idiomas soportados | en, zh, ja, ko, es, fr, de, ru |
| Licencia | apache-2.0 |
| Formato de pesos | shelf-fpx-safetensors v4 (shelf_quantization.json); fichero model.safetensors de 180.536.096 bytes (172,17 MiB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa DFlash-2 con 4 capas transformer y atención GQA. Incorpora convoluciones dinámicas (conv_kernel_size 2, conv_group_size 16), un selector de candidatos con selector_rank 32 y selector_top_k 16, y un tamaño de bloque de borrador de 8 tokens. Se acopla a 32 capas del modelo objetivo mediante target_layer_ids [4, 12, 20, 28]. El vocabulario es de 120.818 tokens con mask_token_id 120.817, y los embeddings y la LM head se reutilizan del modelo objetivo tencent/Hy-MT3-1.8B.

El entrenamiento se realizó sobre un corpus de 1.000.000 de muestras de traducción multilingüe en 14 direcciones (en ↔ zh/ja/ko/es/fr/de/ru), durante 250.000 pasos (1,0 época), con batch global de 4, seq_len 168, num_anchors 16, block_size 8, learning rate 3e-4 y kl_weight 0,2. La cuantización FP8 introduce un error relativo medio L2 de 0,02519 y máximo de 0,02651 frente a la versión BF16. El checkpoint BF16 de referencia es jyohukuchan/Hy-MT3-1.8B-DFlash2.

## Capacidades

- Generación de bloques candidatos de tokens para decodificación especulativa DFlash-2 (bloque de 8 tokens).
- Traducción multilingüe en 14 direcciones entre inglés y chino, japonés, coreano, español, francés, alemán y ruso, siempre verificada por el modelo objetivo tencent/Hy-MT3-1.8B.
- Selección de candidatos mediante selector con libros de códigos int8 y proyección oculta en bfloat16.
- Acoplamiento a capas intermedias del modelo objetivo (capas 4, 12, 20 y 28 de 32).
- No es un modelo autónomo: no genera texto por sí mismo ni soporta tool calling, agentes o razonamiento multi-paso de forma independiente.
- Compatibilidad con el runtime shelf en hardware AMD ROCm (gfx1201) con kv_cache_dtype fp8 y opción --dflash2-drafts 7.

## Casos de uso

- Aceleración de traducción en producción con tencent/Hy-MT3-1.8B: el borrador propone bloques de 8 tokens y el modelo objetivo los verifica, logrando 2,13× de throughput en 14 direcciones (254,38 tok/s frente a 119,46 tok/s autorregresivo) con 0 discrepancias en 140 muestras.
- Servicio de traducción de baja latencia en GPU AMD: sobre una Radeon AI PRO R9700 con el runtime shelf, el modelo permite servir traducciones JA↔EN a 244,24 tok/s (1,99× frente a autorregresivo) con coincidencia exacta del 100%.
- Despliegue con modelo objetivo cuantizado EXL3-INT8 4 bpw: combinado con kusuriya-labs/Hy-MT3-1.8B-EXL3-INT8-4bpw alcanza 563,64 tok/s a concurrencia 1 (1,70×) y 1.591,6 tok/s a concurrencia 8.
- Traducción multilingüe de documentos en 8 idiomas: cubre las 14 direcciones en ↔ zh/ja/ko/es/fr/de/ru con 100% de coincidencia exacta en 1.400 muestras retenidas, lo que permite integrarlo en pipelines de traducción sin degradar la salida del modelo objetivo.
- Inferencia en entornos con VRAM limitada: el checkpoint ocupa 172,17 MiB (frente a 327,05 MiB en BF16), lo que facilita co-alojar el borrador junto al modelo objetivo en la misma GPU.
- Evaluación de técnicas de decodificación especulativa: sirve como referencia reproducible para medir tau_accepted y tau_emitted en tareas de traducción con el runtime shelf.
- Prototipado en ROCm: permite validar flujos de cuantización FP8 con shelf-fpx-safetensors v4 y comparar el rendimiento frente a la versión BF16 del borrador.

## Benchmarks y rendimiento

Evaluación retenida en 14 direcciones (100 muestras por dirección, 1.400 en total), borrador BF16 en PyTorch con decodificación greedy, block_size 8 y modo selector:

| Configuración | Exact match | tau_accepted | tau_emitted |
|---|---|---|---|
| max_new_tokens = 16 | 1.400/1.400 (100,0%) | 2,0390 | 2,8390 |
| max_new_tokens = 64 | 1.400/1.400 (100,0%) | 2,0595 | 2,9074 |

Resultados por dirección (64 tokens, tau_accepted / tau_emitted): es-en 3,1774 / 3,8604; fr-en 3,0496 / 3,7421; de-en 2,9464 / 3,6735; ru-en 2,3691 / 3,1476; en-es 2,3330 / 3,1637; zh-en 2,1916 / 3,0219; en-fr 2,1672 / 3,0331; en-ja 2,1244 / 2,9823; ko-en 2,0174 / 2,8651; ja-en 1,9074 / 2,7721; en-ko 1,8010 / 2,6945; en-de 1,7088 / 2,6086; en-ru 1,6238 / 2,5397; en-zh 1,2046 / 2,0983. Exact match 100/100 en todas las direcciones.

Rendimiento en runtime shelf sobre 1× AMD Radeon AI PRO R9700 (gfx1201, kv_cache_dtype fp8, --dflash2-drafts 7):

| Modelo objetivo | Dataset | Concurrencia | AR tok/s | DFlash-2 FP8 tok/s | Speedup | tau_acc | tau_emit | Exact match vs AR |
|---|---|---:|---:|---:|---:|---:|---:|---|
| BF16 (tencent/Hy-MT3-1.8B) | JA↔EN 100 (96 tok) | c=1 | 122,54 | 244,24 | 1,99× | 1,7186 | 2,7186 | 100/100 |
| BF16 (tencent/Hy-MT3-1.8B) | 14-dir 140 (64 tok) | c=1 | 119,46 | 254,38 | 2,13× | 2,0165 | 3,0203 | 140/140 |
| EXL3-INT8 4 bpw | 14-dir 140 (64 tok, adaptativo) | c=1 | 331,18 | 563,64 | 1,70× | 1,9738 | 2,9768 | no disponible |
| EXL3-INT8 4 bpw | 14-dir 140 (64 tok, adaptativo) | c=8 | 1.591,6 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM del borrador: 172,17 MiB en FP8 (180.536.096 bytes), frente a 327,05 MiB en BF16; debe sumarse la memoria del modelo objetivo tencent/Hy-MT3-1.8B.
- GPU recomendada según la evaluación publicada: 1× AMD Radeon AI PRO R9700 (gfx1201) con ROCm y kv_cache_dtype fp8.
- Compatibilidad con GPU consumer: no disponible; el runtime shelf está orientado a ROCm y no se documenta soporte en tarjetas NVIDIA ni en GPU consumer.
- Opciones de despliegue: únicamente el runtime shelf (https://github.com/kusuriya-labs/shelf); no es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 244,24 tok/s (JA↔EN, c=1 con objetivo BF16), 254,38 tok/s (14 direcciones, c=1 con objetivo BF16) y 563,64 tok/s (c=1 con objetivo EXL3-INT8 4 bpw).
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-DFlash2-FP8 (este) | 171,46 M lógicos (FP8, 8,42 bpw) | no disponible (sliding_window 512) | 2,13× sobre AR con objetivo BF16; 100% exact match en 1.400 muestras | apache-2.0 | Hugging Face; solo runtime shelf |
| jyohukuchan/Hy-MT3-1.8B-DFlash2 (BF16) | 171,46 M lógicos | no disponible | tau_accepted 2,0390 / 2,0595 en evaluación retenida | no disponible | Hugging Face |
| tencent/Hy-MT3-1.8B (modelo objetivo) | 1,8 B (según nombre) | no disponible | 119,46 tok/s AR en R9700 (14 direcciones, c=1) | no disponible | Hugging Face |
| kusuriya-labs/Hy-MT3-1.8B-EXL3-INT8-4bpw (objetivo cuantizado) | 1,8 B (según nombre) | no disponible | 331,18 tok/s AR en R9700 (c=1); 1.591,6 tok/s a c=8 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: sin el modelo objetivo tencent/Hy-MT3-1.8B y el runtime shelf no produce salidas utilizables.
- Formato propietario shelf-fpx-safetensors v4: no se puede cargar en Transformers ni en vLLM, lo que restringe su integración a un único runtime.
- Dependencia de hardware AMD ROCm (evaluado en gfx1201); no hay datos de funcionamiento en NVIDIA.
- La cuantización FP8 introduce un error relativo L2 medio de 0,02519 y máximo de 0,02651 frente a BF16; el impacto en calidad final depende de la verificación del modelo objetivo.
- Cobertura lingüística limitada a 8 idiomas y 14 direcciones de traducción; no se documenta comportamiento fuera de ese conjunto.
- No hay información sobre sesgos, riesgo de alucinación ni robustez ante entradas adversas, ya que la verificación recae en el modelo objetivo.
- Licencia apache-2.0 en el borrador; las condiciones del modelo objetivo tencent/Hy-MT3-1.8B no se detallan en la información disponible y deben comprobarse antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/jyohukuchan/Hy-MT3-1.8B-DFlash2-FP8
- Versión BF16 del borrador: https://huggingface.co/jyohukuchan/Hy-MT3-1.8B-DFlash2
- Modelo objetivo: https://huggingface.co/tencent/Hy-MT3-1.8B
- Modelo objetivo cuantizado EXL3-INT8 4 bpw: https://huggingface.co/kusuriya-labs/Hy-MT3-1.8B-EXL3-INT8-4bpw
- Runtime shelf: https://github.com/kusuriya-labs/shelf

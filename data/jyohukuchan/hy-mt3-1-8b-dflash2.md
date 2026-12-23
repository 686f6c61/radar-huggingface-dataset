# jyohukuchan/Hy-MT3-1.8B-DFlash2

## Resumen

Hy-MT3-1.8B-DFlash2 es un modelo borrador (draft model) de decodificacion especulativa DFlash-2, publicado por el usuario jyohukuchan, disenado especificamente para acelerar la inferencia del modelo de traduccion tencent/Hy-MT3-1.8B. No es un modelo de lenguaje autonomo: propone bloques de tokens candidatos que el modelo objetivo verifica, manteniendo la salida identica a la decodificacion autorregresiva mientras reduce el numero de pasos de generacion.

El modelo se ha entrenado sobre 1.000.000 de muestras de traduccion multilingue en 14 direcciones (en ↔ zh/ja/ko/es/fr/de/ru) y se distribuye en bfloat16 con safetensors. Su arquitectura DFlash2DraftModel, con model_type qwen3, emplea 171.462.784 parametros logicos en 66 tensores, 4 capas ocultas con sliding_window de 512, atencion GQA (16 cabezas de consulta, 2 de clave/valor, head_dim 128) y un tamano de bloque de borrador de 8 tokens.

Su relevancia radica en que habilita aceleraciones de hasta 2,13x en el modelo objetivo BF16 con perdida nula (0 discrepancias en 1.400 muestras evaluadas), lo que lo convierte en una pieza practica para despliegues de traduccion de alto rendimiento en hardware AMD ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (model_type: qwen3) |
| Parametros totales | 171.462.784 (66 tensores logicos; embeddings y LM head prestados del modelo objetivo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sliding_window = 512 por capa) |
| Tipos de cuantizacion | bfloat16 (BF16); existe version FP8 separada (jyohukuchan/Hy-MT3-1.8B-DFlash2-FP8) |
| Idiomas soportados | en, zh, ja, ko, es, fr, de, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16-safetensors) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DFlash2DraftModel con model_type qwen3. Consta de 4 capas ocultas con hidden_size de 2048 e intermediate_size de 4096, atencion GQA con 16 cabezas de consulta y 2 de clave/valor (head_dim 128), y sliding_window de 512. Incorpora convoluciones dinamicas (conv_kernel_size 2, conv_group_size 16) y un selector de candidatos con selector_rank 32 y selector_top_k 16. El tamano de bloque de borrador es 8, y el acoplamiento con el modelo objetivo usa num_target_layers 32 con target_layer_ids [4, 12, 20, 28]. El vocabulario es de 120.818 tokens con mask_token_id 120.817; los embeddings y la LM head se toman prestados del modelo objetivo.

El entrenamiento se realizo sobre un corpus de 1.000.000 de muestras de traduccion multilingue en 14 direcciones, con 250.000 pasos (1,0 epoca), batch global de 4, seq_len 168, num_anchors 16, block_size 8, learning rate 3e-4 y kl_weight 0,2. La innovacion tecnica principal es la decodificacion especulativa DFlash-2 con seleccion de candidatos, que permite al modelo objetivo verificar propuestas de bloques de 8 tokens y aceptar multiples tokens por paso sin alterar la salida final.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre tencent/Hy-MT3-1.8B (BF16 o EXL3-INT8 como objetivo).
- Traduccion multilingue en 14 direcciones: en ↔ zh, ja, ko, es, fr, de, ru.
- Verificacion sin perdida: la salida final coincide exactamente con la decodificacion autorregresiva del modelo objetivo.
- Modo selector de candidatos con top_k 16 y rango 32.
- Compatibilidad con el runtime shelf (shelf-compute) y con cache KV en fp8.
- No soporta tool calling, agentes ni razonamiento multi-paso por si mismo: su funcion es exclusivamente la generacion de borradores.
- No dispone de capacidades de vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Traduccion automatica de alto rendimiento en produccion: desplegando el modelo objetivo tencent/Hy-MT3-1.8B junto a este borrador en shelf, se obtiene hasta 2,13x de aceleracion en BF16 y 1,70x en EXL3-INT8 a concurrencia 1, manteniendo la salida identica a la decodificacion autorregresiva.
- Servicio de traduccion multilingue con 14 direcciones: el borrador esta entrenado especificamente para en ↔ zh/ja/ko/es/fr/de/ru, por lo que cubre los pares mas demandados en entornos empresariales sin degradar la calidad.
- Despliegue en hardware AMD ROCm: el modelo se ha validado en una AMD Radeon AI PRO R9700 (gfx1201) con kv_cache_dtype fp8, lo que lo hace adecuado para infraestructura AMD en lugar de NVIDIA.
- Reduccion de coste en inferencia por lotes: a concurrencia 1 el speedup es de 1,99x-2,13x; con el modo adaptativo y Auto-AR fallback el sistema mantiene el rendimiento incluso a concurrencias altas (c=8, c=16).
- Integracion en pipelines de traduccion de documentos largos: el borrador acelera la generacion token a token en el modelo objetivo, util para procesar lotes de documentos con latencia reducida.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el modelo incluye metricas detalladas de tau_accepted y tau_emitted por direccion, lo que facilita reproducir y comparar variantes de borradores.

## Benchmarks y rendimiento

Evaluacion en 14 direcciones con 100 muestras retenidas por direccion (1.400 en total), borrador BF16, modo selector, block_size 8:

| Metrica | max_new_tokens = 16 | max_new_tokens = 64 |
|---|---|---|
| Exact match | 1.400 / 1.400 (100,0%, 0 discrepancias) | 1.400 / 1.400 (100,0%, 0 discrepancias) |
| tau_accepted | 2,0390 | 2,0595 |
| tau_emitted | 2,8390 | 2,9074 |

Rendimiento en shelf con AMD Radeon AI PRO R9700 (gfx1201), kv_cache_dtype fp8, --dflash2-drafts 7:

| Modelo objetivo | Dataset | Concurrencia | AR tok/s | DFlash-2 FP8 tok/s | Speedup | tau_acc | tau_emit | Exact match vs AR |
|---|---|---:|---:|---:|---:|---:|---:|---|
| BF16 (tencent/Hy-MT3-1.8B) | JA↔EN 100 (96 tok) | c=1 | 122,54 | 244,24 | 1,99x | 1,7186 | 2,7186 | 100/100 |
| BF16 (tencent/Hy-MT3-1.8B) | 14-dir 140 (64 tok) | c=1 | 119,46 | 254,38 | 2,13x | 2,0165 | 3,0203 | 140/140 |
| EXL3-INT8 4 bpw | 14-dir 140 (64 tok, adaptativo) | c=1 | 331,18 | 563,64 | 1,70x | 1,9738 | 2,9768 | no disponible |
| EXL3-INT8 4 bpw | 14-dir 140 (64 tok, adaptativo) | c=8 | 1.591,60 | 1.652,78 | 1,04x | 1,4894 | 2,4919 | no disponible |
| EXL3-INT8 4 bpw | 14-dir 140 (64 tok, Auto-AR) | c=16 | 2.417,76 | 2.412,43 | 1,00x | no disponible | no disponible | Auto-AR fallback |

Desglose por direccion (max_new_tokens = 64, tau_accepted / tau_emitted): es-en 3,1774 / 3,8604; fr-en 3,0496 / 3,7421; de-en 2,9464 / 3,6735; ru-en 2,3691 / 3,1476; en-es 2,3330 / 3,1637; zh-en 2,1916 / 3,0219; en-fr 2,1672 / 3,0331; en-ja 2,1244 / 2,9823; ko-en 2,0174 / 2,8651; ja-en 1,9074 / 2,7721; en-ko 1,8010 / 2,6945; en-de 1,7088 / 2,6086; en-ru 1,6238 / 2,5397; en-zh 1,2046 / 2,0983.

## Requisitos de hardware

- VRAM estimada para el borrador BF16: 342.932.672 bytes (327,05 MiB) solo de pesos; hay que sumar el modelo objetivo tencent/Hy-MT3-1.8B (no disponible el detalle exacto de VRAM total).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201) validada en la documentacion; no se han publicado resultados en NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU consumer: no disponible (no se especifica).
- Opciones de despliegue: runtime shelf (shelf-compute) con los flags --model-dir, --dflash2-model-dir, --dflash2-drafts 7, --dflash2-adaptive y --kv-cache-dtype fp8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en BF16 con c=1 se alcanzan 244,24-254,38 tok/s; en EXL3-INT8 con c=1, 563,64 tok/s; con c=8, 1.652,78 tok/s; con c=16, 2.412,43 tok/s (Auto-AR fallback).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-DFlash2 | Borrador DFlash-2 | 171.462.784 | no disponible (sliding_window 512) | Apache-2.0 | Hugging Face |
| Hy-MT3-1.8B-DFlash2-FP8 | Borrador DFlash-2 cuantizado FP8 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| tencent/Hy-MT3-1.8B | Modelo objetivo de traduccion | no disponible | no disponible | Apache-2.0 | Hugging Face |
| kusuriya-labs/Hy-MT3-1.8B-EXL3-INT8-4bpw | Modelo objetivo cuantizado EXL3-INT8 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos borradores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: requiere tencent/Hy-MT3-1.8B (BF16 o EXL3-INT8) y un runtime de decodificacion especulativa como shelf para funcionar.
- La ventana deslizante por capa es de 512 tokens; el contexto efectivo del modelo objetivo no se detalla.
- El entrenamiento cubre exclusivamente 14 direcciones de traduccion; no se ha validado para otras tareas (codigo, razonamiento, generacion abierta).
- A concurrencia alta (c=16) el speedup cae a 1,00x con Auto-AR fallback; el beneficio real se concentra en concurrencia baja.
- El modelo se ha validado en hardware AMD ROCm (gfx1201); el comportamiento en CUDA/NVIDIA no esta documentado.
- Riesgo de alucinacion: no aplica de forma directa porque la salida se verifica contra el modelo objetivo, pero depende de la calidad de este.
- Restricciones de licencia: Apache-2.0, compatible con uso comercial, aunque conviene revisar la licencia del modelo objetivo y del runtime shelf.
- El recuento de parametros no esta verificado por la plataforma; el tamano del repo (0,3 GB) coincide con los pesos BF16, pero no se deben inferir requisitos de VRAM solo a partir de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jyohukuchan/Hy-MT3-1.8B-DFlash2
- Version FP8: https://huggingface.co/jyohukuchan/Hy-MT3-1.8B-DFlash2-FP8
- Modelo objetivo: https://huggingface.co/tencent/Hy-MT3-1.8B
- Modelo objetivo cuantizado EXL3-INT8: https://huggingface.co/kusuriya-labs/Hy-MT3-1.8B-EXL3-INT8-4bpw
- Runtime shelf: https://github.com/kusuriya-labs/shelf

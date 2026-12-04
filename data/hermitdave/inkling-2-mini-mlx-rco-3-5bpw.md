# hermitdave/Inkling-2-Mini-MLX-RCO-3.5bpw

## Resumen

Inkling-2-Mini-MLX-RCO-3.5bpw es una cuantizacion de precision mixta del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario hermitdave y orientada especificamente a Apple Silicon mediante la libreria mlx-lm. El modelo emplea una arquitectura MoE (mixture of experts) con un total de 26.388.641.280 parametros y un esquema de cuantizacion RCO (mixed-precision) de aproximadamente 3,5 bits por peso, complementado con embeddings de tokens y `lm_head` en 8 bits afines con grupo 64. El repositorio ocupa 16,7 GB y los safetensors suman 13,402 GB (12,481 GiB).

La relevancia de esta publicacion radica en que demuestra que es posible servir un modelo MoE de 26B parametros en hardware de consumo Apple Silicon con un pico de memoria medido de 12,914 GB en MLX-LM para generacion corta. Incorpora ademas la cabeza oficial DSpark/MTP (multi-token prediction) para decodificacion especulativa, con ganancias de throughput de 1,12x en prompts cortos y 1,17x en prompts largos sobre un M3 Max de 64 GB.

La model card documenta un protocolo de fidelidad estadistica frente al teacher BF16 dequantizado, con una divergencia KL de 0,0519 y un acuerdo top-1 del 89,07%, y concluye que la cuantizacion es "estadisticamente sin perdida" en un protocolo pareado de cinco tareas, sin degradacion significativa bajo correccion de Bonferroni (alfa = 0,01). La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con cabeza MTP/DSpark; runtime MLX (mlx-lm) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens segun config (`mtp_config.max_position_embeddings`); probado directamente 5.110 tokens de prompt + 256 de salida; hasta ~260.035 tokens con KV 4-bit en M3 Max de 64 GB |
| Tipos de cuantizacion | Pesos RCO mixed-precision ~3,5 bpw; embeddings y `lm_head` 8-bit affine group 64; sidecar DSpark BF16 en disco (8-bit en runtime); KV-cache configurable off / 8-bit / 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repo de 16,7 GB, safetensors 13,402 GB / 12,481 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE (Inkling-2-Mini de Thinking Machines) con 26,39B parametros totales y una cabeza MTP (multi-token prediction) denominada DSpark, que actua como draft head para decodificacion especulativa. La arquitectura presenta 48 visitas de capa por token, de las cuales ocho son de atencion completa y el resto corresponden a ventanas deslizantes; esta estructura condiciona el coste del KV-cache (unos 32 KiB/token en BF16 para las visitas de atencion completa, mas una cache fija de ventana deslizante de ~160 MiB). La cuantizacion RCO redistribuye la precision entre expertos y capas, manteniendo embeddings y `lm_head` en 8 bits afines con grupo 64 para preservar la calidad del vocabulario.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica documentada por el autor de la cuantizacion es el protocolo de fidelidad pareada: comparacion de logits contra un teacher BF16 dequantizado localmente sobre 8 filas de WikiText-2 (512 tokens) para KL y top-1, y 256 filas para perplejidad completa, con PPL del teacher de 8,4582. El checkpoint actual obtiene KL 0,0519 ± 0,0012, acuerdo top-1 del 89,07% ± 0,61 y PPL completa de 8,7776 ± 0,1659, con un delta de entropia cruzada de +0,0371 frente al teacher.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado image-text-to-text (entrada imagen-texto).
- Procesamiento multimodal de entrada (imagen y texto) segun el `pipeline_tag` del repositorio.
- Razonamiento de un solo paso evaluado en tareas zero-shot: ARC-Challenge, ARC-Easy, HellaSwag, WinoGrande y MMLU.
- Decodificacion especulativa mediante la cabeza DSpark/MTP, con 1,44-1,58 tokens aceptados por ronda y 0,77-0,80 de aceptacion posicional.
- Soporte de KV-cache cuantizado en 8 y 4 bits para extender el contexto efectivo en memoria limitada.
- Recuperacion determinista de aguja en contexto largo: respuestas correctas verificadas a 4.038, 32.041, 128.059 y 260.035 tokens de prompt con KV 4-bit en un M3 Max de 64 GB.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se sirve con mlx-lm o MLX-Serve en Apple Silicon con un pico de 12,914 GB, lo que permite mantener conversaciones multi-turno en un equipo de 16 GB de memoria unificada sin depender de la nube.
- Procesamiento de documentos largos con KV 4-bit: en un M3 Max de 64 GB se ha validado recuperacion de informacion hasta ~260.000 tokens de prompt, adecuado para analisis de contratos, expedientes o bases de codigo extensas en local.
- Generacion asistida con decodificacion especulativa: la cabeza DSpark aporta 1,12x-1,17x de throughput (79,82 a 89,26 tok/s en prompts cortos; 72,78 a 85,08 tok/s en prompts de 5.110 tokens), util para interfaces interactivas de escritura o chat.
- Evaluacion y prototipado de investigacion: el repositorio incluye ficheros de validacion (`validation/zero_shot_current.json`) y un protocolo reproducible de fidelidad frente al teacher, lo que facilita comparar variantes de cuantizacion en estudios de compresion.
- Despliegue de bajo coste en flotas de Mac: al ser Apache 2.0 y ejecutable con MLX-Serve (estado `ready` confirmado), encaja en entornos de desarrollo y CI sobre hardware Apple sin licencias adicionales.
- Tareas multimodales imagen-texto: el pipeline image-text-to-text permite prototipar descripcion de imagenes o respuesta a preguntas visuales en local, aunque no se documentan benchmarks especificos de vision.
- Clasificacion y respuesta zero-shot: los resultados medidos en ARC, HellaSwag, WinoGrande y MMLU (59,00%-88,50%) permiten usarlo como baseline ligero en pipelines de evaluacion automatizada.

## Benchmarks y rendimiento

Resultados zero-shot del checkpoint actual frente a la version RCO 3.5 anterior (400 items por tarea, temperatura 0, McNemar exacto pareado, alfa corregida 0,01):

| Tarea | RCO 3.5 anterior | Actual | Delta | p(McNemar) |
|---|---:|---:|---:|---:|
| ARC-Challenge | 62,00% | 62,75% | +0,75 pp | 0,5488 |
| ARC-Easy | 88,25% | 88,50% | +0,25 pp | 1,0000 |
| HellaSwag | 46,75% | 46,75% | 0,00 pp | 1,0000 |
| WinoGrande | 51,25% | 52,75% | +1,50 pp | 0,2101 |
| MMLU | 59,50% | 59,00% | -0,50 pp | 0,6875 |

Fidelidad frente al teacher BF16 (WikiText-2):

| Metrica | Checkpoint actual | RCO 3.5 anterior |
|---|---:|---:|
| KL vs teacher | 0,0519 ± 0,0012 | 0,0513 ± 0,0012 |
| Acuerdo top-1 | 89,07% ± 0,61 | 89,46% ± 0,61 |
| PPL completa | 8,7776 ± 0,1659 | 8,7759 ± 0,1661 |
| Delta CE vs teacher | +0,0371 ± 0,0012 | +0,0369 ± 0,0012 |

Calidad del KV-cache (8 filas WikiText, 511 objetivos por fila, MTP off):

| Modo KV | CE | Delta CE | Top-1 vs teacher |
|---|---:|---:|---:|
| off | 2,2414 | +0,0362 ± 0,0077 | 89,21% ± 0,46 |
| `--kv-quant 8` | 2,2427 | +0,0376 ± 0,0074 | 89,04% ± 0,60 |
| `--kv-quant 4` | 2,2465 | +0,0413 ± 0,0064 | 87,99% ± 0,23 |

Throughput en M3 Max 64 GB con MLX-Serve 26.11.4, 256 tokens de salida:

| Prompt | MTP off | Profundidad 1 | Ganancia |
|---|---:|---:|---:|
| Corto, 32 tokens | 79,82 tok/s | 89,26 tok/s | 1,12x |
| Largo, 5.110 tokens | 72,78 tok/s | 85,08 tok/s | 1,17x |

## Requisitos de hardware

- VRAM/memoria estimada: pico medido de 12,914 GB en MLX-LM para generacion corta; safetensors de 13,402 GB en disco.
- Hardware recomendado: Apple Silicon con memoria unificada; validado en M3 Max de 64 GB. Cabe en equipos de 16 GB con contexto practico de 8k-16k tokens en BF16 KV, 32k-64k con `--kv-quant 8` y potencialmente 64k+ con `--kv-quant 4` (no validado en 16 GB).
- GPU NVIDIA: no disponible; el repositorio es especifico de MLX y no documenta ruta CUDA.
- Coste de KV-cache: ~32 KiB/token en BF16 para las ocho visitas de atencion completa, mas ~160 MiB fijos de ventana deslizante; ~16 KiB/token en 8 bits y ~8 KiB/token en 4 bits.
- Opciones de despliegue: mlx-lm y MLX-Serve (estado `ready` confirmado); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 79,82-89,26 tok/s (prompt corto) y 72,78-85,08 tok/s (prompt largo) con y sin DSpark en M3 Max 64 GB; prefill medido de 4,4 s a 4.038 tokens y 622,0 s a 260.035 tokens incluyendo subida de prompt, prefill y 12 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-RCO-3.5bpw (este) | 26,39B totales (MoE) | 1.048.576 config; ~260k validado con KV 4-bit | MMLU 59,00%; ARC-C 62,75%; HellaSwag 46,75%; ~80-89 tok/s en M3 Max | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-MLX-RCO-3.5bpw (version anterior) | 26,39B totales (MoE) | misma config | MMLU 59,50%; ARC-C 62,00%; PPL 8,7759 | Apache 2.0 | Sustituida en el mismo repo |
| thinkingmachines/Inkling-2-Mini (base BF16) | 26,39B totales (MoE) | 1.048.576 config | Teacher PPL 8,4582 | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible aunque no significativa: delta CE de +0,0371 y KL de 0,0519 frente al teacher BF16; el veredicto "estadisticamente sin perdida" se refiere a no degradacion significativa bajo el protocolo de cinco tareas, no a identidad bit a bit.
- El contexto de 1.048.576 tokens es un techo del formato del modelo, no un contexto practico de servicio: en un dispositivo de 16 GB el rango realista es de 8k-16k tokens en BF16 KV.
- El contexto de ~260k tokens solo se ha validado en un M3 Max de 64 GB con `--kv-quant 4` y MTP desactivado, con tiempos de pared de hasta 622 s; no hay evidencia de margen en 16 GB.
- El KV 4-bit anade una penalizacion de CE de +0,0413 y una caida de ~1,2 puntos de top-1 respecto a KV sin cuantizar en la sonda de 8 filas.
- El repositorio esta especifico de MLX y Apple Silicon; no se documenta soporte para CUDA, vLLM, llama.cpp ni Ollama.
- La model card no documenta sesgos conocidos, tasas de alucinacion, idiomas soportados ni comportamiento de tool calling o agentes; no hay datos para evaluar estos aspectos.
- El sidecar DSpark se almacena en BF16 en disco y se cuantiza a 8 bits en runtime; rutas de ejecucion distintas de la soportada pueden degradar la decodificacion especulativa.
- El repositorio se declara "superseded-in-place": el ID se mantiene por continuidad pero los pesos han cambiado respecto al checkpoint anterior, lo que puede romper la reproducibilidad de experimentos que referencien el mismo ID.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos derivados deben verificarse contra las condiciones del autor original (thinkingmachines) antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hermitdave/Inkling-2-Mini-MLX-RCO-3.5bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Libreria MLX-LM: no disponible enlace directo en la informacion proporcionada
- MLX-Serve: no disponible enlace directo en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
- Fichero de validacion citado: `validation/zero_shot_current.json` (dentro del repositorio)

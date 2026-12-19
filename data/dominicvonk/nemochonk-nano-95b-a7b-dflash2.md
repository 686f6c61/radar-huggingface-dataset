# DominicVonk/NemoChonk-Nano-95B-A7B-DFlash2

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2 es un modelo borrador (draft model) de decodificacion especulativa de 5 capas y 559,84 millones de parametros en BF16, desarrollado por DominicVonk para el modelo objetivo `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Implementa la arquitectura DFlash2, compatible con el runtime Splash (Metal) y con NVIDIA NeMo AutoModel, y se distribuye en formato MLX/safetensors para Apple Silicon.

No es un modelo de proposito general: su funcion es acelerar la inferencia del modelo objetivo prediciendo multiples tokens por ciclo, que luego se verifican contra los logits del modelo grande. Con 559,84 M de parametros y una huella de 485,58 MiB cargado en Splash, logra 2,33 tokens por ciclo en Python y 2,04 en la evaluacion global greedy, lo que lo convierte en una pieza practica para reducir la latencia de un MoE de 95B (A7B) en hardware Apple.

Es relevante ahora porque demuestra que el entrenamiento de draft models de decodificacion especulativa es viable en un unico Mac Studio de 128 GiB (M4 Max), sin cache de estados ocultos en disco, y porque publica codigo de entrenamiento, logs y un checkpoint de arranque en caliente para escalar en clusters multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft model (transformer de 5 capas, atencion no causal, `is_causal=false`) |
| Parametros totales | 559.838.464 (559,84 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `sliding_window=2048` (ventana deslizante del draft); contexto objetivo de referencia 4K en las pruebas |
| Tipos de cuantizacion | BF16 para pesos del draft; proyecciones `af4g64` en el runtime Splash; el modelo objetivo usa Q8 y MXFP4 en las pruebas |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), BF16 |

Detalles adicionales de configuracion: 16 cabezas de query y 2 de KV, `head_dim=128`, `intermediate_size=6144`, `rope_theta=10000.0`, `rms_norm_eps=1e-6`, `block_size=8`, convoluciones dinamicas depthwise de grupo 16 con 2 taps alrededor de atencion y MLP, selector de rutas pairwise de rango 256 y top-16, y `mask_token_id=500` (`<SPECIAL_500>`) emparejado con un `mask_embedding` BF16 aprendido de dimension 3072.

## Arquitectura y entrenamiento

El modelo sigue la especificacion `DFlash2DraftModel` de Splash (`DraftCheckpoint.cpp` / `DFlashDraft.cpp`) y de NVIDIA NeMo AutoModel. Lee cinco taps de estados ocultos del modelo objetivo en las capas `[5, 21, 39, 57, 72]` (cuatro lecturas residuales anchas de capas dispersas mas la lectura final) mediante una proyeccion `fc` de 5 taps. El backbone tiene 5 capas con atencion no causal, convoluciones dinamicas depthwise de 2 taps y un selector pairwise de candidatos que elige la ruta de decodificacion.

El entrenamiento se realizo integramente en un Apple Silicon Mac Studio de 128 GiB (M4 Max), sin cache de estados ocultos en disco, extrayendo los taps BF16 en streaming desde el runtime Metal de Splash (`nemochonk-extract`, 8 lanes en lote a ~960-983 tok/s) hacia un entrenador MLX con forward/backward en BF16, AdamW maestro en FP32 y entropia cruzada troceada con VJP personalizado sobre un vocabulario de 262.144 tokens. Se dividio en dos fases: Stage 1 (warmup amplio, 1.999 pasos, 7,49 M de tokens, 4 h 08 min) con 15.999 secuencias de codigo, chat multi-turno y matematicas (`Magicoder-Evol-Instruct`, `CodeFeedback`, `Capybara`, `OpenMathInstruct-1`), `lr=3e-4`, `grad_accum=8`, `num_anchors=64`; y Stage 2 (ajuste 100% on-policy, 1.692 pasos en 4 epocas, 6,34 M de tokens on-policy, ~4 h 50 min) con 3.386 respuestas regeneradas directamente desde NemoChonk-Nano (65% greedy, 35% muestreadas con `T=0.7, top_p=0.95`, 20% con `reasoning_effort="low"` y formato de prompt Tekken v15 con etiquetas think, 98,0% de acuerdo en `tap[4]`), `num_anchors=128`, `lr=2e-4 → 9.3e-6`. En total, 13,8 M de tokens y 3.691 pasos de optimizador.

## Capacidades

- Prediccion de tokens especulativa para el modelo objetivo `mistralai/NemoChonk-Nano-95B-A7B-Preview`: genera bloques de 8 tokens candidatos por ciclo.
- Decodificacion multi-token con verificacion contra los logits exactos de la capa 72 del modelo objetivo (rechazo por muestreo con `T=1.0, top_p=0.95`).
- Selector pairwise de rutas de rango 256 con top-16 para elegir candidatos durante la decodificacion secuencial.
- Soporte de modo thinking: entrenado con un 20% de turnos con `reasoning_effort="low"` y formato de prompt Tekken v15 con etiquetas think.
- Dominios cubiertos en el entrenamiento: codigo Python, TypeScript/SQL, sistemas y prosa, ademas de chat multi-turno y matematicas.
- Integracion con el runtime Splash (Metal, Apple Silicon) mediante `DraftCheckpointLoader`, `loadDFlashDraftWeights` y `DFlashDraft`.
- Compatibilidad declarada con NVIDIA NeMo AutoModel (`dflash2`) y con el formato MLX.
- No es un modelo de generacion autonoma: no se usa como modelo base ni para tareas fuera de la decodificacion especulativa.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: cargar el draft en Splash junto al modelo objetivo Q8 y reducir la latencia por token en un Mac Studio M4 Max; el ciclo completo de 4 filas con verificacion y DFlash2 de una pasada se situa en ~23,8 ms, por debajo de los 26,17 ms del ciclo MTP-3 de 3 pasos del MoE nativo.
- Servicio de generacion de codigo en estacion de trabajo: con 2,33 tok/cyc en Python y 2,18 tok/cyc en TypeScript/SQL, es adecuado para asistentes de codigo interactivos donde la latencia percibida es critica y el hardware es un Mac con memoria unificada.
- Investigacion en decodificacion especulativa: el checkpoint y el codigo de entrenamiento permiten reproducir y extender experimentos de draft models con taps de estados ocultos y selectores pairwise.
- Arranque en caliente para escalado en cluster: el checkpoint v1 esta pensado como warm-start para continuar el entrenamiento con 50-100 M+ de tokens on-policy en clusters multi-GPU.
- Evaluacion comparativa de metodos de aceleracion: sirve para medir frente a MTP-3 u otras tecnicas de draft con las mismas condiciones de contexto (ring de 2048, `block=8`).
- Integracion en pipelines de agentes con razonamiento: al soportar turnos con `reasoning_effort="low"` y etiquetas think, puede acelerar respuestas de agentes que alternan razonamiento breve y generacion de codigo.
- Prototipado de runtimes Metal: el PR de Splash (`incoai/splash#1312`) y el extractor Metal online permiten validar implementaciones de draft models en GPU Apple.

## Benchmarks y rendimiento

Validacion on-policy con 48 prompts no vistos y 40 anclas por secuencia, caminata secuencial del selector en greedy y rechazo por muestreo exacto con los logits de la capa 72 del objetivo (`T=1.0, top_p=0.95`):

| Categoria (n) | val_loss | base_acc | sel_acc | recall@16 | 4 filas greedy (tok/cyc) | 8 filas greedy (tok/cyc) | 8 filas sampled (tok/cyc) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Overall (48) | 5.960 | 0.240 | 0.229 | 0.535 | 1.897 | 2.040 | 1.900 |
| Python (12) | 4.953 | 0.300 | 0.290 | 0.624 | 2.133 | 2.334 | 2.312 |
| TypeScript / SQL (12) | 5.555 | 0.267 | 0.256 | 0.588 | 2.010 | 2.177 | 2.036 |
| Systems (12) | 6.016 | 0.242 | 0.237 | 0.529 | 1.902 | 2.082 | 1.786 |
| Prose (12) | 7.318 | 0.150 | 0.131 | 0.399 | 1.544 | 1.567 | 1.464 |

Precision por posicion en la caminata secuencial (`k = 1..7`): `[49,9%, 36,4%, 24,8%, 18,8%, 13,2%, 8,6%, 6,5%]`.

Latencia en Splash Metal (ring de contexto 2048, 1 lane, `block=8`, `allocated=485,58 MiB`, `hasMaskEmbedding=1`):

| Componente | GPU mediana | Wall mediana |
| --- | ---: | ---: |
| Backbone DFlash2 de 5 capas (`addLayers`) | 1,27 ms | 1,48 ms |
| Pasada completa (capas + cabeza Q4 de 262K + selector) | 2,41 ms | 2,64 ms |
| Pasada completa (capas + subconjunto Q4 de vocabulario de 64K + selector) | 1,70 ms | 1,93 ms |

Contexto de verificacion del objetivo (`--weights auto` tronco Q8, 4K de contexto en M4 Max): decodificacion de 1 fila 13,94 ms; verificacion pura de 4 filas 21,08 ms (sampled) / 22,40 ms (greedy), ~23,8 ms total con DFlash2 de una pasada; verificacion pura de 8 filas 31,63 ms (sampled) / 33,70 ms (greedy), con +11 ms sobre 4 filas por activar mas expertos distintos en el MoE MXFP4 29x512 de Nano.

## Requisitos de hardware

- VRAM/memoria: 1,12 GB en disco en BF16; 485,58 MiB cargados en Splash (proyecciones `af4g64` mas normas, convoluciones, codebooks y mascara en BF16). El modelo objetivo Q8 con 4K de contexto y el tronco completo requieren memoria unificada adicional, no cuantificada en la informacion disponible.
- GPU recomendadas: Apple Silicon con Metal, validado en un Mac Studio M4 Max de 128 GiB. No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el modelo objetivo; el draft por si solo ocupa menos de 500 MiB. No se especifican modelos concretos de Mac ni de GPU NVIDIA.
- Opciones de despliegue: runtime Splash (Metal, Apple Silicon) con `DraftCheckpointLoader` / `DFlashDraft`; MLX; compatibilidad declarada con NVIDIA NeMo AutoModel (`dflash2`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: backbone de 5 capas 1,27 ms en GPU (1,48 ms wall); pasada completa 2,41 ms (2,64 ms wall) con cabeza Q4 de 262K y 1,70 ms (1,93 ms wall) con subconjunto de 64K; extraccion de taps en entrenamiento a ~960-983 tok/s con 8 lanes en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2 | 559,84 M (draft) | `sliding_window=2048` | 2,04 tok/cyc greedy global; 2,33 en Python | apache-2.0 | Hugging Face (MLX/safetensors) |
| MTP-3 nativo de NemoChonk-Nano-95B-A7B-Preview | no disponible | no disponible | ciclo de 3 pasos en 26,17 ms (frente a ~23,8 ms con DFlash2) | no disponible | incluido en el modelo objetivo |
| Otros draft models DFlash2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros draft models comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un draft model, no un modelo de generacion: no debe usarse de forma autonoma ni con prompts fuera del modelo objetivo para el que fue entrenado.
- Solo soporta ingles (`en`); el rendimiento en otros idiomas no esta evaluado.
- El checkpoint es una version v1 entrenada con 13,8 M de tokens; el propio autor lo describe como punto de partida para escalar, no como resultado final.
- La precision decae rapidamente con la posicion en el bloque: del 49,9% en `k=1` al 6,5% en `k=7`, lo que limita la ganancia en bloques largos.
- El rendimiento en prosa es claramente inferior al de codigo (1,544-1,567 tok/cyc frente a 2,133-2,334 en Python), con `val_loss` de 7,318 y `recall@16` de 0,399.
- La verificacion de 8 filas penaliza la latencia (+11 ms sobre 4 filas) por la activacion de mas expertos en el MoE del objetivo; el bloque de 4 filas puede ser preferible en la practica.
- Las mediciones de latencia corresponden a un unico M4 Max de 128 GiB con el tronco Q8 y 4K de contexto; no hay datos de otros hardwares.
- Riesgo de alucinacion: no aplica directamente al draft, pero una seleccion erronea de candidatos puede reducir la tasa de aceptacion y, por tanto, el beneficio de velocidad.
- Aunque la licencia es Apache 2.0, el uso en produccion depende tambien de la licencia y las condiciones del modelo objetivo `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DominicVonk/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo objetivo: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Codigo de entrenamiento, extractor Splash Metal y logs: https://github.com/DominicVonk/NemoChonk-Nano-95B-A7B-DFlash2
- PR del runtime Splash Nano Metal: https://github.com/incoai/splash/pull/1312
- Discusion del PR: https://github.com/incoai/splash/issues/1310

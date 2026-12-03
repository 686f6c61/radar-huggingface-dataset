# botdevhq/dspark-delta-DeepSeek-V4.1-Flash

## Resumen

`dspark-delta-DeepSeek-V4.1-Flash` es un adaptador LoRA de tipo draft-head destilado, publicado por botdevhq (bot.dev / Chatlio LLC), que se acopla al cabezal de decodificacion especulativa DSpark del modelo DeepSeek-V4.1-Flash-1017. No es un modelo de lenguaje autonomo: es un artefacto de 137 MiB (57 tensores, LoRA gated de rango 16 con `block_size=7`) cuyo unico proposito es proponer tokens candidatos que luego se verifican contra el modelo objetivo exacto. Su interes radica en que mejora la tasa de aceptacion del drafter sin alterar la salida greedy: la model card reporta 0 diferencias de token frente a la decodificacion sin drafting.

El adaptador se ha destilado exclusivamente sobre un corpus publico de codigo y documentacion tecnica (589.824 tokens, 257 documentos, 114.808 anclas de entrenamiento), usando como profesor los estados ocultos exactos de las capas 37-39 del trunk de DeepSeek-V4.1-Flash-1017 y sus distribuciones top-64 de logits. El entrenamiento consistio en 900 pasos de optimizador en una Apple M5 Ultra, con 13,1 GiB de memoria pico.

Es relevante ahora porque demuestra un flujo reproducible de destilacion de drafters especulativos sobre hardware Apple Silicon con MLX, y porque cuantifica ganancias modestas pero medibles (hasta +2,0% de throughput simulado, -24,9% de divergencia KL) manteniendo verificacion bit-exacta. El modelo base declarado tiene `dim=5120`, `vocab_size=129280` y `n_stages=3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA gated de rango 16 (`block_size=7`) sobre cabezal DSpark de decodificacion especulativa; `head_type=gated` con `markov_rank=256`, `selector_top_k=16`, `selector_decode=greedy` |
| Parametros totales | 71,8 M parametros entrenables (adaptador); 137 MiB en disco (143.609.040 B, 57 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base DeepSeek-V4.1-Flash-1017, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar; el modelo base se sirve en un pack nativo sin perdidas de 512 GB) |
| Idiomas soportados | no disponibles (el corpus de destilacion es codigo y documentacion tecnica en ingles) |
| Licencia | MIT (incluye aviso MIT de DeepSeek) |
| Formato de pesos | safetensors (`dspark-delta-gated-lora-b7.safetensors`, esquema `dspark-delta-v1`) |

## Arquitectura y entrenamiento

El adaptador es una LoRA gated de rango 16 (`lora_rank=16`, `lora_alpha=16`) aplicada al cabezal DSpark del modelo DeepSeek-V4.1-Flash-1017, con `block_size=7` y un selector greedy de top-16 sobre un `markov_rank=256`. Se integra en el motor `botdevhq/mlx-serve` mediante la bandera `--dspark-delta`, y se combina con `--dspark-grow` / `--dspark-grow-policy` para habilitar anchos de bloque dinamicos hasta `B=7`. La verificacion se hace con `--verify-exact served,fused`, lo que garantiza que todos los tokens propuestos se contrastan contra el modelo objetivo.

El entrenamiento es una destilacion de conocimiento con profesor exacto: estados ocultos de las capas 37-39 del trunk de DeepSeek-V4.1-Flash-1017 y distribuciones top-64 de logits. El corpus es 100% publico (0 tokens privados): 60% codigo (Go stdlib, Zig stdlib, Python 3.11 stdlib, `mlx-serve` en Zig/Metal, `llama.cpp` en C++/Metal, MLX en C++/Python, Traefik, Gitea) y 40% documentacion y prosa tecnica (manpages de Linux, docs de Traefik, oauth2-proxy, mlx-serve, llama.cpp, Strata y textos de licencias open source). Se usaron 589.824 tokens en 16 shards de entrenamiento y 3 de evaluacion, con 114.808 anclas de entrenamiento y 60.946 anclas de evaluacion retenidas. El presupuesto fue de 900 pasos de optimizador (`grad_accum=4`, `lr=1.5e-4`, decaimiento coseno, `slot_weight_decay=0.9`), 246 s en Apple M5 Ultra y 13,1 GiB de memoria pico.

## Capacidades

- Decodificacion especulativa sin perdidas: propone tokens candidatos que se verifican contra el modelo objetivo, con 0 diferencias greedy frente a decodificacion plana.
- Aceleracion de inferencia del modelo base DeepSeek-V4.1-Flash-1017 en Apple Silicon mediante MLX.
- Mejora de la calibracion de confianza del drafter (Brier score de 0,1174 a 0,1085).
- Mayor tasa de aceptacion en prompts de codigo (aceptacion greedy media de 3,64 a 3,7624 tokens/ronda; +13,54 puntos en aceptacion de slot-6 para codigo).
- Integracion con `botdevhq/mlx-serve` (`--dspark-delta`, `--dspark-grow`, `--verify-exact`).
- Soporte de cargas concurrentes (medido con `N=8` en batching plano, 154,4 tok/s, salida exacta).
- No es un modelo generativo autonomo: no realiza tool calling, agentes, vision, audio ni razonamiento por si mismo; esas capacidades pertenecen al modelo base.

## Casos de uso

- Servicio de inferencia local en Apple Silicon: desplegar DeepSeek-V4.1-Flash-1017 con `mlx-serve` y cargar este adaptador para reducir latencia en prompts de razonamiento (+1,9% medido, 118,1 frente a 115,9 tok/s) sin alterar la salida.
- Aceleracion de generacion de codigo en estaciones de trabajo Mac: en prompts de codigo el drafter alcanza 140,3 tok/s con el adaptador frente a 140,0 tok/s en stock, manteniendo 0 diferencias greedy; util en asistentes de programacion locales.
- Referencia reproducible para investigacion en decodificacion especulativa: el checkpoint sirve como artefacto publico y reproducible para validar el loader `--dspark-delta` de `mlx-serve` y experimentar con variantes de destilacion.
- Evaluacion de pipelines de verificacion exacta: permite comparar tecnicas de drafting con garantia bit-exacta en entornos donde no se tolera desviacion de la salida greedy (por ejemplo, generacion de parches de codigo o edicion de ficheros).
- Benchmarking de hardware: util para medir throughput y memoria cableada en configuraciones de 512 GB (huella de 303,40 GiB con adaptador frente a 303,02 GiB sin el, +0,38 GiB).
- Servicio multiusuario con batching: en configuracion de 8 streams concurrentes mantiene la salida exacta y 154,4 tok/s, adecuado para entornos de inferencia compartida en un unico equipo de gran memoria.
- Base para destilaciones adicionales: su esquema `dspark-delta-v1` y su corpus publico permiten reutilizar la receta para otros dominios (por ejemplo, documentacion en castellano) partiendo de los mismos hiperparametros.

## Benchmarks y rendimiento

Evaluacion offline retenida sobre 60.946 anclas publicas con `block_size=7`:

| Metrica | DSpark stock (`b=7`) | `dspark-delta-gated-lora-b7` | Delta |
|---|---:|---:|---:|
| Divergencia KL de evaluacion | 2,1509 | 1,6153 | -24,9% (-0,5356) |
| Aceptacion estricta media (tok/ronda) | 2,9552 | 3,0504 | +0,0952 |
| Aceptacion greedy media (tok/ronda) | 3,0041 | 3,1009 | +0,0968 |
| Aceptacion greedy media en codigo (36.621 anclas) | 3,64 | 3,7624 | +0,12 (slot-6 +13,54 pts) |
| Brier score de calibracion | 0,1174 | 0,1085 | -7,6% |
| Throughput simulado con politica 512 | 115,19 tok/s | 117,46 tok/s | +2,0% (+4,2% frente a stock `b=5`) |

Prueba en vivo end-to-end en M5 Ultra de 512 GB con pack nativo sin perdidas (`--verify-exact served,fused`, greedy `T=0`, 1 usuario):

| Tipo de prompt | Sin drafting | DSpark stock | Con `--dspark-delta` | Diferencias greedy vs. plano |
|---|---:|---:|---:|---:|
| Razonamiento (512 tok de salida) | 61,5 tok/s | 115,9 tok/s | 118,1 tok/s (+1,9%) | 0 |
| Codigo (256 tok de salida) | 61,3 tok/s | 140,0 tok/s | 140,3 tok/s (+0,2%) | 0 |
| Edicion (700 tok de salida) | 61,3 tok/s | 170,1 tok/s | 169,7 tok/s (-0,2%) | 0 |
| Prosa (256 tok de salida) | 61,4 tok/s | 78,9-80,1 tok/s | 77,7-78,5 tok/s (-1,8%) | 0 |
| 8 streams concurrentes (`N=8`, batching plano) | - | 153,6 tok/s | 154,4 tok/s | 0 (exacto) |
| Memoria cableada | - | 303,02 GiB | 303,40 GiB (+0,38 GiB) | - |

## Requisitos de hardware

- VRAM/memoria unificada: el adaptador ocupa 137 MiB en disco y anade 0,38 GiB de memoria cableada al pack del modelo base. El pack nativo sin perdidas de DeepSeek-V4.1-Flash-1017 medido requiere 303,02-303,40 GiB de memoria unificada.
- Hardware de referencia: Apple M5 Ultra con 512 GB de memoria unificada; el entrenamiento se realizo en el mismo tipo de equipo con 13,1 GiB de pico.
- GPU dedicadas: no disponible; la model card solo documenta despliegue en Apple Silicon con MLX. No se proporcionan datos para A100, H100 ni RTX 4090.
- GPU de consumo: el adaptador en si es ligero, pero el modelo base servido en el pack medido (303 GiB) no cabe en ninguna GPU de consumo.
- Opciones de despliegue: `botdevhq/mlx-serve` (fork de `ddalcu/mlx-serve`), version `v26.11.4-botdev.5`, con `--dspark-delta`, `--dspark-grow` y `--verify-exact served,fused`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: 118,1 tok/s en razonamiento, 140,3 tok/s en codigo, 169,7 tok/s en edicion y 77,7-78,5 tok/s en prosa, con un solo usuario; 154,4 tok/s con 8 streams concurrentes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dspark-delta-DeepSeek-V4.1-Flash` (este) | Adaptador LoRA de draft-head para decodificacion especulativa | 71,8 M entrenables (137 MiB) | no disponible | KL 1,6153; 118,1 tok/s razonamiento en M5 Ultra | MIT | Hugging Face, requiere `mlx-serve` |
| DSpark stock (`b=7`) | Drafter integrado en DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | KL 2,1509; 115,9 tok/s razonamiento en M5 Ultra | MIT (modelo base) | Integrado en el modelo base |
| `botdevhq/GLM-5.3-mtp-affine4` | Drafter MTP Q4 para GLM-5.3 (744B) | no disponible | no disponible | no disponible | no disponible | Hugging Face, pack de 512 GB |
| `botdevhq/twig-DeepSeek-V4.1-Flash` | Pack de modelo base DeepSeek-V4.1-Flash para 256 GB | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion directa con drafters de otros ecosistemas (por ejemplo, cabezales MTP de modelos tipo Llama o Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: no genera texto por si mismo, solo propone tokens candidatos para el drafter; requiere DeepSeek-V4.1-Flash-1017 y `botdevhq/mlx-serve`.
- Checkpoint de investigacion de etapa 1: entrenado sobre solo ~590K tokens publicos, por lo que las ganancias son modestas y pueden no generalizar a otros dominios.
- En prosa el rendimiento retrocede ligeramente (-1,8%: 77,7-78,5 frente a 78,9-80,1 tok/s) y en edicion se observa una variacion de -0,2%, dentro del ruido de medida.
- El corpus de destilacion esta compuesto exclusivamente por codigo y documentacion tecnica en ingles; no se documenta soporte multilingue ni comportamiento en castellano.
- Sesgos conocidos: no documentados en la model card; al derivar de un corpus de codigo open source, puede heredar sesgos de estilo y vocabulario de ese material.
- Riesgo de alucinacion: no aplica directamente al adaptador (la verificacion exacta garantiza 0 diferencias greedy), pero el modelo base subyacente conserva sus propios riesgos.
- Restricciones de licencia: MIT, incluido el aviso MIT de DeepSeek; permite uso comercial, pero conviene revisar la licencia del modelo base y del motor `mlx-serve`.
- Dependencia estricta del motor: solo se documenta compatibilidad con `botdevhq/mlx-serve` `v26.11.4-botdev.5`; no hay soporte declarado para otras pilas de inferencia.
- Requisito de memoria muy elevado para el modelo base (303 GiB cableados), lo que limita el despliegue a equipos Apple de gran capacidad.
- Fecha de publicacion futura respecto a la informacion habitual de modelos (creado el 2026-11-28); verificar disponibilidad y vigencia antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/dspark-delta-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor de inferencia `botdevhq/mlx-serve`: https://github.com/botdevhq/mlx-serve
- Fork original `ddalcu/mlx-serve`: https://github.com/ddalcu/mlx-serve
- Pack de 256 GB DeepSeek-V4.1-Flash: https://huggingface.co/botdevhq/twig-DeepSeek-V4.1-Flash
- Drafter MTP de GLM-5.3 (512 GB): https://huggingface.co/botdevhq/GLM-5.3-mtp-affine4
- Benchmarks y vision general: https://bot.dev/twig
- Publicador: https://bot.dev/twig

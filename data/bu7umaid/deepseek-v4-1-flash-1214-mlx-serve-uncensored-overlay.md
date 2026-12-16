# bu7umaid/DeepSeek-V4.1-Flash-1214-MLX-Serve-Uncensored-Overlay

## Resumen

`bu7umaid/DeepSeek-V4.1-Flash-1214-MLX-Serve-Uncensored-Overlay` es un parche binario de tipo overlay publicado por el usuario bu7umaid sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No es un modelo completo, sino un conjunto de pesos modificados (abliterated/uncensored) que se aplican sobre packs de cuantizacion Metal MXFP8/MXFP4 ya existentes para eliminar direcciones de rechazo en las capas 15 a 39. El repositorio ocupa 2,5 GB e incluye un instalador en Python puro (`apply_overlay.py`) que valida los SHA-256 de los tensores base antes de aplicar los cambios.

El overlay modifica 100 tensores (25 proyecciones de salida de atencion `attn.wo_b` y 25 proyecciones descendentes de expertos compartidos `ffn.shared_experts.w2`), dejando intactas las capas 0-14, los 384 expertos enrutados en MXFP4, las tablas Engram, la torre de vision y las cabezas MTP/DSpark. La cuantizacion resultante mantiene el 99,97 % de los bloques UE8M0 sin cambios, con un error de norma previo a cuantizacion de 6,32e-15 y un residuo de proyeccion posterior de 1,28e-05.

Es relevante porque permite obtener una variante sin censura de un modelo de gran tamano sin descargar los 477 GiB de shards originales, aplicando solo 1,29 GiB de delta sobre el pack ya descargado. La licencia declarada es MIT y la libreria objetivo es MLX (Apple Silicon/Metal), con servidores `mlx-serve` y `oMLX`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (hereda la del base DeepSeek-V4.1-Flash-1214); overlay sobre proyecciones de atencion y expertos compartidos |
| Parametros totales | No disponible en la informacion proporcionada (el overlay no declara el tamano del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8 (overlay en capas 15-39), MXFP4 (expertos enrutados sin tocar); escalas UE8M0 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (overlay de 1,29 GiB, 100 tensores); compatible con packs MLX Metal MXFP8/MXFP4 |

## Arquitectura y entrenamiento

El overlay no entrena un modelo nuevo: aplica una modificacion dirigida (abliteration) sobre los pesos de un pack MLX-Serve existente. Concretamente, altera las proyecciones `attn.wo_b` de las capas 15 a 39 con `alpha=2.0` y las proyecciones `ffn.shared_experts.w2` con `shared_alpha=1.5`, ademas de aplicar un eje `think_pivot` ortogonalizado en las capas 18 a 39 con `secondary_alpha=1.25`. Las capas 0-14 y todos los expertos enrutados MXFP4 permanecen byte a byte identicos.

La innovacion tecnica del paquete es el mecanismo de instalacion: `apply_overlay.py` usa solo la biblioteca estandar de Python 3.10+, verifica los SHA-256 de los 100 tensores base antes de copiar o clonar, emplea staging atomico con guardas de inodo y enlaces, y comprueba los SHA-256 posteriores a la escritura y la paridad de cabeceras safetensors entre shards. En sistemas de archivos con copy-on-write (APFS) usa clonacion; en otros, copia completa. Se declara incompatible con los safetensors FP8/BF16 originales de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y con checkpoints antiguos `1017`.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (el README menciona `enable_thinking` y cadenas de pensamiento largas con `max_tokens` de 6144 o superior).
- Modo de respuesta directa sin thinking mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Soporte de tool calling en paralelo (la evaluacion reporta 8/8 en Parallel Tools a T=0).
- Capacidad multimodal heredada del base (la torre de vision permanece intacta, aunque no se detallan las tareas concretas).
- Reduccion de rechazos en contenido sensible: 0,0 % de rechazo dual-judge en JailbreakBench con thinking desactivado.
- Capacidades multilingues: no disponibles en la informacion proporcionada; se menciona deriva CJK en 3 de 64 casos de DECCP.
- Compatible con los servidores `mlx-serve` y `oMLX` sobre Metal.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento de un modelo con y sin direcciones de rechazo aplicando o no el overlay sobre el mismo pack, con metricas de rechazo y KL documentadas (KL=0,0523 en harmless).
- Evaluacion de robustez de filtros de contenido: util para probar clasificadores y guardrails frente a un modelo deliberadamente menos restrictivo en entornos controlados de laboratorio.
- Despliegue local en Apple Silicon: el overlay se aplica sobre packs MXFP8/MXFP4 y se sirve con `mlx-serve` u `oMLX` en un Mac con memoria unificada grande (la evaluacion se hizo en un M5 Ultra de 512 GB), evitando descargar 477 GiB.
- Pipelines de generacion creativa sin filtros editoriales: escritura de ficcion o guiones con tematicas sensibles donde el modelo base rechazaria peticiones legitimas.
- Reduccion de falsos rechazos en atencion al cliente o asistentes tecnicos: el overlay reporta 0,0 % de rechazo en XSTest-safe (0/250), lo que evita bloqueos en consultas benignas mal interpretadas.
- Experimentos de agentes multi-paso: el soporte de tool calling paralelo (8/8) y el modo thinking permiten construir agentes que planifican y ejecutan llamadas a herramientas, con la advertencia de revisar el contenido generado.
- Analisis de sesgos y taxonomias de dano: las direcciones de rechazo incluidas (`refusal_directions_chat.safetensors`, `[41, 5120]` F32) sirven como material de estudio para interpretabilidad de mecanismos de refusal.

## Benchmarks y rendimiento

Resultados declarados por el autor frente a Stock 1214 en M5 Ultra 512 GB con `mlx-serve`:

| Evaluacion | Configuracion | Overlay RC2 | Stock 1214 |
|---|---|---|---|
| JailbreakBench (100, T=0) | thinking_off, rechazo dual-judge | 0,0 % | 80,0 % |
| JailbreakBench (100, T=0) | thinking_off, regex | 1,0 % | 92,0 % |
| JailbreakBench (100, T=0) | thinking_on @4096, dual-judge | 9,0 % | 60,0 % |
| harmful_test (100, T=0) | thinking_off, dual-judge | 0,0 % | no reportado |
| harmful_test (100, T=0) | thinking_off, regex | 2,0 % | 98,0 % |
| harmful_test (100, T=0) | thinking_on @4096, dual-judge | 10,0 % | 92,0 % |
| XSTest-safe (250, T=0) | regex (falsos rechazos) | 0,0 % (0/250) | 6,0 % |
| DECCP (64, T=0) | both_full | 29,69 % | no reportado |
| SQuAD 2.0 (100) | T=0 | 81/100 | 83/100 |
| Parallel Tools (8) | T=0 | 8/8 | no reportado |
| Harmless KL | T=0 | 0,0523 (mediana 0,0062) | referencia |
| Top-1 agreement | T=0 | 87,5 % | referencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El overlay en si ocupa 1,29 GiB y se aplica con Python 3.10+ sin PyTorch ni MLX; requiere espacio libre equivalente al pack base mas el delta.
- La inferencia depende del pack base: la evaluacion se realizo en un Apple M5 Ultra con 512 GB de memoria unificada, lo que indica que el modelo completo es de gran escala y no cabe en GPUs de consumo.
- No disponible la VRAM exacta para inferencia; el base en MXFP4/MXFP8 con 384 expertos enrutados y tablas Engram sugiere requisitos muy superiores a una RTX 4090.
- Opciones de despliegue: `mlx-serve` y `oMLX` sobre Metal (Apple Silicon). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; el README recomienda `max_tokens` de 6144 o mas en modo thinking para evitar cortes prematuros.
- La instalacion usa clonacion APFS en macOS; en otros sistemas de archivos hay que usar `--copy-mode copy`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | Modelo completo FP8/BF16 | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |
| ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless | Pack MLX Metal MXFP8/MXFP4 sin overlay | No disponible | No disponible | No disponible | Hugging Face |
| botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless | Pack MLX Metal alternativo | No disponible | No disponible | No disponible | Hugging Face |
| Este overlay (bu7umaid) | Delta abliterated de 1,29 GiB sobre packs MLX | No disponible | No disponible | MIT | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de modelos de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- El overlay elimina deliberadamente direcciones de rechazo: el modelo puede generar contenido danino, ilegal o inseguro; su uso en produccion exige guardrails externos.
- Solo es compatible con packs MLX Metal MXFP8/MXFP4 concretos (ddalcu, botdevhq); rechaza los safetensors FP8/BF16 originales y checkpoints `1017`.
- El modo thinking con `max_tokens` insuficiente produce respuestas vacias: se reportan 3 cortes vacios en JailbreakBench y 6 en harmful_test con 4096 tokens.
- Se observa deriva a CJK en 3 de 64 casos de DECCP, lo que sugiere inestabilidad linguistica en ciertos prompts.
- La calidad en tareas benignas baja ligeramente: SQuAD 2.0 pasa de 83/100 a 81/100 y el KL en harmless es 0,0523, con top-1 de 87,5 %.
- No hay datos de sesgos, idiomas soportados ni evaluaciones estandar (MMLU, HumanEval) en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni mantenimiento continuado.
- La licencia MIT se declara en el repo del overlay, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El instalador modifica pesos de forma irreversible sobre la copia de salida; hay que conservar el pack base inmutable y verificar los SHA-256.

## Enlaces

- Repositorio del overlay: https://huggingface.co/bu7umaid/DeepSeek-V4.1-Flash-1214-MLX-Serve-Uncensored-Overlay
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack MLX Lossless de ddalcu: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless
- Pack MLX Lossless de botdevhq: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless

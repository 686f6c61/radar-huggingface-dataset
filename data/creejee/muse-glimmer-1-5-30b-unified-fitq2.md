# CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2

## Resumen
Muse-Glimmer-1.5-30B-Unified-FITQ2 es un repositorio unificado publicado por el usuario CreeJee que contiene tres variantes cuantizadas con FITQ 2.0 (`fq6`, 6,00 bits por peso) de un modelo base de 30B llamado Muse-Glimmer-1.5-30B: las pistas `General`, `Heretic` y `Heretic-Cyber`. No es un modelo entrenado desde cero, sino una recodificación de pesos en BF16 continuo sobre checkpoints del autor wrldsuksgo2mars, con matrices reescritas a 6 bpw en formato `safetensors` y contenedor v2 alignment 256 B / 16 KiB (`input_major`).

La relevancia del artefacto es doble: por un lado, ofrece una cuantización de 6 bits de un modelo de 30B que ocupa 28,13 GB por pista, pensada para Apple Silicon y GPUs con 36-48 GB de VRAM o memoria unificada; por otro, el repositorio incluye tres direcciones conductuales distintas (alineamiento estándar, ortogonalización de rechazos y una variante orientada a ciberseguridad defensiva), lo que permite seleccionar el comportamiento sin cambiar de arquitectura.

Falta información básica del modelo subyacente (arquitectura, contexto, idiomas, benchmarks) en la información proporcionada, por lo que esas filas se marcan como no disponibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse-Glimmer-1.5-30B; el repositorio solo documenta la cuantización FITQ 2.0) |
| Parametros totales | No disponible (la nomenclatura indica 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 `fq6` (6,00 bpw, `input_major`, 256 B / 16 KiB alineado); en repositorios hermanos: GGUF GSQ-RCO (IQ2_XXS..Q3_K_XL) y MLX affine (oQ3e, oQ4e, oQ6e) |
| Idiomas soportados | No disponible (la pista General menciona "multilingual chat") |
| Licencia | Apache-2.0 (código y formato FITQ según Morrowmake: Apache-2.0 / CC-BY-4.0) |
| Formato de pesos | safetensors (7 shards por pista, 28,13 GB por pista; repo total 65,9 GB) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo base Muse-Glimmer-1.5-30B ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí documenta es el proceso de cuantización: 72 matrices escritoras (`layers.12..47.{self_attn.o_proj,mlp.down_proj}` en shards `00001..00004`) se recodificaron desde pesos BF16 continuos mediante un codificador `fq6` Metal threadgroup-SRAM para Apple Silicon, con `top2 K=128, starts=2`, manteniendo `sign_in` y `out_signs` existentes y sobreescribiendo `.s_row` y `.streams` in-place. Los shards `model-00005..00007-of-00007.safetensors` (9,22 GB) se copiaron sin modificar del checkpoint `wrldsuksgo2mars/Muse-Glimmer-1.5-30B-FITQ2-K6` y se deduplican por Xet.

La innovación destacable es la verificación dual: cada pista pasa `fitq verify --write-sha256` (exit 0) y un lector independiente en NumPy puro (`reader2/fitq_read.py --sample 8`, exit 0). Los errores relativos medios quedan en ~0,018076 con máximo 0,019284, y la comprobación round-trip de `L0 self_attn.o_proj` da `cos=0.999999`, `rel_err=0.001583`, `gamma=1.000108`. El repositorio también actualiza `cuteafd.json` `base.weights_sha256` con el hash invariante al layout de cada pista.

## Capacidades
- Generación de texto, código y chat multilingüe según la pista `General` (según la model card: "everyday coding, STEM, multilingual chat").
- Modo de razonamiento con etiquetas think, con una reducción documentada del 7,7 % de tokens de pensamiento en la pista `General` respecto al stock.
- Escritura creativa y prompting sin restricciones en la pista `Heretic` (ortogonalización de rechazos; 0/4 de rechazos de frontera en una prueba con M5 Max).
- Ciberseguridad defensiva y tool calling en la pista `Heretic-Cyber` (dirección rank-1 defensiva; 8/8 en pruebas de cyber defensivo y tool-call).
- Soporte de tool calling implícito en la variante `Heretic-Cyber` (mencionado en la evaluación 8/8).
- Capacidades multimodales referenciadas indirectamente en el repo hermano GGUF (`mmproj`), no confirmadas en esta pista.
- No se documentan capacidades de visión, audio ni agentes multi-paso para este repositorio FITQ2 en concreto.

## Casos de uso
- Inferencia local en Apple Silicon: la cuantización `fq6` a 6,00 bpw con codificador Metal está diseñada para ejecutarse en memoria unificada de 36-48 GB (por ejemplo, Mac con chip M5 Max, hardware citado en la evaluación de `Heretic`), permitiendo correr un modelo de 30B sin GPU dedicada.
- Despliegue en GPUs de gama alta con VRAM limitada: los 28,13 GB por pista caben en una RTX 4090 de 24 GB solo con offload parcial, o en una A100/H100 de 40/80 GB; útil cuando se necesita un checkpoint compacto sin recurrir a GGUF.
- Escribir ficción o contenido creativo sin fricciones de rechazo: la pista `Heretic` ortogonaliza la dirección de rechazo, suitable para asistentes de escritura y generación de escenarios donde el modelo base stock bloquearía prompts legítimos.
- Automatización de triage defensivo: la pista `Heretic-Cyber` incorpora una dirección rank-1 orientada a ciberseguridad defensiva y pasa 8/8 en pruebas de cyber defensivo acompañadas de tool-call, útil para asistentes de detección, análisis de alertas y respuesta inicial en SOC.
- Razonamiento y código en flujos de desarrollo: la pista `General` mantiene alineamiento de seguridad y un modo razonamiento con menos tokens de pensamiento (-7,7 % mediano), lo que reduce coste de latencia en asistentes de código integrados en IDE.
- Investigación sobre cuantización format-aware: el repositorio incluye tooling de verificación reproducible (`fitq verify`, `fitq_read.py --sample 8`) y una arquitectura de contenedor v2 alignment 256 B, lo que facilita estudios sobre la fidelidad numérica de cuantizaciones de 6 bpw frente a BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni cifras comparativas de calidad frente a otros modelos). Los únicos datos numéricos son de fidelidad de cuantización:

| Pista | Esfuerzo | rel_err medio / máximo | pg_stock | weights_sha256 (prefijo) |
|---|---|---|---|---|
| General | keep128-s2 | 0,018076 / 0,019284 | 0,9971..1,0033 | b72142d786137a18... |
| Heretic | keep128-s2 | 0,018075 / 0,019266 | 0,9998..1,0005 | 9d4a87a559f5fdd0... |
| Heretic-Cyber | keep128-s2 | 0,018075 / 0,019270 | 0,9997..1,0004 | 711ff9c03ebf2863... |

## Requisitos de hardware
- Memoria por pista: 28,13 GB en disco (7 shards + manifiestos); el repo unificado completo es de 65,9 GB.
- RAM / VRAM recomendadas en la model card: 36-48 GB+ en memoria unificada o VRAM.
- GPU compatibles: no documentadas explícitamente; por tamaño, encajan en A100 40/80 GB, H100 80 GB, RTX 6000 Ada (48 GB) y en un Mac con Apple Silicon de 48 GB o más.
- Consumer GPU: no cabe completo en una RTX 4090 (24 GB) sin offload; en Apple Silicon con memoria unificada de 48 GB o más sí.
- Otros despliegues del mismo autor: GGUF para llama.cpp / LM Studio / Ollama (tiers IQ2_XXS..Q3_K_XL, DFlash-2, mmproj) y MLX affine para oMLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos de benchmarks ni especificaciones del modelo base que permitan comparar. Se listan los propios repositorios hermanos publicados por el autor como alternativas al mismo peso:

| Repositorio | Formato | Tamaño / tiers | Uso previsto | Licencia |
|---|---|---|---|---|
| CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2 (este) | FITQ 2.0 `fq6` safetensors | 28,13 GB por pista, 3 pistas | Apple Silicon, GPUs 36-48 GB+ | Apache-2.0 |
| CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF | GGUF GSQ-RCO | 6 tiers (IQ2_XXS..Q3_K_XL), mmproj, DFlash-2 | llama.cpp / LM Studio / Ollama | Apache-2.0 |
| CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX | MLX affine safetensors | oQ3e, oQ4e, oQ6e + DFlash2-MLX-4bit | oMLX / Apple Silicon | Apache-2.0 |

Alternativas de terceros de la misma categoría y rango: no disponible.

## Limitaciones y advertencias
- El repositorio es un artefacto de cuantización: si el modelo base tiene sesgos, alucinaciones o problemas de contexto, estos se heredan y no se mitigan aquí.
- Clonar sin `--include` descarga las tres pistas y los 65,9 GB completos; la propia model card advierte de no usar `git clone` ni `hf download` sin filtrado.
- La cuantización `fq6` introduce un error relativo medio de ~0,018 sobre las matrices recodificadas; no es una copia exacta del BF16 original.
- La pista `Heretic` ortogonaliza rechazos (0/4 rechazos de frontera en una prueba con M5 Max), lo cual reduce salvaguardas y debe evaluarse antes de uso en producción.
- `Heretic-Cyber` está orientada a ciberseguridad defensiva; su uso ofensivo queda fuera del alcance previsto y las pruebas 8/8 se hicieron en defensa.
- La licencia Apache-2.0 cubre el artefacto publicado, pero los datos y pesos subyacentes del modelo base (Muse-Glimmer-1.5-30B) no se documentan aquí; hay que revisar la licencia del upstream antes de uso comercial.
- La librería indicada es `trellis` (custom), no `transformers`; el despliegue requiere el toolchain FITQ (`github.com/Morrowmake/fitq`) para verificación y lectura.
- Datos ausentes críticos: contexto máximo, idiomas, arquitectura y benchmarks; sin ellos no es posible evaluar calidad frente a competidores.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2
- Repo base: https://huggingface.co/wrldsuksgo2mars/Muse-Glimmer-1.5-30B-FITQ2-K6
- Repo hermano GGUF: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Repo hermano MLX: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX
- Toolchain FITQ: https://github.com/Morrowmake/fitq

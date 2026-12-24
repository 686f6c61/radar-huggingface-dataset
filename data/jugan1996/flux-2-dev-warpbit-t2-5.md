# Jugan1996/FLUX.2-dev-WarpBit-T2.5

## Resumen

`FLUX.2-dev-WarpBit-T2.5` es una cuantizacion del transformer de difusion `FLUX.2-dev` de Black Forest Labs (32,2B parametros, arquitectura MMDiT con 8 bloques dobles y 48 bloques simples) publicada por el usuario Jugan1996 bajo el formato WarpBit v0.6 F2-X10. El objetivo es claro: hacer viable en una GPU de consumo de 12 GB un modelo que en BF16 ocupa 60,02 GiB y provoca OOM incluso en tarjetas de 24 y 48 GB. El checkpoint reduce el transformer a 8,97 GiB (6,69x de reduccion, dos shards de safetensors) manteniendo el pipeline `text-to-image` de Diffusers y el espacio latente original.

La compresion es 100% data-free: no se ha usado conjunto de calibracion ni destilacion posterior, solo cuantizacion de los pesos con un esquema mixto `v6_f2_x10` (2,25 bits por peso) en 199 capas lineales y `H4-Chirp` (4,125 bits por peso) en las modulaciones globales, lo que da 2,391 bits por peso efectivos y una cobertura del 99,47% de los parametros (32,05B de 32,22B). Segun la model card, el modelo carga en una RTX 3060 de 12 GB con cero offload a CPU, consume 8,97 GiB residentes y 10,77 GiB de pico a 1024x1024 (4096 tokens de imagen y 256 de texto), y genera a 11,35 s por pasada en modo Full-Turbo.

La relevancia practica esta en el angulo de hardware: la cuantizacion esta pensada tambien para AMD via ROCm/HIP (verificada en RX 7900 XTX y RX 9070 XT) y para adaptadores domesticos, tipos de accelerator que el autor documenta en `docs/HARDWARE.md`. Conviene tratarlo como una base de cuantizacion de un tercero: no hay datos de calidad perceptual en la informacion disponible, y la licencia `other` restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (MMDiT) `Flux2Transformer2DModel`; 8 bloques dobles + 48 bloques simples; backbone base `FLUX.2-dev` |
| Parametros totales | 32,22B (transformer) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible en terminos de contexto textual; la inferencia verificada usa 4096 tokens latentes de imagen + 256 tokens de texto a 1024x1024 |
| Tipos de cuantizacion | WarpBit `v6_f2_x10` (2,25 bits/peso) + `H4-Chirp` Global Modulations (4,125 bits/peso); 2,391 bits/peso efectivos; 99,47% de parametros cuantizados; 132 tensores protegidos |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | `other` (pesos custom de Black Forest Labs; runtime WarpBit AGPL-3.0 o licencia comercial) |
| Formato de pesos | safetensors difundido en 2 shards (8,97 GiB) |
| Tarea | Text-to-image (`pipeline_tag: text-to-image`) |
| Libreria | diffusers + runtime WarpBit v0.6 |
| Tamano del repo | 9,6 GB |
| Calibracion / destilacion | Ninguna (100% data-free); `vault_key_384b.json` (codebook de 384 bytes Native64) |
| Backends | CUDA sm_80–sm_120 (Ampere/Ada/Hopper/Blackwell) y ROCm/HIP (`gfx1100`, `gfx1201`) |

## Arquitectura y entrenamiento

El transformer es el `Flux2Transformer2DModel` original de FLUX.2-dev: un MMDiT (Muiltimodal Diffusion Transformer, nota: en la documentacion del modelo aparece como "MMDiT") de 32,22B parametros con 8 bloques dobles y 48 bloques simples. La capa de doble stream combina atencion conjunta entre tokens de texto e imagen, mientras que los bloques simples procesan el stream unificado; la proyeccion `to_qkv_mlp_proj` de los bloques simples tiene forma (55296, 6144). Las modulaciones globales (global modulation) se mantienen en `H4-Chirp` (4,125 bits/peso) y el resto de matrices lineales en `v6_f2_x10` (2,25 bits/peso).

El punto tecnico diferenciador es que la cuantizacion es completamente data-free: el autor declara que no hay conjunto de calibracion ni destilacion posterior ("zero-calibration, zero-distillation"), sino una rotacion ortogonal aplicada a los pesos (`F2-Chirp`, rotacion de 128 elementos in-place en los bloques) antes de cuantizar. Para que el descomprimido quepa en 12 GB, WarpBit implementa un "Row-Tiled Unpack" bit-exacto con un buffer de borradores limitado a 192 MiB, que evita el scratch de mas de 900 MiB que generaria la matriz de `to_qkv_mlp_proj` completa. En inferencia, el modo Full-Turbo combina acumulacion FP16 con `SageAttention` en los 56/56 bloques y un guard "SafeGuard" que evita NaN; frente a BF16-SDPA la similitud coseno reportada es de 0,999481. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) porque el modelo es una cuantizacion del checkpoint upstream y no un reentrenamiento.

## Capacidades

- Generacion texto-imagen a partir de prompts en ingles y chino, con soporte de resolucion 1024x1024 verificado (4096 tokens latentes de imagen + 256 de texto).
- Inferencia de baja huella: transformer residente de 8,97 GiB y pico de 10,77 GiB con cero offload a CPU en una GPU de 12 GB.
- Ejecucion multiplataforma: kernels CUDA para sm_80–sm_120 y build HIP/ROCm para `gfx1100` y `gfx1201`.
- Aceleracion opcional con SageAttention en el 100% de los bloques (56/56) y acumulacion FP16 en modo Full-Turbo.
- Compatibilidad directa con `diffusers` (`Flux2Transformer2DModel`) mediante `load_warpbit_dit_into_module`, sin necesitar reentrenar ni reajustar el scheduler.
- Descompresion escalonada por filas (`Row-Tiled Unpack`) con techo de 192 MiB para matrices grandes.
- No se documentan capacidades de tool calling, agentes o multimodales de entrada (vision/audio); no estan disponibles en la informacion.

## Casos de uso

- Generacion de imagenes en estacion de trabajo de consumidor: con una RTX 3060 de 12 GB basta para inferencia completa a 1024x1024 sin offload, lo que permite prototipar prompts y variaciones localmente en lugar de depender de una API.
- Despliegue en portatiles con GPU discreta de gama media (serie RTX 30/40 de 12 GB): la carga de 8,97 GiB deja margen para el encoder de texto y el decoder VAE en el mismo dispositivo, algo imposible con el BF16 de 60 GiB.
- Evaluacion en GPUs AMD: la build HIP permite probar FLUX.2-dev en RX 7900 XTX o RX 9070 XT sin traducir el kernel a CUDA; util en laboratorios con equipos Radeon.
- Pipelines de investigacion con presupuestos de VRAM compartidos: al ser un modulo `Flux2Transformer2DModel` de Diffusers, puede integrarse en el mismo script que otros pipelines y liberarse de la memoria tras cada lote.
- Generacion masiva de assets en entornos con muchas tarjetas pequeñas: en vez de una A100/H100 por nodo, se puede repartir el trabajo entre varias GPUs de 12 GB con un coste por imagen mayor pero con escalado horizontal simple.
- Reproduccion de evaluaciones del upstream: al ser una cuantizacion fiel (coseno 0,999481 frente a BF16-SDPA, sin NaN) puede usarse para comprobar si la caida de calidad perceptual es tolerable antes de invertir en hardware de 80 GB.
- Experimentos de cuantizacion de difusores: la combinacion `v6_f2_x10` + `H4-Chirp` + rotacion 384-byte VaultKey sirve como base para estudiar metodos data-free en transformers de imagen.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad de imagen (FID, CLIP-score, HPSv2, GenEval) ni resultados MMLU/HumanEval/GSM8K porque no aplican a este modelo. Los unicos numeros disponibles son la telemetria de memoria y velocidad del autor en una RTX 3060 de 12 GB a 1024x1024 (4096 tokens de imagen + 256 de texto, WSL2, CUDA 13.0):

| Modo | Latencia | VRAM pico | Aciertos SageAttention | Coseno vs BF16-SDPA | NaN |
|---|---|---|---|---|---|
| WarpBit v0.6 BF16-acc + PyTorch SDPA | 13,485 s/pasada | 10,699 GiB | no aplica | 1,000000 (referencia) | 0 |
| WarpBit v0.6 Full-Turbo (FP16-acc + SageAttn + Row-Tile) | 11,346 s/pasada (1,19x) | 10,766 GiB | 56/56 (100%) | 0,999481 | 0 |

Otros datos reportados: reduccion de 60,02 GiB a 8,97 GiB, cobertura cuantizada del 99,47% (32,05B/32,22B), RMSE ponderado del 25,05%. No hay resultados de fidelidad visual (perdida perceptual respecto al BF16) citados en la informacion disponible.

## Requisitos de hardware

- VRAM del transformer cuantizado: 8,97 GiB residentes; 10,77 GiB de pico a 1024x1024 en Full-Turbo segun la medicion del autor. Presupuesto adicional para el encoder de texto y el VAE de FLUX.2-dev no detallado en la model card.
- GPU verificada: NVIDIA GeForce RTX 3060 12 GB (WSL2, CUDA 13.0), con carga sin offload.
- GPUs NVIDIA soportadas por kernels: sm_80–sm_120 (Ampere, Ada, Hopper, Blackwell); el autor indica compatibilidad con RTX 30/40/50.
- GPUs AMD: verificacion de silicio en RX 7900 XTX / W7900D 48 GB (`gfx1100`) y RX 9070 XT (`gfx1201`) via `csrc/build_hip.sh`; no se publican cifras de latencia en esas tarjetas.
- Cabe en GPU de consumo: si, con al menos 12 GB; con menos de 12 GB no hay dato publicado de si funciona con offload.
- Despliegue: runtime WarpBit v0.6 con kernels compilados (`pip install --no-build-isolation -e .` y `warpbit build`), integrado en `diffusers` (`Flux2Transformer2DModel`). No se documenta soporte de llama.cpp, Ollama, TGI ni vLLM, logicamente por tratarse de un transformer de difusion.
- Latencia medida: 11,346 s/pasada a 1024x1024 en RTX 3060 en Full-Turbo; 13,485 s/pasada en BF16-acc + SDPA. No hay datos de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `FLUX.2-dev-WarpBit-T2.5` (este) | 32,22B (cuantizado 2,25/4,125 b/w) | 4096 tokens imagen + 256 texto | safetensors (2 shards, 8,97 GiB) | `other` (pesos BFL + runtime AGPL-3.0/comercial) | Hugging Face y ModelScope |
| `black-forest-labs/FLUX.2-dev` (upstream BF16) | 32,22B | mismo espacio latente | safetensors BF16 (60,02 GiB) | `other` | Hugging Face |
| Cuantizaciones GGUF de FLUX.2-dev | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| FLUX.1-dev | no disponible en la informacion recogida | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al hecho de que este checkpoint es una version cuantizada del mismo `FLUX.2-dev`; no se han publicado datos de modelos comparables de otros tamanos en la informacion disponible, y no se deben asumir cifras de FID ni de contextos.

## Limitaciones y advertencias

- Licencia `other`: los pesos derivan de `black-forest-labs/FLUX.2-dev` y conservan sus condiciones; el runtime WarpBit es AGPL-3.0 o comercial. Verificar ambos textos antes de uso en produccion.
- Cuantizacion agresiva a 2,25 bits/peso: la model card reporta RMSE ponderado del 25,05% y coseno de 0,999481 frente a BF16-SDPA en una prueba, pero no se aportan evaluaciones perceptuales ni FID; la fidelidad visual real a 12 GB no esta publicada.
- No es un modelo de reentrenamiento ni de ajuste fino: cualquier mejora o sesgo de `FLUX.2-dev` se hereda tal cual; no se aplico calibracion ni destilacion.
- Riesgo de artefactos y alucinacion visual: inherente a los modelos de difusion en prompts complejos, contadores, texto en la imagen y anatomias; no hay datos especificos para este checkpoint.
- Idiomas: solo ingles y chino; otros idiomas pueden degradar el seguimiento de prompts.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta (creado el 14 de diciembre de 2026, actualizado el 17 de diciembre de 2026): sin validacion comunitaria independiente.
- Dependencia de una cadena de herramientas externa (runtime WarpBit v0.6, compilacion CUDA/HIP, `vault_key_384b.json`); un fallo de version del runtime puede invalidar el checkpoint.
- El modo Full-Turbo usa acumulacion FP16 y SageAttention, con el guard SafeGuard; no esta documentado el comportamiento fuera de RTX 3060, por ejemplo en GPUs Blackwell o AMD, en terminos de NaN y exactitud.
- La verificacion publicada se hizo en WSL2 con CUDA 13.0; no hay datos de rendimiento en Linux nativo ni en Windows nativo.
- Los enlaces del banner y la telemetria apuntan a recursos externos (GitHub del proyectos WarpBit) que no se han podido verificar en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/FLUX.2-dev-WarpBit-T2.5
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria JSON (RTX 3060): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_flux2_dev_rtx3060.json
- Documentacion de hardware de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/FLUX.2-dev-WarpBit-T2.5

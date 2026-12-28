# LuminaryAnalytics/Kimi-K3.1-Pro-E8RM13-Coder-GGUF

## Resumen

Kimi-K3.1-Pro-E8RM13-Coder-GGUF es un conjunto de checkpoints cuantizados en GGUF del modelo Kimi-K3.1-Pro de Moonshot AI, publicados por LuminaryAnalytics. El modelo base es un transformer MoE de 2,8 billones (T) de parametros totales con 104.000 millones (B) activos, 896 expertos enrutados por capa y top-16 activos mas un experto compartido a lo largo de 92 capas MoE, con enrutamiento sigmoide no agrupado y renormalizacion.

La aportacion de este repositorio no es el modelo base sino el pipeline de compresion "GeoTier-DomainCarve": parte de los 5,6 TB en BF16 (o 1,56 TB en MXFP4 nativo) y produce especializaciones de codigo y matematicas sin recuantizacion y bit-exactas. El repositorio ofrece cuatro variantes con presupuestos de almacenamiento distintos: `256E-Energy` (187,74 GB, energia ponderada al 97,66%), `336E` (239,23 GB), `560E` (383,40 GB) y `896E`, cada una pensada para una clase concreta de hardware (workstations de 192-256 GB, Mac Studio de 256 GB, RTX PRO 6000 de 96 GB, etc.).

Es relevante porque demuestra que un modelo de 2,8 T de parametros puede ejecutarse localmente con velocidades practicas (hasta 45 tok/s de prefill y ~15 tok/s de decode en un Mac Studio M3 Ultra, o 33 tok/s pico en una RTX PRO 6000 Blackwell) mediante recorte de expertos guiado por energia del residual stream, kernels CUDA fusionados del formato E8RM13 y decodificacion especulativa con `DSpark`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (enrutamiento sigmoide no agrupado, `moe_renormalize=true`, `n_group=0`, 92 capas MoE, top-16 + 1 experto compartido) |
| Parametros totales | ~2,8 T (2,8 billones; alcance no verificado por el autor del fichero) |
| Parametros activos | ~104 B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Variantes E8RM13 con recorte de expertos: `256E-Energy` (0,54 bpw efectivos), `336E` (0,68 bpw), `560E` (1,09 bpw), `896E`; tambien `DSpark-Q8_0` (draft especulativo, 2,64 GB) y `mmproj` vision en F16 (903,24 MB) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (splits de hasta 12,08 GB en `256E-Energy`); draft especulativo en GGUF; adaptador LoRA universal en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 92 capas con enrutamiento sigmoide no agrupado (`moe_renormalize = true`, `n_group = 0`): 896 expertos enrutados por capa, top-16 activos por token mas un experto compartido, con 2,8 T de parametros totales y ~104 B activos. El pipeline `GeoTier-DomainCarve` no recuantiza: parte de los pesos originales y elimina expertos completos de forma bit-exacta, conservando subconjuntos (256, 336, 560 u 896 expertos) seleccionados por su contribucion energetica al residual stream; en `256E-Energy` se publica `expert_energy_92layers.json` con la energia por capa (`||w_e · y_e||²`), reteniendo un 97,66% de energia ponderada (minimo por capa del 91,20%).

Las trazas de enrutamiento usadas para el recorte combinan chat XTML, tool calling multi-turno y codigo (v2), lo que eleva la cobertura XTML de ruteo del 57,5% al 78,0-89,3% en `336E` y al 94,4-97,7% en `560E`. Junto al modelo se publica un LoRA universal (Geofield-Kimi-v1, 238,86 MB) entrenado con RLVR sobre la espina densa, compatible zero-shot con las cuatro variantes via `--lora`. En cuanto a datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO), no hay informacion disponible en el repositorio.

## Capacidades

- Generacion de texto en modo chat mediante plantilla Jinja embebida (XTML), con `thinking_effort` configurable (`low` para latencia, `max` por defecto; recomendado `temp=1.0`, `top_p=0.95` con thinking preservado entre turnos).
- Tool calling nativo en formato OpenAI (`tool_calls`) y llamadas en paralelo (validado con 3 tool calls paralelas).
- Razonamiento multi-paso y cadena de pensamiento (etiquetas think).
- Codigo: generacion, edicion agentica de ficheros (benchmark interno Lumi, 128 tokens) y matematicas/algebra de varios pasos.
- Capacidad multimodal de vision mediante el proyector `mmproj-Kimi-K3.1-Pro-F16.gguf` (MoonViT-V2).
- Adaptador LoRA universal via `--lora` (compatible entre variantes 256E, 336E, 560E y 896E).
- Decodificacion especulativa con `DSpark-Q8_0` (`p_min=0.35`, `n_max=7`, `n_min=0`), con ~92,7% de aceptacion en `560E` sobre RTX PRO 6000.
- Prefill y decode acelerados por kernels CUDA MMQ batcheados y prefill rotate-once (contribucion de StreamingKV LLC, MIT) y paralelizacion de lecturas delta Matryoshka en 16 hilos.

## Casos de uso

- Edicion agentica de codigo en local: el modelo ejecuta ediciones de ficheros de 128 tokens manteniendo 22,99 tok/s en una RTX PRO 6000 Blackwell con `560E`, lo que permite bucles de agente con lectura/escritura en repositorio sin salir al cloud.
- Asistente de programacion con tool calling nativo: el ruteo XTML cubre 89,3-97,7% de las trazas de chat+tool calling en `336E`/`560E`, habilitando integracion directa con endpoints `/v1/chat/completions`.
- Pipeline de CI/CD con revisiones de codigo asistidas: el modelo puede cargarse con `--jinja --reasoning-format auto` y `thinking_effort=low` para revisiones de latencia acotada, o con thinking completo para correcciones complejas.
- Investigacion de matematicas asistida: las variantes se validan contra puertas de calidad de algebra multi-paso (`3x+7=28 → x²-5x+1=15`), adecuadas para resolucion simbolica asistida y comprobacion.
- Despliegue air-gapped en workstation de 256 GB: `336E` encaja 100% en memoria unificada de un Mac Studio M3 Ultra (zero SSD streaming) o al 99,8% en RAM de una RTX 5090 + 256 GB DDR5.
- Servidor de bajo coste con streaming NVMe: `256E-Energy` reduce el volumen de lectura NVMe un 21,5% frente a `336E` y permite residencia comoda en 192-256 GB, sirviendo como backend para hasta 3 llamadas tool paralelas con `DSpark-Q8_0` (tiempo de pared 2,29x menor).
- Analisis multimodal de capturas y diagramas de codigo: via `mmproj` MoonViT-V2 sobre las mismas variantes GGUF, util para revisar interfaces y diagramas en repositorio.

## Benchmarks y rendimiento

| Metrica | 256E-Energy | 336E-v2 | 560E | 896E |
|---|---|---|---|---|
| Tamano | 187,74 GB (174,85 GiB) | 239,23 GB (222,80 GiB) | 383,40 GB (357,07 GiB) | no disponible en detalle |
| bpw efectivo (vs 2,8T) | 0,54 | 0,68 | 1,09 | no disponible |
| Compresion vs BF16 | 29,9x | 23,4x | 14,6x | no disponible |
| Compresion vs MXFP4 nativo | 8,31x | 6,52x | 4,07x | no disponible |
| PPL coding+math (held-out) | 2,1115 ± 0,205 | 2,0932 ± 0,203 | no disponible | no disponible |
| Energia ponderada retenida | 97,66% (min por capa 91,20%) | no disponible | 95,21% Zipf knee (93,57% top-16 raw) | no disponible |
| Cobertura ruteo XTML (v2) | no disponible | 78,0-89,3% | 94,4-97,7% | no disponible |
| Throughput pico | no disponible | 33,02 tok/s (RTX PRO 6000); 19,04 tok/s (RTX 5090+256GB DDR5) | 29,55 tok/s (RTX PRO 6000) | no disponible |
| Throughput 6 turnos agregado | no disponible | 23,01 tok/s | 18,38 tok/s | no disponible |
| Aceptacion especulativa | no disponible | no disponible | ~92,7% | no disponible |
| Prefill (Mac Studio M3 Ultra, 336E+DSpark) | n/a | 45,07 tok/s Lumi | n/a | n/a |
| Decode en vivo (Mac Studio M3 Ultra) | n/a | 8,41-14,98 tok/s | n/a | n/a |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son internas del autor del repositorio.

## Requisitos de hardware

- `256E-Energy` (187,74 GB): pensado para workstations y Macs de 192-256 GB con margen para KV cache y `DSpark`; lecturas NVMe reducidas un 21,5% en PCs con GPU discreta de 64-128 GB.
- `336E` (239,23 GB): cabe entero en un Mac Studio M3 Ultra de 256 GB (sin streaming SSD); ~99,8% residente en RAM en una RTX 5090 de 32 GB + 256 GB DDR5 (19,04 tok/s pico); 33,02 tok/s pico / 29,23 tok/s warm en 1x RTX PRO 6000 Blackwell de 96 GB.
- `560E` (383,40 GB): 29,55 tok/s pico / 25,92 tok/s warm / 18,38 tok/s en 6 turnos en 1x RTX PRO 6000 Blackwell de 96 GB; 100% de aprobacion en puertas de calidad de codigo y algebra.
- VRAM estimada para inferencia: no disponible de forma explicita; en todos los casos se depende de streaming NVMe parcial, con tasas de `0,007 GiB/tok` en 336E sobre RTX 5090 y `0,027 GiB/tok` en 560E sobre RTX PRO 6000.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB, RTX 5090 (32 GB con RAM DDR5 de 256 GB), RTX 3090 con Optane PMem (72,2-107,6 tok/s prefill en kernels batcheados); no cabe en consumer GPU aislada (32 GB o menos) sin streaming.
- Opciones de despliegue: runtime GeoTier con kernels CUDA E8RM13, `llama.cpp`-compatible con `--jinja --reasoning-format auto`, `mmproj` para vision, `--lora` para el LoRA universal, `DSpark-Q8_0` como draft especulativo (`--spec-type draft-dspark`), proxy `geotier_hive_proxy.py` (GeoTier-HIVE, 0-token repo fast-path, 92,5% context packing). En GPU discreta con cache MoE Tier-1 se recomienda omitir `--spec-type ngram-mod` para evitar thrashing del batch cache.
- Latencia y throughput: prefill 72,2-107,6 tok/s en 1x RTX 3090 + Optane PMem; prefill Lumi 45,07 tok/s en Mac Studio M3 Ultra; decodificacion 8,41-14,98 tok/s en vivo en Mac Studio con 336E+DSpark.

## Comparativa con modelos similares

No se dispone de datos verificables de benchmarks publicos frente a alternativas de la misma categoria en la informacion proporcionada; la comparativa queda limitada a las cuatro variantes del propio repositorio y a los datos internos de la comparativa anterior.

| Aspecto | 256E-Energy | 336E | 560E | 896E |
|---|---|---|---|---|
| Tamano de repositorio | 187,74 GB | 239,23 GB | 383,40 GB | no disponible en detalle |
| Licencia | MIT | MIT | MIT | MIT |
| Hardware objetivo | workstation 192-256 GB | Mac Studio 256 GB / RTX 5090+256GB DDR5 / RTX PRO 6000 96 GB | RTX PRO 6000 96 GB | no disponible |
| Perfil de calidad | PPL 2,1115 (vs 2,0932 en 336E) | 78-89,3% cobertura XTML | 94,4-97,7% cobertura XTML | no disponible |
| Throughput punta | no disponible | 33,02 tok/s (PRO 6000) | 29,55 tok/s (PRO 6000) | no disponible |

Frente a modelos comparables de terceros (p. ej. otras cuantizaciones GGUF de modelos frontier MoE en el rango 100-500 GB), no hay datos disponibles para tabular.

## Limitaciones y advertencias

- El alcance de los parametros (2,8 T totales, 104 B activos) no esta verificado por el autor del fichero y no debe inferirse de los tamanos del repositorio ni usarse para estimar VRAM.
- El recorte de expertos puede degradar el enrutamiento fuera del dominio de codigo y matematicas, que es el que se uso para construir las trazas de calibracion.
- La PPL reportada es sobre un set held-out de codigo y matematicas; no hay datos sobre tareas generales, multilingues ni conversacionales fuera del dominio.
- Las cuantizaciones E8RM13 dependen de kernels especificos (GeoTier, MMQ) para rendimiento; sin ellos, el throughput cae drásticamente y la carga en RAM supera ampliamente el de una GPU consumer.
- El despliegue requiere flags especificos: `--jinja --reasoning-format auto`, `--mmproj` para vision, `--lora` para el adaptador; el template por defecto usa `thinking_effort="max"`, lo que penaliza fuertemente la latencia en llamadas cortas.
- En `336E` y `560E` se requiere `DSpark-Q8_0` y omitir `ngram-mod` en GPUs discretas para evitar thrashing; su omision puede degradar la velocidad en produccion.
- En Optane `fsdax` debe fijarse `LLAMA_MOE_IOURING=0`.
- La licencia MIT se hereda del modelo base y del repositorio, pero el modelo base (Moonshot AI) es de terceros; conviene revisar terminos de uso del modelo base para productos comerciales.
- No se han publicado datos de sesgos, toxicidad ni alucinacion; al ser un recorte de un modelo frontier, los riesgos son los del modelo base.
- El repositorio ocupa 1.438,2 GB en total, lo que complica el almacenamiento y la descarga si no se elige una sola variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuminaryAnalytics/Kimi-K3.1-Pro-E8RM13-Coder-GGUF
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- No se han encontrado otros enlaces (paper, blog, demo) en la informacion proporcionada.

# duycaoxyz/Muse-Glimmer-1.5-30B-Uncensored-p150a

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-p150a es un paquete de despliegue autocontenido para hardware Tenstorrent Blackhole p150a (32 GB de GDDR6) del modelo Muse-Glimmer-1.5-30B en su variante abliterada (sin rechazos) de OBLITERATUS. Lo publica el usuario `duycaoxyz` y combina pesos cuantizados a BFP4-GPTQ, un borrador especulativo DFlash2 de 5 capas y cachés de dispositivo precompiladas en formato `.tensorbin`, de modo que no hace falta descargar un checkpoint base de 60 GB ni ejecutar cuantización propia.

El interés del paquete es de ingeniería de despliegue más que de investigación de modelos: se trata de una receta cerrada para servir un transformer de 52 capas en un único chip Blackhole con decodificación especulativa (Tree32), cabezal LM en CPU con rescore y caché KV configurable (`k8v4`). El repositorio ocupa 58,0 GB en total (22,04 GiB de contenido funcional según la model card) y se publica bajo licencia Apache 2.0.

No se dispone de información sobre la arquitectura interna del modelo base, el número exacto de parámetros, la composición de los datos de entrenamiento ni los idiomas soportados; todos esos datos se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (L0..L51) con stream residual; borrador especulativo DFlash2 de 5 capas con atención cruzada no causal; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo indica 30B, no confirmado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 524.288 tokens (`max_seq_len=524288`); benchmarks publicados a 256, 4K, 16K y 64K |
| Tipos de cuantizacion | BFP4-GPTQ (atención, MLP y cabezal LM), BFP8 (normas y alternativa de cabezal LM), FP16/BF16 para embeddings y `lm_head` en host |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (shards en host) + cachés de dispositivo `.tensorbin` (TTNN); librería `ttnn`, hardware Tenstorrent |

## Arquitectura y entrenamiento

El modelo base declarado es `OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED`, una versión abliterada (abliterated) de `meta-models/Muse-Glimmer-1.5-30B-assistant`. Según la model card, la abliteración afecta a las capas L8..L51 del stream residual, mientras que L0..L7, `embed_tokens` y `lm_head` permanecen sin modificar respecto al modelo original. No se detalla la arquitectura interna del transformer (tipo de atención, número de cabezas, dimensión oculta) ni los datos de entrenamiento originales.

La cuantización se realizó con GPTQ BFP4 sobre una calibración equilibrada de 16.384 tokens: 35 % prosa de WikiText-2, 35 % diálogo multiturno de UltraChat SFT y 30 % código en Python, C++, Rust y SQL. Se aplicó regularización ajustada fuera de muestra (`down_groups=2`, `down_damp=0.25`, `damp=0.15`, `attn_damp=0.20`, `o_damp=0.12`). El borrador DFlash2 de 5 capas se cuantizó con pasadas de bloque enmascaradas exactas (496 ventanas deslizantes, 7.936 tokens de borrador y 16.384 tokens de contexto) usando `mask_token_id` real y atención cruzada no causal. La model card reporta una retención media de delta del 98,99 % (rango 98,91-99,07 %) en diez matrices de escritura residual muestreadas, como medida de fidelidad de la abliteración tras la cuantización.

La innovación técnica principal del paquete es la decodificación especulativa DFlash2 con verificación en árbol (Tree32) y un cabezal LM BFP4-GPTQ con rescore en CPU, más cachés de dispositivo precompiladas que reducen el arranque del servidor a unos 27 segundos.

## Capacidades

- Generación de texto autoregresiva en un transformer de 52 capas con ventana de hasta 524.288 tokens.
- Decodificación especulativa con borrador DFlash2 de 5 capas y verificación en árbol (`--tree-verify`, `--tree-temp`).
- Servicio concurrente multiusuario con batching de hasta 32 ranuras simultáneas y caché KV configurable (`k8v4`).
- Caché de prefijos (`--prefix-cache`) para reutilizar contexto entre peticiones.
- Cabezal LM alternativo en CPU con rescore (`--lm-head-cpu-rescore`) para mejorar la calidad de la distribución de salida.
- Variante sin rechazos (abliterated/uncensored) del modelo base.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Servicio de generación de texto en un único chip Blackhole p150a: el paquete está diseñado para arrancar en unos 27 segundos desde las cachés `.tensorbin`, con 25-27 tok/s en decodificación objetivo único y hasta 743,9 tok/s agregados con 32 ranuras concurrentes a 256 tokens de contexto.
- Asistencia de código en producción: en la carga `short_code_256` el paquete alcanza 45,66 tok/s con cabezal BFP4 y rescore en CPU, lo que permite servir completado de código en un nodo de inferencia dedicado con baja latencia por ciclo (54,7 ms).
- Procesamiento de documentos largos: con contexto de hasta 524.288 tokens y 29,67 tok/s a 64K (2.871 tok/s de prefill en caliente a 64K), es adecuado para resumen y extracción sobre contratos, informes o bases de código extensas.
- Atención al cliente automatizada: el batching de 6 ranuras a 64K de contexto mantiene 56,7 tok/s con 393.216 tokens KV vivos, suficiente para conversaciones multiturno con historial largo.
- Generación de prosa técnica y documentación: 41,59 tok/s en `short_prose_256` con cabezal BFP4, útil para pipelines de redacción asistida por lotes.
- Despliegue en entornos con restricciones de memoria: el paquete completo en BFP4 ocupa 22,04 GiB funcionales sobre 32 GB de GDDR6, dejando margen para caché KV y el borrador especulativo en el mismo chip.
- Experimentación con modelos sin rechazos: la variante abliterada con retención del 98,99 % permite estudiar el efecto de la abliteración bajo cuantización agresiva BFP4.

## Benchmarks y rendimiento

Los únicos benchmarks publicados son de rendimiento de inferencia en 1x Blackhole p150a (32 GB), no de calidad (MMLU, HumanEval, GSM8K u otros no están disponibles).

| Carga | v9 cabezal BFP8 | v9 cabezal BFP4-GPTQ + rescore CPU | Notas |
|---|---:|---:|---|
| Objetivo único (`--no-dflash`) | 25,16-25,33 tok/s | 26,91 tok/s | 39,7 ms/paso (2,36x vs v1) |
| Código estructurado (`short_code_256`) | 45,24 tok/s | 45,66 tok/s (4K); 44,50 (64K) | 54,7 ms/ciclo (Tree32) |
| Prosa técnica (`short_prose_256`) | 41,27 tok/s | 41,59 tok/s (4K); 40,30 (64K) | +23,4 % vs v8 |
| Texto repetitivo (`short_rep_192`) | 163,62 tok/s | 182,08 tok/s (4K); 178,03 (64K) | 54,4 ms/ciclo (+49,7 % vs v8) |
| Decodificación 16K (`k8v4`) | 51,68 tok/s | 55,21 tok/s | Prefill 16K en caliente: 3.334,0 tok/s |
| Decodificación 64K (`k8v4`) | 29,22 tok/s | 29,67 tok/s | Prefill 64K en caliente: 2.871,0 tok/s |
| Contexto 512K (`max_seq_len=524288`) | Soportado | 43,92 tok/s (`short_code_256`) | Carga de caché en frío: 34,5 s |
| B=6, 256 ctx | 154,4 tok/s dev (149,3 e2e) | 159,9 tok/s dev (154,8 e2e) | Batching plano, paridad 48/48 |
| B=32, 256 ctx | 733,0 tok/s dev (707,6 e2e) | 743,9 tok/s dev (717,9 e2e) | 23,25 tok/s/ranura |
| B=32, 4K ctx | 609,1 tok/s dev (591,1 e2e) | 616,5 tok/s dev (598,1 e2e) | 19,26 tok/s/ranura |
| B=16, 16K ctx | 263,4 tok/s dev (257,2 e2e) | 269,4 tok/s dev (263,3 e2e) | 16,83 tok/s/ranura |
| B=6, 64K ctx | 56,0 tok/s dev (55,3 e2e) | 56,7 tok/s dev (56,0 e2e) | 393.216 tokens KV vivos |

## Requisitos de hardware

- VRAM: 32 GB de GDDR6 en un único chip Tenstorrent Blackhole p150a; el bundle funcional ocupa 22,04 GiB (caché objetivo BFP4 de 14 GiB, caché BFP8 de 1,4 GiB, cabezal BFP4 de 0,75 GiB, caché del borrador de 1,6 GiB, shard host de embeddings y LM head de 5,02 GiB). El repositorio completo pesa 58,0 GB.
- GPU recomendadas: exclusivamente Tenstorrent Blackhole p150a; no hay soporte documentado para GPU NVIDIA, AMD ni aceleradores de otro tipo.
- ¿Cabe en GPU de consumo? No disponible; el paquete está ligado a TTNN y al backend Blackhole.
- Opciones de despliegue: servidor propio `python -m muse_glimmer.server.server` con `ttnn==0.84.0`, `ARCH_NAME=blackhole` y `TT_CACHE_PATH` apuntando a `cache/target_cache`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,7 ms por paso en decodificación objetivo único; 54,7 ms por ciclo con Tree32; prefill en caliente de 3.334 tok/s a 16K y 2.871 tok/s a 64K; arranque en ~27 s con caché y 34,5 s de carga en frío para el contexto de 512K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-p150a (este) | No disponible (nombre indica 30B) | 524.288 tokens | 25-27 tok/s objetivo único; 743,9 tok/s B=32 (256 ctx) | Apache 2.0 | Hugging Face, hardware Tenstorrent |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | No disponible (nombre indica 30B) | No disponible | No disponible | No disponible | Hugging Face |
| duycaoxyz/Muse-Glimmer-1.5-30B-p150a (deprecado) | No disponible | No disponible | Inferior: el paquete v9 reporta 2,36x en objetivo único frente a v1 | Apache 2.0 (según este repo) | Hugging Face (deprecado) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible (nombre indica 30B) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: no hay evaluación de calidad publicada; la cuantización BFP4 puede degradar la precisión respecto al modelo en BF16, y la model card solo reporta fidelidad de la abliteración, no de la calidad general.
- Abliteración: el modelo está modificado para eliminar rechazos; puede producir contenido inapropiado y no se han publicado evaluaciones de seguridad ni de sesgos.
- Idiomas: no se ha documentado qué idiomas soporta; el conjunto de calibración es mayoritariamente inglés (WikiText-2 y UltraChat).
- Contexto: aunque se declara soporte hasta 524.288 tokens, los benchmarks de decodificación solo llegan a 64K; el rendimiento a 512K se midió únicamente en `short_code_256`.
- Licencia: Apache 2.0 en este repositorio, pero no se detalla la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant` ni si impone restricciones adicionales para uso comercial.
- Hardware: dependencia total de Tenstorrent Blackhole p150a y `ttnn==0.84.0`; no es portable a GPU convencionales sin recompilación.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y el paquete sustituye a una versión anterior deprecada; se recomienda validar el servidor y las cachés antes de usarlo en producción.
- El repositorio pesa 58,0 GB aunque el contenido funcional declarado es de 22,04 GiB, por lo que hay que prever espacio en disco adicional.

## Enlaces

- Hugging Face: https://huggingface.co/duycaoxyz/Muse-Glimmer-1.5-30B-Uncensored-p150a
- Repositorio de runtime v9: https://github.com/duycaoxyz/muse-glimmer-1.5-p150a
- Repositorio deprecado: https://huggingface.co/duycaoxyz/Muse-Glimmer-1.5-30B-p150a
- Modelo base abliterado: OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED (referenciado en la model card, sin URL directa proporcionada)
- Modelo base assistant: meta-models/Muse-Glimmer-1.5-30B-assistant (referenciado en la model card, sin URL directa proporcionada)

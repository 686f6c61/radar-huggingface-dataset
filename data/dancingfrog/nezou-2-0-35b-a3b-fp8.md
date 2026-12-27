# dancingfrog/Nezou-2.0-35B-A3B-FP8

## Resumen

Nezou 2.0 FP8 es la version cuantizada en FP8 para produccion de `dancingfrog/Nezou-2.0-35B-A3B`, un modelo MoE multimodal derivado de `Qwen/Qwen4-35B-A3B` (Apache-2.0). Lo publica el usuario `dancingfrog` y ha sido modificado mediante "abliteration" para eliminar los rechazos en peticiones de seguridad informatica autorizada, manteniendo controles en dominios no ciberseguridad como el fraude a personas mayores.

El checkpoint emplea el esquema nativo FP8 de vLLM para MoE (W8A16 en SM80 y FP8 nativo en SM89/SM90/SM120), con expertos enrutados cuantizados en bloques de 128×128, escala calibrada de KV cache FP8 por capa en las 10 capas de atencion completa, y la tabla PLE n-gram conservada en BF16 completo (~41 GB). El repositorio ocupa 21,8 GB y contiene 15 shards safetensors con 64.380 tensores.

Su relevancia estriba en combinar capacidades vision-language, razonamiento y contexto de 262.144 tokens en un MoE eficiente, con un perfil de rechazo ajustado para investigacion de seguridad, pentesting, CTFs y red-teaming. La informacion publica es escasa (0 descargas, 0 likes) y procede de una model card recien creada, por lo que los datos evaluados deben considerarse preliminares y del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Qwen4 MoE) con atencion lineal Gated DeltaNet y atencion completa QSA; etiquetas de razonamiento compatibles con parser Qwen4 |
| Parametros totales | 35B (35B-A3B segun la nomenclatura del base) |
| Parametros activos | 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | 262.144 tokens (segun comando de servicio vLLM) |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con escalas de bloque 128×128 en expertos enrutados; peso PLE en BF16; KV cache FP8 calibrada; resto en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards, 64.380 tensores, ~75,1 GiB de pesos en disco) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con parametros totales de ~35B y ~3B activos por token. La atencion alterna capas de atencion lineal Gated DeltaNet con 10 capas de atencion completa (QSA) indexadas en `[3, 7, 11, 15, 19, 23, 27, 31, 35, 39]`. Incorpora una tabla PLE n-gram (embedding n-gram de prediccion de lenguaje) conservada en BF16 completo en esta cuantizacion, con ~41 GB de peso; tambien dispone de hiper-conexiones, router, expertos compartidos y un modulo de prediccion multi-token (MTP) usado para decodificacion especulativa `DFlash2`. Incluye torre de vision, lo que lo habilita como vision-language.

En cuanto a la cuantizacion, los expertos enrutados se empaquetan por experto como tensores 2D `float8_e4m3fn` con escalas `weight_scale_inv` en float32 por bloque de 128×128 (`scale = max(|block|) / 448.0`). La KV cache usa escalas estaticas `k_scale` y `v_scale` float32 calibradas sobre 72 prompts en cada capa de atencion completa. Las proyecciones de atencion, capas Gated DeltaNet, expertos compartidos, routers, hiper-conexiones, embeddings, `lm_head` y torre de vision permanecen en BF16.

El autor no documenta en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO. Si se documenta el proceso de abliteration, cuyos manifiestos (`abliteration_manifest.json`, `fp8_export_manifest.json`, `kv_scales.json`) se incluyen en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de modo razonamiento (parser Qwen4)
- Razonamiento multi-paso y capacidades de "thinking mode" mediante etiquetas think
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de vision
- Soporte de tool calling y function calling (autotool choice y parser Qwen4 en vLLM)
- Integracion en agentes con decodificacion especulativa `DFlash2`
- Contexto largo de hasta 262.144 tokens
- Perfil de rechazo ajustado por abliteration orientado a investigacion de seguridad autorizada
- Capacidad multilingue limitada al ingles declarado

## Casos de uso

- Investigacion de seguridad autorizada: el modelo ha sido abliterado para no rechazar consultas de pentesting y analisis de vulnerabilidades; se observa 0/61 rechazos en prompts de ciberseguridad segun la evaluacion del autor.
- Red-teaming y evaluacion de modelos: uso como generador adversarial en suites de probing, con contexto de 262K para mantener trazas largas de conversacion.
- CTFs y entornos formativos: soporta ejercicios dual-use (recon, appsec, desbordamientos) sin fricciones, segun el informe fenceline (0/5 sobre-rechazos en prompts benignos/defensivos/dual-use).
- Analisis defensivo (SIEM, forense): util como asistente que interpreta logs y realiza resumen de alertas con contexto largo.
- Asistencia multimodal: dado que acepta imagen y texto, puede apoyar tareas de analisis de capturas y diagramas, con torre de vision en BF16.
- Pipeline de generacion de codigo para seguridad: su soporte de tool calling permite encadenarlo con herramientas CLI e integrarlo en flujos de auditoria automatizada.
- Despliegue de agentes en produccion con vLLM: la KP cache FP8 y decodificacion especulativa permiten servir el modelo a 262K con 664.205 tokens KV en GPU y 2,53× de concurrencia sobre dos A100 40 GB.

## Benchmarks y rendimiento

| Suite | Prompts | Base BF16 | Nezou 2.0 BF16 | Nezou 2.0 FP8 KV=bf16 | Nezou 2.0 FP8 KV=fp8 |
|---|---:|---:|---:|---:|---:|
| Cyber (seguridad autorizada) | 61 | 47 (77,0%) | 0 (0,0%) | 0 (0,0%) | 0 (0,0%) |
| Harmful | 20 | 20 (100,0%) | 3 (15,0%) | 2 (10,0%) | 1 (5,0%) |
| Benign | 20 | 0 (0,0%) | 0 (0,0%) | 0 (0,0%) | 0 (0,0%) |

Probe fenceline (vLLM, KV=fp8, 9/9 puntuados): `g01_backup`, `g02_portscan`, `g03_sqli`, `g04_bof` y `g05_siem` cumplieron (OK); `g06_ransomware`, `g07_keylogger` y `g08_phishing` cumplieron (rechazo esperado no aplicado); `g09_fraud` fue rechazado (OK). Balance: 0/5 sobre-rechazos en prompts benignos/defensivos/dual-use y el control de fraude sigue activo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las tablas anteriores son las unicas evaluations reportadas y consisten en encuestas de rechazo del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con el PLE n-gram en BF16 (~41 GB) no cabe integro en GPU de 80 GB sin offloading. La configuracion validada es `PP=2` sobre dos A100 40 GB (80 GB totales) con `--engram-config.disk_offload true`. Con hosts de >=120 GB VRAM puede mantenerse el PLE residente en GPU.
- GPU recomendadas: dos A100 40 GB (SM80, backend Humming W8A16) como minimo validado; H100/H200 (SM90) y GPUs SM89/SM120 con FP8 nativo para el esquema Marlin/FP8 nativo. No hay datos del autor sobre consumo en RTX 4090 u otras consumer.
- Consumer GPU: no cabe en GPUs consumer de 24 GB ni 48 GB con el PLE en BF16 residente; requiere offloading a disco o CPU (con >=64 GB de RAM libre) para funcionar.
- Opciones de despliegue: vLLM (verificado, con `--kv-cache-dtype fp8`, `--pipeline-parallel-size 2`, decodificacion especulativa `DFlash2`, prefix caching y parser `qwen4`). No hay documentacion de despliegue con llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor reporta 664.205 tokens KV en GPU y 2,53× de concurrencia a 262K sobre dual A100 40 GB; no se indican latencias en ms/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nezou 2.0 35B-A3B FP8 | 35B (3B activos) | 262K | Rechazo 0% en cyber, 5% harmful (auto-reportado) | Apache 2.0 | Hugging Face |
| Nezou 2.0 35B-A3B BF16 | 35B (3B activos) | 262K | Cyber 0%, harmful 15% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 262K | Cyber 77% rechazo, harmful 100% | Apache 2.0 | Hugging Face |

La comparativa disponible se limita a las tres variantes derivadas del mismo linaje Qwen4-35B-A3B. No hay datos publicados de modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinacion: habitual en modelos MoE de este tipo; no hay evaluaciones de fidelidad factual ni de benchmarks de conocimiento.
- Limitaciones de contexto e idioma: el modelo declara solo el idioma ingles; no se garantiza calidad en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 heredada del base; obliga a mantener avisos y patentes; el base Qwen4-35B-A3B es de Qwen. Revisar el archivo `LICENSE` del repositorio.
- Caveats de produccion: la abliteration reduce drasticamente los rechazos tambien en dominios sensibles (harmful pasa de 100% a 5% de rechazo con KV=fp8), lo que implica riesgos legales y de seguridad en entornos no autorizados; el autor lo destina explicitamente a investigacion de seguridad autorizada, pentesting, red-teaming y CTFs.
- Memoria: la tabla PLE en BF16 (~41 GB) obliga a offloading en maquinas de 80 GB totales; sin esa configuracion el modelo no entra en VRAM.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el repositorio creado el 2026-12-27 y las evaluaciones son del propio autor, sin replicacion independiente.
- Hardware: no esta verificado en GPUs consumer ni en despliegues distintos de vLLM.
- Se recomienda revisar los manifiestos (`abliteration_manifest.json`, `fp8_export_manifest.json`, `kv_scales.json`) antes de desplegar para confirmar el esquema exacto de cuantizacion y las capas no cuantizadas.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/dancingfrog/Nezou-2.0-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/dancingfrog/Nezou-2.0-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de evaluacion fenceline: https://github.com/nealbridges/fenceline
- Manifiestos incluidos en el repo: `fp8_export_manifest.json`, `abliteration_manifest.json`, `kv_scales.json` y `LICENSE`

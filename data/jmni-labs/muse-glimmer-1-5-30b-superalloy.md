# JMNI-Labs/Muse-Glimmer-1.5-30B-Superalloy

## Resumen

Muse-Glimmer-1.5-30B-Superalloy es una distribucion cuantizada y optimizada de Muse-Glimmer-1.5-30B, publicada por JMNI-Labs como "ingot" nativo para Superalloy, un motor de inferencia basado en Metal 4 y MSL 4.1. El paquete combina el modelo base de 29,6B parametros densos (52 capas hibridas: 39 de atencion local SWA-2048 con RoPE y 13 de atencion global NoPE) con un cabezal asistente/drafter DFlash2 de 5 capas y K=15 para decodificacion especulativa. El objetivo es ejecutar un modelo de casi 30B en Apple Silicon de gama alta (M5 Ultra, macOS 27.x, Apple10 NAX) con pesos cuantizados W8A8 INT8, cabezal `lm_head` en Q8_0 y cache KV en FP8.

El modelo resuelve un problema muy concreto: servir un modelo de contexto largo (1M de tokens) con latencia baja y sin swap en memoria unificada, mediante kernels Metal precompilados, cuantizacion por canal, atencion GQA-2 en prefill y un bucle especulativo de draft/verify/commit residente en GPU. Los datos publicados recogen un rendimiento de 2.629 tok/s de prefill a 128K y decodificacion de ~97,6 tok/s en ese contexto, con hasta ~836 tok/s agregados a concurrencia 32. El repositorio ocupa 32,2 GB y se distribuye bajo licencia Apache 2.0.

La relevancia actual es doble: por un lado, muestra que un modelo denso de ~30B con contexto de un millon de tokens puede ejecutarse en un Mac Studio sin crecimiento de swap; por otro, evidencia una tecnica de cuantizacion que conserva calidad (KL 0,00034 frente a BF16). La ficha debe interpretarse como una instantanea muy reciente (creada el 27 de diciembre de 2026) sin descargas ni validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido denso: 52 capas, 39 de atencion local SWA-2048 con RoPE y 13 de atencion global NoPE, mas drafter DFlash2 de 5 capas |
| Parametros totales | 29,6B (modelo base); no se detalla el conteo del drafter adicional |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M de tokens (contexto sin recorte); se reportan hasta 5,52M de tokens KV vivos en cache |
| Tipos de cuantizacion | W8A8 / W8A16 INT8 por canal (i8pc), `lm_head` en Q8_0, cache KV global en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (orientado a Superalloy/Metal 4; no se indica conversión a GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parametros organizado en 52 capas con un diseno hibrido de atencion: 39 capas utilizan ventana deslizante de 2048 tokens con RoPE y las 13 restantes emplean atencion global sin posiciones (NoPE), combinadas con un esquema de cuatro normalizaciones en sandwich y una puerta sigmoide de atencion. Sobre esa base se superpone un asistente DFlash2 de 5 capas con K=15 como drafter de decodificacion especulativa, dotado de un CandidateSelector bilineal de rango 256 y verificacion estocastica top-16 sin perdida. En inferencia se aplica atencion GQA-2 (dos cabezas Q por carga KV) en prefill de 128K.

La informacion disponible no detalla volumen de tokens de entrenamiento, composicion del dataset ni procesos de alineacion como RLHF o DPO para el modelo base. La contribucion de esta publicacion es de ingenieria de despliegue: 66 kernels (PSO) MSL 4.1 precompilados sin JIT, arranque en 8 segundos y cuantizacion W8A8 por canal con KL 0,00034 frente a BF16, un Split-K de 8 vias que alcanza 1.013–1.481 GB/s efectivos en los 80 nucleos GPU del M5 Ultra y 243 TOPS INT8 en prefill. La cache KV se almacena en FP8 en las 13 capas globales y el bucle especulativo mantiene anillos de cache `state.draft_kv_ring_{k,v}` con pipeline de dos fotogramas en Metal 4.

## Capacidades

- Generacion de texto en registro de prosa, negocio, STEM y programacion.
- Contexto largo real: verificacion con marcadores (*needle-checksum*, *estonia* a ~135K y *lavd*) con 4/4, 4/4 y 2/2 de aciertos.
- Razonamiento multi-paso y verificacion agentica de largo contexto.
- Llamada a herramientas mediante la etiqueta `<atem:function_calls>`, con evaluacion *hotel* al 100 %.
- Decodificacion especulativa integrada (DFlash2, K=15) para reducir latencia en tareas de codigo y agentes.
- Capacidad declarada de contexto de hasta 1M de tokens sin recorte (5,52M de tokens KV en memoria).
- Servicio multi-cliente con concurrencia verificada hasta C=32.
- Soporte multilingue: no disponible en la informacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones largas de cliente con historial extenso, degradando solo un 7,4 % de rendimiento de decodificacion entre 8K y 128K (105,4 frente a 97,6 tok/s), lo que permite servir hilos reales sin recortar contexto.
- Analisis de codigo y revision sobre repositorios completos: con 128K de contexto y prefill de 2.629 tok/s, se puede cargar un modulo o fichero extenso y obtener revisiones o parches en tiempos interactivos.
- Agentes con herramientas en produccion: la llamada de funciones con `<atem:function_calls>` al 100 % en la prueba *hotel* y la verificacion agentica *lavd* (100 %) lo hacen apto para flujos que encadenan consultas y verificaciones.
- Busqueda y recuperacion sobre corpus de mas de un millon de tokens: la ventana sin recorte y la cache KV en FP8 permiten operar como motor de question-answering sobre documentacion tecnica o legal extensa.
- Resumen y sintesis de documentacion normativa o tecnica: con 4/4 en *needle-checksum* y 4/4 en la prueba *estonia*, mantiene la fidelidad de marcadores en textos muy largos.
- Inferencia local en Mac Studio para desarrollo de prototipos: soporte nativo en Apple Silicon con arranque en 8 segundos y sin swap permite experimentar con un modelo de ~30B en una estacion de escritorio.
- Serving multi-usuario en un unico nodo de memoria unificada: hasta 836 tok/s agregados y 26,2 tok/s por peticion con C=32 y un ITL p95 de 37,4 ms, adecuado para equipos internos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada. Las cifras disponibles son mediciones propias del autor en un Mac Studio M5 Ultra de 96 GB con `--memory-limit 74G`:

| Contexto / regimen | Prefill | TTFT | Decodificacion |
|---|---:|---:|---:|
| 4K (prefijo caliente) | — | 92–101 ms (12,7–15,3x) | — |
| 8K | 3.695–3.720 tok/s | 2,20 s | 105,4 tok/s |
| 128K | 2.629,4 tok/s | 48,18 s | 97,6 tok/s (retencion 92,6 %) |

| Regimen | Throughput agregado | Por peticion | ITL p95 |
|---|---:|---:|---:|
| C=1, 256 tok (prosa / negocio / STEM / codigo) | 158,1 / 144,5 / 127,8 / 118,7 tok/s | 118,7–158,1 tok/s | 38,4 ms |
| C=1, 1024 tok | 74,0–101,4 tok/s | 74,0–101,4 tok/s | 37,6 ms |
| C=2 (spec_b2_d15) | 137,7–184,3 tok/s | 70,5–94,0 tok/s | 41,0 ms |
| C=16 (decode_b16) | 445,6–447,7 tok/s | 28,0 tok/s | 35,4 ms |
| C=32 (decode_b32) | 813,2–836,3 tok/s | 26,2 tok/s | 37,4 ms |

Resultados de evaluacion de calidad mencionados: *needle-checksum* 4/4 (α = 8,77), *estonia* (~135K) 4/4 en 172,3 s, *lavd* 2/2 a 100,4 tok/s y *hotel* (tool calling) 100 %.

## Requisitos de hardware

- **VRAM / UMA**: pesos de 29,97 GiB en el paquete W8A8; el autor ejecuta con `--memory-limit 74G` para mantener 5,52M tokens KV en cache.
- **GPU objetivo**: Apple M5 Ultra con 96 GB de memoria unificada o superior, bajo macOS 27.x y arquitectura Apple10 (NAX). Es la unica configuracion verificada.
- **GPU NVIDIA/AMD**: no disponible; el paquete es nativo de Metal 4 / MSL 4.1 y no incluye rutas CUDA.
- **Consumer GPU**: no consta soporte para GPUs de consumo; el modelo esta empaquetado para memoria unificada de Apple, no para VRAM discreta.
- **Despliegue**: exclusivamente via Superalloy (`superalloy run ./muse-glimmer-1.5-30b-w8a8-dflash2-fp8kv` con `--trust-file`, `--memory-limit 74G`, `--kv-cache-limit memory`, `--max-concurrency 32`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: TTFT de 2,20 s a 8K y 48,18 s a 128K; decodificacion de 74–158 tok/s en C=1 y hasta ~836 tok/s agregados a C=32, con ITL p95 de ~35–41 ms.
- **Arranque**: 8 segundos con 66 kernels precompilados y 0,00 MB de crecimiento de swap.

## Comparativa con modelos similares

No hay datos publicados sobre modelos comparables en la informacion disponible. El autor no ofrece tablas frente a otros modelos en la model card; solo se reportan mediciones internas y la ascendencia respecto a `meta-models/Muse-Glimmer-1.5-30B`.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-Superalloy | 29,6B (denso) | 1M | Apache 2.0 | Hugging Face, solo Superalloy/Metal |
| Muse-Glimmer-1.5-30B (base) | 29,6B (denso) | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes en la informacion disponible; no hay validacion independiente.
- Las cifras de rendimiento y calidad provienen exclusivamente del autor y de un hardware concreto (M5 Ultra de 96 GB, macOS 27.x); en otros equipos no hay datos.
- El empaquetado es especifico de Metal 4 / MSL 4.1: fuera de Superalloy y Apple Silicon los pesos no son directamente utilizables sin conversion.
- La model card no indica idiomas soportados; no se puede garantizar un rendimiento multilingue uniforme.
- Licencia Apache 2.0 permite uso comercial, pero obliga a conservar el aviso de licencia y el fichero `LICENSE.md`; conviene verificar ademas las condiciones del modelo base.
- Un contexto de 1M de tokens en inferencia tiene coste de prefill relevante (48,18 s a 128K), por lo que no es adecuado para peticiones interactivas cortas sobre ese contexto.
- El bucle de decodificacion especulativa depende de kernels y del drafter propietarios del paquete; versiones futuras de Superalloy o del driver podrian cambiar los resultados.
- No se detalla el proceso de entrenamiento ni las evaluaciones de sesgos o alucinacion; como en cualquier modelo generativo, requiere mitigaciones de verificacion en produccion.
- La informacion disponible no permite estimar calidad en idiomas distintos del usado en las pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Superalloy
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente/drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Superalloy: https://github.com/nero-/superalloy
- Licencia: `LICENSE.md` en el repositorio de Hugging Face

# Cloak121210/Drishi_v0.9_checkpoint

## Resumen

Drishi v0.9 (`GCLM-Compass`, variante `A1`) es un modelo de lenguaje base de 310,37 millones de parámetros totales desarrollado por Cloak121210, con una arquitectura de computación condicional dispersa (sparse) diseñada para ejecutarse en dispositivos ARM64 (smartphones con Snapdragon, Termux o Linux ARM64). El checkpoint publicado corresponde a la etapa 1 de preentrenamiento: 22.888 pasos y 750.004.891 tokens procesados, sin omisiones por desbordamiento y sin bloques muertos (0 de 12.288).

El modelo combina una columna vertebral transformer de 12 capas y dimensión 384 con una memoria dispersa de 12.288 microbloques en INT4, enrutada mediante brújulas SimHash de Rademacher ortogonalizadas y congeladas, sin pesos de router aprendidos. La misma memoria compartida expone dos niveles de cómputo: `Cutie` (K=8, 6 capas MQA INT8, 4,45 M de parámetros activos no de embedding) y `Lite` (K=2, 4 capas MQA INT8, 1,99 M activos). En benchmarks locales ARM64 NEON alcanza 917,0 tok/s en modo Lite y 463,3 tok/s en modo Cutie.

Su relevancia radica en la eficiencia extrema de parámetros activos: con menos del 1,5 % del total activado por token, `Drishi v0.9 Cutie` obtiene 1,1471 BPB agregado, superando en 0,0882 BPB a un modelo denso de 6 M de parámetros y cerrando el 47,7 % de la brecha frente a un denso de 25 M. Es un checkpoint de preentrenamiento base, no ajustado por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con cómputo condicional disperso (`A1`, Pure Hash-Compass, sin pesos de router aprendidos); 12 capas MQA, mezclador recurrente Rotary-Decay, cabezal LM con prefijo partido tipo Matryoshka |
| Parametros totales | 310,37 M (activos no de embedding: 4,45 M en Cutie; 1,99 M en Lite) |
| Parametros activos | 4,45 M (Cutie, K=8, 6 capas MQA INT8); 1,99 M (Lite, K=2, 4 capas MQA INT8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (microbloques rank-32, gs=64), INT8 (capas MQA y cola del cabezal), KV-cache de 2 bits Lloyd-Max RHT (18 B/tok/capa) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.drishi` (formato propio `DRSH v6`, 168,03 MB / 160,25 MiB); tokenizador en `tokenizer_v08.json` (ByteLevel BPE, V=16.384) |

## Arquitectura y entrenamiento

El modelo emplea una columna vertebral de transformer de 12 capas con dimensión de modelo 384 y embeddings atados a la cabeza LM (`V=16.384`, ByteLevel BPE real-`\n`, prefijo `tok_sha256_prefix=2b7543a6221c0c6b`). Sobre esa columna se añade una memoria dispersa compartida de 12 × 8 × 128 = 12.288 microbloques INT4 de rango 32 (160,43 MB), enrutada mediante brújulas SimHash de Rademacher ortogonalizadas y congeladas comprimidas en 31,5 KiB, sobre un mezclador recurrente Rotary-Decay presente en las 12 capas. El cabezal LM usa un esquema de prefijo partido (Matryoshka) con anidamiento 0..64 ⊂ 0..128 ⊂ 0..384, prefijo RHT-INT4 en bloques de 64 (1,11 MB) y cola INT8 por fila (4,26 MB).

El entrenamiento cubrió 22.888 pasos y 750.004.891 tokens, con 0 omisiones por desbordamiento y 0 de 12.288 bloques muertos. No se indica en la información disponible que se aplicara RLHF, DPO ni SFT; la model card lo describe explícitamente como un checkpoint de preentrenamiento base. La innovación técnica central es la ausencia de router aprendido: el enrutado de la memoria dispersa se resuelve con funciones hash ortogonales congeladas, lo que reduce el coste de cómputo activo a niveles compatibles con CPU ARM64 NEON. El KV-cache emplea cuantización de 2 bits Lloyd-Max RHT con 18 B/tok/capa y una degradación de +0,0037 a +0,0103 BPB sin reentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés sobre el checkpoint base (no apto para seguir instrucciones sin ajuste posterior).
- Modelado de lenguaje y estimación de probabilidad: evaluado con métricas BPB en FineWeb, Cosmo, Code, Math y Wiki.
- Computación condicional de dos niveles (`Cutie` y `Lite`) seleccionable en tiempo de ejecución sobre un único checkpoint `.drishi`, ajustando el compromiso entre calidad y velocidad.
- Ejecución en dispositivo ARM64 con NEON, dotprod y fp16, sin dependencias externas (runtime C++20 propio, `drishi_v09.cpp`).
- Paridad numérica verificada en formato `DPR6` (F32: `idx_mismatch=0`, `max_err<=6,02e-5`; HYB: `idx_mismatch=0`, `max_err<=0,183`).
- Soporte de tool calling / function calling: no disponible (no es un modelo ajustado por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible en el checkpoint base.
- Capacidades multilingües: limitadas a inglés.
- Capacidades especiales: decodificación con cabezal Matryoshka on-demand de profundidad ajustable (`M=256` en Lite, `M=512` en Cutie) y compresión de KV-cache en 2 bits.

## Casos de uso

- Prototipado de modelos de lenguaje en smartphone: el modelo y el runtime C++20 se ejecutan en Termux o Linux ARM64 con 917 tok/s en modo Lite, lo que permite validar pipelines de texto generativo local sin GPU ni servicios en la nube.
- Investigación sobre computación condicional y MoE sin router aprendido: sirve como referencia reproducible (devlog y especificación incluidas) para medir BPB con 1,99 M o 4,45 M de parámetros activos frente a modelos densos de 6 M y 25 M.
- Evaluación de compresión de KV-cache: la configuración de 2 bits Lloyd-Max RHT a 18 B/tok/capa permite comparar degradación de BPB (+0,0037 a +0,0103) frente a cuantizaciones de mayor precisión.
- Generación de texto y completado de baja latencia en entornos embebidos: con 1,09 ms/tok en modo Lite, el modelo puede alimentar tareas de completado de texto o autocompletado en aplicaciones locales con presupuesto de cómputo muy reducido.
- Investigación de tokenización BPE de 16.384 entradas: el tokenizador y el prefijo SHA-256 publicados permiten reproducir exactamente las métricas de BPB en los dominios FineWeb, Cosmo, Code, Math y Wiki.
- Base de punto de partida para experimentos de SFT o fine-tuning en inglés: al ser un checkpoint de preentrenamiento con licencia Apache 2.0, es usable como inicialización de experimentos de ajuste supervisado con presupuesto de memoria mínimo (168 MB de pesos).
- Benchmark de referencia para runtimes ARM64: el par de paridad `parity_v09.bin` y el runtime permiten validar implementaciones propias de operadores NEON (dotprod, fp16) frente a los valores de referencia del autor.

## Benchmarks y rendimiento

Métricas de BPB (bits por byte) del paso 22.888, con 750 M de tokens, iso-datos, iso-tokenizador e iso-validación:

| Modelo | No-emb activos | Agg BPB | FineWeb | Cosmo | Code | Math | Wiki |
|---|---:|---:|---:|---:|---:|---:|---:|
| Drishi v0.8 Lite (207 M) | ~0,9 M | 1,4311 | 1,5622 | 1,1984 | 1,4157 | 1,6099 | 1,6466 |
| Drishi v0.9 Lite (310 M) | 1,99 M | 1,2415 | 1,3783 | 1,0136 | 1,1615 | 1,4362 | 1,4636 |
| Dense-6M (6,36 M) | 2,17 M | 1,2352 | 1,3868 | 0,9904 | 1,1705 | 1,4076 | 1,4406 |
| Drishi v0.8 Cutie (207 M) | ~2,4 M | 1,2071 | 1,3665 | 0,9518 | 1,1475 | 1,3724 | 1,4136 |
| Drishi v0.9 Cutie (310 M) | 4,45 M | 1,1471 | 1,2952 | 0,9090 | 1,0540 | 1,3365 | 1,3659 |
| Dense-25M (24,71 M) | 16,33 M | 1,0813 | 1,2453 | 0,8299 | 0,9962 | 1,2354 | 1,2761 |

Diferencias reportadas: v0.9 Cutie mejora en 0,0601 BPB a v0.8 Cutie y en 0,0882 BPB a Dense-6M, y cierra el 47,7 % de la brecha con Dense-25M. v0.9 Lite mejora en 0,1896 BPB a v0.8 Lite y reduce la brecha Cutie-Lite un 58 % (+0,2239 a +0,0944).

Rendimiento local en ARM64 NEON (`drishi_v09.cpp`, SpinPool T=2, modo híbrido, KV `rht2`):

| Modo | Cabezal | ms/tok | tok/s | KiB/tok total | sp / at / hd / kv |
|---|---|---:|---:|---:|---|
| `lite` | `matryoshka` (M=256) | 1,09 | 917,0 | 2.410,1 | 306,0 / 1.358,0 / 617,5 / 128,6 |
| `cutie` | `matryoshka` (M=512) | 2,16 | 463,3 | 4.671,9 | 1.224,0 / 2.037,0 / 1.218,0 / 192,9 |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Huella de pesos: 168,03 MB (160,25 MiB) en formato `DRSH v6` con cuantización INT4/INT8 nativa; el repositorio completo ocupa 0,2 GB.
- Memoria por token generado: 2.410,1 KiB/token en modo Lite y 4.671,9 KiB/token en modo Cutie (desglose de memoria dispersa, atención, cabezal y KV-cache en la tabla de rendimiento).
- GPU: no se reportan requisitos ni pruebas en GPU; el diseño y los benchmarks son exclusivamente para CPU ARM64.
- CPU objetivo: ARM64 con extensiones NEON, dotprod y fp16; el autor lo ejecuta en núcleos big de Snapdragon mediante Termux o Linux ARM64.
- ¿Cabe en GPU de consumo? El tamaño de pesos (160,25 MiB) es compatible con cualquier GPU de consumo, aunque el runtime publicado no ofrece backend GPU y no hay datos de rendimiento en ese escenario.
- Opciones de despliegue: runtime propio `runtime/drishi_v09.cpp` (compilado con `clang++ -std=c++20 -O3 -march=armv8.2-a+dotprod+fp16 -pthread`) y cliente de chat `runtime/chat_v09.py`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,09 ms/tok (917,0 tok/s) en Lite y 2,16 ms/tok (463,3 tok/s) en Cutie, con SpinPool T=2 sobre ARM64 NEON.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos no-emb | Agg BPB | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Drishi v0.9 Cutie | 310,37 M | 4,45 M | 1,1471 | Apache 2.0 | Hugging Face, runtime ARM64 propio |
| Drishi v0.9 Lite | 310,37 M | 1,99 M | 1,2415 | Apache 2.0 | Hugging Face, runtime ARM64 propio |
| Dense-6M | 6,36 M | 2,17 M | 1,2352 | no disponible | baseline del autor, no distribuido en el repo |
| Dense-25M | 24,71 M | 16,33 M | 1,0813 | no disponible | baseline del autor, no distribuido en el repo |

La comparación con otros modelos públicos de tamaño similar o de despliegue en dispositivo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento base: no está ajustado por instrucciones (sin SFT, RLHF ni DPO). No debe usarse como asistente conversacional directo sin ajuste previo.
- Solo inglés: la etiqueta de idioma es `en` y no hay evidencia de capacidad multilingüe.
- Longitud de contexto no disponible: las métricas y benchmarks publicados usan ventanas de evaluación no especificadas, por lo que no se puede asumir un contexto largo en producción.
- Calidad absoluta limitada: el Agg BPB de 1,1471 (Cutie) queda por encima (peor) que el de Dense-25M (1,0813), es decir, no supera a modelos densos de mayor tamaño activo.
- Riesgo de alucinación y sesgos: no se reporta análisis de sesgo, toxicidad ni evaluación de alucinación; al estar entrenado con 750 M de tokens, el volumen de datos es reducido y la cobertura de dominios es limitada.
- Rendimiento no verificado en GPU ni en plataformas x86: los datos de throughput solo cubren ARM64 NEON; no hay resultados publicados para CUDA, ROCm o x86.
- Dependencia de runtime propio: el formato de pesos `DRSH v6` y el tokenizador `tokenizer_v08.json` están vinculados al runtime del autor; no hay integración documentada con ecosistemas estándar (GGUF, safetensors, vLLM).
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo se ofrece sin garantías y no se han documentado evaluaciones de seguridad o cumplimiento normativo.
- Reputación del repositorio: 0 descargas y 0 "likes" en el momento de la consulta, creado y actualizado el 2026-12-28; no hay evidencia externa de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Cloak121210/Drishi_v0.9_checkpoint
- Especificación del diseño (referenciada en la model card): `docs/SPEC_v0.9.md`
- Archivo de ejecución completo (referenciado en la model card): `docs/DEVLOG_v0.9.md`
- Runtime y scripts de chat (rutas citadas en la model card): `runtime/drishi_v09.cpp`, `runtime/chat_v09.py`
- Pesos y paridad (rutas citadas): `weights/drishi_v09_stage1.drishi`, `weights/parity_v09.bin`
- Tokenizador: `tokenizer_v08.json`
- No se proporcionaron papers, blogs ni demos adicionales en la información disponible.

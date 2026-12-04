# apbernalTT/qwen3.8-flash-next-qb2-regen

## Resumen

Qwen3.8-Flash-Next QB2 `regen` es un paquete de despliegue e inferencia para el modelo multimodal Qwen/Qwen3.8-Flash-Next, publicado por el usuario apbernalTT. No se trata de un modelo nuevo entrenado desde cero, sino de un motor de inferencia bare-metal en C++20 (denominado `tt-lab`) empaquetado como bundle v6 de `tt-model-manager` para hardware Tenstorrent Blackhole QuietBox 2. El paquete incluye firmware embebido para los núcleos RISC-V de Blackhole, kernels SFPU, servidor HTTP compatible con OpenAI y los pesos cuantizados en formato TTQ.

El objetivo del proyecto es ejecutar un modelo de lenguaje multimodal de gran tamaño (arquitectura MoE con atención dispersa y decodificación especulativa MTP) sobre aceleradores Tenstorrent, sin depender de Python, PyTorch, TT-Metal, Docker ni compilación JIT en el host. El bundle se distribuye junto con los pesos pre-cuantizados (97,5 GiB) en un repositorio separado y aprovecha los 480 núcleos Tensix y los 32 GiB de GDDR6 por chip de un QuietBox 2 de 4 chips.

La relevancia actual radica en que demuestra una vía de despliegue de LLMs multimodales de contexto largo (hasta 256K tokens) sobre hardware no convencional, con cifras concretas de throughput, latencia de primer token y caché de prefijos, además de incluir el código fuente completo inspeccionable. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con atención dispersa (QSA), GDN, torre de visión ViT y cabezas MTP; motor de inferencia bare-metal C++20 sobre Tenstorrent Blackhole |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) por defecto; configurable a 36.864 tokens en perfil B=8 |
| Tipos de cuantización | RTN mixta BFP4/BFP8/BF16/FP32 (expertos enrutados BFP4 a 4,5 bpw; densos, QSA, GDN y cabezas en BFP8 a 8,5 bpw; router, embeddings y normas en BF16/FP32); KV cache BFP8 por defecto con opción `--kv-bfp4` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TTQ (`model-bfp4e-bfp8d-mtp.ttq`, `vision-bfp8.ttq`, `ple-table.bin`); conversión desde safetensors de Hugging Face mediante `stream_convert_qwen38.py` |
| Modelo base | Qwen/Qwen3.8-Flash-Next (commit `de4b8e4d43b917e7706784d8bb445c9af86a3540`) |
| Hardware objetivo | 4 chips Tenstorrent Blackhole QuietBox 2 (2× p300c), 480 núcleos Tensix, 32 GiB GDDR6/chip |
| Tamaño de pesos | 70,2 GiB (LM + MTP) + 26,8 GiB (tabla PLE) + 459 MiB (torre de visión) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con atención dispersa (QSA), capas GDN, una torre de visión ViT con merger espacial y cabezas de decodificación especulativa MTP (multi-token prediction). El paquete `regen` no entrena el modelo: parte de los pesos publicados por Qwen y los convierte directamente mediante cuantización RTN (round-to-nearest) mixta en formato de bloque BFP4/BFP8, sin dataset de calibración ni QAT. Los expertos enrutados se almacenan en BFP4 (4,5 bpw), mientras que las capas densas, los mecanismos de atención, las cabezas LM/MTP y las proyecciones de visión usan BFP8 (8,5 bpw). Router, embeddings y normas se mantienen en BF16/FP32.

La innovación principal reside en el motor `tt-lab`: firmware RISC-V BRISC/TRISC/ERISC1 embebido, kernels SFPU escritos a mano, prefill sistólico TP4 con tres TRISC, batching continuo (B=1..8), decodificación especulativa MTP-3/4 en dispositivo, caché de prefijos paginada copy-on-write en GDDR6, gramática FSM en dispositivo para JSON Schema y tool calling, y una torre de visión distribuida en 480 núcleos con PCC de 0,999843 frente a la referencia FP32 de Hugging Face. Todo el motor opera desde una única copia unificada de pesos en GDDR6, sin recompilación JIT ni toolchain SFPI en el host.

## Capacidades

- Generación de texto y razonamiento con contexto de hasta 262.144 tokens.
- Procesamiento multimodal image-text-to-text: entrada de imágenes vía `image_url` junto a texto, con torre de visión de 480 núcleos.
- Tool calling nativo con formato `qwen3_xml` y modo de razonamiento con etiquetas think (el autor reporta 45/45 de cumplimiento).
- Salida estructurada mediante JSON Schema Draft 2020-12 a través de `response_format`, con gramática FSM en dispositivo (`ShardedStripMask`).
- Decodificación especulativa MTP-3/MTP-4 para acelerar la generación.
- Batching continuo de hasta 8 usuarios concurrentes.
- Caché de prefijos paginada copy-on-write para reutilización de contexto en conversaciones multi-turno.
- Servidor compatible con la API de OpenAI (HTTP/1.1 + SSE) en el puerto 20000.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: con 256K tokens de ventana y caché de prefijos de hasta ~850K tokens, el modelo puede mantener conversaciones multi-turno con documentos extensos sin recargar el contexto, con TTFT en caliente de 160–181 ms.
- Análisis de documentos e imágenes combinados: el pipeline image-text-to-text permite extraer información de capturas, gráficos o formularios junto a texto de referencia, usando la torre de visión con PCC 0,999843.
- Generación de código con salida estructurada: la gramática FSM garantiza JSON válido y tool calling conforme a esquema, lo que permite integrar el modelo en pipelines que consumen respuestas parseables sin post-procesado.
- Agentes multi-paso: el soporte de tool calling nativo y el razonamiento con etiquetas think habilitan bucles de planificación y ejecución de herramientas sobre la API compatible con OpenAI.
- Servicio de inferencia de alta concurrencia: el perfil B=8 con 36.864 tokens de contexto y 745K de caché de prefijos ofrece 359,1 tok/s agregados E2E (439,0 en régimen estable), adecuado para backends con varios usuarios simultáneos.
- Recuperación aumentada (RAG) sobre corpus grandes: la ventana de 256K y la caché de prefijos con speedup de 72,2× en TTFT a 128K permiten inyectar grandes bloques de contexto recuperado de forma económica.
- Evaluación de hardware Tenstorrent en laboratorio: el bundle incluye código fuente C++20 y firmware inspeccionable, útil para investigadores que quieran estudiar o modificar el motor de inferencia.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Métrica | Valor |
|---|---|
| Prefill (3-TRISC sistólico TP4) | 10,3K–15,0K tok/s |
| TTFT en frío a 8K | 0,78 s |
| TTFT en frío a 32K | 2,93 s |
| TTFT en frío a 128K | 13,0 s |
| TTFT en frío a 256K | 27,6 s |
| Decodificación single-user | 270–360 tok/s |
| Agregado E2E SPEED-Bench 8K B=8 (frío) | 359,1 tok/s (439,0 en régimen estable) |
| Agregado E2E con caché de prefijos en caliente | 531,4 tok/s (562,2 en tramo de decodificación) |
| TTFT en caliente con caché de prefijos | ~160–181 ms (8K a 128K) |
| Speedup TTFT a 128K | 72,2× |
| Speedup TTFT a 32K B=8 | 54,6× |
| PCC torre de visión vs. HF FP32 | 0,999843 |
| Cumplimiento tool calling | 45/45 (100%) |
| Sobrecarga de decodificación por gramática FSM | +0,08% a +2,10% |
| Recall needle a 256K (perfil single-user) | 5/5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole QuietBox 2 con 4 chips (2× p300c), 480 núcleos Tensix y 32 GiB GDDR6 por chip; uso máximo reportado de 30,81 GiB/chip.
- KMD (kernel mode driver) de Tenstorrent versión ≥ 2.11.0.
- Almacenamiento: ~97,5 GiB para los pesos pre-cuantizados más ~16 MB del bundle v6.
- Host: binario Linux x86_64 precompilado con firmware embebido y loader `glibc`/`libstdc++` incluido; no requiere Python, PyTorch, TT-Metal, Docker ni toolchain SFPI.
- No cabe en GPU consumer (NVIDIA/AMD); el despliegue está atado a aceleradores Tenstorrent.
- Despliegue mediante `tt-model-manager` v6: `tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`.
- Perfiles de servicio: 256K/B=4 por defecto; B=8 con 36.864 tokens de contexto; single-user 256K con MTP-4; B=1 sin decodificación especulativa.
- Latencia y throughput: ver tabla de benchmarks (TTFT 0,78–27,6 s en frío según contexto; 270–360 tok/s de decodificación single-user).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next QB2 `regen` (este paquete) | no disponible (MoE, pesos 70,2 GiB LM + 26,8 GiB PLE) | 262.144 | Apache 2.0 | Tenstorrent Blackhole QuietBox 2 (4 chips) | Hugging Face, bundle TTQ |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | GPU convencional | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole QuietBox 2; no es ejecutable en GPU convencional ni CPU.
- El paquete no incluye los pesos en el repositorio principal (0,0 GB); hay que descargarlos del repositorio separado `apbernalTT/Qwen3.8-Flash-Next-QB2-ttq` (~97,5 GiB).
- La cuantización BFP4 en expertos enrutados puede degradar la calidad frente al modelo base en FP32/BF16; no se aportan métricas de calidad (MMLU, HumanEval, GSM8G) que lo cuantifiquen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad.
- El servidor escucha por defecto en `127.0.0.1`; exponerlo en LAN requiere `-- --host 0.0.0.0`, con los riesgos de seguridad asociados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la estabilidad del firmware bare-metal.
- Los perfiles de servicio tienen límites de concurrencia y contexto acoplados (p. ej., B=8 reduce el contexto a 36.864 tokens), por lo que no se puede maximizar simultáneamente contexto y concurrencia.

## Enlaces

- Repositorio del paquete: https://huggingface.co/apbernalTT/qwen3.8-flash-next-qb2-regen
- Repositorio de pesos cuantizados: https://huggingface.co/apbernalTT/Qwen3.8-Flash-Next-QB2-ttq
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager

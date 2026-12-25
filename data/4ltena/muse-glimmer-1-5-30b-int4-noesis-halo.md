# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo

## Resumen
Muse-Glimmer-1.5-30B-INT4-noesis-halo es un paquete derivado del modelo multimodal base meta-models/Muse-Glimmer-1.5-30B-INT4, publicado por el usuario 4ltena (Altena Works). Mantiene intactos, bit a bit, todos los pesos INT4 del backbone original (tres shards safetensors verificados por SHA-256) y les superpone la arquitectura de memoria jerárquica Noesis-Halo (perfil O1-Std / TBCR_Base), que fija el coste de atención en O(1) y mantiene constante el consumo de memoria durante contextos muy largos.

El backbone es un transformer causal denso de aproximadamente 29,6B de parámetros en precisión nativa Fractional INT4 (group size 256), con 52 capas, de las cuales 39 usan slot-wise attention local SWA-2048 y 13 usan atención global NoPE; la dimensión oculta es 6656 y la atención es GQA con 32 cabezas de consulta y 2 de valor. El pipeline declarado es image-text-to-text, por lo que el paquete incluye capacidades de percepción visual.

El interés práctico de esta variante reside en que reduce el KV cache global de 13,0 GiB en BF16 a 101,2 MiB fijos (una compresión de 132x) sin crecimiento entre 4K y 1M+ tokens, lo que permite ejecutar un modelo de 30B en una GPU de consumo de 16 GB (verificado en RTX 5070 Ti con 12,55 GiB de VRAM híbrida máxima). La licencia del bundle deriva de MITNC-1.0, mientras que los pesos ascendentes siguen bajo Apache-2.0 y una política de uso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con ViT-G/14 perception encoder; 52 capas (39 SWA-2048 locales + 13 Global NoPE en las capas 3, 7, ..., 51); retrofit de memoria jerarquica Noesis-Halo |
| Parametros totales | ~29,6B (backbone) + 2.146.305 parametros en el adaptador gist auxiliar |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no se indica limite nominal; el autor verifica funcionamiento sin crecimiento de memoria entre 4K y 1M+ tokens |
| Tipos de cuantizacion | INT4 nativo con Fractional Q4 (group_size 256, escalas y ceros en FP16); GGUF Q4_1 lossless via QAT en el repositorio hermano |
| Idiomas soportados | en, ja, multilingual |
| Licencia | other / mitnc-1.0 (LicenseRef-MITNC-1.0) para el bundle y las adiciones Noesis-Halo; Apache-2.0 y USAGE_POLICY.md para los pesos ascendentes |
| Formato de pesos | safetensors (3 shards de backbone + noesis_halo.safetensors de 8,21 MiB); GGUF disponible en repo separado |

## Arquitectura y entrenamiento
El backbone es un transformer causal denso de ~29,6B parametros con d_model = 6656 y atencion GQA de 32 cabezas Q / 2 cabezas KV (d_h = 128). La capa intercala dos patrones: 39 capas con sliding-window attention de 2048 tokens y 13 capas globales sin positional encoding (NoPE), situadas en indices 3, 7, ..., 51. Los pesos estan cuantizados nativamente en INT4 fraccional con group_size 256 y escalas/ceros en FP16, producidos mediante quantization-aware training. El modelo base integra tambien un perception encoder ViT-G/14 para la tarea image-text-to-text.

Sobre ese backbone congelado se aplica el retrofit Noesis-Halo: un working desk GPU fijo de 101,2 MiB (97,56 MiB de KV mas 3,63 MiB de mascara compartida) estructurado en Sink(4) | Recall(512) | RecentRing(1024), y una piramide en host RAM de 300,4-312,9 MiB con N_tot = 2.048 bloques (Tier-R/M/L/D), un diccionario de 16.384 claves y 256 episodios. Las correcciones de masa de multiplicidad (+log(m_r)) se inyectan mediante una mascara de atencion compartida aplicada tras el softcapping final (20,0) y antes del softmax, lo que permite el retrofit sin editar pesos ni atencion. El paquete incluye un adaptador gist auxiliar de 8,21 MiB con d_gist = 256.

## Capacidades
- Generacion de texto conversacional multi-turno con contexto largo, con memoria fija O(1) independiente de la longitud.
- Comprension de imagen junto con texto (pipeline image-text-to-text; perception encoder ViT-G/14).
- Razonamiento multi-paso y seguimiento de hilos largos mediante la piramide de memoria por episodios.
- Multilingue, con soporte destacado de ingles y japones.
- Compatibilidad con endpoints de inferencia de Hugging Face (tag endpoints_compatible).
- Empaquetado con transformers y, mediante el repo hermano, con llama.cpp-noesis (C++17 / CUDA / GGUF).

No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, generacion de codigo, matematicas, modo thinking, audio ni etiquetas think.

## Casos de uso
- Asistente documental de largo alcance: con memoria constante entre 4K y 1M+ tokens y sin derrame a disco, el modelo puede mantener el hilo de un corpus extenso en una sola GPU de consumo, evitando el colapso de VRAM tipico de KV caches lineales.
- Atencion al cliente multi-turno: combina contexto largo estable con memoria de episodios (256 episodios en RAM) para recordar interacciones previas, en ingles o japones, sin reentrenamiento.
- Analisis de imagenes con texto largo asociado (informes, fichas, capturas): el pipeline image-text-to-text con perception encoder permite razonar sobre la imagen y sostener contexto amplio en la misma llamada.
- Despliegue en estaciones de trabajo modestas: un modelo de 30B INT4 ejecutable en 16 GB de VRAM (RTX 5070 Ti, 12,55 GiB pico hibrido con 34/52 capas en GPU, o 4,31 GiB en modo OOC capa a capa) habilita experimentacion local sin servidores.
- Investigacion en memorias jerarquicas de atencion: sirve como implementacion de referencia O1-Std para comparar estrategias de compresion de KV frente a full-KV O(T).
- Inferencia en produccion con presupuesto de VRAM acotado: el desk fijo de 101,2 MiB y la piramide de 300,4-312,9 MiB permiten planificar capacidad sin escalado por longitud de prompt.
- Evaluacion de cuantizacion INT4 con QAT: el repo GGUF Q4_1 lossless y la verificacion SHA-256 de los shards facilitan estudios de fidelidad numerica respecto al modelo base.

## Benchmarks y rendimiento
La model card no reporta metricas de calidad tipo MMLU, HumanEval o GSM8K; los datos publicados son invariantes de ingenieria medidos en una RTX 5070 Ti (16 GB).

| Invariante | Resultado | Medicion |
|---|---|---|
| Integridad de pesos del backbone | PASS | Diferencia de 0 bits en los 3 shards, SHA-256 verificado |
| Identidad en contexto corto (T = 1024) | PASS | diff_bits = 0, max_abs = 0.0 |
| Causalidad sin lookahead | PASS | diff_bits = 0, max_abs = 0.0 (delta futuro 18.594) |
| Crecimiento GPU / host / disco (4K a 64K) | PASS | 0 B en las tres |
| Revocacion de memoria sin fuga | PASS | revocada con cero fuga y abstencion ante senuelo |

Datos de memoria comparados: el KV global en BF16 a 1M asciende a 13,0 GiB, frente a 101,2 MiB fijos en el desk GPU de Noesis-Halo (132x de compresion). No se han publicado resultados de calidad en benchmark en la informacion disponible mas alla de esta tabla.

## Requisitos de hardware
- VRAM para inferencia: el repo pesa 14,4 GB en safetensors INT4; ejecucion verificada en una unica GPU de 16 GB de VRAM (RTX 5070 Ti) con 12,55 GiB de pico hibrido usando 34/52 capas en GPU, o 4,31 GiB en modo out-of-core capa a capa.
- Memoria host adicional: 300,4-312,9 MiB fijos para la piramide Tier-R/M/L/D, sin derrame a disco.
- GPUs recomendadas: RTX 5070 Ti (verificada por el autor) y, por vram, cualquier GPU de 16 GB o superior; GPUs de datacenter (A100, H100) no se mencionan en la documentacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas cuando se usa el track hibrido/OOC documentado.
- Opciones de despliegue: transformers; llama.cpp-noesis con GGUF Q4_1 (repo 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF); runtime oficial Noesis-Halo en C++17/CUDA; endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-noesis-halo | ~29,6B + 2,1M gist | hasta 1M+ documentado | 101,2 MiB fijos en GPU | MITNC-1.0 (bundle) / Apache-2.0 (base) | Hugging Face, runtime y GGUF en repos de Altena Works |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (base) | ~29,6B | no disponible | 13,0 GiB BF16 a 1M (O(T)) | Apache-2.0 + USAGE_POLICY | Hugging Face |
| Alternativas de 30B denso INT4 de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparados modelo base y variante retrofit, el backbone es identico bit a bit, de modo que la diferencia de calidad no procede de pesos sino de la gestion de memoria; no hay modelos comparables de terceros con datos en la informacion disponible.

## Limitaciones y advertencias
- Dataset de entrenamiento y composicion no disponibles; no se puede auditar la procedencia de los datos del backbone.
- Riesgo de alucinacion no cuantificado; no hay benchmark de calidad que lo caracterice en esta variante.
- El limite nominal de contexto no se declara; aunque el funcionamiento se verifica hasta 1M+ tokens con memoria constante, la degradacion de calidad a longitudes extremas no esta reportada.
- Idiomas cubiertos oficialmente: en, ja y multilingue generico; el rendimiento en castellano no esta documentado.
- Licencia dual y matizada: el bundle usa MITNC-1.0 (LicenseRef-MITNC-1.0) y los pesos ascendentes Apache-2.0 con una USAGE_POLICY.md adjunta; es imprescindible revisar ambos textos antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha: la adopcion y el mantenimiento comunitario son incipientes.
- Los benchmarks disponibles solo cubren invariantes tecnicos (fidelidad numerica, causalidad, memoria), no calidad de respuestas.
- Las capacidades de tool calling, agentes y modo thinking no estan documentadas y no deben asumirse.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Implementacion y runtime Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Informe tecnico: https://github.com/Altena-Works/Noesis-Halo/blob/main/docs/technical_report.md
- GGUF Q4_1 (llama.cpp-noesis ready): https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF
- Motor de inferencia llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- Verificacion de shards: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/noesis_halo_verification.json
- Licencia MITNC-1.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/LICENSE
- Licencia Apache-2.0 heredada: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/LICENSE-APACHE-2.0
- Politica de uso: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo/blob/main/USAGE_POLICY.md

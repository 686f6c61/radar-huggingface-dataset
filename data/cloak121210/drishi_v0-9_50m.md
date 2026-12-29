# Cloak121210/Drishi_v0.9_50M

## Resumen

Drishi v0.9 50M (también conocido como Cutie-50M) es un modelo de chat de lenguaje de la familia Drishi v0.9, basada en la arquitectura experimental GCLM-Compass, publicado por el usuario de Hugging Face Cloak121210 bajo licencia Apache 2.0. Está diseñado explícitamente para inferencia en dispositivos edge, en particular CPU ARM64 de smartphones sin GPU ni NPU.

El modelo emplea una arquitectura dispersa (sparse) de microbloques con 55,52 millones de parámetros totales, de los cuales solo 2,57 millones (un 4,63%) permanecen activos por token, lo que permite empaquetarlo en un binario personalizado de 32,15 MB (formato propietario DRSH v6) y alcanzar velocidades de entre 629 y 701 tokens por segundo en CPU ARM64 mediante un runtime en C++20 con NEON.

Pasó por dos fases de entrenamiento: 750 millones de tokens de preentrenamiento general y 199,21 millones de tokens de SFT curado orientado a conversación, código y matemáticas. Su relevancia reside en demostrar que un modelo conversacional funcional puede ejecutarse en un teléfono con un runtime sin dependencias, una línea poco cubierta por los modelos de pesos abiertos habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GCLM-Compass Cutie-Only (sparse de microbloques; hidden dim 256, L=12, B=5 bancos × K_max=8 × m=32 = 3.072 microbloques; MQA en capas [1,3,5,7,9,11] con n_q=4, n_kv=1, d_h=64) |
| Parametros totales | 55.523.840 (55,52M) |
| Parametros activos | 2.570.752 no-embedding por token (2,57M, 4,63%) |
| Longitud de contexto | No disponible de forma explícita; el SFT se entrenó con secuencias de hasta 1.024 tokens |
| Tipos de cuantizacion | INT8 por fila en el prefijo de embedding (FLAG_EMB_INT8) y RHT-INT4 para el binario legacy |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario DRSH v6 (no safetensors/GGUF); tokenizer JSON separado (tokenizer_v08.json, V=16.384) |

## Arquitectura y entrenamiento

Drishi v0.9 50M implementa una arquitectura sparse de microbloques organizada en 5 bancos de 32 bloques, con hasta 8 bloques activos por banco y tamaño de bloque m=32, sumando 3.072 microbloques con una dimensión oculta de 256 y 12 capas. La capa de atención es multi-query (4 cabezas de consulta, 1 clave/valor, d_h=64) y solo aparece en las capas pares de índice impar [1, 3, 5, 7, 9, 11]. El enrutamiento inicial usa SimHash en la capa 0, y la cabeza de salida emplea un diseño Matryoshka con c_cutie=64 y M_cutie=512, además de una cabeza exacta soportada por el runtime. Una innovación destacada es FLAG_EMB_INT8: promover solo el prefijo de embedding de 64 dimensiones de RHT-INT4 a INT8 por fila (+0,55 MB) reduce las inversiones de enrutamiento de la capa 0 en 7 veces (14,7% a 2,1%) y recupera aproximadamente un 40% de la pérdida de BPB por cuantización.

El entrenamiento se realizó en dos fases sobre Kaggle (2× T4). La fase 1 de preentrenamiento cubrió 750M tokens en 22.888 pasos (410,92 minutos) con 0 skips y 0 microbloques muertos; el BPB medio en 5 dominios fue 1,2500 con una tasa de aprendizaje final de 6,71e-4, sin anillar (5,6× mayor que la de las líneas base). Los dominios fueron FineWeb, Cosmopedia, Code, Math y Wiki. La fase 2 de SFT consumió 199,21M tokens curados en 6.079 pasos (102,55 minutos, 33.934 tok/s pico, VRAM 10,06 GB), con una mezcla de ultrachat_200k, smol_magpie_ultra, openhermes_100k, tulu3_sft, smol_skills, code_instruct, metamathqa_50k y python_alpaca_18k, pérdida solo en el turno del asistente y máscara de atención de hasta 1.024 tokens. La pérdida de entrenamiento descendió de 2,9215 a 2,2052 y el mejor val_sft BPB fue 0,7932 en el paso 6.000; la proporción de inversiones de enrutamiento bajó de un 46,6% a un 16,26% tras congelar mu/tau.

## Capacidades

- Generación de texto conversacional en inglés con modo chat interactivo.
- Razonamiento y respuesta a instrucciones gracias al fine-tuning SFT supervisado.
- Generación y asistencia de código (entrenamiento específico en code_instruct y python_alpaca_18k).
- Matemáticas básicas (ejemplos de metamathqa en el SFT).
- Ejecución en dispositivo (on-device) mediante runtime C++20 sin dependencias con kernels NEON para ARM64.
- Dos cabezas de salida conmutables en tiempo de ejecución (exact y matryoshka).
- Dos modos de KV cache conmutables (dense y rht2) y dos kernels conmutables (hybrid).
- Parámetros de muestreo ajustables en caliente (temperatura, top_k, top_p, penalización por repetición).
- Soporte de tool calling, agentes, multimodalandad y visión: no disponible según la información del autor.

## Casos de uso

- Asistente conversacional en smartphone offline: el binario de 32,15 MB cabe sin problemas en el almacenamiento de cualquier móvil y corre a 629-701 tok/s sobre CPU ARM64 sin GPU, lo que permite un asistente de chat local sin conexión a internet ni consumo de batería por GPU.
- Integración en aplicaciones Android o Termux mediante el runtime C++20 sin dependencias: el código se compila con clang++ o g++, sin paquetes de Python externos, lo que facilita incrustar el modelo en una app nativa.
- Prototipado de interfaces de chat educativas en entornos con hardware limitado: al soportar conmutación en vivo de temperatura, penalización por repetición y modo de cabeza, permite experimentar con decodificación en aulas o hackatones sin infraestructura GPU.
- Autocompletado y ayuda de escritura en inglés en dispositivos de bajo consumo: la arquitectura sparse activa solo 2,57M parámetros no-embedding por token, lo que reduce el trabajo computacional por predicción en dispositivos embebidos.
- Evaluación de investigación sobre arquitecturas sparse y enrutamiento SimHash: el modelo publica métricas detalladas de inversiones de enrutamiento (flip%), entropía de bloques y auditorías de cabeza, útiles para estudiar modelos MoE-like de tamaño reducido.
- Referencia de despliegue edge-first para pipelines de CI: el script build_and_run.sh con compilación y verificación de paridad numérica DPR6 permite validar regresiones en integración continua sin depender de GPUs.
- Asistente de programación básica en inglés para entornos sin acceso a la nube: el SFT incluye code_instruct y python_alpaca_18k, lo que da cobertura mínima para generar fragmentos de código en contextos aislados.

## Benchmarks y rendimiento

Los resultados publicados por el autor se refieren mayoritariamente a BPB de preentrenamiento y SFT, no a benchmarks estándar tipo MMLU o HumanEval.

| Modelo | Params activos no-emb | LR final | BPB medio 5 dominios |
|---|---:|---:|---:|
| Dense-25M | 16,33M | 1,2e-4 | 1,0813 |
| Drishi v0.9 A1 (310,37M) | 4,45M | 1,2e-4 | 1,1471 |
| Drishi v0.8 Cutie (207M) | ~6,0M cargados | 1,2e-4 | 1,2071 |
| Dense-6M | 2,17M | 1,2e-4 | 1,2352 |
| Drishi v0.9 50M (Pass 1) | 2,57M | 6,71e-4 (sin anillar) | 1,2500 |

BPB Stage-1 por dominio en el paso 22.888: FineWeb 1,4035; Cosmopedia 0,9981; Code 1,2000; Math 1,4212; Wiki 1,4623. Mejor val_sft BPB: 0,7932 (paso 6.000, con fallback de 4,0 B/tok). Auditoría de cabeza HeadAudit(c=64, M=512): tgt_rec = 96,39%. Ratios de inversión de enrutamiento tras congelar mu/tau: 16,26% (desde 46,6%). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: no aplica para el binario principal; se ejecuta en CPU ARM64. El entrenamiento usó 2× T4 con 8,08 GB (Stage 1) y 10,06 GB (Stage 2) de VRAM.
- GPU recomendadas: no requiere GPU; el runtime se orienta a CPU ARM64 con NEON y dotprod. Para entrenamiento se usaron NVIDIA T4.
- Cabe en consumer GPU: no está pensado para GPU, pero el binario de 32,15 MB de tamaño permitiría ejecución en cualquier dispositivo ARM64 con soporte NEON, incluidos Raspberry Pi o Apple Silicon con dotprod.
- Opciones de despliegue: runtime propio drishi_v09 (C++20, sin dependencias); chat_v09.py para chat interactivo; launch_cutie50m_tab.sh para Termux; no hay soporte reportado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 629,2 tok/s (cabeza exact, T=2, binario i8e de 32,15 MB); 631,5 tok/s (matryoshka, T=2); 700,9 tok/s con el binario legacy RHT-INT4 de 31,60 MB.

## Comparativa con modelos similares

| Modelo | Params totales | Activos no-emb | Contexto | BPB 5 dominios | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Drishi v0.9 50M | 55,52M | 2,57M | no disponible | 1,2500 | Apache 2.0 | Hugging Face (este repo) |
| Dense-25M (línea base del autor) | ~25M | 16,33M | no disponible | 1,0813 | no disponible | línea base interna |
| Dense-6M (línea base del autor) | ~6M | 2,17M | no disponible | 1,2352 | no disponible | línea base interna |
| Drishi v0.9 A1 (310,37M) | 310,37M | 4,45M | no disponible | 1,1471 | Apache 2.0 | Hugging Face (Cloak121210/Drishi_v0.9_checkpoint) |

La comparación con modelos de terceros de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El contexto efectivo del SFT es de hasta 1.024 tokens; no se especifica una ventana máxima declarada, y el rendimiento a contextos largos no está validado.
- Riesgo de alucinación inherente a un modelo de 55M con 2,57M de parámetros activos, agravado por el tamaño reducido y por el SFT de un solo epoch.
- El BPB de preentrenamiento (1,2500) es peor que el de líneas base densas más pequeñas como Dense-25M (1,0813), porque la fase 1 no se anilló (LR final 6,71e-4).
- Formato de pesos propietario DRSH v6: no es compatible con llama.cpp, vLLM, Ollama ni safetensors estándar; requiere el runtime propio del autor.
- La cuantización RHT-INT4 legacy provoca un 14,7% de inversiones de enrutamiento en la capa 0, mitigado solo parcialmente con FLAG_EMB_INT8 (2,1%).
- No hay datos de sesgos, evaluaciones de seguridad ni benchmarks estándar publicados; el uso en producción es en gran medida experimental.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay revisión independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el runtime y el formato propietario pueden limitar la portabilidad a otros ecosistemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cloak121210/Drishi_v0.9_50M
- Modelo base Stage-1 (310,37M): https://huggingface.co/Cloak121210/Drishi_v0.9_checkpoint

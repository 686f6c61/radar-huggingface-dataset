# FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-GGUF

## Resumen

Qwen3.8-Flash-Next-ZH-Writing-RP-GGUF es una colección de cuantizaciones GGUF derivadas del modelo Qwen3.8-Flash-Next mediante una técnica de poda de expertos sin reentrenamiento (expert pruning, variante REAP). El autor, FangZhangTNS, parte del modelo base de Qwen y de la versión abliterated de huihui-ai, aplica un parche de 96 tensores no-expertos y reduce los expertos enrutados de 512 a 192 o 128 (manteniendo top-10), obteniendo un modelo especializado en escritura literaria en chino y roleplay de taberna (SillyTavern).

El objetivo es permitir la inferencia local offline de un modelo MoE de gran tamaño en máquinas domésticas con 24-32 GB de RAM y 8-16 GB de VRAM, manteniendo una ventana de contexto de 262K tokens y cuantizaciones de 3 y 4 bits. El precio de esta reducción es una degradación severa de las capacidades fuera del dominio: el propio autor documenta Pass@1 de código del 0,0 % y resultados muy bajos en conocimiento enciclopédico chino.

El modelo tiene 86.299.747.200 parámetros totales y está disponible exclusivamente en chino (zh), con licencia qwen-community-1.0. Se distribuye en cuatro variantes GGUF (K192-IQ4_XS, K192-IQ3_S, K128-IQ4_XS, K128-IQ3_S) más un proyector visual multimodal en BF16, con un tamaño de repositorio de 204,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda de expertos (REAP), formato GGUF `qwen4_exp` |
| Parametros totales | 86.299.747.200 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | IQ4_XS (gate/up) + IQ4_NL (down/PLE); IQ3_S (gate/up) + IQ4_NL (down/PLE); proyector visual BF16 |
| Idiomas soportados | chino (zh) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en la model card) |
| Formato de pesos | GGUF (llama.cpp / Strata) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) derivado de Qwen3.8-Flash-Next. La intervención principal es una poda de expertos enrutados sin entrenamiento: se reducen de 512 a 192 o 128 expertos según la variante, manteniendo el enrutamiento top-10. Sobre el modelo base se aplica además un parche de 96 tensores no-expertos procedente de la versión abliterated de huihui-ai, que elimina los mecanismos de rechazo del modelo original. El resultado se cuantiza con una matriz de importancia (imatrix) nativa calibrada tras la poda (`v3_k128_native_imx.gguf` para las variantes K128).

La cuantización IQ4_XS emplea IQ4_XS en las proyecciones gate/up e IQ4_NL en down y en el segmento PLE (26,84 GiB en todas las variantes), y activa un kernel CUDA de prefill fusionado de 512 ranuras en Strata 0.1.63 que, según el autor, es 8 veces más rápido que la combinación Q4_K + IQ4_NL. El modelo conserva el segmento PLE (per-layer embeddings) de gran tamaño, que puede residir en NVMe mediante `--ple-io direct` para no consumir RAM. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni fases de RLHF/DPO, ya que la poda no implica reentrenamiento.

## Capacidades

- Generación de texto creativo en chino, con especialización en escritura literaria y narrativa larga.
- Roleplay conversacional multi-turno orientado a SillyTavern (酒馆 RP).
- Contexto largo de 262.144 tokens para mantener coherencia en textos extensos.
- Capacidad multimodal mediante el proyector visual `mmproj-Qwen3.8-Flash-Next-BF16.gguf` (etiqueta `multimodal` en el repo).
- Modo "uncensored" / abliterated: sin mecanismos de rechazo heredados del modelo base.
- Inferencia local offline en hardware de consumo mediante llama.cpp, ik_llama.cpp, koboldcpp, LM Studio o Strata.
- Decodificación especulativa MTP opcional (512 expertos) en Strata.
- No soporta de forma fiable generación de código, conocimiento enciclopédico ni tareas en inglés (ver limitaciones).

## Casos de uso

- Escritura literaria en chino: el modelo está calibrado al 86,6 % en cadenas de pensamiento de literatura/RP china, por lo que se usa para redactar novelas, relatos y ficción larga manteniendo coherencia gracias a los 262K tokens de contexto.
- Roleplay de personajes en SillyTavern: la variante abliterated y el ajuste al dominio RP permiten conversaciones multi-turno sin rechazos, con perfiles de personaje persistentes en contexto largo.
- Generación de ficción por capítulos: la ventana de 262K permite mantener arcos narrativos completos y continuidad de personajes en una sola sesión.
- Asistente de escritura creativa local y privado: al ejecutarse offline en una máquina doméstica, es adecuado para autores que no quieren enviar manuscritos a servicios en la nube.
- Prototipado de experiencias conversacionales en chino: útil para probar interfaces de chat con contexto muy largo en hardware de gama media (24-32 GB RAM, 8-16 GB VRAM).
- Investigación sobre poda de expertos MoE: las cuatro variantes (K192/K128, IQ4_XS/IQ3_S) y el perfil de expertos adjunto (`expert-profile-v3`) sirven para estudiar el impacto de la poda en calidad y velocidad.
- Despliegue con entrada visual: el proyector BF16 permite experimentar con descripción de imágenes en chino dentro de flujos narrativos.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento de inferencia (no benchmarks de calidad estándar) medidas en Windows 11 con Strata 0.1.63, RTX 5070 Ti 16 GB y 47 GB de RAM, contexto 262K, KV k8v4, MTP de 512 expertos y prompt de 4.053 tokens.

| Variante | Expertos | Tamano total | Prefill 4K (t/s) | Generacion T=0.7 (t/s) | Generacion T=0.0 (t/s) | VRAM hit |
|---|---:|---:|---:|---:|---:|---:|
| K192-IQ4_XS | 192 | 52,55 GiB | 2.455,5 | 74,4 | 86,6 | 93,0 % |
| K192-IQ3_S | 192 | 49,31 GiB | 2.502,2 | 83,5 | 86,9 | 94,0 % |
| K128-IQ4_XS | 128 | 44,90 GiB | 2.679,7 | 76,3 | 94,3 | 96,6 % |
| K128-IQ3_S | 128 | 42,61 GiB | 2.690,4 | 87,4 | 99,9 | 97,4 % |

Datos de calidad declarados por el autor (sin detallar el conjunto de evaluación): Pass@1 en código = 0,0 %; conocimiento enciclopédico chino = 11,7 %–23,3 %; LogiQA2 = 52,4 %–66,7 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el segmento PLE ocupa 26,84 GiB en todas las variantes; el segmento de expertos varía entre 13,33 GiB (K128-IQ3_S) y 22,85 GiB (K192-IQ4_XS).
- Configuración objetivo: 24-32 GB de RAM + 8-16 GB de VRAM para las variantes K128; 32 GB + 16 GB para K192-IQ4_XS.
- GPU probada: RTX 5070 Ti 16 GB (datos reales del autor).
- Cabe en GPU de consumo: sí, con descarga parcial a RAM/NVMe; las simulaciones de 8 GB y 12 GB de VRAM se validaron solo como límite de residencia (0 lecturas de disco), no como velocidad real en esas tarjetas.
- Despliegue: Strata 0.1.63 (recomendado para 24-32 GB de RAM, con `--ple-io direct`), llama.cpp, ik_llama.cpp, koboldcpp, LM Studio (64 GB+ de RAM o Mac con memoria unificada).
- Throughput medido: 34,4-99,9 t/s de generación y 1.037-2.690 t/s de prefill según variante y límite de memoria.
- Nota: en tarjetas de 8 GB, ajustar `--vram-reserve-mib` a 1800-2200 por la memoria compartida de Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ZH-Writing-RP (este) | 86,3 B (MoE podado) | 262K | qwen-community-1.0 | GGUF en HF | Especializado en chino literario/RP, sin censura |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | qwen-community-1.0 | HF | Modelo original sin podar, capacidades generales |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2 | no disponible | no disponible | no disponible | GGUF en HF | Base abliterated sin poda de expertos |
| V2-ZH / V2-EN del mismo autor | no disponible | no disponible | qwen-community-1.0 | GGUF en HF | Versiones equilibradas con capas densas protegidas y Super Experts |

## Limitaciones y advertencias

- Degradación severa fuera del dominio: Pass@1 de código = 0,0 %, conocimiento enciclopédico chino del 11,7 %-23,3 % y LogiQA2 del 52,4 %-66,7 %. No usar para programación, ciencia ni tareas generales.
- Solo chino: el inglés presenta errores ortográficos según el autor; el modelo no está pensado para otros idiomas.
- Riesgo de alucinación elevado en tareas factuales por la poda agresiva (62,5 %-75 % de expertos eliminados).
- Modelo abliterated: elimina los rechazos del modelo base, lo que implica riesgo de generar contenido inapropiado sin filtros.
- Licencia qwen-community-1.0: revisar las condiciones de uso comercial antes de desplegar en producción.
- El rendimiento real en GPU de 8-12 GB depende de la memoria DDR4/DDR5, PCIe y NVMe; las cifras simuladas no representan la velocidad en hardware antiguo.
- Requiere plantilla de chat específica (`templates/chat_template.jinja`) en algunos motores para evitar errores con `{%- generation %}`.
- El repositorio ocupa 204,2 GB; la descarga y el almacenamiento son considerables.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-GGUF
- V2-ZH: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF
- V2-EN: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF
- Colección completa: https://huggingface.co/collections/FangZhangTNS/qwen38-flash-next-reap-pruned-writing-and-rp-6b10982e97635bffcb628d09
- GitHub del proyecto: https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP
- ModelScope: https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-ZH-Writing-RP-GGUF
- Strata (motor de inferencia): https://github.com/Niko1221/Strata
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF

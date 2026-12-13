# FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP-GGUF

## Resumen

Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP es un modelo derivado de Qwen4-35B-A3B, la arquitectura MoE de Qwen (40 capas híbridas GDN, 10 capas de atención completa QSA y tabla PLE). El autor, FangZhangTNS, parte de la variante abliterated de huihui-ai y aplica una poda de expertos enrutados del 37,5% (de 256 a 160 por capa), manteniendo el enrutamiento top-8 activo y protegiendo a alta precisión los componentes densos, de atención, router, shared experts y PLE. El resultado se distribuye en formato GGUF con cuantizaciones Q4_K_M y Q3_K_M.

El objetivo declarado es la escritura creativa en inglés y el roleplay multi-turno en entornos tipo SillyTavern, sobre equipos de consumo con 8 GB de VRAM y entre 16 y 32 GB de RAM. La poda elimina deliberadamente capacidad de código y de idiomas distintos del inglés, de modo que el modelo no es un generalista multilingüe sino una especialización de dominio. La licencia es Apache-2.0 sobre los pesos, aunque las herramientas internas de poda y los datasets de evaluación permanecen cerrados.

El modelo es relevante porque demuestra una estrategia de compresión MoE orientada a hardware de gama media: en lugar de reducir la cuantización global, se eliminan expertos y se deja que el resto mantenga precisión, con un diseño de shard PLE compartido que permite hacer streaming desde NVMe sin consumir RAM del sistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas GDN + 10 capas de atención completa QSA + tabla PLE |
| Parámetros totales | 35B (nominal, según nombre del modelo); no disponible el recuento exacto tras poda |
| Parámetros activos | no disponible (enrutamiento top-8 sobre 160 expertos enrutados por capa) |
| Longitud de contexto | Hasta 262K; hasta 512K con 32 GB de RAM + 8 GB VRAM (techo sin spill en 8 GB) |
| Tipos de cuantización | Q4_K_M (14,08 GiB core) y Q3_K_M (11,64 GiB core); shard PLE en IQ4_NL (10,73 GiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Strata) |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un MoE con 40 capas híbridas GDN (gated delta network) más 10 capas de atención completa QSA y una tabla PLE (probablemente parameter-level embedding o componente similar de gran tamaño). El modelo original tiene 256 expertos enrutados por capa con enrutamiento top-8; esta variante poda a 160 expertos por capa, es decir, un 37,5% menos, sin tocar el top-8. Los componentes densos, de atención, hyper-connection, router, shared experts y PLE se mantienen a alta precisión.

No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en esta variante. La poda se describe como "domain-pruned": se eliminan expertos asociados a código y a idiomas no ingleses. La variante abliterated de huihui-ai elimina la dirección de rechazo del modelo base. El shard 2 del PLE es byte-idéntico entre todas las cuantizaciones y tracks, y con el modo `--ple-io direct` de Strata las filas PLE se leen directamente desde SSD NVMe sin ocupar RAM del sistema. El despliegue recomendado usa decodificación especulativa DFlash2 (variante `selq4`, unos 449 MiB de VRAM, frente a los 923 MiB del MTP nativo).

## Capacidades

- Generación de texto en inglés orientada a escritura creativa y prosa literaria.
- Roleplay multi-turno con contexto largo (hasta 262K–512K tokens según configuración).
- Razonamiento lógico y conocimiento general del mundo, según el autor.
- Modo "uncensored" por la ablación de la dirección de rechazo.
- Decodificación especulativa DFlash2 para acelerar la generación.
- Streaming de expertos y PLE desde SSD con el runtime Strata.
- No soporta (por poda intencionada) generación de código ni idiomas distintos del inglés.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking.

## Casos de uso

- Roleplay con personajes en SillyTavern: el modelo está ajustado para conversaciones multi-turno con contexto largo, y su ventana de 262K permite mantener historiales extensos sin truncar la memoria del personaje.
- Escritura creativa y narrativa larga: la poda preserva los expertos de prosa en inglés, de modo que se puede generar ficción por capítulos manteniendo coherencia con un contexto de cientos de miles de tokens.
- Asistente de escritura en local para equipos con 16 GB de RAM y 8 GB de VRAM: con Q3_K_M y DFlash2 cabe sin spill a disco, con unos 103 tok/s de decodificación medidos en la configuración simulada.
- Generación de diálogos y guiones: útil para guionistas que necesitan iterar sobre escenas conversacionales en inglés con un modelo sin filtros de contenido.
- Prototipado de agentes conversacionales de dominio abierto: el contexto largo permite inyectar manuales de estilo o bases de conocimiento narrativo sin recurrir a RAG.
- Investigación sobre poda de MoE: sirve como caso de estudio reproducible de compresión de expertos con preservación de componentes críticos y despliegue en hardware de consumo.
- Despliegue en estaciones de trabajo con 32 GB de RAM y 8 GB de VRAM para contextos de 512K, útil en tareas de análisis de documentos narrativos extensos.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor con el runtime Strata (`q4_lite 0.1.77`) en Windows 11, concurrencia única, `--ple-io direct`, `--kv k8v4`, prompt de prefill de 4K y decodificación de 350 tokens.

| Tier | Cuantización | Contexto y KV | Drafter | Prefill 4K (tok/s) | Decode T=0.7 (tok/s) | Decode T=0.0 (tok/s) | VRAM neta / WS | Lecturas de expertos en disco |
|---|---|---|---|---|---|---|---|---|
| Sim 16G+8G (recomendado) | Q3_K_M | 262K + res20k | DFlash2 | 3.623,3 | 103,1 | 105,5 | 6,86 GiB / 9,37 GiB | 0 |
| Sim 16G+8G (mínima RAM) | Q3_K_M | 262K + res20k | Plain (`--spec 2`) | 3.720,3 | 102,4 | 105,9 | 6,93 GiB / 8,69 GiB | 0 |
| 16–32 GB RAM + 16 GB VRAM | Q4_K_M | 262K–512K | DFlash2 | no disponible | 121–132 | no disponible | 12,6–13,3 GiB | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son de rendimiento de inferencia, no de calidad.

## Requisitos de hardware

- VRAM estimada: unos 6,86–6,93 GiB netos con Q3_K_M y DFlash2 en el tier 16G+8G; 12,6–13,3 GiB netos con Q4_K_M en 16 GB de VRAM.
- RAM: 16 GB mínimo con Q3_K_M (working set de 8,69–9,37 GiB); 24 GB con Q4_K_M; 32 GB para contexto de 512K (pico de unos 16,6 GiB).
- GPU recomendadas: RTX 5070 Ti para las mediciones del autor; tarjetas de 8 GB como RTX 3060 Ti, 3070 o 4060 escalan a unos 35–65 tok/s en DDR4 según el autor.
- Cabe en GPU de consumo de 8 GB de VRAM con las cuantizaciones indicadas y sin spill de expertos a disco.
- Despliegue: llama.cpp y runtime Strata (`q4_lite`), con `--ple-io direct`, `--kv k8v4 --kv-resident 20480` y DFlash2 como drafter.
- Throughput medido: 103–106 tok/s de decodificación en el tier simulado 16G+8G; 121–132 tok/s con 16 GB de VRAM.
- Almacenamiento: SSD NVMe recomendado por el streaming de PLE y expertos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP | 35B nominales, 160 expertos/capa | 262K–512K | Apache-2.0 | GGUF | Poda de dominio para inglés y RP |
| Huihui-Qwen4-35B-A3B-abliterated (base) | 35B, 256 expertos/capa | no disponible | Apache-2.0 | safetensors/GGUF | Sin poda; core Q4_K_M de 22,0 GiB |
| Qwen3.8-Flash-Next REAP V2 EN Track (hermano del mismo autor) | no disponible | no disponible | no disponible | GGUF | Pensado para 32–64 GB de RAM |

No se dispone de datos de benchmarks comparativos de calidad entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La poda elimina capacidad de código y de idiomas no ingleses de forma intencionada; no debe usarse como modelo generalista ni multilingüe.
- El modelo es "abliterated" y "uncensored": puede generar contenido que los modelos alineados rechazarían, con el riesgo asociado en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks de calidad publicados.
- Las herramientas de poda y los datasets de evaluación son cerrados, lo que limita la reproducibilidad del proceso.
- Las mediciones de rendimiento son del autor en hardware concreto; en tarjetas de 8 GB más antiguas y DDR4 el rendimiento baja.
- El contexto de 1M no es viable en tarjetas de 8 GB según el propio autor.
- La licencia Apache-2.0 cubre los pesos, pero conviene verificar las obligaciones derivadas del modelo base y de la variante abliterated.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP-GGUF
- Repositorio GitHub: https://github.com/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP
- Track chino (ZH): https://github.com/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP
- Colección HF de la serie: https://huggingface.co/collections/FangZhangTNS/qwen4-35b-a3b-pruned-writing-and-rp-16g-24g-32g8g-6b1de9b398d9f84219c4c726
- Mirror en ModelScope: https://modelscope.cn/models/FangZhangTNS/Qwen4-35B-A3B-EN-Writing-RP-GGUF
- Mirror HF-Mirror: https://hf-mirror.com/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Hermano mayor (32–64 GB RAM): https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2

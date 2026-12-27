# CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX

## Resumen

Swift-Qwen4-35B-A3B-Unified-oMLX es un repositorio unificado de checkpoints cuantizados para Apple Silicon derivados de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, con capacidades de vision (pipeline `image-text-to-text`). Lo publica el usuario CreeJee y agrupa en un unico repositorio Xet 15 checkpoints: 3 variantes de ajuste (Multilingual-Fix, Heretic y Heretic-Cyber) por 5 niveles de cuantizacion `oQh v2 Trellis` (oQ2h, oQ2.5h, oQ3h, oQ4h y oQ6h), todos con decodificacion especulativa MTP y una tabla PLE de n-gramas en BF16 de 41,0 GB que se descarga a SSD.

El modelo resuelve la necesidad de ejecutar un MoE multimodal de 35B en Macs con memoria unificada limitada: los pesos residentes van de 14,6 GB (tier oQ2h) a 30,6 GB (tier oQ6h), lo que permite inferencia en equipos de 24 GB o mas. Es relevante porque combina correcciones especificas de la comunidad (langleak-fix, Multilingual-Fix con enfasis en coreano), variantes sin rechazos por cirugia de subespacios ortogonales y un tuning orientado a ciberseguridad defensiva y ofensiva autorizada, todo empaquetado para oMLX 0.8.9 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4 MoE, `qwen4_moe`) con vision; decodificacion especulativa MTP y tabla PLE de n-gramas |
| Parametros totales | 35.000 millones (denominacion del modelo: 35B) |
| Parametros activos | 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh v2 Trellis: oQ2h, oQ2.5h, oQ3h, oQ4h, oQ6h (pesos residentes de 14,6 GB a 30,6 GB); PLE N-gram en BF16 (41,0 GB) |
| Idiomas soportados | no disponibles en la ficha; la variante Multilingual-Fix incluye ajuste multilingue con enfasis en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors con cuantizacion oqh-trellis; no compatible con `mlx-lm` estandar ni Splash |
| Libreria | MLX (requiere oMLX v0.8.9+, minimo v0.8.6rc2+) |
| Tamano del repositorio | 290,6 GB (15 checkpoints con deduplicacion Xet) |
| Pipeline | image-text-to-text (vision + texto) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B de parametros totales y 3B activos por token, al que se le anaden varias innovaciones tecnicas. Por un lado, decodificacion especulativa mediante MTP (multi-token prediction) activable con `mtp_enabled: true`, y por otro una tabla PLE (probablemente positional/lexical embedding) de n-gramas en BF16 de 41,0 GB que se mantiene en SSD mediante `qwen4_ple_ssd_offload: true`, de modo que no consume RAM. Los kernels `oQh` incluyen MLP fusionado con rotacion y se ejecutan con prefijo en Neural Engine (`ANE Prefill`), y los checkpoints estan "horneados" a rango completo para evitar conflictos de adaptadores LoRA en tiempo de ejecucion.

El entrenamiento y los ajustes derivan de una cadena de modelos base de la comunidad: ukisai/Swift-Qwen4-35B-A3B como base, sobre el que se aplican Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA (correccion de fugas en generaciones largas), LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (correccion multilingue), rezraf/Qwen4-35B-A3B-Cyber (ciberseguridad) y cinco checkpoints cuantizados de Jundot con n-gram y MTP (oQ2h, oQ2.5h, oQ3h, oQ4h, oQ6h). La variante Heretic reduce los rechazos estandar mediante cirugia de subespacios ortogonales; Heretic-Cyber anade ademas un ajuste dual de ciberseguridad (Cyber-Frost y rezraf v3 ortogonalizados). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Razonamiento multi-paso y soporte para agentes con tool calling en entornos sandbox.
- Capacidades multilingues, reforzadas en la variante Multilingual-Fix (con enfasis en coreano).
- Decodificacion especulativa MTP para acelerar la generacion.
- Tres perfiles de comportamiento: Multilingual-Fix (seguridad original preservada), Heretic (reduccion de rechazos) y Heretic-Cyber (ciberseguridad defensiva y ofensiva autorizada, red-teaming).
- Ejecucion optimizada en Apple Silicon con prefijo en Neural Engine y offload de la tabla PLE a SSD.

## Casos de uso

- Asistente multimodal en local para Mac: analisis de imagenes y documentos con conversaciones de texto, aprovechando que los pesos residentes caben en 24 GB de memoria unificada en los tiers oQ2h y oQ2.5h.
- Desarrollo y depuracion de codigo en entornos Apple Silicon: el modelo activa solo 3B parametros por token, lo que reduce el coste por token frente a un denso de 35B y permite iteraciones rapidas con MTP.
- Red-teaming y evaluacion de seguridad en laboratorio: la variante Heretic-Cyber incorpora tuning de ciberseguridad y reduccion de rechazos para pruebas autorizadas, siempre en sandbox.
- Investigacion sobre alineacion y rechazos: la variante Heretic permite estudiar el efecto de la cirugia de subespacios ortogonales en la tasa de rechazos frente a la variante con seguridad original.
- Procesamiento multilingue con enfasis en coreano: la variante Multilingual-Fix corrige problemas de idioma del modelo base para tareas de traduccion y generacion en coreano.
- Despliegue en portatiles con memoria limitada: el offload de la tabla PLE de 41,0 GB a SSD permite cargar el modelo con solo 14,6-22,4 GB de RAM residente segun tier.
- Evaluacion de decodificacion especulativa: util para medir el impacto de MTP y del prefijo en Neural Engine en el throughput real de Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (MLX). Requiere oMLX v0.8.9+ (minimo v0.8.6rc2+) con motor MLX en proceso (`external_engine: None`).
- Memoria unificada recomendada por tier: oQ2h y oQ2.5h, 24 GB+; oQ3h, 32 GB+; oQ4h, 36 GB+; oQ6h, 48 GB+.
- Pesos residentes por tier: 14,6 GB (oQ2h), 15,1 GB (oQ2.5h), 18,2 GB (oQ3h), 22,4 GB (oQ4h) y 30,6 GB (oQ6h).
- Almacenamiento: 55,53 GB (oQ2h), 56,05 GB (oQ2.5h), 59,25 GB (oQ3h), 63,50 GB (oQ4h) y 71,59 GB (oQ6h) por checkpoint, de los cuales 41,0 GB corresponden a la tabla PLE en BF16 que se descarga a SSD sin ocupar RAM.
- Configuracion recomendada: `qwen4_ple_ssd_offload: true`, `trust_remote_code: true`, `mtp_enabled: true`.
- No es compatible con Splash ni con `mlx-lm` estandar; para Splash existen repositorios hermanos `-MLX-Splash-oQ*e-mtp`. No hay soporte documentado para GPU NVIDIA ni para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Unified-oMLX | 35B totales / 3B activos | no disponible | MLX oQh Trellis (5 tiers, 3 tracks) | Apache 2.0 | Hugging Face (Xet) |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE | no disponible | safetensors | no disponible | Hugging Face |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ*e-mtp | 35B MoE | no disponible | MLX/Splash oQ*e | no disponible | Hugging Face |
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF | 35B MoE | no disponible | GGUF | no disponible | Hugging Face |

Las alternativas comparadas son variantes del mismo modelo base, por lo que no hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- Las variantes Heretic y Heretic-Cyber reducen los rechazos de forma deliberada, lo que aumenta el riesgo de respuestas no seguras; los entornos de agentes con tool calling deben estar en sandbox.
- El ajuste de ciberseguridad debe usarse solo en investigacion y pruebas autorizadas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados y longitud de contexto no documentados; puede haber regresiones fuera de los idiomas cubiertos por el ajuste multilingue.
- Requiere oMLX 0.8.9+ y Apple Silicon; no funciona con `mlx-lm` estandar ni Splash, lo que limita el despliegue fuera de macOS.
- El modelo es una integracion de multiples fuentes de la comunidad (LoRA, cuantizaciones y ortogonalizacion), por lo que las condiciones de licencia de los modelos base intermedios no estan documentadas y conviene verificarlas antes de uso comercial, pese a que la licencia declarada es Apache 2.0.
- El repositorio pesa 290,6 GB; la descarga indiscriminada es costosa y debe seleccionarse un unico track y tier con `--include`.
- No se recomienda entrenar ni afinar sobre estos checkpoints cuantizados Trellis.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX)
- [Carpeta Multilingual-Fix](https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX/tree/main/Multilingual-Fix)
- [Carpeta Heretic](https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX/tree/main/Heretic)
- [Carpeta Heretic-Cyber](https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX/tree/main/Heretic-Cyber)
- [Variante GGUF Heretic-Cyber-Multilingual-Fix](https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF)
- [Muse-Glimmer-1.5-30B-Unified-oMLX](https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX)
- [NemoChonk-Nano-95B-A7B-Unified-oMLX](https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX)
- Modelos base: ukisai/Swift-Qwen4-35B-A3B, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, rezraf/Qwen4-35B-A3B-Cyber y los cinco checkpoints oQ*h-ngram-mtp de Jundot.

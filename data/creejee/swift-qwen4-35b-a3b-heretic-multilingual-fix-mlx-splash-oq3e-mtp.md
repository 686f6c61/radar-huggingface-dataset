# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix MLX Splash (oQ3e-mtp) es un derivado cuantizado y fusionado del modelo Swift-Qwen4-35B-A3B, publicado por el usuario CreeJee sobre la infraestructura de Apple MLX. Se distribuye como un "merge" de multiples variantes (Heretic v3 sin censura, langleak-fix de Baguvics y Multilingual-Fix v3.2 de LPFchan) combinadas en una sola pasada en FP32 a partir de pesos BF16. El resultado es un modelo MoE de 35B de parametros totales con 3B activos, orientado a Apple Silicon mediante los motores oMLX/Splash.

El modelo emplea cuantizacion mixta agresiva: expertos MoE en 3 bits, PLE en 4 bits (group_size=32) y tronco, cabeza y MTP en 8 bits, lo que reduce el repositorio a unos 29,1 GiB en disco y aproximadamente 17,1 GiB residentes con offload SSD de PLE. Incluye decodificacion especulativa por MTP compatible con RadixArk/Qwen4-35B-A3B-Dflash2 y una variante "uncensored/abliterated" que elimina refusal de seguridad.

Su relevancia actual radica en que permite ejecutar un modelo multimodal (image-text-to-text) MoE de 35B en Macs de 16-24 GB de memoria unificada, con correcciones de "language leak" y multilingues, aunque con advertencias importantes sobre uso responsable derivadas de la eliminacion de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con atencion Transformer, PLE y Multi-Token Prediction (MTP); multimodal image-text-to-text |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit expertos MoE, 4-bit PLE (group_size=32), 8-bit tronco/cabeza/MTP (gs=64), oQ3e-mtp |
| Idiomas soportados | no disponible (incluye "Multilingual-Fix" y tag "korean") |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 7 shards, ~29,1 GiB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen4 MoE con expertos enrutados y prediccion multitoken (MTP) para decodificacion especulativa. Sobre la base `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp` se fusionaron cuarenta y cuatro tensores de proyeccion BF16 de las capas 18 a 39 procedentes de la variante "Heretic v3" (sin tocar los 40 expertos enrutados) con el langleak-fix de Baguvics v1.0 y el Multilingual-Fix v3.2 de LPFchan (rank=37, scale=0.80, aplicado a lm_head). La fusion se realizo en una sola pasada en FP32, seguida de cuantizacion a 8 bits (group_size=64), parcheando 132 arrays de tensores. La verificacion estatica reporta un coseno minimo post-cuantizacion de pesos de 0,999932 y una media de 0,999956.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones adicionales mas alla del esquema de fusion y cuantizacion descrito.

## Capacidades

- Generacion de texto y procesamiento de imagenes (pipeline image-text-to-text, tag vision).
- Modo thinking y modo no-thinking con parametros de muestreo diferenciados.
- Capacidad multimodal: entrada de imagen mas texto para conversacion.
- Soporte de decodificacion especulativa mediante MTP y Dflash2 (compilador RadixArk/Qwen4-35B-A3B-Dflash2).
- Correcciones multilingues y de "language leak" heredadas de los adaptadores fusionados.
- Capacidad "abliterated/uncensored": refusal de seguridad sustancialmente reducido o eliminado.
- Uso conversacional y multi-turno (tag conversational).
- No se documentan explicitamente tool calling, function calling ni capacidad de agente multi-paso en la informacion disponible.

## Casos de uso

- Generacion de codigo en local: ejecutable en Macs de 16-24 GB con el motor Splash y KV en int8, permitiendo asistencia de programacion sin salida a red.
- Conversacion multimodal local: clasificacion o descripcion de imagenes junto a texto, aprovechando el pipeline image-text-to-text en Apple Silicon.
- Experimentacion de alineacion y evaluacion de seguridad: el modelo es util como sujeto controlado en estudios de refusal y alineacion al haberse eliminado las salvaguardas.
- Escritura creativa sin restricciones de filtrado: adecuado para generacion de ficcion y contenido creativo en entornos controlados.
- Investigacion multilingue: las correcciones Multilingual-Fix permiten probar generacion en idiomas distintos del ingles junto con texto e imagenes.
- Evaluacion de tecnicas de cuantizacion: la mezcla 3-bit/4-bit/8-bit sirve para estudiar el impacto de la cuantizacion en calidad de salida.
- Pruebas de decodificacion especulativa: la integracion con Dflash2 y MTP permite medir aceleracion de inferencia en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion (coseno minimo 0,999932 y medio 0,999956) que no equivalen a benchmarks de calidad.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~17,1 GiB residentes con `qwen4_ple_ssd_offload: true`; ~29,1 GiB en disco (7 shards).
- Hardware recomendado: Apple Silicon con memoria unificada de 16-24 GB (objetivo declarado); 32 GB o mas para margen sin offload.
- No cabe en GPU consumer tipo RTX 4090 via MLX (solo Apple Silicon); para GPU NVIDIA o AMD se ofrecen variantes GGUF y ROCm en otros repositorios del autor.
- Opciones de despliegue: oMLX/Splash (`splash serve ... --kv-format int8`), con `trust_remote_code: true` y decodificacion especulativa Dflash2; variantes GGUF compatibles con llama.cpp/Ollama y una variante ROCm IQ-V4.
- Parametros de muestreo: thinking mode `temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7`; non-thinking `temperature=0.70, top_p=0.80, top_k=20, repetition_penalty=1.05, presence_penalty=1.5`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos de rendimiento en la informacion. Se listan alternativas del mismo ecosistema del autor:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX, Apple Silicon |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp | 35B / 3B | no disponible | Apache 2.0 | MLX, hasta 5-bit |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF |
| Swift-Qwen4-35B-A3B-Unified-Radiance (ROCm) | 35B / 3B | no disponible | Apache 2.0 | AMD ROCm |

No hay datos de rendimiento publicados para estas alternativas, por lo que la comparacion se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": los refusal de seguridad estan sustancialmente reducidos o eliminados; riesgo alto de contenido danino si no se aplica filtrado externo.
- Licencia Apache 2.0 permite uso comercial, pero el autor lo declare "AS IS" solo para investigacion, evaluacion de alineacion y experimentacion local controlada; el usuario asume la responsabilidad de las salidas.
- Riesgo de alucinacion inherente a modelos MoE cuantizados a 3 bits, sin benchmarks publicados que lo cuantifiquen.
- Cuantizacion agresiva (expertos 3-bit, PLE 4-bit) puede degradar calidad respecto a la version BF16; no hay evaluacion comparativa publicada.
- Limitaciones de contexto e idiomas: no se documenta la longitud de contexto ni la lista real de idiomas soportados; las correcciones multilingues no garantizan calidad uniforme en todos los idiomas.
- Dependencia de hardware Apple Silicon y del stack oMLX/Splash; requiere `trust_remote_code: true`, con los riesgos de seguridad que conlleva.
- Requiere activar `qwen4_ple_ssd_offload: true` en Macs de 16-32 GB para caber en memoria; sin offload puede exceder la memoria disponible.
- Metricas de parametros "35B/3B" no verificadas segun el autor del recuento.

## Enlaces

- Repositorio HF de este modelo: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Variante MLX oQ3e-mtp Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante MLX oQ5e-mtp Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante MLX oQ6e-mtp Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante MLX oQ8e-mtp Multilingual-Fix: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Portfolio oMLX Unified: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Portfolio ROCm Radiance: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Heretic Uncensored: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

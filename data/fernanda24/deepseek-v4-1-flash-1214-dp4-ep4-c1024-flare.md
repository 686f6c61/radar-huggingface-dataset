# Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE es un paquete de inferencia precompilado y firmado para el modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario Fernanda24 en Hugging Face. No es un modelo nuevo, sino un artefacto de despliegue optimizado para cuatro NVIDIA RTX PRO 6000 Blackwell (SM120a) con conexión PCIe Gen4/Gen5 sin NVLink, servido por el runtime Rust Apache-2.0 Ember v0.4.1, que no requiere Python, PyTorch ni NCCL.

El paquete se organiza en una topología dual: catalogos estrecho (Narrow TP4) y ancho (Wide DP4-EP4 + CP4 hasta C=1024), con 285 grafos CUDA firmados y una arquitectura MoE con atención MLA. Su objetivo es maximizar el rendimiento en estaciones de trabajo con GPUs Blackwell de escritorio, habilitando 180 millones de tokens KV en vivo repartidos entre GDDR7 y Host-NUMA VMM.

Es relevante ahora porque demuestra hasta dónde se puede llevar el servicio de un modelo MoE grande en hardware no datacenter (sin NVLink), con rendimientos medidos de hasta 18.554,6 tok/s en decodificación multi-turno a C=1024 y 600 W por tarjeta, y con deduplicación Xet que reduce la actualización a 1,96 GiB sobre un paquete de 512,85 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA (Multi-head Latent Attention) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256k tokens (verificado mediante NIAH en prefijado en frio) |
| Tipos de cuantizacion | NVFP4, W4A8_MX, W4A4-MX, MXFP8, MXFP4, BF16 (atencion), FP32 (logits objetivo), 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y artefacto); runtime y scripts de exportacion bajo Apache-2.0 |
| Formato de pesos | safetensors (185 ficheros; model.safetensors de 20.179.344 bytes) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con atención MLA. El paquete FLARE no modifica el modelo, sino que precompila 285 grafos CUDA firmados (11.668 funciones, 6.746 modulos, 314,6 MB de grafos serializados) para su ejecucion sobre cuatro GPUs Blackwell SM120a mediante el runtime Ember v0.4.1. Los datos de entrenamiento del modelo base no se detallan en la informacion disponible.

La innovacion principal del paquete reside en la gestion de memoria y distribucion: las paginas KV de MLA de cabeza unica (113.920 B/pagina) son identicas a nivel de layout en TP4, DP4-EP4 y CP4, lo que permite que un mismo paquete de 285 grafos ejecute tanto el modo Narrow TP4 a baja concurrencia como el modo Wide DP4-EP4 + CP4 hasta C=1024. El sistema EPLB (Elastic Shadow) usa un CSF `k4` no uniforme firmado con 640 slots de flota (160 por rank) sobre 34 capas activas, con hasta `max_layer_k=14` y correccion de sesgo en el router. La precision por subsistema combina NVFP4/W4A8_MX en pesos MoE, MXFP8 en despacho y combinacion EP, BF16 en atencion y AllReduce TP4 sin perdidas, y W4A4-MX/MXFP4 en prefijado.

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Generacion de codigo con soporte multi-turno (verificado con escalera de coding multi-turno por encima de 12.500 turnos sin fallos).
- Razonamiento matematico (GSM8K 57/58, 98,3%).
- Capacidad de vision verificada (2/2 pruebas de vision).
- Tool calling y uso de herramientas (32/32 en herramientas anchas con JSON; 35/36 en condiciones agenticas).
- Razonamiento agentico multi-paso.
- Decodificacion especulativa con aislamiento de errores por carril en muestreo y especulacion empaquetada.
- Modo de sombra elastico con EPLB para balanceo de carga entre ranks.
- Capacidad multimodal segun el pipeline declarado (image-text-to-text).
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de codificacion multi-turno en produccion: el paquete alcanza 18.554,6 tok/s a C=1024 y 600 W por tarjeta, con 0 turnos fallidos de 3.940, lo que lo hace adecuado para servidores de autocompletado y agentes de codigo concurrentes en estaciones de trabajo Blackwell.
- Atendimiento de agentes autonomos con contexto largo: soporta hasta 256k tokens de contexto con prefijado en frio verificado (8/8 NIAH, 49,3-49,8k tok/s) y 5,09 s de TTFT a 256k, adecuado para flujos agenticos de varias herramientas.
- Despliegue en estaciones de trabajo sin NVLink: el modo Narrow TP4 a baja concurrencia no gasta ampliacion de grafo (0,00 ms / 0 B) y consolida en 0,42-2,79 ms, util para equipos con 4x RTX PRO 6000 PCIe.
- Procesamiento multimodal con imagen y texto: el pipeline image-text-to-text permite integrar el paquete en aplicaciones de analisis documental con imagenes, aunque los benchmarks de vision disponibles son limitados (2/2).
- Generacion de codigo asistida por herramientas: con soporte de tool calling verificado (32/32 con JSON) y function calling, se puede integrar en pipelines de CI/CD para generacion y validacion de parches.
- Inferencia de alto rendimiento con memoria desbordada a NUMA: los 180,0M de tokens KV en vivo (40,3M en GDDR7 + 139,7M en Host-NUMA VMM) permiten servir sesiones concurrentes muy largas en un solo nodo con 512 GiB de RAM.
- Actualizacion incremental en produccion: la deduplicacion Xet reduce el cambio a 1,96 GiB sobre el paquete de 512,85 GiB (99,62% deduplicado), adecuado para flotas que actualizan via `hf download`.

## Benchmarks y rendimiento

Medidos en 4x NVIDIA RTX PRO 6000 Blackwell Workstation Edition, PCIe Gen4 x16 directo a CPU, sin NVLink, driver NVIDIA 615.71.09, CUDA 13.4, con offsets NVML +250 MHz de nucleo y +6000 MHz de memoria.

| Benchmark | Configuracion | Resultado |
|---|---|---|
| Coding multi-turno, C=1 (325 W) | 16 GPUs? | 582,5 tok/s |
| Coding multi-turno, C=16 (325 W) | | 1.974,7 tok/s |
| Coding multi-turno, C=64 (325 W) | | 4.392,2 tok/s |
| Coding multi-turno, C=256 (325 W) | | 9.606,9 tok/s |
| Coding multi-turno, C=1024 (325 W) | | 14.670,7 tok/s (14.395,7 pass 1) |
| Coding multi-turno, C=1 (600 W) | | 595,2 tok/s |
| Coding multi-turno, C=64 (600 W) | | 5.313,0 tok/s |
| Coding multi-turno, C=256 (600 W) | | 11.968,7 tok/s |
| Coding multi-turno, C=1024 (600 W) | | 18.554,6 tok/s (3.940 turnos, 0 fallos) |
| lil-bench C=1 (325 W, 0k/64k/128k) | | 366,8 / 343,6 / 315,5 tok/s |
| lil-bench C=32 (325 W, 0k/64k/128k) | | 2.330 / 2.250 / 2.247 tok/s |
| Prefijado en frio 128k | | 49.329 tok/s |
| Prefijado en frio 128k-256k | | 49,3-49,8k tok/s |
| TTFT a 256k | | 5,09 s |
| GSM8K | 57/58 | 98,3% |
| Agenticas | 35/36 | 97,2% |
| Herramientas + JSON anchas | 32/32 | 100% |
| Vision | 2/2 | 100% |
| NIAH 32k-256k | 8/8 | 100% |
| Paridad de logits primer token vs v0.4.0 | 58/58 | 0 flips (mediana 3e-6, max 1,2e-4) |
| Desvio remoto EPLB | 18,10% (sobre 11,5 h) | 15,9%-23,9% |
| Envios PCIe reducidos | | 8,3%-12,8% (0 fallos) |

## Requisitos de hardware

- 4x NVIDIA RTX PRO 6000 Blackwell Workstation Edition (SM120a), conexion PCIe Gen4 o Gen5, sin NVLink requerido.
- Huella de memoria por rank: ~83,9 GiB de VRAM (pesos, 285 grafos CUDA, activaciones y buffers de runtime).
- RAM de host: >= 512 GiB para Engram completo en RAM y Host-NUMA VMM completo; >= 256 GiB con offload de Engram a NVMe.
- Tablas Engram en host: 183,11 GiB deduplicadas 1x entre los 4 ranks.
- Consumo: 1.745-2.118 W promedio de flota GPU a 600 W/card, 1.920 W a C=1024.
- Opciones de despliegue: runtime Ember v0.4.1 (Apache-2.0) con `libcuda.so.1`; no compatible con Flare upstream. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; TTFT 5,09 s a 256k; 0,42-2,79 ms de consolidacion Narrow TP4.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. La referencia mas directa es la version anterior del mismo paquete, Ember v0.4.0, con la que se compara en paridad de logits (0 flips) y en desvio remoto EPLB (18,10% frente a 11,5%). El modelo base, DeepSeek-V4.1-Flash-1214, se distribuye bajo licencia MIT en `deepseek-ai/DeepSeek-V4.1-Flash-1214`, pero no hay datos comparativos publicados en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE | no disponible | 256k | hasta 18.554,6 tok/s (C=1024, 600 W) | MIT | HF, Ember v0.4.1 |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | MIT | HF |
| Paquete Ember v0.4.0 | no disponible | no disponible | paridad de logits, 11,5% desvio remoto | MIT | HF (actualizable via Xet) |

## Limitaciones y advertencias

- Requiere Ember v0.4.1 o superior; no es compatible con Flare upstream.
- El recuento de parametros del alcance de HF no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- El paquete ocupa 512,85 GiB logicos (1203,3 GB de repo en HF), con actualizacion deduplicada de 1,96 GiB si se parte de v0.4.0.
- Hardware especifico: solo funciona en 4x Blackwell SM120a; no se documenta compatibilidad con otras GPUs.
- Requisitos de memoria muy altos: 512 GiB de RAM de host para el modo completo o 256 GiB con offload NVMe.
- El benchmark se midio en PCIe Gen4 x16; PCIe Gen5 x16 duplica el ancho de banda teorico pero no se reportan cifras medidas.
- Las condiciones experimentales (MXFP4 combine, W4A4 verify y draft) estan desactivadas; no estan validadas en produccion.
- Idiomas soportados no disponibles, por lo que no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los sesgos conocidos no se detallan.
- La licencia MIT de los pesos y la Apache-2.0 del runtime permiten uso comercial, pero debe verificarse el cumplimiento de ambas.
- El pipeline image-text-to-text declara capacidad multimodal, pero solo hay 2/2 pruebas de vision publicadas, insuficiente para evaluar robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE
- Repositorio del runtime Ember v0.4.1: https://github.com/ember-inference-engine/ember/releases/tag/v0.4.1
- Telemetria y tablas de benchmarks: https://github.com/ember-inference-engine/ember/blob/v0.4.1/BENCHMARKS.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214

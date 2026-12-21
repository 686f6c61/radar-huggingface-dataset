# Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE es un paquete de inferencia precompilado y firmado criptográficamente para el modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario Fernanda24 bajo el ecosistema del motor Ember v0.3.1. No se trata de un modelo entrenado desde cero, sino de una distribución optimizada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, empaquetada con grafos CUDA precompilados y configuraciones específicas para 4 GPU NVIDIA RTX PRO 6000 Blackwell (SM120a, 96 GB) conectadas por PCIe Gen4 x16 sin NVLink.

El paquete implementa una arquitectura de ejecución dual-catalog que combina paralelismo de datos y expertos (DP4-EP4) con paralelismo de contexto (CP4, hasta C1024), soporte para decodificación especulativa MTP-5 con autómata de sufijos (SA-16) y cuantización MXFP4 (W4A4) en prefill. El modelo base emplea arquitectura MoE con atención MLA (Multi-head Latent Attention), y el paquete está orientado a despliegues de alta concurrencia en servidores con múltiples GPU Blackwell.

Su relevancia actual radica en que demuestra un patrón de distribución de modelos de gran escala optimizados para hardware concreto, con un binario Rust autónomo (sin Python, PyTorch ni NCCL en tiempo de servicio) y una API compatible con OpenAI, Anthropic y Ollama. El tamaño del repositorio es de 851,2 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con MLA (Multi-head Latent Attention), transformer; paquete de inferencia con DP4-EP4 y CP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el paquete indica 96/384 expertos NVFP4 por GPU en EP4) |
| Longitud de contexto | hasta 768k tokens en pruebas NIAH; 115,3M tokens de KV en vivo con Two-Tier VRAM + Host-NUMA (4 GPU, host de 512 GiB) |
| Tipos de cuantizacion | MXFP4 (W4A4) en prefill, NVFP4 en expertos, BF16 en combine/AllReduce, mxfp8 en dispatch |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (paquete firmado con publisher.json) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE (Mixture of Experts) con atención MLA, característica de la familia DeepSeek. El paquete FLARE no modifica los pesos del modelo base, sino que distribuye una configuración de ejecución optimizada para 4 GPU RTX PRO 6000 Blackwell (SM120a) con PCIe Gen4 x16 sin NVLink, mediante el motor Ember v0.3.1 (binario Rust autónomo que carga dinámicamente libcuda.so.1).

La arquitectura de ejecución combina cuatro regímenes sobre un footprint residente de 67,2 GiB por rango en EP4 (96/384 expertos NVFP4 por GPU) y una tabla Engram deduplicada en host de ~188,8 GiB compartida entre las 4 GPU. El modo Narrow (C1-C32) usa TP4-Attention + EP4-local MoE sin All-to-All EP; el modo Wide (DP4-EP4, hasta C1024) usa cuatro pools MLA KV independientes con PCIeEpAllToAll en CuTe-DSL SM120a (dispatch mxfp8, combine bf16 sin pérdida), solapamiento prefill/decode HeteroMain (ep_hetero_recv_tokens = 8192) y KV en dos niveles (VRAM + Host-NUMA CUDA VMM: 372.762 tokens en VRAM + 527.821 en Host-NUMA = 115,3M tokens KV en vivo). El modo CP4 reparte el prefill de contexto largo y el decode con KV sharded sin replicación. La decodificación especulativa usa MTP-5 + Suffix Automaton SA-16 con propuesta/verificación en dos fases causal (hasta 16 tokens por paso) y preservación exacta de la distribución objetivo a cualquier temperatura T >= 0. La escalada Narrow a Wide es de 0,00 ms / 0 B (partición de propiedad zero-copy) y la consolidación Wide a Narrow tarda 0,42-2,79 ms con cuMemcpyPeerAsync solapado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO para el modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto muy largas (hasta 768k tokens verificados en NIAH; 115,3M tokens KV en vivo agregados).
- Capacidades multimodales de entrada: el pipeline declarado es image-text-to-text, por lo que el modelo base acepta imágenes y texto.
- Soporte de tool calling y function calling a través de la API HTTP compatible con OpenAI, Anthropic y Ollama del motor Ember.
- Soporte de agentes autónomos y razonamiento multi-paso: el paquete se ha validado con arneses de codificación multi-contenedor (DSH, Pi, omp) con subagentes, edición de ficheros, tool calls y ejecución de tests.
- Decodificación especulativa MTP-5 con autómata de sufijos SA-16 (hasta 16 tokens por paso) con preservación exacta de la distribución objetivo.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Prefill W4A4 MXFP4 nativo en Blackwell con paridad 128/128 en pruebas NIAH de 128k a 768k.
- API compatible con OpenAI, Anthropic y Ollama en el puerto 8000; WebUI opcional Live Mission Control (Python 3 stdlib, sin dependencias).

## Casos de uso

- Enjambres autónomos de codificación en producción: el paquete se ha validado con flotas Docker de agentes de codificación (DSH, Pi, omp) con subagentes multi-turno, edición de ficheros, tool calls y ejecución de tests, alcanzando 2.177 peticiones HTTP 200 en 13,3 minutos con 0 errores y 0 restauraciones rechazadas. Es adecuado porque combina tool calling, contexto largo y decodificación especulativa para alto throughput.
- Atención al cliente automatizada de alta concurrencia: el modo Wide DP4-EP4 soporta hasta C1024 (256 por rango x 4) con pools KV independientes y 115,3M tokens KV en vivo, lo que permite gestionar conversaciones multi-turno concurrentes con contexto muy largo sin replicación de KV.
- Procesamiento de documentos largos y RAG a gran escala: el modo CP4 reparte el prefill de contexto largo y el decode con KV sharded sin replicación, con paridad verificada en NIAH de 128k a 768k tokens, adecuado para análisis de contratos, informes o bases de código extensas.
- Servicio de inferencia compatible con OpenAI/Anthropic/Ollama: el binario Ember expone una API HTTP en el puerto 8000 con endpoints /v1/chat/completions y /v1/models, lo que permite sustituir proveedores externos en pipelines existentes sin cambiar el código cliente.
- Despliegue en infraestructura Blackwell sin NVLink: el paquete está optimizado para 4 GPU RTX PRO 6000 Blackwell por PCIe Gen4 x16 con P2P habilitado, con All-to-All EP en mxfp8 y consolidación Wide a Narrow en 0,42-2,79 ms, ideal para servidores PCIe sin NVLink.
- Evaluación de modelos con decodificación especulativa: MTP-5 + SA-16 permite hasta 16 tokens por paso con preservación exacta de la distribución objetivo a cualquier temperatura, útil para benchmarks de latencia y throughput en entornos de investigación.
- Monitorización y control en vivo: la WebUI Live Mission Control (Python 3 stdlib, sin pip) permite inspeccionar el estado del motor y las métricas de inferencia en http://127.0.0.1:8099.

## Benchmarks y rendimiento

Resultados verificados en 4 GPU NVIDIA RTX PRO 6000 Blackwell, PCIe Gen4 x16, límite de potencia 325 W por tarjeta, con Two-Tier VRAM + Host-NUMA VMM (115,3M tokens KV en vivo):

| Carga de trabajo (325 W) | Peticiones (HTTP 200) | Tokens de prompt (caché %) | Prefill / Decode del motor (tok/s) | TTFT p50 / p95 (s) | Decode por petición p50 | Errores / restauraciones rechazadas |
|---|---:|---:|---:|---:|---:|---:|
| DSH 16-17 celdas (codificación interactiva) | 308 - 796 | 62,0M - 108,5M (95,1-98,4 %) | 4.013 - 9.058 / 843 - 1.076 | 0,13 - 0,73 / 0,44 - 2,72 | 73,9 - 188,4 tok/s | 0 / 0 |
| Pi 96 celdas (13,3 min) | 2.177 | no disponible | no disponible | no disponible | no disponible | no disponible |

Otros datos verificados: paridad 128/128 en NIAH de 128k a 768k con prefill W4A4 MXFP4; escalada Narrow a Wide de 0,00 ms / 0 B; consolidación Wide a Narrow de 0,42-2,79 ms. SHA-256 del paquete: aef65920f83d5b5ef0aad63845fb0b621892849fda383cdd34149ea17a34d135. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4 GPU de 96 GB cada una (RTX PRO 6000 Blackwell, SM120a), con footprint residente de 67,2 GiB por rango en EP4 (96/384 expertos NVFP4 por GPU).
- GPU recomendadas: 4x NVIDIA RTX PRO 6000 Blackwell (SM120a, 96 GB) con PCIe P2P habilitado y PCIe Gen4 x16; no se mencionan A100, H100 ni RTX 4090 como soportadas.
- Consumer GPU: no cabe en GPU de consumo; el paquete requiere 4 GPU profesionales Blackwell de 96 GB.
- RAM de host: mínimo 256 GB, recomendado 512 GB para la tabla Engram compartida (~188,8 GiB) y la caché KV Two-Tier Host-NUMA VMM.
- Requisitos de sistema: Linux x86-64 (glibc >= 2.35), NVIDIA driver >= 570 (driver CUDA 13.x), sin necesidad de CUDA toolkit, Python, PyTorch ni NCCL en tiempo de servicio.
- Opciones de despliegue: binario Rust Ember v0.3.1 (tarball de 16 MB) o imagen Docker (~48 MB comprimida) desde ghcr.io/ember-inference-engine/ember:v0.3.1; API compatible con OpenAI, Anthropic y Ollama en el puerto 8000; WebUI opcional Live Mission Control.
- Latencia y throughput: TTFT p50 de 0,13-0,73 s y p95 de 0,44-2,72 s; decode por petición p50 de 73,9-188,4 tok/s; prefill de 4.013-9.058 tok/s y decode de 843-1.076 tok/s a nivel de motor (carga DSH, 325 W por tarjeta).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El paquete es una distribución optimizada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 para hardware Blackwell concreto, y no se han publicado comparativas con alternativas de la misma categoría (mismo tamaño o misma tarea) en la información disponible.

## Limitaciones y advertencias

- El paquete está altamente acoplado a hardware específico: 4x RTX PRO 6000 Blackwell (SM120a, 96 GB) con PCIe P2P; no es portable a otras GPU sin recompilación.
- Requiere Linux x86-64 con glibc >= 2.35 y driver NVIDIA >= 570; no funciona en Windows ni macOS.
- Requiere al menos 256 GB de RAM de host (512 GB recomendado) para la tabla Engram y la caché KV Host-NUMA.
- El paquete es una distribución de inferencia, no un modelo entrenado: los sesgos y riesgos de alucinación son los del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, sobre el que no se proporciona información en esta ficha.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- La licencia MIT del paquete no necesariamente cubre los términos del modelo base; conviene verificar la licencia de deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los benchmarks publicados corresponden a cargas de trabajo de agentes de codificación en un entorno concreto (325 W por tarjeta, PCIe Gen4 x16); el rendimiento puede variar en otras configuraciones.
- El paquete está firmado criptográficamente (publisher.json); servir sin verificar la firma o el SHA-256 del carrier expone a riesgos de integridad.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar el modelo base con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Fernanda24/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Ember v0.3.1 (release): https://github.com/ember-inference-engine/ember/releases/tag/v0.3.1
- Paquete anterior (tag v1-dec14-flare): https://huggingface.co/ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE/tree/v1-dec14-flare
- Imagen Docker: ghcr.io/ember-inference-engine/ember:v0.3.1
- Tarball del binario: https://github.com/ember-inference-engine/ember/releases/download/v0.3.1/ember-v0.3.1-linux-x86_64.tar.gz

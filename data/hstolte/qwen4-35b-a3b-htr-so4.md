# hstolte/Qwen4-35B-A3B-HTR-SO4

## Resumen

Qwen4-35B-A3B-HTR-SO4 es un checkpoint cuantizado del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Este checkpoint concreto lo publica el usuario hstolte y aplica el codec de cuantizacion propietario HTR (High-throughput Tensor Representation) en su variante SO4, disenado especificamente para ejecutar la inferencia en NPUs AMD XDNA2 combinadas con CPUs Zen 5 (plataforma Strix Halo), sin usar GPU en la ruta de computo.

El modelo resuelve un problema de despliegue muy concreto: permitir la inferencia local de un MoE de 35B parametros totales (con aproximadamente 3B parametros activos por token) en hardware integrado, sin depender de VRAM de GPU dedicada. Para ello combina un backbone cuantizado a 5 bits y expertos enrutados a 3 bits, mantiene las embeddings por capa (PLE) en BF16 sin cuantizar transmitidas desde NVMe, e incorpora un drafter MTP (multi-token prediction) nativo para decodificacion especulativa.

Es relevante ahora porque demuestra una ruta de inferencia de gran modelo en hardware de consumo integrado (Strix Halo) con un servidor compatible con la API de OpenAI, sin asignacion de VRAM de GPU. El repo ocupa 71,7 GB en total, con pesos residentes de aproximadamente 16 GB y un sidecar PLE de 40,96 GB en SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) Qwen4, con backbone cuantizado SO4-K5.0 y expertos enrutados SO4-K3.0; incluye drafter MTP nativo |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-XDNA-SO4-K5bb-K3moe: 5.000 BPW (SO4-K5.0, L=11, V=2, S_CB=32) en 164 matrices del backbone + 3.000 BPW (SO4-K3.0, L=11, V=4, S_CB=24) en los 256 expertos enrutados; PLE en BF16 sin cuantizar |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | Pesos propios HTR SO4 (no GGUF, no safetensors estandar, no drop-in Transformers); sidecar PLE en BF16 (8 shards .bin de 5,12 GB); sharding en ~49 archivos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa. Este checkpoint no reentrena el modelo: aplica un proceso de cuantizacion calibrada sobre el checkpoint BF16 original. El esquema HTR-XDNA-SO4 combina un backbone de 5 bits (SO4-K5.0) en las 164 matrices del backbone con expertos enrutados de 3 bits (SO4-K3.0) en los 256 expertos, logrando un peso medio de 5,000 BPW en backbone y 3,000 BPW en MoE. Las embeddings por capa (PLE) se mantienen en BF16 sin cuantizar y se transmiten bajo demanda desde NVMe mediante una cache LRU acotada de 2 GiB.

La innovacion tecnica principal es el runtime HTR-XDNA: un motor de inferencia en C (`qwen4_so4_engine.c`, `qwen4_ple_ssd.c`) y servidor Python (`qwen4_server.py`) que ejecuta el modelo en la NPU AMD XDNA2 (AIE2P) mas CPU Zen 5 con AVX-512, con variables de entorno que desactivan explicitamente CUDA/HIP/ROCm (`CUDA_VISIBLE_DEVICES=""`). Incluye un drafter MTP nativo para decodificacion especulativa sin perdida (verificado con `DET=EXACT` y `SEED_PARITY=EXACT`). La calibracion y la evaluacion de referencia BF16 se realizan por separado de la ruta de servicio NPU+CPU. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tags conversational).
- Razonamiento y generacion de codigo, incluyendo edicion de codigo en flujos de alta superposicion (el autor reporta mejoras de throughput en escenarios de code-editing).
- Capacidades multilingues limitadas a ingles, chino y multilingue segun los metadatos del modelo base.
- Decodificacion especulativa mediante drafter MTP nativo incluido en el checkpoint.
- Recuperacion en contexto largo (RAG): el autor reporta 2/2 needles recuperados en pruebas de aguja en pajar.
- Servicio compatible con la API de OpenAI a traves del servidor HTR-xdna-server.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el autor menciona "raw agentic logs" en el conjunto de evaluacion de calidad, pero no detalla capacidades agenticas).
- Capacidades de vision o audio: no disponible (modelo de texto).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local sin GPU en estaciones Strix Halo: el modelo permite servir un MoE de 35B en una NPU XDNA2 mas CPU Zen 5 con 16,04 GB de pesos residentes y 0 GB de VRAM, adecuado para desarrolladores que quieren ejecutar un modelo grande en un portatil o mini-PC sin GPU dedicada.
- Edicion de codigo interactiva: con decodificacion especulativa apilada (N-gram + MTP) el autor reporta hasta 128,1 tok/s en flujos de code-editing de alta superposicion, lo que lo hace util para asistentes de codigo en local con baja latencia percibida.
- RAG sobre documentacion: la ventana de contexto y la cache PLE transmitida desde NVMe permiten recuperar pasajes largos; el autor verifico recuperacion de needles concretos, adecuado para busquedas documentales con contexto extendido.
- Servicio de chat multi-slot: con B=4 y B=8 el autor reporta 143,8 y 156,6 tok/s agregados, lo que permite atender varios usuarios concurrentes en un unico nodo sin GPU.
- Despliegue en entornos con restricciones de GPU: al no asignar VRAM, encaja en servidores donde la GPU esta reservada para otras cargas o no existe, usando la NPU integrada y la CPU.
- Prototipado de agentes y pipelines con API OpenAI-compatible: el servidor expone un endpoint compatible que facilita integrar el modelo en herramientas existentes sin reescribir clientes.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden usar el checkpoint para estudiar el equilibrio calidad/memoria del codec SO4 (KL medio de cinco dominios 0,08204 y 90,11% de acuerdo top-1 frente a BF16).

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de inferencia (no benchmarks de calidad tipo MMLU/HumanEval/GSM8K) sobre NPU AMD XDNA2 de 32 nucleos mas CPU Zen 5 de 16 nucleos, sin GPU:

| Metrica | Valor medido | Notas |
|---|---:|---|
| Pesos residentes activos | 16,04 GB (14,94 GiB) | 15,67 GB tronco K5bb+K3moe + 0,37 GB drafter MTP; 0,0 GB VRAM |
| RAM viva total (PSS) | 16,26 GiB cargado | Incluye MTP y cache LRU PLE de 2 GiB |
| Sidecar PLE BF16 | 40,96 GB (38,15 GiB) | 8 shards de 5,12 GB transmitidos desde NVMe |
| Descarga total autocontenida | 57,00 GB (~49 archivos) | 4 shards MoE de 3,02 GB + 8 shards PLE de 5,12 GB |
| Prefill PF2048 / PF3584 | 2.040,9 / 1.754,5 tok/s | PF512 = 1.428,5 tok/s; RAG 3.860 tok = 1.626,2 tok/s en caliente |
| Decodificacion mono-usuario (B=1) | 42,0 tok/s | 23,79 ms/tok, sin GPU |
| Decodificacion especulativa MTP (K=3) | 73,2 tok/s | 32,46 ms/step, DET=EXACT / SEED_PARITY=EXACT |
| N-gram + MTP apilados (B=1) | 128,1 tok/s | Resultado de code-editing de alta superposicion, no chat general |
| Multi-slot concurrente (B=4 / B=8) | 143,8 / 156,6 tok/s | B=4 MTP batcheado (K=1): 143,8 tok/s (134,9 greedy); RAG compartido 4 vias: 122,0 tok/s |
| Pruebas RAG needle | 2/2 needles recuperados | COBALT-FALCON-9417 y EMERALD-HAWK-4281 |

Calidad frente a BF16: KL medio de cinco dominios 0,08204 y 90,11% de acuerdo top-1 sobre 163.780 tokens disjuntos; el resultado de seis dominios incluyendo logs agenticos crudos es 0,15782 KL. No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB de VRAM de GPU en la ruta de servicio; el modelo esta disenado para no asignar memoria de GPU.
- RAM de sistema: aproximadamente 16,26 GiB de PSS cargado (pesos residentes 16,04 GB mas cache PLE de 2 GiB); el autor advierte que el PSS cargado no es una garantia de memoria minima ni de pico.
- Almacenamiento: 57,00 GB de descarga autocontenida; el sidecar PLE de 40,96 GB debe residir en NVMe para la transmision bajo demanda.
- Hardware objetivo: NPU AMD XDNA2 (AIE2P) de 32 nucleos mas CPU Zen 5 de 16 nucleos con AVX-512 (`vpermi2b`), plataforma Strix Halo.
- GPU recomendadas: no aplica; la ruta de inferencia desactiva CUDA/HIP/ROCm. No se documenta soporte para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no aplica en esta variante (disenada para NPU+CPU). No se documenta una variante GPU de este checkpoint.
- Opciones de despliegue: runtime HTR-xdna-server (motor C propio `libqwen4_so4.so`, `libqwen4_ple_ssd.so`, `libxdna_hal.so`) con servidor compatible con la API de OpenAI en el puerto 8102. No es compatible con vLLM, llama.cpp, Ollama ni TGI (no es GGUF ni safetensors estandar).
- Latencia y throughput: ver tabla de benchmarks; 42,0 tok/s base mono-usuario, 73,2 tok/s con MTP, 128,1 tok/s en code-editing apilado y 143,8-156,6 tok/s agregados en multi-slot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-HTR-SO4 (este) | 35B totales, ~3B activos | no disponible | HTR SO4, apache-2.0 | Hugging Face, runtime propio HTR |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | BF16, apache-2.0 | Hugging Face |
| hstolte/Inkling-2-Mini-HTR-SO4 | no disponible | no disponible | HTR SO4, licencia no disponible | Hugging Face (checkpoint hermano NPU) |
| hstolte/LFM3-1.7B-HTR-SO4 | 1,7B | no disponible | HTR SO4, licencia no disponible | Hugging Face (checkpoint hermano NPU) |

No se dispone de datos de benchmarks de calidad comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- No es un modelo drop-in de Transformers ni GGUF: requiere el runtime HTR-xdna-server y compilacion de librerias propias (`build_hal.sh`, `build_qwen4.sh`); no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de hardware muy especifica: NPU AMD XDNA2 mas CPU Zen 5 (Strix Halo); no se documenta soporte para otras plataformas.
- El sidecar PLE de 40,96 GB debe residir en NVMe; sin SSD rapido el rendimiento de prefill y decodificacion puede degradarse.
- El PSS cargado (16,26 GiB) no es una garantia de memoria minima ni de pico; en produccion hay que dimensionar RAM con margen.
- La cifra de 128,1 tok/s corresponde a code-editing de alta superposicion, no a velocidad de chat general; usar 42,0 tok/s (base) o 73,2 tok/s (MTP) como referencia realista de chat.
- Las dos pruebas RAG needle superadas no constituyen una evaluacion exhaustiva de precision en contexto largo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 3 bits en expertos puede aumentar la degradacion en tareas sensibles (KL de seis dominios 0,15782 frente a 0,08204 de cinco dominios).
- Idiomas: limitado a ingles, chino y multilingue segun metadatos; no se garantiza un rendimiento optimo en castellano.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado; verificar la licencia del modelo base Qwen4-35B-A3B (apache-2.0 segun los tags).
- Calidad medida frente a BF16 sobre 163.780 tokens disjuntos, no sobre benchmarks estandar; el 90,11% de acuerdo top-1 implica un 9,89% de discrepancias frente al modelo sin cuantizar.
- El modelo base Qwen4-35B-A3B y la fecha del checkpoint (diciembre de 2026) deben verificarse en el repositorio original antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/Qwen4-35B-A3B-HTR-SO4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime y servidor OpenAI: https://github.com/HawgAuto/HTR-xdna-server
- Cuantizador y especificacion del codec: https://github.com/HawgAuto/HTR
- Especificacion XDNA_SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Checkpoint hermano NPU: https://huggingface.co/hstolte/Inkling-2-Mini-HTR-SO4
- Checkpoint hermano NPU: https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4
- Checkpoint hermano NPU: https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4
- Checkpoint hermano NPU: https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

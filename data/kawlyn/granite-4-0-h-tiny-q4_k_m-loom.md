# Kawlyn/granite-4.0-h-tiny-q4_k_m-loom

## Resumen

Kawlyn/granite-4.0-h-tiny-q4_k_m-loom es un bundle nativo de HRX Loom v0.3.0 que empaqueta los pesos Q4_K_M de ibm-granite/granite-4.0-h-tiny, un modelo hibrido de IBM con arquitectura Mamba2 y Mixture-of-Experts (MoE) de 64 expertos. El modelo combina 36 capas Mamba2 (state space models) con 4 capas de atencion Grouped-Query Attention sin codificacion posicional (NoPE), totalizando unos 6.940 millones de parametros con aproximadamente 1.000 millones activos por token.

El bundle esta optimizado para GPUs AMD RDNA 4 (gfx1201, RX 9070 XT) y RDNA 3 (gfx1103, Radeon 780M y Ryzen Z1 Extreme), incluyendo kernels personalizados de Mamba2 State-Space Duality (SSD) escritos para el runtime IREE/HRX Loom. Su relevancia radica en que demuestra que un formato cuantizado Q4_K_M puede mantener la calidad de Q8_0 en modelos SSM/MoE manteniendo las dinamicas recurrentes de Mamba2 en F32, con mejoras sustanciales de rendimiento frente a llama.cpp con ROCm y frente a backends Vulkan.

El repositorio ocupa 4,2 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 36 capas Mamba2 (SSM) + 4 capas NoPE Grouped-Query Attention, con MoE de 64 expertos |
| Parametros totales | 6.939.037.248 (aproximadamente 7B) |
| Parametros activos | Aproximadamente 1B (MoE, 64 expertos) |
| Longitud de contexto | 16.384 tokens (preset `chat`); 8.192 tokens (preset `chat-8gb`); pool KV de 32K en 0,2 GiB |
| Tipos de cuantizacion | Q4_K_M (pesos principales); dinamicas Mamba2 (`ssm_a`, `ssm_d`, `ssm_dt.bias`, `ssm_conv1d`, `ssm_norm`) y routers MoE en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle HRX Loom con pesos GGUF Q4_K_M (layout nativo para runtime Loom/IREE) |

## Arquitectura y entrenamiento

El modelo base es granite-4.0-h-tiny de IBM, una arquitectura hibrida que alterna 36 capas Mamba2 con 4 capas de atencion GQA sin codificacion posicional (NoPE). Esta combinacion reduce el coste de atencion cuadratica al tiempo que mantiene capacidad de recuperacion en ventanas largas. La componente MoE contiene 64 expertos, de los cuales se activa una fraccion pequena por token, lo que resulta en aproximadamente 1B parametros activos sobre los 7B totales. El estado recurrente de Mamba2 ocupa 55,4 MiB por fila y el pool KV de 32K cabe en 0,2 GiB.

Los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF/DPO) no estan disponibles en la informacion proporcionada sobre el modelo base. La innovacion tecnica principal del bundle es la implementacion de kernels personalizados de Mamba2 SSD para el runtime HRX Loom v0.3.0, junto con la decision de mantener las dinamicas de Mamba2 y los routers MoE en F32 dentro de los GGUF cuantizados. El autor compara Q4_K_M (4,21 GB) frente a Q8_0 (7,42 GB) y reporta paridad de calidad (3/3 en Mini-NIAH a 1K/4K/8K y 4/4 en usabilidad) con mejoras de velocidad de +15% en RX 9070 XT, +26% en Legion Go Z1E y +45% en Radeon 780M.

## Capacidades

- Generacion de texto conversacional multi-turno (el repo incluye tag `conversational` y soporte para endpoints compatibles).
- Razonamiento y generacion de texto general; el modelo base Granite-4.0 esta orientado a tareas empresariales de lenguaje.
- Generacion de codigo: el benchmark del autor mide "Code Decode" especificamente, con 214,5 tok/s en RX 9070 XT.
- Capacidad de recuperacion con ventana larga: supera 3/3 en Mini-NIAH con 1K, 4K y 8K tokens.
- Mecanismo MoE de 64 expertos que activa aproximadamente 1B parametros por token, reduciendo el coste de inferencia frente a un modelo denso de 7B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking/razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Chat conversacional de baja latencia en escritorio: con 18,4 ms de TTFT y 214,5 tok/s de decodificacion en RX 9070 XT, es adecuado para interfaces de chat interactivas que requieren respuesta casi instantanea, manteniendo hasta 4 filas concurrentes (4 sesiones simultaneas).
- Asistentes locales en handhelds y APUs: el preset `chat-8gb` cabe en aproximadamente 4,3 GiB de GTT en dispositivos como Legion Go Z1E, permitiendo asistentes offline con 8K de contexto y 67 tok/s.
- Procesamiento de documentos largos: los 16K de contexto del preset `chat` y el comportamiento 3/3 en Mini-NIAH permiten resumir y responder preguntas sobre informes, contratos o documentacion tecnica sin trocear en exceso.
- Generacion de codigo en entornos con GPU AMD: el Code Decode de 214,5 tok/s en RX 9070 XT lo hace viable para autocompletado y generacion de fragmentos en editores integrados o pipelines de CI/CD locales.
- Servidor local de inferencia self-hosted para desarrollo: el binario `loom-serve` expone un endpoint HTTP en 127.0.0.1:8080 con soporte de presets por memoria, util para pruebas de integracion frente a APIs compatibles.
- Relleno y prefill de prompts masivos por lotes: el prefill de 8.943 tok/s (1K) y 13.050 tok/s (8K) en RX 9070 XT lo hace adecuado para tareas de clasificacion, extraccion de entidades o resumen por lotes en GPU de consumo.
- Prototipado de modelos SSM/MoE en investigacion: el bundle expone kernels Mamba2 SSD personalizados y permite comparar Q4_K_M frente a Q8_0 con paridad de calidad, interesante para quien investiga cuantizacion de arquitecturas hibridas.

## Benchmarks y rendimiento

El autor publica mediciones especificas del runtime HRX Loom v0.3.0 con kernels Mamba2 SSD personalizados. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| GPU | Target | Load | TTFT | Essay Decode | Code Decode | 1K Prefill | 8K Prefill | 8K Decode | Mini-NIAH |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Radeon RX 9070 XT (16 GB) | @rdna4 | 2,14 s | 18,4 ms | 214,5 tok/s | 214,5 tok/s | 8.943 tok/s | 13.050 tok/s | 207,0 tok/s | 3/3 |
| Legion Go Z1 Extreme (chat-8gb) | @rdna3 | 2,03 s | 104,8 ms | 67,0 tok/s | 66,9 tok/s | 1.212,5 tok/s | no disponible | no disponible | no disponible |
| Radeon 780M iGPU (DDR5) | @rdna3 | 2,43 s | 218,5 ms | 27,8 tok/s | 28,0 tok/s | 757,4 tok/s | no disponible | no disponible | no disponible |

Segun el autor, en RX 9070 XT el runtime alcanza un +16% de decode y 2,2-3,7x en prefill frente a Vulkan, y frente a llama.cpp con ROCm b12973 un +91% de decode y 2,3-2,8x en prefill, con paridad greedy del 100% en tokens. En comparacion Q4_K_M frente a Q8_0: 3/3 en Mini-NIAH y 4/4 en usabilidad para ambos formatos, pero Q4_K_M es un 15% mas rapido en RX 9070 XT, un 26% mas rapido en Legion Go Z1E y un 45% mas rapido en Radeon 780M.

## Requisitos de hardware

- VRAM/GTT estimada: aproximadamente 4,21 GB para los pesos Q4_K_M; el preset `chat` (16K contexto, 4 filas, chunk 1024) tiene un presupuesto aproximado de 9 GB; el preset `chat-8gb` (8K contexto, 1 fila, chunk 512) cabe en aproximadamente 4,3 GiB de GTT.
- GPU recomendadas: AMD RX 9070 XT (16 GB) para el preset `chat`; APUs RDNA 3 como Radeon 780M o Ryzen Z1 Extreme para el preset `chat-8gb`.
- Compatibilidad con GPUs NVIDIA/consumer en general: no disponible; el bundle esta especificamente compilado para targets AMD RDNA 4 (`gfx1201`) y RDNA 3 (`gfx1103`).
- Opciones de despliegue: runtime HRX Loom (`loom-serve`) sobre IREE, con endpoint HTTP en 127.0.0.1:8080 y seleccion de dispositivo via `--device=amdgpu://0`. Soporte para vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada para este bundle concreto.
- Latencia y throughput medidos: TTFT de 18,4 ms (RX 9070 XT), 104,8 ms (Z1E) y 218,5 ms (780M); decodificacion de 214,5, 67,0 y 27,8 tok/s respectivamente; prefill de 8.943-13.050 tok/s en RX 9070 XT y 757-1.212 tok/s en RDNA 3.
- Tiempo de carga: 2,03-2,43 s segun dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| Kawlyn/granite-4.0-h-tiny-q4_k_m-loom (este) | 7B totales / ~1B activos (MoE) | 8K-16K segun preset | Apache 2.0 | Bundle HRX Loom, GPU AMD RDNA 3/4 | Kernels Mamba2 SSD personalizados; TTFT 18,4 ms y 214,5 tok/s en RX 9070 XT |
| ibm-granite/granite-4.0-h-tiny (base) | 7B totales / ~1B activos | depende del runtime | Apache 2.0 | Pesos safetensors/GGUF genericos | Modelo base sin kernels especificos para AMD |
| ibm-granite/granite-4.0-h-tiny-GGUF | 7B totales / ~1B activos | depende del runtime | Apache 2.0 | GGUF generico (Q4_K_M y Q8_0 disponibles) | Usable con llama.cpp; el autor reporta +91% decode frente a llama.cpp ROCm b12973 |
| No hay mas alternativas comparables identificadas en la informacion proporcionada (`q4_k_m` con runtime AMD especifico para Mamba2/MoE) | | | | | |

## Limitaciones y advertencias

- Idioma soportado no declarado en los metadatos del repo: no hay garantia documentada de cobertura multilingue concreta.
- Restriccion de hardware: el bundle esta compilado para AMD RDNA 4 y RDNA 3; no hay informacion de soporte para NVIDIA, Apple Silicon ni CPU, por lo que no es portable a otros entornos sin recompilar o usar los GGUF genericos.
- Calidad del modelo base: al ser un modelo MoE con solo ~1B parametros activos, cabe esperar menor capacidad de razonamiento profundo y mayor riesgo de alucinacion que modelos densos de 7B o superiores, aunque no hay benchmarks academicos publicados que lo cuantifiquen.
- Los benchmarks reportados son del autor y miden latencia y recuperacion (Mini-NIAH), no calidad de razonamiento ni tareas academicas estandar.
- Dependencia del runtime HRX Loom v0.3.0 y su ecosistema de kernels: cambios de version podrian afectar al rendimiento o a la compatibilidad del bundle.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, la ausencia de datos sobre el dataset de entrenamiento (composicion, filtrado, sesgos conocidos) dificulta evaluar riesgos regulatorios o de sesgo en produccion.
- Los datos de benchmark para RDNA 3 en 8K prefill/decode y Mini-NIAH no estan publicados en la informacion disponible.
- El modelo esta marcado con tag `conversational` y `endpoints_compatible`, pero no se documenta soporte verificado de tool calling o modos de agente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/granite-4.0-h-tiny-q4_k_m-loom
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- GGUF oficial: https://huggingface.co/ibm-granite/granite-4.0-h-tiny-GGUF
- Runtime HRX Loom: https://github.com/loom-fun/loom
- Benchmarks y kernels Mamba2: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/

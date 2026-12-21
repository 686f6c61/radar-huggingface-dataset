# AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp

## Resumen

DeepSeek-V4.1-Flash-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo DeepSeek-V4.1-Flash (en su variante cuantizada NVFP4 de NVIDIA) sobre un servidor con cuatro aceleradores PCIe AX8860 mediante una compilación estática de llama.cpp con el backend multi-chip ggml-axera. No es un modelo entrenado desde cero, sino un runtime optimizado: incluye binarios, un tokenizador GGUF de 5,1 MB sin tensores y scripts de arranque, mientras que los pesos oficiales (~429 GB) se descargan por separado desde nvidia/DeepSeek-V4.1-Flash-NVFP4.

El modelo base es un transformer MoE con 40 capas, atención MLA combinada con SWA-128 y CSA2 (atención dispersa), 384 expertos y 4-stream mHC. El motor carga los pesos NVFP4 de forma declarada 100 % sin pérdida, incorpora decodificación especulativa DSpark con 3 capas MTP y Markov AVX2, soporta de 1 a 8 peticiones concurrentes con reutilización de caché KV de prefijo y expone una API compatible con OpenAI.

Su relevancia radica en que demuestra la ejecución de un modelo MoE de gran escala en hardware de inferencia no-GPU (aceleradores AX8860 de 128 GB por tarjeta), con métricas publicadas de 55,1 t/s en un solo usuario y 105 t/s agregados con 8 concurrentes, además de validación de recuperación de contexto de hasta 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, SWA-128 y CSA2 (atención dispersa); 40 capas; 4-stream mHC |
| Parametros totales | no disponible (384 expertos; cifra total no publicada en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens por slot por defecto (8 slots = 32K); validado hasta 256K con paquete AOT independiente |
| Tipos de cuantizacion | NVFP4 (nativo, 100 % sin pérdida) y MXFP4 (experimental, 4 bits); pesos originales en NVFP4 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors NVFP4 (pesos oficiales); GGUF (tokenizador y assets de runtime); .axmodel precompilados |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash emplea un transformer de mezcla de expertos (MoE) con 384 expertos y 40 capas. La atención combina MLA (Multi-head Latent Attention) con ventana deslizante de 128 tokens (SWA-128) y CSA2, un esquema de atención dispersa que reduce el coste de cómputo en contextos largos. El bloque 4-stream mHC (hyper-connections de cuatro flujos) es una innovación estructural del modelo que gestiona el enrutamiento de información residual entre capas.

El paquete de AXERA-TECH no documenta el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), dato que corresponde a la model card de deepseek-ai/DeepSeek-V4.1-Flash y que no está presente en la información proporcionada. La contribución técnica del repositorio es de inferencia: descompresión sin pérdida de pesos NVFP4 a formato nativo AX8860 mediante `pread` con mmap cero y 12 hilos AVX2 PSHUFB en cuatro procesos paralelos (carga en frío de ~90–105 s para 40 capas en 4 tarjetas), decodificación especulativa DSpark con 3 capas MTP y una capa Markov en AVX2, y NeuLink en grafo sin `libaxccl`.

## Capacidades

- Generación de texto en chino e inglés con modo de razonamiento visible mediante etiquetas think.
- Razonamiento matemático: 52,37 t/s en pruebas de MATH con decodificación especulativa activa.
- Generación y edición de código: 45,64 t/s en PYTHON y 38,12 t/s en CODE_EDIT (refactorización).
- Recuperación en contexto largo: 12/12 aciertos en la prueba de aguja en pajar entre 4K y 256K tokens.
- Servicio concurrente multiusuario: hasta 8 slots simultáneos con 4K de contexto cada uno y reutilización de caché KV de prefijo (tasa de acierto del 98,3 %–98,9 % en conversaciones multi-turno).
- API compatible con OpenAI (`/v1/chat/completions` vía HTTP SSE) con plantilla Jinja.
- Decodificación especulativa sin pérdida (DSpark MTP + N-gram híbrido en CPU) con aceleración de hasta 2,31×.
- Interfaz web de chat ligera opcional (puerto 8080) y modo de conversación interactiva por terminal.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Servicio de inferencia on-premise de un MoE grande sobre aceleradores PCIe: el paquete permite desplegar DeepSeek-V4.1-Flash sin GPUs NVIDIA en servidores x86-64 con 4×AX8860, con carga en frío de ~100 s y API compatible con OpenAI para integrarse en aplicaciones existentes.
- Asistente de razonamiento matemático en producción: con decodificación especulativa activa alcanza 52,37 t/s en problemas de matemáticas, adecuado para tutores o validadores de ejercicios que requieren cadenas de razonamiento largas.
- Generación y refactorización de código asistida: 45,64 t/s en tareas de algoritmos y tests unitarios y 38,12 t/s en edición de código con prompts de ~286 tokens, útil en pipelines de revisión o generación de parches.
- Análisis de documentos largos: el paquete AOT de 256K con 100 % de recuperación en la prueba de aguja permite resumir o consultar contratos, informes o bases de código extensas, con prefill de 360 t/s a 252K.
- Chatbot multi-turno con caché de prefijo: la reutilización de KV con 98,3 %–98,9 % de acierto reduce el TTFT de 2,7 s a 0,15 s (11–18×), lo que hace viable la atención al cliente con historial conversacional persistente.
- Servicio multiusuario de alto rendimiento: 4 concurrentes suman 85,4 t/s y 8 concurrentes 105,0 t/s sin corrupción de salida, apropiado para plataformas internas de chat o generación de contenido con decenas de usuarios activos.
- Evaluación e investigación de decodificación especulativa: el repositorio incluye `bench.sh` y variables `DSPARK`/`NGRAM` para reproducir comparativas con y sin especulación, útil para estudiar aceleración sin pérdida en hardware no convencional.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en 4×AX8860, 40 capas en modo Native sin pérdida, `temperature=0.0`, HTTP SSE extremo a extremo, `-np 8 --kv-unified -b 2048 -ub 2048 --jinja`.

### Decodificación de un solo usuario por escenario (SPEC_OFF vs SPEC_ON)

| Escenario | Prompt / generación | TTFT (ON/OFF) | SPEC_OFF | SPEC_ON | Aceleración (τ) |
|---|---:|---:|---:|---:|---:|
| MATH | 41 / 192 | 0,261 / 0,244 s | 23,86 t/s | 52,37 t/s | 2,19× (τ=4,00) |
| PYTHON | 30 / 192 | 0,183 / 0,168 s | 23,75 t/s | 45,64 t/s | 1,92× (τ=3,69) |
| ZH_QA | 27 / 192 | 0,168 / 0,156 s | 23,50 t/s | 36,83 t/s | 1,57× (τ=2,82) |
| EN_TECH | 28 / 190 | 0,177 / 0,165 s | 23,51 t/s | 33,56 t/s | 1,43× (τ=2,60) |
| Media 4 dominios | 31,5 / 191,5 | 0,197 / 0,183 s | 23,66 t/s | 42,10 t/s | 1,78× (τ=3,28) |
| CODE_EDIT | 286 / 320 | 0,611 / 0,601 s | 23,81 t/s | 38,12 t/s | 1,60× (τ=2,91) |

### Escalado con concurrencia (`bench.sh`, 192 tokens SSE por vía)

| Concurrencia C | SPEC_OFF (vía / total) | SPEC_ON (vía / total) | Ganancia | TTFT medio (ON/OFF) | TPOT medio (ON/OFF) |
|:---:|---:|---:|---:|---:|---:|
| 1 | 23,82 / 23,82 t/s | 55,11 / 55,11 t/s | 2,31× | 0,248 / 0,236 s | 18,05 / 41,76 ms |
| 2 | 18,04 / 36,08 t/s | 33,85 / 67,70 t/s | 1,88× | 0,396 / 0,401 s | 29,39 / 55,14 ms |
| 4 | 14,83 / 59,32 t/s | 21,34 / 85,36 t/s | 1,44× | 0,677 / 0,667 s | 47,16 / 67,06 ms |
| 8 | 10,95 / 87,60 t/s | 13,12 / 104,97 t/s | 1,20× | 1,211 / 1,217 s | 76,95 / 90,87 ms |

### Prefill y contexto largo

| Métrica | Valor |
|---|---|
| Prefill 2K (macro) | 823 t/s |
| Prefill 4K | 737 t/s |
| Prefill a 252K | 360 t/s |
| Decode a 252K | 12,7 t/s |
| Acierto de caché de prefijo multi-turno | 98,3 %–98,9 % |
| Reducción de TTFT multi-turno | 2,7 s → 0,15 s (11–18×) |
| Aguja en pajar 4K–256K | 12/12 (100 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son de rendimiento de inferencia, no de calidad de tarea.

## Requisitos de hardware

- Aceleradores: 4×AX8860 PCIe en versión de 128 GB por tarjeta. Consumo CMM por chip en estado estable a 4K: 72,2 GiB con especulación activada y 70,4 GiB desactivada, con más de 32 GiB de margen por tarjeta.
- Host: x86-64 Linux con AVX2+FMA, glibc ≥ 2.34 (Ubuntu 22.04 o superior), RAM recomendada ≥ 64 GB.
- Software: AXCL 3.1.0 y firmware V0.13.1, con `libaxcl_engine.so`, `libaxcl_sys.so` y `libaxshmem.so` en `/usr/local/axhelix/lib` (configurable con `AXCL_LIB_DIR`).
- Almacenamiento: ~429 GB para los pesos NVFP4 de `nvidia/DeepSeek-V4.1-Flash-NVFP4`, más 0,8 GB del repositorio de runtime.
- GPU consumer: no aplica; el paquete no soporta RTX 4090 ni GPUs NVIDIA en esta configuración. No se documentan alternativas de despliegue con vLLM, Ollama o TGI para este modelo en la información disponible.
- Despliegue: llama.cpp estático con backend ggml-axera mediante `run.sh` (servidor OpenAI-compatible, CLI y chat interactivo) y `bench.sh` para reproducir benchmarks.
- Latencia y rendimiento: TTFT de 0,17–0,26 s en prompts cortos con especulación; TPOT de 18,05 ms (C=1) a 76,95 ms (C=8); carga en frío de 90–105 s para las 40 capas en 4 tarjetas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash (AX8860, este paquete) | MoE 384 expertos, 40 capas (total no disponible) | 4K/slot × 8; validado 256K | 55,1 t/s C=1; 105,0 t/s C=8 en 4×AX8860 | MIT | Runtime en Hugging Face; pesos NVFP4 aparte |
| DeepSeek-V4.1-Flash (base, deepseek-ai) | MoE 384 expertos, 40 capas (total no disponible) | no disponible | no disponible | MIT | Pesos en Hugging Face |
| DeepSeek-V4.1-Flash-NVFP4 (NVIDIA) | Mismo modelo, cuantizado NVFP4 | no disponible | no disponible | MIT | Pesos en Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: solo 0,8 GB de binarios y scripts. Es obligatorio descargar por separado ~429 GB de `nvidia/DeepSeek-V4.1-Flash-NVFP4`.
- Dependencia estricta de hardware y firmware: 4×AX8860 de 128 GB, AXCL 3.1.0 y firmware V0.13.1. No funciona en GPUs NVIDIA, Apple Silicon ni GPUs consumer.
- El contexto por defecto es de 4K por slot (32K totales con 8 slots). El contexto de 256K requiere un paquete AOT independiente que no está incluido en la publicación por defecto.
- El modo MXFP4 está marcado como experimental en la documentación del autor; el modo recomendado es `native`.
- Idiomas soportados limitados a chino e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso; no deben asumirse en producción.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan evaluar la precisión del modelo; las métricas disponibles son exclusivamente de rendimiento de inferencia.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información proporcionada; deben evaluarse con pruebas propias antes de un despliegue en producción.
- Licencia MIT en el paquete y en el modelo base, lo que permite uso comercial, pero la dependencia de bibliotecas propietarias de AXERA (AXCL) puede introducir condiciones adicionales no detalladas.
- El paquete tiene 381 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio del paquete: https://huggingface.co/AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp
- Pesos NVFP4 recomendados: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- README en inglés: README_EN.md (referenciado en la model card del repositorio)

# allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10

## Resumen

DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10 es un paquete de runtime y pesos cuantizados del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario allenc87. Se trata de una reexportación de los pesos Hybrid TrellisMX a 2,35 bits por peso (bpw) desde el repositorio local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE, sin modificación de pesos ni cuantización adicional, compilada y ajustada específicamente para dos nodos NVIDIA DGX Spark / GB10 (SM121, 128 GB de memoria unificada) sobre ConnectX-7 RoCEv2.

El modelo base es DeepSeek-V4.1-Flash-1214, un modelo multimodal de tipo image-text-to-text de DeepSeek. Esta variante no es un checkpoint estándar: es un paquete listo para el runtime nativo Flare/Hyperflare de NVIDIA (Rust, sin Python ni compilación en tiempo de ejecución), con perfil de paralelismo TP=2, decodificación especulativa MTP, contexto declarado de 1.048.576 tokens y soporte completo de visión y de las cabeceras Engram nativas.

Su relevancia radica en que demuestra el despliegue de un modelo multimodal de gran tamaño en hardware de borde con memoria unificada (dos DGX Spark), con métricas de rendimiento publicadas para prefill en frío, recuperación de agujas y decodificación concurrente. La licencia declarada es MIT, aunque el formato solo es cargable por el runtime Flare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención MLA, cabeceras Engram y decodificación especulativa MTP (DSpark); detalles completos no disponibles |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se infiere) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (configuración de runtime con packed-prefill desactivado) |
| Tipos de cuantizacion | Hybrid TrellisMX 2,35 bpw (mezcla pura k2/k3/k4: k2=10.781, k3=3.782, k4=797, p25=0); escalas de expertos CSF; cabecera draft NVFP4; cabecera Markov FP8; MLA en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime Flare; no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

La información disponible describe la arquitectura a nivel de runtime y cuantización, no el diseño completo del modelo base. Se confirma que es un modelo multimodal image-text-to-text con atención MLA en BF16, cabeceras Engram (8 shards nativos en la variante 1214), expertos cuantizados con escalas CSF y un mecanismo de decodificación especulativa MTP-only (DSpark) con 5 tokens draft, capacidad especulativa de 96 y presupuesto de grafo de 64. Los pesos emplean una cuantización híbrida TrellisMX de 2,35 bpw con mezcla pura {k2, k3, k4}, sin expertos p25 y sin poda de expertos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La variante publicada es una reexportación sin modificación de pesos desde el repositorio de local-inference-lab, calibrada como versión pre-QAD. El paquete incluye firma Ed25519 del publicador (SHA-256 915c4b6d80a652f9c2a4659972fc6c7169d03babf3d0a30a6a280764583ef96b) y está construido sobre hyperflare-inference, flashinfer, PyTorch 2.14.1+cu132, Triton 3.8.0 y CUDA 13.2.

## Capacidades

- Generación de texto multimodal: pipeline image-text-to-text con soporte completo de visión.
- Razonamiento multi-turno con etiquetas think y reutilización de prefijo KV entre turnos (99,4 % de reutilización con la configuración por defecto).
- Contexto largo de hasta 1.048.576 tokens, con recuperación de agujas verificada en frío hasta 128K.
- Decodificación especulativa MTP (DSpark) con verificación adaptativa (alpha=1.0).
- Concurrencia de hasta 16 peticiones de texto y 4 de imagen.
- Muestreo con contrato fijo: temperature=1.0, top_p=1.0, top_k=-1, min_p=0.0, repetition_penalty en rango 1.0–1.1 y seed controlado por petición.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Procesamiento de documentos largos con visión: el modelo puede analizar documentos escaneados o PDF extensos combinando entrada de imagen y contexto de hasta 1.048.576 tokens, con TTFT de 23,47 s para 147.057 tokens en frío sobre dos GB10.
- Recuperación de información en corpus masivos: la ventana de contexto y la recuperación de agujas verificada hasta 128K permiten consultas sobre grandes volúmenes de texto sin fragmentación agresiva.
- Asistentes conversacionales multi-turno: la reutilización de prefijo KV del 99,4 % entre turnos reduce el coste de prefill en conversaciones largas con razonamiento.
- Inferencia en borde con memoria unificada: despliegue en dos DGX Spark (128 GB cada uno) para entornos sin acceso a GPUs de centro de datos, con arranque en caché de ~28 s.
- Servicio concurrente de baja/media carga: con concurrencia 16 y 217,13 tok/s agregados en decodificación C=16, es adecuado para equipos pequeños o entornos de laboratorio.
- Evaluación de modelos multimodales en investigación: el paquete permite reproducir benchmarks de prefill y decodificación con configuración documentada y firma verificable.
- Prototipado de pipelines image-text-to-text: integración vía API HTTP del runtime Flare (puerto 8000) con nombre de modelo servido DeepSeek-V4.1-Flash-1214.

## Benchmarks y rendimiento

Prefill en frío y recuperación de agujas (2× GB10 TP=2, dual-rail CX7 RoCEv2, Engram en disco de 2 GiB, cached_tokens=0):

| Contexto | Tokens de prompt | TTFT (s) | tok/s cliente | Aguja |
|---|---:|---:|---:|---|
| 8K | 9.243 | 1,83 | 5.059 | PASS (SPARK-8192-ALPHA) |
| 16K | 18.441 | 2,96 | 6.241 | PASS (SPARK-16384-BETA) |
| 32K | 36.812 | 5,21 | 7.063 | PASS (SPARK-32768-GAMMA) |
| 64K | 73.550 | 9,99 | 7.361 | PASS (SPARK-65536-DELTA) |
| 128K | 147.057 | 23,47 | 6.265 | PASS (SPARK-128K-OMEGA) |

Decodificación agregada (tok/s, temperature=1.0):

| Carga | C=1 | C=4 | C=16 | Notas |
|---|---:|---:|---:|---|
| Decode en caliente (3×512 / 4×256 / 16×192) | 66,19 | 107,29 | 217,13 | S1: 52,6 ms/step, 4,37 d/rd, 3,28 tok/rd (code 82,8 / prose 51,5 / math 64,2); C16: 155,8 ms/step |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 2× NVIDIA DGX Spark / GB10 (SM121, 128 GB de memoria unificada por nodo), interconexión dual-rail ConnectX-7 RoCEv2 con MTU 9000.
- Huella fija de GPU: 91,11 GiB por rank, con 385,1 MiB de host mapeado, 112 grafos y 6.651 kernels en 3.572 módulos.
- Capacidad de caché KV: 10.209.024 tokens KV (79.758 páginas) con --memory-limit=-6GiB, caché de filas Engram en disco de 2 GiB (7,43M filas) y escalas Engram residentes de 2,86 GiB.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.): el formato y el runtime requieren SM121 y TP=2 sobre GB10.
- Despliegue: exclusivamente mediante el runtime Flare/Hyperflare (Rust) con flare orbit run; no es compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Arranque en caché caliente: ~28 s en dos nodos.
- Throughput: hasta 7.361 tok/s de prefill en 64K y 217,13 tok/s agregados en decodificación C=16.
- Ajustes recomendados: --embedding-table-resident-scales (+29 % en prefill en frío), --embedding-table-workers 1, --embedding-table-cache-size 2G y mantener --scheduler-checkpoint-extra-work-fraction 0.05.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10 (este) | No disponible | 1.048.576 | MIT | safetensors + Flare (Rust) | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | Pesos originales | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE (origen) | No disponible | No disponible | No disponible | safetensors + Flare | Hugging Face (local-inference-lab) |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias

- Formato propietario: no es cargable por Transformers, vLLM, SGLang ni llama.cpp; requiere el runtime Flare/Hyperflare y hardware SM121 (GB10).
- Hardware muy específico: solo funciona en configuraciones de 2× DGX Spark / GB10 con ConnectX-7 RoCEv2; no es portable a GPUs de centro de datos ni de consumo.
- Contrato de muestreo fijo: temperature, top_p, top_k y min_p están fijados; solo repetition_penalty (1.0–1.1) y seed son ajustables.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; los benchmarks publicados son de rendimiento, no de calidad.
- Sesgos conocidos: no disponibles.
- La licencia MIT se declara en el paquete, pero el modelo base y el repositorio de origen no especifican licencia en la información proporcionada; conviene verificar antes de uso comercial.
- El ajuste --scheduler-checkpoint-extra-work-fraction a 0 rompe la reutilización de prefijo KV en modelos de razonamiento (0 % frente a 99,4 %).
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de origen (TrellisMX 2.35bpw FLARE): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Runtime NVIDIA Hyperflare / Flare: https://github.com/NVIDIA/hyperflare-inference

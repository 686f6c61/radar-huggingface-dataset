# 1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom` es un paquete de despliegue para el runtime Loom (ecosistema de ROCm/AMD) que empaqueta el checkpoint GGUF `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf`, derivado de `unsloth/Qwen3.5-35B-A3B-MTP-GGUF`, un modelo Qwen3.5 con arquitectura Mixture-of-Experts de 35B parámetros totales y 3B activos (A3B) con Multi-Token Prediction (MTP) para decodificación especulativa. El paquete incluye programas `.loom` y una tarjeta `model.json` generados en un AMD Ryzen AI Max+ 395 "Strix Halo" mediante el flujo `loom-skills`.

El valor principal del repositorio no es un modelo nuevo, sino una cuantización seleccionada con criterio medido (UD-Q4_K_XL, 22,85 GB) que supera un umbral de 95 % de coincidencia top-1 frente al BF16 de referencia, junto con una configuración de servidor optimizada para GPUs integradas AMD. El autor publica además una comparativa de rendimiento frente a llama.cpp ROCm en la misma máquina.

La relevancia actual radica en que demuestra un flujo reproducible de cuantización y despliegue para hardware AMD de consumo (Strix Halo) con métricas de fidelidad (KLD, top-1) y de rendimiento (decode y prefill tok/s) verificables, algo poco habitual en paquetes GGUF de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Multi-Token Prediction (MTP); detalles internos no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible en la información proporcionada; la comparativa mide hasta 32k tokens |
| Tipos de cuantizacion | GGUF: BF16 (referencia, 71,07 GB en 2 shards), Q8_0 (37,80 GB), UD-Q4_K_XL (22,85 GB, incluida en el paquete), Q3_K_M local (17,15 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; el paquete Loom añade programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.5-35B-A3B, es decir, un transformer con capas Mixture-of-Experts donde se activan aproximadamente 3B parámetros por token, lo que reduce el coste de inferencia frente a un modelo denso de 35B. Incorpora Multi-Token Prediction (MTP), utilizado aquí como mecanismo de decodificación especulativa con profundidad 3 en Loom.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO: esos datos corresponden al modelo base de Qwen y no aparecen en la información proporcionada. La innovación destacable de este repositorio es metodológica: el autor mide la fidelidad de cada cuantización frente al BF16 de referencia usando `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw, con PPL de referencia 7,0099 ± 0,27014, y selecciona la cuantización más pequeña que supera el 95 % de coincidencia top-1 con al menos un error estándar de margen.

Resultados de la escalera de cuantización medida:

| Fichero | Tamano | KLD medio vs BF16 | Top-1 coincidente |
|---|---|---|---|
| BF16 (referencia, 2 shards) | 71,07 GB | 0,0000 | 100,00 % |
| Q8_0 | 37,80 GB | 0,0043 | 97,38 ± 0,25 % |
| UD-Q4_K_XL (paquete) | 22,85 GB | 0,0103 | 96,28 ± 0,30 % |
| Q3_K_M local (sin imatrix) | 17,15 GB | 0,0774 | 87,70 ± 0,51 % |

## Capacidades

- Generación de texto y razonamiento conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlable con `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think del modelo base).
- Decodificación especulativa mediante MTP con profundidad configurable (3 en las mediciones del autor).
- Servicio multi-stream: la comparativa incluye 4 peticiones paralelas con agregado de tokens por segundo.
- Procesamiento de prompts largos: se miden prefill hasta 32k tokens.
- Capacidades de código, matemáticas o tool calling: no disponibles en la información proporcionada (dependen del modelo base Qwen3.5, no documentadas aquí).

## Casos de uso

- Despliegue local en equipos con AMD Ryzen AI Max+ 395 (Strix Halo): el paquete está generado y ajustado para esa plataforma con `loom-serve`, lo que permite servir el modelo en una GPU integrada con 22,85 GB de pesos en Q4_K_XL.
- Procesamiento de documentos largos: el prefill de Loom alcanza 2.135-2.716 tok/s entre 1k y 32k tokens (hasta +127 % frente a llama.cpp ROCm), adecuado para resumir o analizar documentos de decenas de miles de tokens.
- Servicio de chat multi-usuario en hardware de consumo: con 4 streams paralelos el agregado es de 157,3 tok/s, suficiente para un pequeño grupo de usuarios concurrentes.
- Evaluación de cuantizaciones en pipelines de CI: la metodología KLD/top-1 con `llama-perplexity --kl-divergence` es replicable para validar cuantizaciones propias antes de desplegarlas.
- Inferencia con razonamiento desactivable: útil en aplicaciones donde la latencia importa y no se necesita el modo think, desactivándolo por petición.
- Integración en aplicaciones existentes: el endpoint es compatible con el formato OpenAI, por lo que clientes y frameworks habituales pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de código.
- Prototipado de decodificación especulativa: el paquete sirve como referencia para medir el efecto de MTP con profundidad 3 frente a decodificación sin drafting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de fidelidad de cuantización (ver sección de arquitectura) y de rendimiento en AMD Ryzen AI Max+ 395 con Radeon 8060S, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 70,3 | 54,0 | -23 % | 81,2 | 67 % |
| Decode tok/s, contexto 2k | 63,3 | 53,1 | -16 % | 80,0 | 66 % |
| Decode tok/s, contexto 32k | 50,8 | 38,2 | -25 % | 65,8 | 58 % |
| Prefill tok/s, documento 1k | 1256,9 | 2319,6 | +85 % | 8611,7 | 27 % |
| Prefill tok/s, documento 2k | 1270,6 | 2550,9 | +101 % | 8475,2 | 30 % |
| Prefill tok/s, documento 8k | 1267,1 | 2715,9 | +114 % | 7739,1 | 35 % |
| Prefill tok/s, documento 16k | 1104,1 | 2494,5 | +126 % | 6936,0 | 36 % |
| Prefill tok/s, documento 32k | 940,9 | 2135,3 | +127 % | 5743,8 | 37 % |
| 4 streams, decode agregado tok/s | 137,4 | 157,3 | +14 % | 322,5 | 49 % |
| Tokens aceptados en speculative decoding | no disponible | no disponible | n/a | n/a | n/a |

Notas de metodología del autor: Loom usa MTP con profundidad 3 en las filas de un stream y llama.cpp ROCm sin drafting (no es la misma configuración en ambos motores); en 4 streams ambos van sin drafting; los valores son la mediana de 1 sesión; la máquina tenía carga (load average 3,52 al inicio y 7,85 al final sobre 32 núcleos), por lo que las cifras son un suelo y no una medición en máquina en reposo.

## Requisitos de hardware

- VRAM estimada: 22,85 GB para el fichero UD-Q4_K_XL incluido; 37,80 GB para Q8_0; 71,07 GB para BF16 en dos shards.
- GPU medidas: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (Strix Halo), con memoria unificada; es el único hardware con datos en la información proporcionada.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el paquete está orientado a AMD y al runtime Loom, aunque el GGUF subyacente es portable a otros motores.
- Cabe en GPU de consumo: sí, en Strix Halo con memoria unificada; en GPUs discretas de 24 GB el Q4_K_XL queda muy justo y las opciones más pequeñas (Q3_K_M, 17,15 GB) sacrifican fidelidad (87,70 % top-1).
- Opciones de despliegue: `loom-serve` (runtime Loom, con `--device=amdgpu://`, `--pool_backing=fixed` y opcionalmente `completion_spin_ns=4294967295`); llama.cpp ROCm como alternativa medida; otros motores GGUF (Ollama, vLLM, TGI) no están documentados en la información proporcionada.
- Latencia y throughput: decode 54,0 tok/s en prompt corto y 38,2 tok/s a 32k de contexto con Loom; prefill entre 2.135 y 2.716 tok/s; 157,3 tok/s agregados con 4 streams.
- Nota de despliegue: en hosts con memlock de 8 MiB hay que lanzar `loom-serve` mediante `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (base, vía unsloth GGUF) | 35B totales / 3B activos | no disponible | Referencia BF16 con PPL 7,0099 en wikitext-2-raw | Apache 2.0 | GGUF en Hugging Face |
| Este paquete (UD-Q4_K_XL para Loom) | 35B / 3B activos | no disponible | 96,28 % top-1 vs BF16; 54,0 tok/s decode en Strix Halo | Apache 2.0 | Paquete Loom + GGUF |
| Qwen3.5-35B-A3B-Q8_0 | 35B / 3B activos | no disponible | 97,38 % top-1 vs BF16; 37,80 GB | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-35B-A3B Q3_K_M local | 35B / 3B activos | no disponible | 87,70 % top-1 vs BF16; 17,15 GB | Apache 2.0 | GGUF generado localmente |

No se dispone de comparación con modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- El paquete está optimizado para Loom sobre AMD Strix Halo; en otras plataformas el GGUF es utilizable, pero las ventajas de prefill medidas no están verificadas.
- La cuantización UD-Q4_K_XL pierde un 3,72 % de coincidencia top-1 frente al BF16; para tareas sensibles a la fidelidad exacta conviene Q8_0 o BF16.
- La cuantización Q3_K_M local no supera el umbral de calidad del autor (87,70 % top-1) y no debería usarse en producción sin validación propia.
- Las mediciones de rendimiento se tomaron con carga en la máquina (load average hasta 7,85) y con una sola sesión; son un suelo, no un máximo.
- La comparativa Loom vs llama.cpp no usa la misma configuración de drafting en las filas de un stream (MTP activo en Loom, desactivado en llama.cpp), por lo que el margen de decode no es directamente atribuible solo al motor.
- No hay datos de sesgos, tasas de alucinación ni cobertura de idiomas en la información proporcionada; deben evaluarse sobre el modelo base Qwen3.5.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse en el repositorio de origen.
- El repositorio tiene 155 descargas y 0 likes: es un paquete de terceros con validación comunitaria escasa.
- El campo `pipeline` no está definido en la ficha de Hugging Face y los idiomas no están declarados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom
- Modelo base (GGUF de unsloth): https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

# beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La versión aquí descrita la publica el usuario beamster y está optimizada específicamente para el motor de inferencia Sushi sobre Apple Silicon (chips de la serie M). El objetivo es claro: reducir un modelo MoE de gran tamaño a un peso en GPU de en torno a 14,66 GiB, de modo que pueda ejecutarse en Macs con 24 o 32 GB de memoria unificada manteniendo una fidelidad alta respecto al modelo BF16 de referencia.

La cuantización emplea el esquema STQ (Sushi Trellis Quantization) con tasas mixtas: los expertos enrutados se comprimen a una media de 3,00 bits por peso (bpw) mediante una mezcla K2.5/K3.0/K4.0, mientras que el tronco denso y el `lm_head` se mantienen a 6,0 bpw con cuantización trellis. El resultado es un paquete que ocupa 53,08 GiB en disco (incluyendo una tabla n-gram PLE de 38,15 GiB que reside solo en SSD) y que, según el autor, cabe en un presupuesto de 18 GiB de GPU con hasta 49,5k tokens de contexto, o de 24 GiB con 468k tokens.

Es relevante ahora porque demuestra que un MoE de ~29.000 millones de parámetros reales (etiquetado comercialmente como 35B-A3B) puede servirse de forma interactiva en hardware de consumo Apple, con decodificación especulativa mediante MTP y una calidad medida en KLD frente a BF16 de aproximadamente 0,07 a 0,10 según el conjunto de evaluación. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa MTP (multi-token prediction) y torre de visión |
| Parametros totales | 28.874.354.067 (~28,9B reales según safetensors; etiquetado comercial 35B-A3B) |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con `--kv-quant 8 --mtp --mtp-head-kv-quant --vision`; 49,5k en presupuesto de 18 GiB |
| Tipos de cuantizacion | STQ PAIR1 mixto K2.5/K3.0/K4.0 (expertos, 3,00 bpw medio); STQ SPEC1 K6.0 (tronco y `lm_head`); 8-bit affine (embeddings, HC, GDN gates, PLE, MTP denso); BF16/F32 (visión, routers, norms) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa enrutada. La cuantización STQ aplica un esquema trellis por pares (`pair1-w16-v1`, ventana 16) sobre los expertos enrutados, con una distribución de 30% a K2.5, 55% a K3.0 y 15% a K4.0, ajustada mediante una alineación KL end-to-end de 2 épocas. El tronco denso y el `lm_head` usan cuantización trellis `spec1-w15` a 6,0 bpw. Los embeddings, las compuertas GDN, las proyecciones PLE y la parte densa del MTP se cuantizan a 8 bits affine con `group_size` 64/128, mientras que la torre de visión y los routers/norms se preservan en BF16/F32 sin cuantizar.

El paquete incluye una capa MTP (multi-token prediction) de tipo QSA+MoE hiperconectada, cuantizada a K3.0, que actúa como cabezal de borrador para decodificación especulativa. Además incorpora una tabla n-gram PLE de 128 fragmentos en BF16 (38,15 GiB) que se mapea desde SSD sin ocupar RAM de GPU, y un módulo opcional de razonamiento en bucle (Looped-Qwen4-35B-A3B v2.2, recurrencia pura sin LoRAs) empaquetado bajo `loop/` y desactivado por defecto. No se especifican en la información el número de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de visión: la torre de visión se conserva en BF16 y se activa con el flag `--vision`.
- Decodificación especulativa mediante capa MTP, con ganancia de velocidad en `tok/s` de decode.
- Razonamiento en bucle opcional (modo `--loop`) con recurrencia pura y control de profundidad (`--loop-depth`) y parámetros `omega`/`ref`.
- Soporte de contexto largo: hasta 1.048.576 tokens con cuantización de KV a 8 bits.
- Capacidades multilingües: no disponibles en la información.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidad de thinking mode: no disponible en la información.

## Casos de uso

- Asistente de código en local sobre Mac: gracias a su contexto de hasta 468k tokens en un presupuesto de 24 GiB y a la decodificación MTP (~250 tok/s en M5 Ultra), puede mantener conversaciones largas sobre repositorios completos sin salir del equipo.
- Análisis de documentos extensos con visión: la torre de visión preservada en BF16 permite procesar capturas, diagramas o PDFs renderizados junto con texto largo en una sola ventana de contexto.
- Prototipado de agentes multi-paso en Apple Silicon: el modelo puede ejecutarse con `sushi serve` y combinarse con bucles de razonamiento opcionales para tareas que requieren varias pasadas de reflexión.
- Inferencia privada y offline: al residir los pesos en GPU (14,66 GiB) y la tabla PLE en SSD, es apto para entornos sin conexión donde no se pueden enviar datos a la nube.
- Evaluación de cuantizaciones para investigación: los datos de KLD y top-1 agreement publicados permiten comparar el impacto de distintas tasas bpw y configuraciones de KV sobre la fidelidad del modelo.
- Servicio de chat interactivo en Mac de 32 GB: con 24 GiB de presupuesto y contexto de 468k tokens, puede atender conversaciones multi-turno con baja latencia de primer token (~0,6 s en 4k).
- Generación de texto por lotes en estaciones de trabajo Apple: el prefill de ~7.000 tok/s permite procesar prompts largos de forma eficiente en hardware de consumo.

## Benchmarks y rendimiento

Calidad (KLD frente a referencia BF16, medido con `sushi kld compare`, `--kv-quant off --qwen-gdn 32 --no-mtp --ctx-size 8192`):

| Fixture | KLD medio (to-EOS) | Top-1 agreement |
|---|---:|---:|
| `8cat` (16×512) | 0,099802 (0,103756 completo) | 90,78% |
| `code8-prose8` (16×512) | 0,069216 (0,070166 completo) | 92,28% |
| `8cat` en serving kv8 | 0,103204 | 90,76% |
| `code8-prose8` en serving kv8 | 0,069797 | 92,26% |

Throughput (`sushi bench`, Apple Silicon M5 Ultra 256 GB, `--mtp --kv-quant 8 --mtp-head-kv-quant`):

| Contexto | Prefill (tok/s) | TTFT | Decode (tok/s, MTP) |
|---|---:|---:|---:|
| 4k | 7.159 | 0,61 s | 252,1 |
| 8k | 6.979 | 0,64 s | 268,4 |
| 16k | 6.906 | 1,24 s | 234,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos residentes en GPU: 14,66 GiB (11,40 GiB expertos enrutados + 2,27 GiB tronco/`lm_head`/embeddings + 442,4 MiB MTP + 576,1 MiB visión).
- Factura total del modelo: 16,15 GiB incluyendo arenas y márgenes medidos.
- Cabe en Mac de 24 GB con contexto de 49,5k tokens en un presupuesto de 18 GiB.
- Cabe en Mac de 32 GB con contexto de 468k tokens en un presupuesto de 24 GiB.
- Contexto completo de 1M tokens: 32,08 GiB de GPU (33,08 GiB sin `--mtp-head-kv-quant`).
- Disco: 53,08 GiB (14,93 GiB de pesos + 38,15 GiB de fragmentos n-gram PLE solo en SSD).
- GPU recomendadas: Apple Silicon de la serie M; el benchmark se ejecutó en M5 Ultra de 256 GB. No se indican requisitos para GPU NVIDIA.
- Despliegue: motor Sushi (`sushi serve`, `sushi bench`, `sushi memory-bill`, `sushi kld compare`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,61 a 1,24 s según contexto; decode de 234,8 a 268,4 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-3bpw | ~28,9B reales (MoE) | Hasta 1M | STQ 3,00 bpw medio | Apache 2.0 | Hugging Face (MLX/Sushi) |
| Qwen/Qwen4-35B-A3B (BF16) | ~28,9B reales (MoE) | No disponible | BF16 | Apache 2.0 | Hugging Face |
| sliderforthewin/Looped-Qwen4-35B-A3B | Derivado del mismo base | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de benchmarks.

## Limitaciones y advertencias

- La cuantización a 3,00 bpw medio introduce degradación medible: KLD de ~0,07 a ~0,10 y top-1 agreement de ~90,8% a ~92,3% frente a BF16, lo que implica divergencias en generación libre.
- El modelo está diseñado para el motor Sushi y el stack MLX; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI.
- La tabla n-gram PLE de 38,15 GiB requiere SSD con mmap y fragmentación; el rendimiento depende de la velocidad del almacenamiento.
- El modo de razonamiento en bucle está desactivado por defecto y su activación altera el comportamiento respecto al modelo base.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones idiomáticas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la fidelidad del modelo cuantizado en dominios especializados.
- El etiquetado "35B-A3B" no coincide con los 28,87B reales de safetensors; conviene verificar los parámetros activos antes de dimensionar infraestructura.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan validar capacidades fuera del conjunto de evaluación KLD del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Sushi: https://github.com/beamivalice/sushi
- Módulo de razonamiento en bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B

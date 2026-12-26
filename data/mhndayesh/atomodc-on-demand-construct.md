# mhndayesh/AtomODC-on-demand-construct

## Resumen

Atom ODC (On-Demand Layer Construction) es un modelo de lenguaje de 360 millones de parámetros desarrollado por Mohannad Ayesh (usuario `mhndayesh`) como prueba de concepto de una arquitectura que desacopla el almacenamiento persistente de pesos de la computación transitoria de capas. En lugar de mantener las 32 capas del transformer cargadas en memoria de GPU, el modelo almacena tres bloques constructivos compartidos de pequeño tamaño más "recetas" por capa, y reconstruye una capa cada vez durante la inferencia, disolviéndola antes de pasar a la siguiente.

El proyecto se publica en diciembre de 2026 bajo una licencia propia (MITNC-1.0, etiquetada como `other` en Hugging Face) y se distribuye como checkpoint PyTorch en BF16 (169,6 MiB por archivo) junto con pesos de 500M tokens como referencia previa. Su relevancia radica en la reducción de huella de memoria: según la documentación del autor, el cuerpo de 32 capas ocupa 79 MiB frente a los 600 MiB de un modelo denso equivalente (7,56× menos) sin cuantización, y la inferencia solo retiene 0 o 1 capa en VRAM.

Se trata explícitamente de un estudio de arquitectura y sistemas, no de un modelo de producción: el autor indica que fue entrenado con 3B tokens y recomienda evaluarlo como PoC arquitectónico, comparándolo con la magnitud de entrenamiento de SmolLM2-360M (4.000B tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con On-Demand Layer Construction (ODC): 32 capas construidas bajo demanda a partir de 3 bloques compartidos; motor de inferencia de dos regímenes (grafo GPU vectorial y kernel fundido) |
| Parametros totales | 360M (denominación del modelo; el repo ocupa 0,7 GB en total) |
| Parametros activos | No aplica (no es MoE en el sentido convencional; los pesos compartidos se usan capa a capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se publican checkpoints cuantizados; el modelo se distribuye en BF16 puro y la documentación menciona que se puede apilar cuantización adicionalmente. En benchmarks internos se usa KV cache en FP8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MITNC-1.0 (etiquetada como `other` en Hugging Face, con enlace a archivo LICENSE) |
| Formato de pesos | PyTorch (`.pt`), BF16; checkpoints de 169,6 MiB por archivo |

## Arquitectura y entrenamiento

La innovación central es la construcción bajo demanda de capas: el modelo no almacena 32 capas independientes, sino 3 bloques constructivos compartidos (56,25 MiB de "Master Bases" en total) más recetas ligeras por capa. Durante la inferencia se materializa una única capa (18,75 MiB), se ejecuta sobre el *batch* completo y se sobrescribe para la capa siguiente. El motor selecciona automáticamente entre dos regímenes: uno vectorial para lotes pequeños (B ≤ 8 con kernel fundido, B ≤ 32 sin fundir) con 0,0 MiB de capas densas materializadas, y otro con un único kernel fundido GPU para lotes mayores (`atom_odc_fused_hip.py` sobre AMD RDNA4 vía `hiprtc` y `atom_odc_fused_triton.py` sobre NVIDIA CUDA), que desempaqueta una capa en 330 µs (6,8× más rápido que PyTorch eager) y ejecuta GEMM sobre Tensor Cores/WMMA.

El entrenamiento se realizó desde cero (`from-scratch`) con 3B tokens en dos etapas: un checkpoint base (5-Domain Val PPL = 5,623; OpenCode = 1,928; OpenMath = 2,385) y un ajuste supervisado de chat en formato ChatML descrito como "refusal-free" (Chat-Val PPL = 3,244). También existen instantáneas previas de 500M tokens (base y chat SFT). No se informa de la composición detallada del dataset ni del uso de RLHF o DPO. El proyecto incluye kernels personalizados para CUDA, HIP/ROCm y Triton, con caída a PyTorch estándar o CPU.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation` y modo chat en formato ChatML.
- Ajuste SFT "refusal-free": el checkpoint de chat está entrenado para no rechazar peticiones, según la descripción del autor.
- Señales cualitativas de capacidades de código y matemáticas en los checkpoints base, medidas solo mediante perplejidad por dominio (OpenCode, OpenMath).
- Ejecución en GPU NVIDIA (CUDA, Triton) y AMD (ROCm, HIP, RDNA4), con respaldo en PyTorch/CPU.
- Inferencia por lotes con dos regímenes automáticos según el tamaño de batch.
- Decodificación de chat mediante el script incluido `run_chat.py`.

No se documenta soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Investigación arquitectónica en memoria: servir como banco de pruebas para validar la hipótesis de que la construcción de capas bajo demanda reduce la VRAM ocupada en modelos transformer sin cuantización, comparando los dos regímenes del motor de inferencia.
- Experimentación académica con checkpoints ligeros: el checkpoint de chat (169,6 MiB) permite ejecutar inferencia en un portátil o GPU de gama media con un `pip install` y dos comandos, útil para docencia y prototipado de pipelines de generación.
- Desarrollo de kernels GPU personalizados: los kernels Triton (NVIDIA) y HIP (AMD RDNA4) sirven como referencia para el desarrollo de operaciones fundidas de desempaquetado de pesos y GEMM sobre Tensor Cores/WMMA.
- Pruebas de concurrencia y throughput en un solo dispositivo: la documentación reporta escenarios con 2.048 usuarios simultáneos en una GPU de 16 GB (13.700+ tok/s a 0,425 GiB) y 3.584 usuarios con KV en FP8 (11.137 tok/s), útiles como base de benchmarks de sistemas de servicio.
- Base para estudios de escalado teórico: las proyecciones del autor (modelo de 35B a ~9 GiB; 250B a ~60 GiB) permiten diseñar experimentos de validación de escalado en GPUs de consumo de 16–24 GB o en una sola GPU de 80–96 GB.
- Punto de partida para ajuste fino educativo en inglés: al partir de pesos BF16 y una implementación PyTorch simple, se puede reentrenar SFT sobre dominios concretos para validar las recetas de capas compartidas.

## Benchmarks y rendimiento

Los datos disponibles son perplejidades y métricas de sistemas publicadas por el autor; no hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Metrica | Valor |
|---|---|
| 5-Domain Val PPL (checkpoint base) | 5,623 |
| OpenCode PPL | 1,928 |
| OpenMath PPL | 2,385 |
| Chat-Val PPL (checkpoint chat SFT) | 3,244 |
| Tamaño de cuerpo de 32 capas (BF16) | 79 MiB frente a 600 MiB de un denso de 360M (7,56×) |
| Tamaño total de archivo con embeddings | 170 MiB frente a 690 MiB (4,07×) |
| Capas retenidas en GPU | 0 a 1 (0–19 MiB) |
| Desempaquetado de una capa | 330 µs (6,8× más rápido que PyTorch eager) |
| Regime 1 (B ≤ 8): throughput y VRAM | 76,0 tok/s a 0,425 GiB |
| 2.048 usuarios simultáneos (BF16 KV) | Ejecución correcta a 13.700+ tok/s (OOM en el modelo denso de referencia) |
| 3.584 usuarios con KV en FP8 | 11.137 tok/s frente a 5.865 tok/s del denso (1,9×) |
| Master Bases compartidas | 56,25 MiB, caben en caché L3 de 64 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en disco de 169,6 MiB; en ejecución, según el autor el modelo retiene 0 o 1 capa (0–19 MiB) además de las Master Bases compartidas (56,25 MiB) y la KV cache, que escala con los usuarios concurrentes.
- GPU recomendadas: el autor reporta pruebas en AMD RDNA4 (ROCm/hiprtc) y en NVIDIA CUDA (Triton); la documentación menciona una GPU única de 16 GB como entorno de prueba del PoC.
- GPU de consumo: con 169,6 MiB de checkpoint y hasta 1 capa materializada de 19 MiB, cabe con holgura en cualquier GPU de consumo, con respaldo en CPU/PyTorch.
- Opciones de despliegue: implementación propia en PyTorch con `run_chat.py` y kernels Triton/HIP; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 76,0 tok/s en régimen vectorial (B ≤ 8, 0,425 GiB), 13.700+ tok/s con 2.048 usuarios y 11.137 tok/s con 3.584 usuarios (KV FP8) según la comparativa del autor; el desempaquetado de una capa tarda 330 µs.
- Proyecciones teóricas del autor (no verificadas en producción): 35B a ~9 GiB y 250B a ~60 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom ODC (360M) | 360M (cuerpo de 79 MiB) | No disponible | PPL 5,623 base / 3,244 chat; 13.700+ tok/s con 2.048 usuarios | MITNC-1.0 (`other`) | Hugging Face, PyTorch |
| SmolLM2-360M | 360M | 2.048 tokens (referencia pública) | Mencionado como referencia de entrenamiento (4.000B tokens frente a 3B) | Apache 2.0 | Hugging Face |
| Denso de 360M equivalente | 360M (600 MiB en BF16) | No disponible | OOM a 2.048 usuarios; 5.865 tok/s con 3.584 usuarios (FP8 KV) | No aplica | Comparativa interna del autor |

No hay resultados de benchmarks estándar para Atom ODC que permitan comparar calidad con SmolLM2-360M u otros modelos de 360M.

## Limitaciones y advertencias

- Es una prueba de concepto arquitectónica, no un modelo de producción: entrenado con solo 3B tokens frente a los 4.000B tokens de referencia de un 360M convencional, con calidad esperablemente muy limitada.
- Solo inglés; no se documenta soporte multilingüe.
- Los checkpoints de chat se describen como "refusal-free", lo que implica ausencia de mecanismos de rechazo ante peticiones dañinas o inapropiadas en producción.
- No hay resultados publicados en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se puede validar la calidad más allá de las perplejidades del autor.
- La licencia MITNC-1.0 es una licencia propia etiquetada como `other` en Hugging Face; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- Las cifras de ahorro de memoria y las proyecciones a 35B/250B son medidas o proyecciones del autor, no verificadas de forma independiente; la proyección a escala grande es explícitamente teórica.
- El rendimiento depende fuertemente de kernels personalizados (Triton/HIP); en ausencia de ellos cae a PyTorch estándar, con menor velocidad.
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- Riesgo de alucinación elevado por el tamaño reducido y el ajuste sin rechazos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/AtomODC-on-demand-construct
- Repositorio GitHub: https://github.com/mhndayesh/AtomODM-on-demand-construct
- Paper (PDF, ODC Architecture v1.3): https://huggingface.co/mhndayesh/AtomODC-on-demand-construct/resolve/main/docs/ODC_Architecture_Paper.pdf
- Licencia: https://huggingface.co/mhndayesh/AtomODC-on-demand-construct/blob/main/LICENSE
- Video explicativo (MP4): https://huggingface.co/mhndayesh/AtomODC-on-demand-construct/resolve/main/assets/atom_on_demand_explainer.mp4

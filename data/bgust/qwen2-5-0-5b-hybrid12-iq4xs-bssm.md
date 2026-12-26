# BGUST/qwen2.5-0.5b-hybrid12-iq4xs-bssm

## Resumen

`BGUST/qwen2.5-0.5b-hybrid12-iq4xs-bssm` es un checkpoint derivado de Qwen2.5-0.5B-Instruct en el que las capas de atención del transformer original se sustituyen por una arquitectura híbrida 1:2 que combina capas Mamba-2 (SSM, state space model) con atención GQA de ventana deslizante (GQA-SWA). El autor, BGUST, lo ha destilado mediante un proceso propio de tres etapas MOHAWK implementado en Rust y lo ha cuantizado a IQ4_XS (4,25 bpw) con matriz de importancia (`imatrix`), obteniendo un fichero de 290,9 MiB en formato `.bssm`.

El objetivo declarado es la inferencia local con memoria de estado recurrente constante O(1): en lugar de una caché KV que crece con la longitud de la secuencia, el motor `bgustssm` mantiene un arena de estado de 8,62 MiB independiente del número de tokens. Esto permite ejecutar el modelo tanto en CPU con AVX-512 como en GPU CUDA `sm_89` o en modo heterogéneo GPU/CPU, sin dependencias de Python. Con 0,5B parámetros de base es un modelo muy pequeño, pensado para despliegue en portátiles y entornos con recursos limitados más que para tareas de razonamiento complejo.

Es relevante ahora porque combina tres tendencias activas: híbridos SSM/atención como alternativa a la caché KV, cuantización de baja precisión con imatrix, y motores de inferencia nativos en Rust orientados a "local-first". Sin embargo, el ecosistema es propietario del autor: la librería `bgustssm` no es compatible con llama.cpp, vLLM ni Transformers, lo que condiciona fuertemente su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 1:2 Mamba-2 (SSM) + GQA con sliding-window attention; derivada de Qwen2.5-0.5B-Instruct |
| Parametros totales | ~0,5B (heredados del modelo base Qwen2.5-0.5B-Instruct; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con `imatrix` (4,25 bpw); se menciona como referencia Q8_0 (8,50 bpw) en la comparativa interna |
| Idiomas soportados | inglés y español (etiquetas `en`, `es`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bssm` (formato nativo de `bgustssm`) + `tokenizer.json` |

Otros datos del repositorio: 327 tensores, tamaño de repo 0,3 GB, fichero de pesos de 290,9 MiB, librería `bgustssm`, pipeline `text-generation`.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct` y lo transforma en un híbrido con proporción 1:2 entre capas Mamba-2 y capas de atención GQA con ventana deslizante (GQA-SWA). La model card menciona además la etiqueta `mohawk` y afirma que la destilación se realizó con "MOHAWK 3-stage progressive distillation" en Rust puro (`bgusttrainer` / Burn Wgpu), sin dependencias de runtime de Python. Se referencia el paper arXiv:2408.10189 como base del enfoque de destilación. No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO posteriores a la destilación.

La innovación técnica principal es la memoria de estado recurrente constante: los benchmarks de la model card reportan `state_memory_constant: true` y un arena de estado de 8,62 MiB tanto antes como después de 128 pasos de decodificación en modo CUDA resident, y de 14,70 MiB en modo split heterogéneo 16G/8C. La cuantización usa IQ4_XS con una matriz de importancia que el autor describe como "zero-leakage imatrix". El formato `.bssm` incluye cabecera y checksums CRC32 de los 327 tensores, verificables con el subcomando `inspect` del motor.

## Capacidades

- Generación de texto en inglés y español, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico e instrucciones de un solo turno, limitado por el tamaño de 0,5B parámetros.
- Capacidad de código y matemáticas: no documentada explícitamente en la model card; por herencia del base es previsible un nivel bajo, pero no hay evaluación publicada.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tamaño del modelo y la ausencia de evaluaciones lo hacen poco probable en la práctica.
- Capacidades multilingües: etiquetado solo en inglés y español; la etiqueta de Hugging Face incluye `ar`, pero la model card y el campo `language` solo declaran `en` y `es`.
- Capacidad especial: estado recurrente O(1) con memoria constante independiente de la longitud de la secuencia, más ejecución heterogénea GPU/CPU con reparto de capas (`--gpu-layers`).
- Sin visión ni audio: no se mencionan.

## Casos de uso

- Inferencia local en portátiles sin GPU: el modelo corre en CPU con AVX-512 a 64,52 tok/s sobre Ryzen 5 8645HS, con 0 MiB de VRAM, lo que lo hace apto para asistentes de texto offline en equipos sin tarjeta gráfica dedicada.
- Despliegue en GPU de gama media-consumo: en una RTX 4050 Laptop (6 GiB, `sm_89`) ocupa 290,3 MiB de VRAM en pesos y alcanza 145,89 tok/s, dejando casi toda la memoria libre para otras tareas.
- Aplicaciones con memoria acotada y secuencias largas: al mantener un arena de estado constante de 8,62 MiB, es adecuado para escenarios donde la caché KV crecería de forma problemática en un 0,5B convencional, aunque el contexto máximo real no está documentado.
- Generación de texto en español o inglés en pipelines Rust: al no requerir Python, se integra como librería o binario en servicios backend escritos en Rust sin añadir un runtime de ML.
- Reparto heterogéneo en equipos con poca VRAM: el modo `--gpu-layers 16` mantiene 143,4 MiB en GPU y el resto en CPU a 87,18 tok/s, útil en máquinas donde el modelo completo no cabe en GPU junto con otras cargas.
- Prototipado e investigación sobre híbridos SSM/atención: sirve como referencia reproducible de destilación MOHAWK y cuantización IQ4_XS con métricas de perplejidad y acuerdo top-1/top-5 frente a un baseline Q8_0.
- Verificación de integridad en entornos controlados: los checksums CRC32 de los 327 tensores permiten auditar la integridad del fichero de pesos antes de desplegarlo.

## Benchmarks y rendimiento

La model card publica métricas de calidad de destilación y de ejecución, no benchmarks estándar tipo MMLU, HumanEval o GSM8K.

Calidad de destilación y cuantización:

| Arquitectura / checkpoint | Cuantización | Tamano en disco | PPL | Top-1 agree | Top-5 agree | Arena O(1) | Estado |
|---|---|---:|---:|---:|---:|---:|---|
| Pure Mamba-2 (SmolLM2-135M v3) | Q8_0 | 190,0 MB | 504,93 | 31,7% | 58,5% | 2,50 MiB | Baseline |
| Hybrid 1:8 GQA-SWA (SmolLM2-135M, sin L0 anchor) | Q8_0 | 193,2 MB | 358,57 (-29,0%) | 35,2% | 62,1% | 4,75 MiB | 5/5 PASS |
| Hybrid 1:2 GQA-SWA (Qwen2.5-0.5B, referencia Q8_0) | Q8_0 (8,50 bpw) | 549,6 MiB | 13,45 (-96,2%) | 74,1% | 95,7% | 8,62 MiB | 5/5 PASS |
| `qwen2.5-0.5b-hybrid12-iq4xs.bssm` (este repo) | IQ4_XS + imatrix (4,25 bpw) | 290,9 MiB | 16,72 | 74,1% | 95,7% | 8,62 MiB | 5/5 PASS |

Rendimiento de ejecución del checkpoint (Ryzen 5 8645HS + RTX 4050 Laptop, 128 pasos):

| Modo | Tiempo (128 tok) | Latencia/token | Throughput | VRAM pesos | Arena O(1) |
|---|---:|---:|---:|---:|---:|
| CUDA `sm_89` residente | 0,877 s | 6,85 ms | 145,89 tok/s | 290,3 MiB | 8,62 MiB |
| Split heterogéneo 16G/8C | 1,468 s | 11,47 ms | 87,18 tok/s | 143,4 MiB | 14,70 MiB |
| CPU AVX-512 puro | 1,984 s | 15,50 ms | 64,52 tok/s | 0 MiB | 8,62 MiB |

La model card incluye también una tabla de referencia del motor con Phi-3.5-mini 3,8B Q4_0 (2,38 GiB), no relacionada con este checkpoint, que reporta 29,56 tok/s en CUDA residente y 11,88 tok/s con split 16/16.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 290,3 MiB en modo CUDA residente; 143,4 MiB en split 16G/8C; 0 MiB en CPU puro.
- Memoria de estado: 8,62 MiB en modo CUDA y CPU; 14,70 MiB en split heterogéneo. Es constante con la longitud de secuencia según las mediciones del autor.
- GPU validadas: NVIDIA GeForce RTX 4050 Laptop (6 GiB GDDR6, `sm_89`, CUDA 13.5). El motor compila con `--features cuda` y es compatible con CUDA Toolkit; otras GPU no están documentadas.
- Cabe holgadamente en cualquier GPU consumer con compute capability `sm_89`: el consumo de pesos es inferior a 0,3 GiB. No hay datos para arquitecturas anteriores a Ada.
- CPU: requiere AVX-512F/VNNI/BF16 para el camino optimizado; existe fallback escalar. Validado en AMD Ryzen 5 8645HS (6C/12T, 14 GiB DDR5).
- Opciones de despliegue: exclusivamente el motor `bgustssm` (binario Rust vía `cargo install bgustssm`, crate en crates.io, engine en GitHub). No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput conocidos: 6,85 ms/token y 145,89 tok/s en CUDA residente; 11,47 ms/token y 87,18 tok/s en split; 15,50 ms/token y 64,52 tok/s en CPU AVX-512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|---|
| `BGUST/qwen2.5-0.5b-hybrid12-iq4xs-bssm` | ~0,5B | no disponible | IQ4_XS, 290,9 MiB | Apache-2.0 | Solo `bgustssm` (formato `.bssm`) | PPL 16,72; top-1 74,1%; top-5 95,7% (vs. base Q8_0); 64-146 tok/s |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,49B | 32K (según especificaciones públicas de Qwen2.5) | GGUF, safetensors y otros | Apache-2.0 | Amplia: Transformers, llama.cpp, vLLM, Ollama | no disponible en la información proporcionada |
| SmolLM2-135M (v3) | 135M | no disponible | Q8_0, ~190 MB | Apache-2.0 | Amplia: llama.cpp, Transformers | PPL 504,93 en modo Mamba-2 puro; 358,57 en híbrido 1:8 GQA-SWA (datos de la model card del autor) |

La comparación directa con el modelo base es la más informativa: la versión híbrida cuantizada a 4,25 bpw conserva el acuerdo top-1 (74,1%) y top-5 (95,7%) de la referencia Q8_0, con una perplejidad de 16,72 frente a 13,45 y un tamaño un 47% menor (290,9 frente a 549,6 MiB). El precio es la pérdida de compatibilidad con el ecosistema estándar de inferencia.

## Limitaciones y advertencias

- Ecosistema cerrado: los pesos en formato `.bssm` solo se cargan con el motor `bgustssm`. No hay conversión documentada a GGUF ni soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Contexto desconocido: la longitud máxima de contexto no se documenta, por lo que no se puede garantizar el comportamiento con secuencias largas pese a la memoria de estado constante.
- Tamaño pequeño: con ~0,5B parámetros, el riesgo de alucinación y de errores en razonamiento, código y matemáticas es alto; no hay benchmarks estándar que lo cuantifiquen.
- Destilación y cuantización agresivas: la perplejidad empeora de 13,45 a 16,72 respecto a la referencia Q8_0, y la destilación MOHAWK no está validada de forma independiente.
- Idiomas: solo se declaran inglés y español; la etiqueta `ar` de Hugging Face no aparece en la model card y no hay evaluación multilingüe.
- Trazabilidad de las métricas: todos los benchmarks proceden del propio autor, en un único equipo de referencia (Ryzen 5 8645HS + RTX 4050 Laptop) y con herramienta propia; no hay reproducciones externas.
- Licencia: Apache-2.0, permisiva para uso comercial, pero hereda las condiciones del modelo base Qwen2.5-0.5B-Instruct, también Apache-2.0.
- Madurez: repositorio creado el 26 de diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado y sin validación de la comunidad.
- Dependencia de hardware: el camino rápido en CPU exige AVX-512F/VNNI/BF16; el soporte CUDA está probado solo en `sm_89`.
- La model card no documenta tool calling, modo thinking ni capacidades de agente; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BGUST/qwen2.5-0.5b-hybrid12-iq4xs-bssm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Motor de inferencia en GitHub: https://github.com/B-GUST/bgustssm
- Crate en crates.io: https://crates.io/crates/bgustssm
- Ecosistema: https://github.com/B-GUST/bgustecosystem
- Documentación: https://bgustops.com/docs
- Paper de referencia citado en los tags: https://arxiv.org/abs/2408.10189

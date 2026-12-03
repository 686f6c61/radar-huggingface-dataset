# Counfield/Collisum-Engine-Qwen3.8-27B-CSQ-2bit

## Resumen

Collisum-Engine-Qwen3.8-27B-CSQ-2bit es una compresión de bajas precisiones del modelo base Qwen/Qwen3.8-27B (27,78 mil millones de parámetros), desarrollada por Counfield mediante su método propietario CSQ (Collisum Shell Quantization). El objetivo es claro: hacer que un modelo de clase 27B quepa y funcione en una única GPU de 8 GB de VRAM, algo imposible en BF16 (55,56 GB) y muy difícil incluso con cuantizaciones convencionales de 4 bits. El checkpoint resultante ocupa 9,79 GB en disco (~2,82 bits por peso) y mide un pico de VRAM de 5,54–6,21 GiB en una RTX 2060 SUPER de 8 GB.

La relevancia de esta ficha no está solo en la compresión, sino en el ecosistema que la acompaña: el repositorio incluye `rust_infer/`, un motor de inferencia en Rust + NVRTC/CUDA sin PyTorch ni runtime de Python, con kernels CUDA fusionados compilados en tiempo de arranque, caché KV acotada O(1) mediante Attention Sink + ventana deslizante y un servidor HTTP compatible con OpenAI. Es, por tanto, una propuesta de despliegue edge para modelos grandes, no solo un fichero de pesos.

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas (48 de atención lineal + 16 de atención completa). CSQ preserva las capas de atención completa a mayor precisión (Q3), el `lm_head` en Q4 y los embeddings en FP16, mientras comprime el núcleo lineal a 2,0 bits. El autor declara una retención del 96,65 % en el benchmark combinado MC-400 frente al original BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (48 de atención lineal + 16 de atención completa), derivado de Qwen3.8-27B |
| Parametros totales | 27,78 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana nominal; la caché KV está acotada a 4 tokens sink + 2048 tokens recientes (`--kv-window 2048`) |
| Tipos de cuantizacion | CSQ 2,0 bits en pesos lineales del núcleo; Q3 en atención completa; Q4 en `lm_head`; FP16 en embeddings; ~2,82 bpw total |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | `other` / `base-model-license` (licencia del modelo base Qwen) |
| Formato de pesos | Safetensors cuantizados CSQ (checkpoint de 9,79 GB); motor propio `csq-infer` en Rust + CUDA |
| Tamano del checkpoint | 9,79 GB (9,12 GiB), ~5,7× menor que BF16 |
| VRAM pico medida | 5,54–6,21 GiB |
| Tiempo de carga en frío | 6,3–7,3 s en GPU de 8 GB |
| Caché KV | 65,1 MiB fijos con `--kv-window 2048` (INT8 ring buffer) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer híbrido con 64 capas: 48 capas de atención lineal (con mecanismo gated delta net según los kernels descritos) y 16 capas de atención completa. CSQ no reentrena el modelo; comprime los pesos del checkpoint BF16 original aplicando cuantización de bajo bit con una transformación Walsh-Hadamard de bloque 256 (`rht_h256_f16`) antes de la cuantización, técnica habitual para reducir outliers y mejorar la calidad en regímenes de 2 bits. Las capas críticas se mantienen a mayor precisión: atención completa en Q3, `lm_head` en Q4 y embeddings en FP16.

El motor de inferencia `rust_infer/` es una pieza técnica destacable por sí misma: decodificación exclusiva en Rust sobre `libcuda.so` y `libnvrtc.so`, sin PyTorch, sin Python en tiempo de ejecución y sin cabeceras del CUDA Toolkit. Compila los kernels CUDA C++ en el arranque vía NVRTC, incluyendo `csq_matvec_f16`/`csq_matmul_f16` con LUT compartida y flips de bit de signo sin ramas, `q3_matvec_f16`, `q4_matvec_f16_to_f32`, `conv1d_silu_f16` + `gated_deltanet_f32` fusionados (1,4 ms en las 48 capas lineales) y `sdpa_gated_i8`. El planificador de colocación consciente de VRAM fija tantas capas como permite la memoria libre (hasta 64/64 + `lm_head` en una GPU de 8 GB limpia; 57–62/64 con compositor de escritorio activo) y solapa el streaming desde host pinned en un stream de copia dedicado.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si CSQ aplicó calibración, RLHF o DPO. La model card no documenta el proceso de calibración de la cuantización.

## Capacidades

- Generación de texto en inglés y turco, con soporte declarado para ambos idiomas en la model card.
- Razonamiento de opción múltiple: los benchmarks MMLU-200 y ARC-Challenge-200 muestran capacidad de resolución de preguntas de conocimiento y razonamiento científico.
- Modelado de lenguaje bilingüe: perplejidad medida en conjuntos held-out en turco (5,46) e inglés (11,04).
- Servidor HTTP compatible con OpenAI con streaming SSE (`--serve`), integrable con clientes SDK estándar, OpenCode y `curl`.
- Inferencia de decodificación exclusiva sin dependencias de Python ni PyTorch, apta para entornos embebidos.
- Caché KV acotada que permite sesiones largas sin crecimiento de VRAM, a costa de limitar el recall a los 4 tokens sink más los 2048 recientes.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 8 GB: el modelo cabe en una RTX 2060 SUPER con 5,54–6,21 GiB de pico, lo que permite ejecutar un modelo de 27B en hardware de gama media sin cuantización adicional ni offloading manual.
- Asistentes bilingües inglés-turco en producción: la perplejidad held-out en turco (5,46) es notablemente baja y el modelo está declarado para ambos idiomas, adecuado para atención al cliente o generación de contenido en turco.
- Servicio local compatible con OpenAI: el servidor SSE integrado permite conectar clientes existentes (SDKs, OpenCode, `curl`) sin adaptar el código de la aplicación, útil para prototipado y despliegue en entornos aislados.
- Evaluación de cuantización de bajo bit: el repositorio incluye el benchmark 1:1 BF16 vs CSQ con retención del 96,65 %, útil para investigadores que quieran reproducir o comparar métodos de compresión a 2 bits.
- Procesamiento por lotes en edge: el motor Rust sin Python reduce el consumo de recursos del sistema y el tiempo de arranque (6,3–7,3 s), adecuado para pipelines de generación en dispositivos con recursos limitados.
- Razonamiento de opción múltiple y tareas de conocimiento: con 86,5 % en el combinado MC-400, sirve para clasificación, respuesta a preguntas de conocimiento y evaluación automática en entornos con restricciones de memoria.
- Sesiones conversacionales largas con VRAM fija: la caché KV acotada a 65,1 MiB permite mantener conversaciones de muchas vueltas sin crecimiento de memoria, aunque con recall limitado a la ventana reciente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`). Comparan CSQ frente al original BF16 en suites 1:1 estratificadas.

| Benchmark | Métrica | CSQ | BF16 original | Retención |
|---|---|---|---|---|
| MMLU-200 (1:1) | Accuracy | 78,50 % | 82,50 % | 95,15 % |
| ARC-Challenge-200 (1:1) | Accuracy | 94,50 % | 96,50 % | 97,93 % |
| Combinado MC-400 | Accuracy | 86,50 % | 89,50 % | 96,65 % |
| Held-out TR (8×512) | Perplejidad | 5,4643 | no disponible | no disponible |
| Held-out EN (8×512) | Perplejidad | 11,0417 | no disponible | no disponible |
| Held-out combinado (16×512) | Perplejidad | 7,7676 | 6,34 | +22,5 % |

Además, el autor declara un 92,0 % de acuerdo exacto de elección (368/400) con el original BF16.

Rendimiento del motor `csq-infer` en RTX 2060 SUPER 8 GB con PCIe 3.0 ×4:

| Métrica | Valor |
|---|---|
| Velocidad de decodificación | 1,9–3,05 tok/s |
| Cómputo puro de capas GPU | 61,3 ms/tok (~16 tok/s de techo de cómputo GPU) |
| Prefill | 25–33 tok/s |
| Carga en frío | 6,3–7,3 s |
| VRAM pico | 5,54–6,21 GiB |
| Caché KV | 65,1 MiB fijos |

## Requisitos de hardware

- VRAM estimada para inferencia: 5,54 GiB en evaluación y 5,69–6,21 GiB en el motor Rust+CUDA, medidos en una RTX 2060 SUPER de 8 GB.
- GPU recomendadas: el autor valida en RTX 2060 SUPER 8 GB; cualquier GPU con al menos 6–7 GB libres debería ser suficiente según las cifras declaradas. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB. Con compositor de escritorio activo el planificador fija 57–62 de 64 capas, lo que implica streaming parcial desde host.
- Opciones de despliegue: motor propio `csq-infer` en Rust + NVRTC/CUDA (recomendado, sin PyTorch), con servidor HTTP compatible con OpenAI (`--serve`) y streaming SSE. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato CSQ es propietario.
- Latencia y throughput: 1,9–3,05 tok/s de decodificación en la configuración medida; techo de cómputo GPU de ~16 tok/s y prefill de 25–33 tok/s. El cuello de botella declarado es el streaming de capas desde host pinned por PCIe 3.0 ×4.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación se limita a métricas estructurales frente al modelo base y a cuantizaciones convencionales, sin cifras de rendimiento de terceros.

| Modelo | Parámetros | Contexto | Formato / precisión | VRAM estimada | Licencia |
|---|---|---|---|---|---|
| Collisum-Engine-Qwen3.8-27B-CSQ-2bit | 27,78B | Ventana KV de 2048 + 4 sink | CSQ ~2,82 bpw | 5,54–6,21 GiB | base-model-license |
| Qwen/Qwen3.8-27B (BF16) | 27,78B | No disponible | BF16 (55,56 GB) | No disponible; no cabe en 8 GB | base-model-license |
| Cuantización convencional de 4 bits (referencia genérica) | 27,78B | No disponible | ~4 bpw | No disponible en esta información | depende del formato |

No se han publicado resultados de benchmarks comparativos con modelos de la competencia en la información disponible.

## Limitaciones y advertencias

- Licencia `other` con nombre `base-model-license`: hereda las restricciones del modelo base Qwen. Es imprescindible revisar los términos de Qwen antes de cualquier uso comercial.
- El recall de contexto está estrictamente acotado: la caché KV fija 4 tokens sink más 2048 tokens recientes. No es recall de contexto ilimitado y las conversaciones largas pierden información fuera de esa ventana.
- Los benchmarks son declarados por el autor con `verified: false` y usan suites personalizadas de 200 y 400 ejemplos, no los benchmarks estándar completos. La retención del 96,65 % debe interpretarse con cautela.
- La perplejidad held-out combinada empeora un 22,5 % frente al BF16 (6,34 → 7,77), lo que indica degradación medible en modelado de lenguaje pese a la buena retención en opción múltiple.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Idiomas limitados a inglés y turco según la model card; el rendimiento en castellano no está documentado.
- El formato CSQ es propietario y el motor de inferencia es propio: no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y obliga a usar `rust_infer/`.
- El throughput es bajo (1,9–3,05 tok/s en la configuración medida), adecuado para uso interactivo ligero pero no para cargas de alta concurrencia.
- El rendimiento depende del ancho de banda PCIe: con PCIe 3.0 ×4 el streaming de capas es el cuello de botella; no se documentan cifras con PCIe 4.0/5.0.
- El repositorio tiene 542 descargas y 1 like, lo que sugiere validación comunitaria escasa.
- No se documentan sesgos específicos del modelo ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Counfield/Collisum-Engine-Qwen3.8-27B-CSQ-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Collisum Engine (sitio del autor): https://counfield.com

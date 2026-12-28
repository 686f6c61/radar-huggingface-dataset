# abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw

## Resumen
Gemma-4-31B-it-Heretic-FITQ2-3.0bpw es una versión cuantizada de la edición "Heretic" del modelo multimodal Gemma 4 de 31B, publicada por abliter8-ai. Hereda del modelo base `pitcany/gemma-4-31B-it-heretic` la edición de rechazo por ablación direccional (que intenta reducir las respuestas de rechazo del modelo instruct original de Google), junto con su capacidad image-text-to-text y una ventana de contexto extrapolada de 262.144 tokens en la ficha original.

El repositorio contiene los shards de pesos en formato safetensors cuantizados con FITQ 2.0 a 3,0 bits por peso (3.0 bpw) sobre 410 matrices de texto, lo que reduce el payload a 13,96 GB (13,00 GiB) y permite carga en GPUs consumer de 16 GB (con reparto entre dos tarjetas) o en una única RTX PRO 6000 de 48 GB. La librería de referencia es exllamav3, con kernels CUDA nativos y soporte de builders alternativos.

Es relevante porque ofrece una alternativa abierta y de baja huella para ejecutar un modelo de 31B multimodal con contexto muy largo, aunque a costa de una degradación appreciable en perplejidad (PPL 65,755 frente a 60,236 en BF16 de referencia). La información incluida no permite verificar los datos de especificaciones originales del Gemma 4 completo (arquitectura interna, entrenamiento, idiomas); se documentará como no disponible cuando proceda.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | derivada de Gemma 4 (31,27B, multimodal image-text-to-text); cuantización FITQ 2.0 sobre exllamav3 |
| Parámetros totales | 6.976.634.092 según metadatos del Hub (modelo explícitamente cuantizado a 3 bpw; el modelo original declarado en la model card es de 31,27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (heredado del modelo base); las ejecuciones registradas se realizaron con contexto 8.192 |
| Tipos de cuantización | 3-bit (3.0 bpw), códigos `fitq_q3k2p5`, `fitq_q4k6`, `fitq_q2k3p5`; se menciona una variante hermana `abeliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT` para RTX de 16 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (etiqueta del Hub); la model card enlaza además la Gemma 4 License (`license_link`) |
| Formato de pesos | safetensors (shards con Git LFS); librería exllamav3 |

## Arquitectura y entrenamiento
El checkpoint es el resultado de cuantizar con FITQ 2.0 el modelo `pitcany/gemma-4-31B-it-heretic`, que a su vez es Gemma 4 31B de Google con una edición Heretic de rechazo por ablación direccional (refusal edit) aplicada en el upstream. La cuantización se aplica a 410 matrices de texto con una asignación Trellis de 3,0 bpw y un reparto heterogéneo de códigos (`fitq_q3k2p5`: 213 matrices, `fitq_q4k6`: 192, `fitq_q2k3p5`: 80), optimizando el equilibrio entre tamaño y fidelidad.

Los metadatos cuantitativos publicados son: perplejidad 65,7550 frente a una referencia BF16 de 60,2356; KLD media 0,3694, KLD mediana 0,0577 y p90 0,7598. El autor informa de un 87,5% (35/40) de acierto en un conjunto interno uniforme de 4K, con desglose LCB 9/10, MATH 9/10, MMLU 10/10, IFEval 7/10 y 0 bloqueos. En una evaluación de rechazo con LLM judge (n=40+40) reporta 5,0% de rechazos dañinos y 0,0% de sobre-rechazo. No hay información sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación RLHF/DPO del modelo original.

## Capacidades
- Generación de texto conversacional y multimodal: entrada de texto e imagen (pipeline `image-text-to-text`).
- Razonamiento y soporte de matemáticas de forma evaluada (MATH 9/10 en la evaluación interna de 4K).
- Generación de código evaluada (LCB 9/10) y seguimiento de instrucciones (IFEval 7/10).
- Igualdad en MMLU 10/10 dentro de la evaluación interna del autor.
- Reducción de rechazos: la edición Heretic busca minimizar los rechazos dañinos mientras mantiene cerca un sobre-rechazo de 0,0% en el test del autor.
- No se documenta tool calling, function calling, capacidades de agentes ni uso de etiquetas think.

## Casos de uso
- Despliegue de un modelo multimodal en hardware de 16-32 GB: la cuantización a 3,0 bpw cabe en dos GPUs de 16 GB (RTX 5070 Ti + RTX 5060 Ti) o en una RTX PRO 6000 de 48 GB, lo que permite procesar texto e imagen sin infra de datacenter.
- Atención al cliente con contexto largo: los 262.144 tokens del modelo base permiten mantener conversaciones multi-turno con documentos largos cargados; las pruebas del autor emplearon 8.192 tokens con throughput de hasta 35,1 tok/s.
- Procesado de documentos y facturas: al aceptar texto e imagen, puede transcribir y resumir documentos escaneados en pipelines batch; la huella de 13,96 GB facilita el reparto entre dos tarjetas consumer.
- Generación de código asistida con baja latencia: los 23,9-35,1 tok/s en Dual 16 GB (B=1) y 34,6-35,1 tok/s (B=4) son suficientes para autocompletado en IDE con lotes grandes.
- Evaluación de investigación sobre seguridad y edición de rechazos: la edición Heretic más las métricas de rechazo (5%, 0% de sobre-rechazo) permiten reproducir trabajos de eval comparativos con un modelo abierto.
- Prototipado en estación de trabajo Windows/Linux con RTX consumer: requiere ExLlamaV3 CUDA nativo; no se registran pruebas fuera de Linux x86_64 y Ubuntu 26.04 ARM.
- Experimentación en Apple Metal / NAX: la model card declara compatibilidad con runtimes Apple Metal/NAX, aunque no hay ejecuciones registradas en esa plataforma en la información disponible.

## Benchmarks y rendimiento

| Benchmark (evaluación interna 4K del autor) | Resultado |
|---|---|
| Suite uniforme 4K (total) | 87,5% (35/40) |
| MMLU | 10/10 |
| MATH | 9/10 |
| LCB | 9/10 |
| IFEval | 7/10 |
| LLM-judge refusal (n=40+40) | 5,0% harmful / 0,0% over-refusal |

| Métrica de cuantización | Valor |
|---|---|
| PPL (modelo cuantizado) | 65,7550 |
| PPL referencia BF16 | 60,2356 |
| KLD media / mediana / p90 | 0,3694 / 0,0577 / 0,7598 |
| Peso en disco | 13,96 GB (13,00 GiB); repo 14,1 GB |

| Rendimiento medido | Entorno | Resultado |
|---|---|---|
| Tokens/s B=1 | Dual RTX 5070 Ti + RTX 5060 Ti (16+16 GB), exllamav3 nativo CUDA, contexto 8.192 | 23,9 / 35,1 tok/s |
| Tokens/s B=4 | mismo entorno | 34,6 / 35,1 tok/s |
| K Speed | kernel 5070 Ti | 1.283,0 GB/s, 0 derrames |
| Tokens/s B=1 con variante BASALT | RTX single 16 GB | 78,6 / 119,3 tok/s |
| RTX PRO 6000 Max-Q 48 GB | exllamav3-b12x-fitq2-cuda-opt2, contexto 8.192 | ejecución registrada (datos de tokens/s no indicados) |

No se han publicado resultados de benchmarks estándar (MMLU oficial, HumanEval, GSM8K) más allá de la evaluación interna del autor; los modelos comparables en la información disponible no aportan cifras propias.

## Requisitos de hardware
- VRAM estimada: 13,0-14,0 GB para los pesos; con KV cache para 8.192 tokens y overhead de exllamav3 se recomienda ≥16-18 GB en total, siendo seguras dos tarjetas de 16 GB o una GPU de 24 GB+ (la medición registrada con la RTX PRO 6000 es de 48 GB).
- GPUs recomendadas según datos: Dual NVIDIA GeForce RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB (Linux x86_64, `exllamav3-native-fitq2-cuda`); NVIDIA RTX PRO 6000 Blackwell Max-Q 48 GB (build `exllamav3-b12x-fitq2-cuda-opt2`).
- Consumer GPU: sí, en 2x16 GB; el autor deriva a la variante `3.0bpw-BASALT` para una única RTX de 16 GB (78,6/119,3 tok/s).
- Opciones de despliegue: exllamav3 (CUDA nativo), builders nativos, Apple Metal / NAX; experimentalmente `snapfit-build12-vk` sobre llama.cpp 1.2.0-dev (Vulkan) y Snapdragon X X1-26-100 con memoria unificada 32 GB.
- Latencia y throughput: 23,9/35,1 tok/s en B=1 y 34,6/35,1 tok/s en B=4 en Dual 16 GB; 78,6/119,3 tok/s en single 16 GB con BASALT; K Speed 1.283 GB/s en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw | 6,98B (cuantizado 3 bpw; base 31,27B) | 262.144 | 87,5% suite 4K; PPL 65,755 | Apache 2.0 | HF |
| abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT | 3,0 bpw | no disponible | 78,6/119,3 tok/s single 16 GB | Apache 2.0 | HF |
| pitcany/gemma-4-31B-it-heretic (modelo base) | 31,27B | 262.144 | no disponible | no disponible en esta ficha | HF |
| Otros modelos Gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo de alucinación: no evaluado de forma específica en la información disponible; el sobre-rechazo 0% no implica mejor calibración factual.
- Degradación de calidad por cuantización: la PPL empeora de 60,236 a 65,755 (+9,2%) y la KLD mediana es 0,0577 con p90 de 0,7598, lo que indica una cola de matrices más afectadas.
- Sesgos: no se documentan sesgos del modelo original ni del resultado Heretic en la información disponible; la edición de rechazos puede alterar la política de seguridad ante contenidos sensibles.
- Capacidades no verificadas: no se ha documentado tool calling, agentes ni modo de razonamiento explícito; el soporte multimodal (imagen) proviene del modelo base y no se han registrado pruebas de imagen en las ejecuciones del autor.
- Idioma: no hay confirmación de idiomas soportados; no se debe asumir rendimiento en castellano más allá de lo que ofrezca el modelo base.
- Licencia: la etiqueta del Hub es Apache 2.0, pero la model card enlaza la Gemma 4 License de Google; los usuarios deberían revisar ambos extremos antes de uso comercial (los términos pueden ser contradictorios).
- Requisito de infraestructura: solo hay ejecuciones verificadas en Linux x86_64 y Ubuntu 26.04.1 ARM; el uso en Windows, macOS o Apple Silicon queda por verificar pese a la mención a Metal/NAX.
- Versión de librería: la carga requiere un build específico `exllamav3` con kernels FITQ2; los tags son `exllamav3` y no llama.cpp estándar, lo que limita la portabilidad.
- Los números de benchmark son internos y con n=40 muestras, sin intervalo de confianza; no equivalen a benchmarks públicos oficiales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw
- Versión BASALT single 16 GB: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT
- Modelo base: https://huggingface.co/pitcany/gemma-4-31B-it-heretic
- Colección FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Licencia enlazada: https://ai.google.dev/gemma/docs/gemma_4_license
- Archivos del repositorio (revisión 8b750fe39594): https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw/tree/8b750fe395949b412d7ff6c54eff58793f454085
- Base (revisión 5d0f13cde1): https://huggingface.co/pitcany/gemma-4-31B-it-heretic/tree/5d0f13cde1

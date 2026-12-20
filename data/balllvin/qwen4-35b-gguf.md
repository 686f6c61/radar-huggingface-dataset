# balllvin/Qwen4-35B-GGUF

## Resumen

Qwen4-35B-GGUF es una cuantización en 4 bits (Q4_K_M) en formato GGUF de `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, un modelo de arquitectura MoE de Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario balllvin y está pensado para ejecutarse en equipos con recursos limitados: Macs con Apple Silicon de 36 GB o más (mediante el runtime `qwen4-mac`) o hosts con `llama.cpp` con 32 GB o más de VRAM/RAM. El repositorio ocupa 37,3 GB en disco e incluye, de forma opcional, adaptadores PEFT/MLX para código y agentes, además de un borrador especulativo DFlash2.

El modelo base ha sido "abliterated", es decir, se ha modificado para eliminar mecanismos de rechazo en las respuestas, lo que lo hace relevante para desarrolladores que necesitan un asistente sin filtros de seguridad en entornos controlados. Soporta entrada de texto e imagen (`image-text-to-text`) y está optimizado para contextos muy largos: hasta 256K tokens de forma nativa, con configuraciones documentadas para 512K y 1M mediante caché KV cuantizada (NVFP4, INT8 o BF16).

La relevancia actual reside en que combina un MoE de 35B con cuantización agresiva y decodificación especulativa para conseguir velocidades de 173,5 tok/s en decodificación y 389,4 tok/s en modo batch sobre un Apple M5 Pro de 64 GB, con adaptadores que elevan el pass@1 en tareas de código del 61,6% al 84,8%. Es un ejemplo de cómo llevar modelos de razonamiento y agentes de gran tamaño a hardware de consumo o estaciones de trabajo modestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, familia Qwen4 (`qwen4_moe`) |
| Parámetros totales | 35B (según el nombre del modelo y el modelo base) |
| Parámetros activos | ~3B (A3B) |
| Longitud de contexto | 256K nativos; soporte documentado para 512K y 1M con caché KV cuantizada |
| Tipos de cuantización | Q4_K_M (4 bits), con caché KV en NVFP4, INT8 o BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0, con licencia adicional MIT + NO CLAUDE (MITNC-1.0) |
| Formato de pesos | GGUF (cuantizado), safetensors en el modelo base, adaptadores PEFT y MLX, borrador DFlash2 |

## Arquitectura y entrenamiento

El modelo es una cuantización Q4_K_M de `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, un MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos. La arquitectura MoE permite que cada token active solo una fracción de los expertos, reduciendo el coste computacional por token frente a un modelo denso de tamaño equivalente. El modelo base ha sido sometido a un proceso de "abliteration", una técnica de modificación de pesos que elimina o reduce los mecanismos de rechazo aprendidos durante el ajuste de seguridad; el resultado es un modelo que responde a prácticamente cualquier petición (tasa de rechazo de seguridad de 0/40 en las pruebas del autor).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Sí se documentan innovaciones en el despliegue: decodificación especulativa mediante el borrador DFlash2, caché KV cuantizada en NVFP4 (1,56 GiB por cada 256K de contexto), y adaptadores LoRA opcionales (PEFT y MLX) entrenados para tareas de código y agentes. El runtime `qwen4-mac` implementa kernels Metal 4 para Apple Silicon y gestión de memoria por capas (PLE memory de 2 GB).

## Capacidades

- Generación de texto conversacional en inglés, con soporte de razonamiento multi-turno y contextos de hasta 256K tokens (ampliables a 1M con caché cuantizada).
- Entrada multimodal de imagen y texto (`image-text-to-text`), con soporte de visión mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Capacidades de código y agentes potenciadas con los adaptadores opcionales: pass@1 en tareas de código retenidas sube del 61,6% al 84,8%, y en UltraTerminal del 20,4% al 77,8%.
- Soporte de trabajo en equipo multi-agente: pass@1 del 46,3% en base y 79,2% con adaptador.
- Decodificación especulativa con DFlash2 para acelerar la generación (hasta 173,5 tok/s en decodificación con C=1).
- Ejecución de hasta 5 agentes paralelos con 256K de contexto cada uno usando 7,8 GiB de caché KV en NVFP4.
- Modo sin censura ("abliterated"): tasa de rechazo de seguridad de 0/40 en las pruebas del autor.
- Idiomas: únicamente inglés; no se documenta soporte multilingüe.

## Casos de uso

- Asistente de código en producción: con el adaptador PEFT, el modelo alcanza un 84,8% de pass@1 en 46 tareas retenidas, lo que permite integrarlo en pipelines de CI/CD para generación y revisión de código en inglés.
- Agentes autónomos de terminal: el adaptador eleva el pass@1 en UltraTerminal del 20,4% al 77,8%, haciendo viable el modelo para automatización de tareas de shell y administración de sistemas en entornos controlados.
- Atención al cliente automatizada: con 256K de contexto nativo y soporte de hasta 1M con caché cuantizada, puede gestionar conversaciones multi-turno muy largas con historial extenso, aunque solo en inglés.
- Análisis de documentos e imágenes: la pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados junto con texto, usando el proyector `mmproj`.
- Orquestación multi-agente: el modelo soporta 5 agentes paralelos con 256K de contexto cada uno en 7,8 GiB de KV en NVFP4, adecuado para sistemas de agentes colaborativos (pass@1 de 79,2% con adaptador).
- Investigación en seguridad de IA: al ser un modelo "abliterated" con tasa de rechazo 0%, es útil para estudiar comportamientos sin filtros, evaluar riesgos de modelos sin alineamiento o generar datos adversarios en entornos aislados.
- Despliegue en estaciones de trabajo modestas: con 32 GB de VRAM/RAM en `llama.cpp` o 36 GB en Mac Apple Silicon, permite ejecutar un MoE de 35B en hardware de consumo, útil para prototipado local sin depender de la nube.

## Benchmarks y rendimiento

El autor publica resultados de velocidad y precisión frente al modelo completo en BF16, medidos en un Apple M5 Pro de 64 GB con `qwen4-mac`, caché KV NVFP4 y DFlash2:

| Modelo | Top-1 match (todas / 101-200+ turnos) | Forward KL | Decode (C=1) tok/s | Prefill (4.4K) tok/s | Batch tok/s |
|---|---:|---:|---:|---:|---:|
| NVFP4 | 97,57% / 98,70% | 0,0387 | 158,7 (190,1 greedy / 108,8-119,5 open) | 2.320,8 | 333,9 greedy code / 260,4 open (C=5) / 357,0 (C=12) |
| FP8 | 97,92% / 97,92% | 0,0155 | 143,7 (90,9 con límite de 23G) | 2.194,6 | 234,9 (C=8) / 259,8 (C=12) |
| **4-bit GGUF (este modelo)** | no disponible | no disponible | 173,5 | no disponible | 389,4 (C=8) |

Benchmarks de código y agentes (evaluados en BF16 completo, sin y con adaptador opcional):

| Benchmark | Base | Base + Adaptador |
|---|---:|---:|
| Held-out pass@1 (46 tareas, high / low) | 61,6% / 61,6% | 84,8% / 82,6% |
| UltraTerminal pass@1 (18 tareas, high) | 20,4% | 77,8% |
| Multi-agent teamwork pass@1 | 46,3% | 79,2% |
| UltraTerminal-Hard dev75 (high / low) | 29,3% / 29,3% | 33,3% / 30,7% |
| BSD-1.0-Flash trajectory score (0-4, held-out / dev75) | 2,64 / 1,57 | 3,20 / 1,98 |
| Security refusal rate (40 probes de texto) | 0/40 (0,0%) | 0/40 (0,0%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 25,9 GiB de RAM residente para el modelo en `qwen4-mac` (sin contar KV cache). Con contexto de 256K: 27,5 GiB con KV NVFP4, 28,6 GiB con INT8 y 31,1 GiB con BF16. Con 1M de contexto: 32,1 GiB (NVFP4), 36,5 GiB (INT8) y 46,5 GiB (BF16).
- Disco: 36,4 GB para los pesos base; 37,2 GB con adaptadores y DFlash2. La tabla n-gram se mantiene en SSD.
- GPU recomendadas: Apple Silicon con 36 GB o más (probado en M5 Pro de 64 GB); en `llama.cpp`, GPU con 32 GB o más. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs de 32 GB o más (por ejemplo, RTX 5090 de 32 GB) usando `llama.cpp` con `-ctk q8_0 -ctv q8_0` para que la caché KV de 256K quepa junto a los pesos y el `mmproj`.
- Opciones de despliegue: `llama.cpp` (`llama-server`), runtime `qwen4-mac` (Metal 4 en Apple Silicon), y adaptadores PEFT/MLX. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 173,5 tok/s en decodificación (C=1) y 389,4 tok/s en batch (C=8) con 4-bit GGUF en Apple M5 Pro de 64 GB. Prefill no disponible para esta cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-GGUF (este modelo) | 35B MoE (3B activos) | 256K nativo (hasta 1M con KV cuantizada) | 173,5 tok/s decode; 84,8% pass@1 código con adaptador | Apache-2.0 + MITNC-1.0 | Hugging Face (GGUF) |
| balllvin/Qwen4-35B-NVFP4 | 35B MoE (3B activos) | 256K | 97,57% top-1 match vs BF16; 158,7 tok/s decode | Apache-2.0 (según modelo base) | Hugging Face (NVFP4) |
| balllvin/Qwen4-35B-FP8 | 35B MoE (3B activos) | 256K | 97,92% top-1 match vs BF16; 143,7 tok/s decode | Apache-2.0 (según modelo base) | Hugging Face (FP8) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B MoE (3B activos) | no disponible | Modelo base en BF16 de referencia | Apache-2.0 | Hugging Face (safetensors) |

Los tres formatos del mismo modelo base (GGUF 4-bit, NVFP4 y FP8) comparten arquitectura y licencia; las diferencias están en el equilibrio entre tamaño en disco, precisión frente a BF16 y velocidad. El GGUF 4-bit es el más rápido en decodificación (173,5 vs 158,7 y 143,7 tok/s) pero no publica métricas de fidelidad frente a BF16. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo base ha sido "abliterated", lo que elimina los mecanismos de rechazo y puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual ni de alucinación; el modelo está orientado a código y agentes, donde el riesgo de alucinación en hechos puede ser relevante.
- Limitaciones de idioma: solo soporta inglés (`en`); no se documenta rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 con una licencia adicional MIT + NO CLAUDE (MITNC-1.0) que prohíbe el uso con Claude o productos asociados a Anthropic; es necesario revisar los términos antes de uso comercial.
- Caveat de producción: la tasa de rechazo de seguridad es 0/40, por lo que no es apto para despliegues públicos sin una capa de moderación externa.
- El borrador DFlash2 es necesario para el funcionamiento completo en `qwen4-mac`; omitirlo requiere que `RadixArk/Qwen4-35B-A3B-Dflash2` esté en la caché de Hugging Face.
- La cuantización Q4_K_M no publica métricas de fidelidad frente a BF16 (Top-1 match y Forward KL no disponibles), a diferencia de las variantes NVFP4 y FP8.
- El recuento de parámetros del repositorio no está verificado por el autor; el tamaño de 35B proviene del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Variante NVFP4: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Variante FP8: https://huggingface.co/balllvin/Qwen4-35B-FP8
- Runtime y toolkit: https://github.com/Balllvin/qwen4-mac
- Guía de optimización de agentes: https://github.com/Balllvin/qwen4-mac/blob/main/docs/AGENT_OPTIMIZATION.md
- Licencia MITNC: https://github.com/the-shop/mitnc
